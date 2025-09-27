
username = input("Enter your username: ")

min_length = 6
max_length = 12
allowed_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_"

if len(username) < min_length or len(username) > max_length:
    print(f"Error: Username must be between {min_length} and {max_length} characters long.")
else:
    is_valid_chars = True
    for char in username:
        if char not in allowed_chars:
            is_valid_chars = False
            break
    
    if not is_valid_chars:
        print(f"Error: Username can only contain letters, numbers, and underscores.")
    else:
        print(f"Username '{username}' is valid. Welcome!")