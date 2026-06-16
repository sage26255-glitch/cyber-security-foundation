import string

print("=== Mini Cybersecurity Checker ===")
print("1. Check password strength")
print("2. Check website / link")
print("3. Check message for scam")

choice = input("Choose an option (1-3): ")

# =========================
# OPTION 1: PASSWORD CHECK
# =========================
if choice == "1":
    password = input("Enter password: ")
    score = 0
    reasons = []

    if len(password) >= 8:
        score += 2
    else:
        reasons.append("Password is too short")

    if any(c.isupper() for c in password):
        score += 2
    else:
        reasons.append("No uppercase letters")

    if any(c.islower() for c in password):
        score += 1
    else:
        reasons.append("No lowercase letters")

    if any(c.isdigit() for c in password):
        score += 2
    else:
        reasons.append("No numbers")

    if any(c in string.punctuation for c in password):
        score += 2
    else:
        reasons.append("No symbols")

    if score <= 3:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\nResult:", strength)
    if reasons:
        print("Issues:")
        for r in reasons:
            print("-", r)

# =========================
# OPTION 2: LINK CHECKER
# =========================
elif choice == "2":
    link = input("Enter the website link: ")
    reasons = []

    if "-" in link:
        reasons.append("Contains dashes")

    keywords = ["login", "verify", "secure", "account"]
    for word in keywords:
        if word in link.lower():
            reasons.append(f"Contains keyword '{word}'")

    brands = ["google", "paypal", "mtn", "facebook", "instagram"]
    for brand in brands:
        if brand in link.lower() and "-" in link:
            reasons.append(f"Possible impersonation of {brand}")

    if reasons:
        print("\nResult: Suspicious")
        print("Reasons:")
        for r in reasons:
            print("-", r)
        print("Advice: Do not click. Type the official website manually.")
    else:
        print("\nResult: No obvious red flags found")

# =========================
# OPTION 3: SCAM MESSAGE CHECK
# =========================
elif choice == "3":
    message = input("Paste the message: ").lower()
    reasons = []

    urgency_words = ["now", "immediately", "urgent", "today", "last warning"]
    fear_words = ["suspended", "blocked", "violated", "hacked", "banned"]
    authority_words = ["admin", "support", "security", "management", "it"]

    for word in urgency_words:
        if word in message:
            reasons.append("Uses urgency")

    for word in fear_words:
        if word in message:
            reasons.append("Uses fear")

    for word in authority_words:
        if word in message:
            reasons.append("Claims authority")

    if reasons:
        print("\nResult: Suspicious")
        print("Reasons:")
        for r in reasons:
            print("-", r)
        print("Advice: Do not reply. Verify through official channels.")
    else:
        print("\nResult: No obvious scam indicators found")

else:
    print("Invalid choice")
