def first_non_repeating(s):
    for char in s:
        if s.count(char) == 1:
            return char
    return None

# Test cases
print(first_non_repeating("Hello"))  # "H"
print(first_non_repeating("Swiss"))  # "w"
print(first_non_repeating("aabbcc"))  # None