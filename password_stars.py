MINIMUM_LENGTH = 6

password = input("Password: ")
while len(password) > MINIMUM_LENGTH:
    print(f"Minimum length {MINIMUM_LENGTH} character long")
    password = input("Password: ")
print("*" * len(password))
