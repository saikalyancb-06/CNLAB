
def crcDivision(data, generator):
    data = list(data)
    genLen = len(generator)

    for i in range(len(data) - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                if data[i + j] == generator[j]:
                    data[i + j] = '0'
                else:
                    data[i + j] = '1'

    return ''.join(data)


# Read generator polynomial
generator = input("Enter the generation polynomial:\n")
genLen = len(generator)

print("Generator polynomial is CRC-CCITT:", generator)

# Read message
message = input("Enter the message:\n")
msgLen = len(message)

# Append zeros
temp = message + '0' * (genLen - 1)

print("\nMessage polynomial appended with zeros:")
print(temp)

# Perform CRC division
temp = crcDivision(temp, generator)

# Extract checksum
checksum = temp[msgLen:]

print("Checksum (remainder):")
print(checksum)

# Append checksum to original message
transmitted = message + checksum

print("\nMessage with checksum appended:")
print(transmitted)

# Receive the transmitted message
received = input("Enter the received message:\n")

# Perform CRC checking
temp = crcDivision(received, generator)

# Check remainder
remainder = temp[-(genLen - 1):]

if remainder == '0' * (genLen - 1):
    print("Received polynomial is error-free")
else:
    print("Received polynomial contains error")
