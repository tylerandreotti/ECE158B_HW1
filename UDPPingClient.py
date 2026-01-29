import socket
import time

SERVER_IP = '127.0.0.1'
SERVER_PORT = 12000
TIMEOUT = 1  
NUM_PINGS = 10

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
clientSocket.settimeout(TIMEOUT)

rtts = []
packets_sent = 0
packets_received = 0

print(f"Pinging {SERVER_IP}:{SERVER_PORT} with {NUM_PINGS} packets...\n")

for sequence_number in range(1, NUM_PINGS + 1):
    send_time = time.time()
    message = f"PING {sequence_number} {send_time}"
    
    try:
        clientSocket.sendto(message.encode(), (SERVER_IP, SERVER_PORT))
        packets_sent += 1
        
        start_time = time.time()
        response, _ = clientSocket.recvfrom(1024)
        end_time = time.time()
        
        rtt = (end_time - start_time) * 1000  
        rtts.append(rtt)
        packets_received += 1
        
        print(f"Reply from {SERVER_IP}: seq={sequence_number} time={rtt:.2f} ms")

    except socket.timeout:
        print(f"Request timed out for seq={sequence_number}")

    except ConnectionResetError:
        # Windows-specific: happens when server port is unreachable
        print(f"Connection reset for seq={sequence_number} (Server not running?)")
    
    except OSError as e:
        # Catch any other socket errors
        print(f"Socket error for seq={sequence_number}: {e}")

clientSocket.close()
packets_lost = packets_sent - packets_received
loss_percentage = (packets_lost / packets_sent) * 100

print("\n--- Ping statistics ---")
print(f"{packets_sent} packets transmitted, {packets_received} packets received, {loss_percentage:.2f}% packet loss")
if rtts:
    print(f"Round-trip min/avg/max = {min(rtts):.2f}/{sum(rtts)/len(rtts):.2f}/{max(rtts):.2f} ms")
else:
    print("No RTT data available.")
print("-----------------------")

