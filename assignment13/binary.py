num = int(input("Enter a number: "))
value = abs(num)
binary = ""

if value == 0:
    binary = "0"
else:
    while value > 0:
        binary = str(value % 2) + binary
        value = value // 2

if num < 0:
    binary = "-" + binary

print(binary)
