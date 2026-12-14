from streamlit import user


name = input("Tell me your name: ")


def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    else:
        return "Sorry, I need more information."


def canteen_agent(question):
    question = question.lower()

    if "timing" in question or "hours" in question or "open" in question:
        return "The canteen is open from 8 AM to 6 PM."

    elif "menu" in question or "food" in question or "lunch" in question:
        return "The canteen serves breakfast, lunch, snacks and beverages."

    elif "location" in question or "where" in question:
        return "The canteen is located near the main academic block."

    elif "payment" in question or "pay" in question:
        return "Please check at the canteen counter for accepted payment methods."

    else:
        return "Sorry, I can help with canteen timings, menu, location and payment."


def labs_and_libraries_agent(question):
    question = question.lower()

    if "lab" in question:
        if "timing" in question or "hours" in question or "open" in question:
            return "College labs are open from 9 AM to 5 PM on working days."
        elif "booking" in question or "available" in question or "reserve" in question:
            return "Lab bookings must be made through the respective department or lab in-charge."
        elif "equipment" in question or "computer" in question or "software" in question:
            return "Lab equipment and software are for academic use; follow the lab in-charge's instructions."
        else:
            return "For lab details, ask about timings, booking or available equipment."

    elif "library" in question:
        if "timing" in question or "hours" in question or "open" in question:
            return "The library is open from 8 AM to 7 PM on working days."
        elif "borrow" in question or "book" in question or "issue" in question:
            return "Students can borrow books with a valid college ID and follow the library due-date rules."
        elif "catalog" in question or "search" in question or "find" in question:
            return "Use the library catalog or ask the librarian to find books and reference materials."
        else:
            return "For library details, ask about timings, borrowing, books or the catalog."

    else:
        return "Sorry, I can help with lab and library information."


print(
    f"AI STUDENT ASSISTANT: Hello, {name}! I can answer college questions, canteen details, and lab or library information. Type 'exit' to end the conversation.")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    lower_input = user_input.lower()

    if any(word in lower_input for word in ("canteen", "food", "menu", "lunch", "snack")):
        response = canteen_agent(user_input)
    elif any(word in lower_input for word in ("lab", "library", "book", "equipment", "catalog")):
        response = labs_and_libraries_agent(user_input)
    else:
        response = student_agent(user_input)

    print("Agent:", response)

# feature1 -
# Added a dedicated Canteen Agent.
# Handles questions about timings and operating hours.
# Provides menu and available food details.
# Shares the canteen location.
# Explains payment-related information through keyword-based responses.

# feature2-

# Added a Labs and Libraries Agent.
# Handles lab timings, bookings, and equipment queries.
# Provides library timings and borrowing information.
# Supports catalog searches and book-related questions.
# Uses keyword detection to return relevant responses.

# mcq
# 1  B. Work toward a goal by observing, deciding and acting
# 2  A. Tool
# 3  B. Retain relevant previous information
# 4  C. Python
# 5  A. It can plan and take actions using tools

# explanation
# Agent1 - The Canteen Agent handles food and canteen-related questions.
# When the program receives a user query, it converts the text to lowercase for easy matching.
#  It checks for keywords such as timing, hours, open, menu, food, lunch, location, where, and payment.
# The agent returns operating hours, menu details, location, or payment guidance based on the matched keyword.
# If no relevant keyword is found, it shows a helpful fallback message.
# Query routing also sends canteen-related terms to this agent.
#  This is implemented through the canteen_agent() function in day1.py.

# Agent2 - The Labs and Libraries Agent handles queries related to college labs and library services.
#  It converts the user's input to lowercase and checks whether the question is about a lab or a library.
# For lab queries, it handles timings, bookings, available resources, computers, software, and equipment.
# For library queries, it handles timings, borrowing, book searches, and the catalog.
# If the query is missing enough detail, the agent provides a more specific prompt.
#  The main program detects terms such as lab, library, book, equipment, and catalog and sends the question to this agent through labs_and_libraries_agent() in day1.py.
