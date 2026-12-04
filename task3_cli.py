import ipaddress

print("Welcome to Network Automation")

device_name = input("Enter Device Name: ")
ip_address = input("Enter IPv4 Address: ")

print("\nDevice Information")
print("------------------")
print("Device Name:", device_name)

try:
    ipaddress.IPv4Address(ip_address)
    print("IP Address:", ip_address)
    print("Status: Valid IPv4 Address")

except ipaddress.AddressValueError:
    print("IP Address:", ip_address)
    print("Status: Invalid IPv4 Address")