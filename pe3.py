#python_code_here

 #two functions
"""
 A. Create an encoding function called encode that takes two arguments:
 input_text, which is the text to be encrypted, and
 shift, which is the number of places to shift along the alphabet to where the replacing letter resides.
 The function should return a tuple that consists of two items:
 1. a list of all lowercase letters of the English alphabet, and
 2. the encoded text 
"""
import datetime 
import string

def encode(input_text, shift):
    alphabet = list(string.ascii_lowercase)
    encoded_text = ""

    for char in input_text:
        if char.isalpha():
            is_upper = char.isupper()
            base = ord('A') if is_upper else ord('a')
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            encoded_text += shifted_char
        else:
            encoded_text += char # keep non-alphabet characters unchanged

    return (alphabet, encoded_text)


"""
Create a decoding function called decode that takes two arguments:
input_text, which is the text to be decrypted, and shift, which is 
the number of places to shift along the alphabet to where the replacing 
letter resides. The function should return only the decoded text.
Examples of function calls for the decode function:
decode ("d", 3) 
    # should return "a" decode (" efg", 4 ) 
    # should return " abc " decode (" abc", 3 ) 
    # # should return " xyz " decode ("m!n,2?", 3)
    # # should return "j!K,2 ?"
"""
 
def decode(input_text, shift):
    decoded_text = ""

    for char in input_text:
        if char.isalpha():
            is_upper = char.isupper()
            base = ord('A') if is_upper else ord('a')
            # Shift backwards for decoding
            shifted_char = chr((ord(char) - base - shift) % 26 + base)
            decoded_text += shifted_char
        else:
            decoded_text += char  # keep non-alphabet characters unchanged

    return decoded_text


# Class named BankAccount and its attributes

class BankAccount:
    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        self.name = name
        self.ID = ID
        self.creation_date = creation_date or datetime.date.today()

        # Validate creation_date
        if self.creation_date > datetime.date.today():
            raise Exception("Account creation date cannot be in the future.")

        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposit successful. New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        self.balance -= amount
        print(f"Withdrawal successful. New balance: ${self.balance:.2f}")

    def view_balance(self):
        print(f"Current balance: ${self.balance:.2f}")
        return self.balance


# Create another subclass named SavingsAccounts

class SavingsAccount(BankAccount):
    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        super().__init__(name, ID, creation_date, balance)

    def withdraw(self, amount):
        today = datetime.date.today()
        account_age = (today - self.creation_date).days

        # Rule 1: Account must be 180+ days old
        if account_age < 180:
            print(f"Withdrawal denied. Account must be at least 180 days old (currently {account_age} days).")
            return

        # Rule 2: No overdrafts
        if amount > self.balance:
            print(f"Withdrawal denied. Insufficient funds. Balance: ${self.balance:.2f}")
            return

        # If both rules pass, allow withdrawal
        self.balance -= amount
        print(f"Withdrawal successful. New balance: ${self.balance:.2f}")
        
        
# Create another class named CheckingAccount

class CheckingAccount(BankAccount):
    OVERDRAFT_FEE = 30  # constant fee

    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        super().__init__(name, ID, creation_date, balance)

    def withdraw(self, amount):
        self.balance -= amount

        # If balance goes negative, apply overdraft fee
        if self.balance < 0:
            self.balance -= self.OVERDRAFT_FEE
            print(f"Overdraft! A ${self.OVERDRAFT_FEE:.2f} fee has been applied.")

        print(f"Withdrawal processed. New balance: ${self.balance:.2f}")

