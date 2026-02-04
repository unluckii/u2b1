# ============================================
# Creating Sets
# ============================================

# Method 1: Using curly braces {}
fruits = {'apple', 'banana', 'cherry'}
print(fruits)  # {'cherry', 'banana', 'apple'} - order may vary!

# Method 2: Using set() constructor
numbers = set([1, 2, 3, 2, 1])  # From a list
print(numbers)  # {1, 2, 3} - duplicates removed!

# Converting string to set (each character becomes an element)
letters = set('hello')
print(letters)  # {'h', 'e', 'l', 'o'} - only one 'l'!

# Creating an empty set
empty_dict = {}        # This is a DICTIONARY!
empty_set = set()      # This is a SET!

print(type(empty_dict))  # <class 'dict'>
print(type(empty_set))   # <class 'set'>

# Demonstrating set characteristics
my_set = {3, 1, 4, 1, 5, 9, 2, 6}
print(my_set)  # {1, 2, 3, 4, 5, 6, 9} - sorted? No! Just happens to look that way

# Cannot index into a set
# print(my_set[0])  # TypeError: 'set' object is not subscriptable

# But you CAN iterate through a set
for num in my_set:
    print(num, end=' ')  # Prints each number (order not guaranteed)

# Fast membership testing - this is where sets SHINE!
print(5 in my_set)   # True - checked instantly!
print(10 in my_set)  # False

# ============================================
# Adding Elements
# ============================================
colors = {'red', 'blue'}

# add() - Add a single element
colors.add('green')
print(colors)  # {'red', 'blue', 'green'}

# Adding a duplicate does nothing (no error!)
colors.add('red')
print(colors)  # {'red', 'blue', 'green'} - still only one 'red'

# update() - Add multiple elements from any iterable
colors.update(['yellow', 'purple'])
print(colors)  # {'red', 'blue', 'green', 'yellow', 'purple'}

# You can even update from a string (each char is added)
letters = set()
letters.update('abc')
print(letters)  # {'a', 'b', 'c'}

# ============================================
# Removing Elements
# ============================================
fruits = {'apple', 'banana', 'cherry', 'date'}

# remove() - Remove an element (raises KeyError if not found!)
fruits.remove('banana')
print(fruits)  # {'apple', 'cherry', 'date'}

# fruits.remove('mango')  # KeyError: 'mango'

# discard() - Remove an element (NO error if not found - safer!)
fruits.discard('cherry')  # Removes cherry
fruits.discard('mango')   # Does nothing, no error!
print(fruits)  # {'apple', 'date'}

# pop() - Remove and return an ARBITRARY element
removed = fruits.pop()
print(f"Removed: {removed}")  # Could be 'apple' or 'date'!

# clear() - Remove ALL elements
fruits.clear()
print(fruits)  # set()


#✏️ Try It Yourself!

#Create a set of 5 numbers.
# Practice using add(), remove(), and discard().
# What happens when you try to remove something that isn't there?

colors: {"red", "blue", "green"}
colors.add("yellow")
print(colors)

# Let's work with two sets
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# ============================================
# UNION (|) - All elements from BOTH sets
# ============================================
print(A | B)            # {1, 2, 3, 4, 5, 6}
print(A.union(B))       # {1, 2, 3, 4, 5, 6}

# ============================================
# INTERSECTION (&) - Only elements in BOTH sets
# ============================================
print(A & B)            # {3, 4}
print(A.intersection(B)) # {3, 4}

# ============================================
# DIFFERENCE (-) - Elements in A but NOT in B
# ============================================
print(A - B)            # {1, 2}
print(A.difference(B))   # {1, 2}
print(B - A)            # {5, 6} - Order matters!

# ============================================
# SYMMETRIC DIFFERENCE (^) - Elements in A OR B, but NOT both
# ============================================
print(A ^ B)            # {1, 2, 5, 6}
print(A.symmetric_difference(B))  # {1, 2, 5, 6}

# Method advantage: Works with any iterable!
my_set = {1, 2, 3}
my_list = [3, 4, 5]

print(my_set.union(my_list))  # {1, 2, 3, 4, 5} - Works!
# print(my_set | my_list)  # TypeError! Can't use | with a list

small = {1, 2}
big = {1, 2, 3, 4}
same = {1, 2}
different = {5, 6}

# issubset() - Is every element of small also in big?
print(small.issubset(big))     # True - {1,2} ⊆ {1,2,3,4}
print(small <= big)            # True - same thing with operator

# issuperset() - Does big contain all elements of small?
print(big.issuperset(small))   # True - {1,2,3,4} ⊇ {1,2}
print(big >= small)            # True - same thing with operator

# Proper subset/superset (must be different sizes)
print(small < big)             # True - proper subset
print(small < same)            # False - same size!
print(small <= same)           # True - subset (can be equal)

# isdisjoint() - Do the sets share ANY elements?
print(small.isdisjoint(different))  # True - no shared elements
print(small.isdisjoint(big))        # False - they share 1 and 2

# ============================================
# Example 1: Remove Duplicates from a List
# ============================================
names = ['alice', 'bob', 'alice', 'carol', 'bob', 'alice']
unique_names = list(set(names))
print(unique_names)  # ['carol', 'alice', 'bob'] - order may vary!

# ============================================
# Example 2: Find Common Friends
# ============================================
alice_friends = {'bob', 'carol', 'dave', 'eve'}
bob_friends = {'alice', 'carol', 'frank', 'eve'}

mutual_friends = alice_friends & bob_friends
print(f"Mutual friends: {mutual_friends}")  # {'carol', 'eve'}

# ============================================
# Example 3: Fast Membership Checking
# ============================================
valid_users = {'admin', 'moderator', 'user', 'guest'}

def check_role(role):
    if role in valid_users:  # O(1) - instant!
        print(f"✅ '{role}' is a valid role")
    else:
        print(f"❌ '{role}' is NOT valid")

check_role('admin')    # ✅ 'admin' is a valid role
check_role('hacker')   # ❌ 'hacker' is NOT valid

# ============================================
# Example 4: Set Comprehension
# ============================================
# Just like list comprehension, but with {}
squares = {x**2 for x in range(1, 6)}
print(squares)  # {1, 4, 9, 16, 25}

# With condition
evens = {x for x in range(10) if x % 2 == 0}
print(evens)  # {0, 2, 4, 6, 8}

friend1 = ['Inception', 'Avatar', 'Titanic', 'Matrix']
friend2 = ['Avatar', 'Jaws', 'Matrix', 'Alien']
s1 = set(friend1)
s2 = set(friend2)

# Movies they both like (intersection)
both_like = s1 & s2

# All unique movies (union)
all_unique = s1 | s2

# Movies only friend1 likes (difference)
only_friend1 = s1 - s2

print("Both like:", both_like)         # {'Avatar', 'Matrix'}
print("All unique:", all_unique)       # {'Inception', 'Avatar', 'Titanic', 'Matrix', 'Jaws', 'Alien'}
print("Only friend1:", only_friend1)   # {'Inception', 'Titanic'}

# Creating a frozenset
immutable = frozenset([1, 2, 3])
print(immutable)  # frozenset({1, 2, 3})

# Cannot modify!
# immutable.add(4)  # AttributeError: no 'add' method

# Why use frozenset?
# 1. Can be used as dictionary keys
groups = {
    frozenset(['alice', 'bob']): 'Team A',
    frozenset(['carol', 'dave']): 'Team B'
}

# 2. Can be elements in another set
set_of_sets = {frozenset([1, 2]), frozenset([3, 4])}
print(set_of_sets)  # {frozenset({1, 2}), frozenset({3, 4})}