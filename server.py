import socket
import os

sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)

server_address = "/tmp/socket_file"

try:
    os.unlink(server_address)
except FileNotFoundError:
    pass

print("starting up on {}".format(server_address))

sock.bind(server_address)

while True:
    print("\nwaiting to receive message")

    data, address = sock.recvfrom(4096)

    print("received {}".format(len(data), address))

    print(data.decode())

    response_message = input("Enter the response message: ")

    if response_message:
        sent = sock.sendto(response_message.encode(), address)
        print("sent {} bytes back to {}".format(sent, address))

