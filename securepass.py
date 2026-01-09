import re
import hashlib

def check_strength(password):
    length = len(password) >= 8
    upper = re.search(r"[A-Z]", password)
    lower = re.search(r"[a-z]", password)
    digit = re.search(r"[0-9]", password)
    special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

    score = sum(bool(x) for x in [length, upper, lower, digit, special])

    if score >= 4:
        return "STRONG"
    elif score == 3:
        return "MEDIUM"
    else:
        return "WEAK"

def hash_password(password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return hashed

def main():
    password = input("Enter a password: ")

    strength = check_strength(password)
    print(f"Password strength: {strength}")

    hashed = hash_password(password)
    print(f"SHA-256 Hash: {hashed}")

if __name__ == "__main__":
    main()
