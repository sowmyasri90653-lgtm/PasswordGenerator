"""
Password Generator (CLI)
- Secure random using `secrets`
- Options for length, include/exclude uppercase, lowercase, digits, symbols
- Optional clipboard copy if `pyperclip` is installed
Run: Open this file in IDLE and press F5
"""

import secrets
import string

# Try to import pyperclip; clipboard support is optional
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except Exception:
    CLIPBOARD_AVAILABLE = False

def build_charset(use_upper, use_lower, use_digits, use_symbols):
    charset = ""
    if use_upper:
        charset += string.ascii_uppercase
    if use_lower:
        charset += string.ascii_lowercase
    if use_digits:
        charset += string.digits
    if use_symbols:
        # a safe set of symbols
        charset += "!@#$%^&*()-_=+[]{};:,.<>/?"
    return charset

def generate_password(length, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    charset = build_charset(use_upper, use_lower, use_digits, use_symbols)
    if not charset:
        raise ValueError("Character set is empty. Enable at least one character type.")
    # Ensure at least one of each selected type is present (if possible)
    password_chars = []
    types = []
    if use_upper: types.append(string.ascii_uppercase)
    if use_lower: types.append(string.ascii_lowercase)
    if use_digits: types.append(string.digits)
    if use_symbols: types.append("!@#$%^&*()-_=+[]{};:,.<>/?")
    # Guarantee inclusion of one character per selected type (if length allows)
    if length >= len(types):
        for t in types:
            password_chars.append(secrets.choice(t))
        # Fill the rest
        for _ in range(length - len(password_chars)):
            password_chars.append(secrets.choice(charset))
        # Shuffle securely
        secrets.SystemRandom().shuffle(password_chars)
        return "".join(password_chars)
    else:
        # If length smaller than number of selected types, just pick randomly
        return "".join(secrets.choice(charset) for _ in range(length))

def yes_no_input(prompt, default=True):
    d = "Y/n" if default else "y/N"
    resp = input(f"{prompt} ({d}): ").strip().lower()
    if resp == "":
        return default
    return resp[0] == "y"

def main():
    print("=== Secure Password Generator ===\n")

    try:
        length = int(input("Password length (e.g. 12): ").strip() or "12")
    except ValueError:
        print("Invalid number — using default length 12.")
        length = 12

    use_upper = yes_no_input("Include UPPERCASE letters?", True)
    use_lower = yes_no_input("Include lowercase letters?", True)
    use_digits = yes_no_input("Include digits?", True)
    use_symbols = yes_no_input("Include symbols (e.g. !@#$)?", True)

    try:
        pwd = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    except ValueError as e:
        print("Error:", e)
        return

    print("\nGenerated password:\n")
    print(pwd)
    print()

    if CLIPBOARD_AVAILABLE:
        try:
            pyperclip.copy(pwd)
            print("Password copied to clipboard.")
        except Exception:
            print("Could not copy to clipboard (pyperclip copy failed).")
    else:
        print("Tip: install `pyperclip` to enable clipboard copy (pip install pyperclip).")

    # Optionally generate more
    while yes_no_input("Generate another password?", False):
        try:
            pwd = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
            print("\n" + pwd + "\n")
            if CLIPBOARD_AVAILABLE:
                try:
                    pyperclip.copy(pwd)
                    print("Password copied to clipboard.")
                except Exception:
                    print("Could not copy to clipboard.")
        except Exception as e:
            print("Error:", e)
            break

    print("\nDone. Keep your passwords safe!")

if __name__ == "__main__":
    main()
