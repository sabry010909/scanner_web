import re

KEYWORDS = {"if", "else", "while", "int", "float", "return", "for", "break"}
OPERATORS = {"+", "-", "*", "/", "=", "==", "!=", "<", ">", "<=", ">="}
SEPARATORS = {"(", ")", "{", "}", ";", ",", "[", "]", ":"}

symbol_table = []

def fsa_identifier(text):
    return re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_]*", text) is not None

def fsa_number(text):
    return re.fullmatch(r"[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?", text) is not None

def is_comment(token):
    return token.startswith("//") or token.startswith("/*")

def add_to_symbol_table(identifier):
    for entry in symbol_table:
        if entry["name"] == identifier:
            return
    symbol_table.append({"name": identifier, "type": "unknown", "value": None})

def classify_token(token):
    if is_comment(token):
        return "Comment"
    elif token in KEYWORDS:
        return "Keyword"
    elif token in OPERATORS:
        return "Operator"
    elif token in SEPARATORS:
        return "Separator"
    elif fsa_identifier(token):
        add_to_symbol_table(token)
        return "Identifier"
    elif fsa_number(token):
        return "Number"
    elif re.fullmatch(r'"[^"\n]*"', token):
        return "String Literal"
    else:
        return "Unknown token (lexical error)"

def tokenize_input(text):
    global symbol_table
    symbol_table = []

    token_pattern = re.compile(r'''
        (//[^\n]*)                 |  # single-line comment
        (/\*.*?\*/)                |  # multi-line comment
        ("[^"\n]*")                |  # String literal
        (==|!=|<=|>=|[+\-*/=<>])   |  # Operators
        ([a-zA-Z_][a-zA-Z0-9_]*)   |  # Identifiers
        ([0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?) |  # Numbers
        ([;(){}\[\],.:])           |  # Separators
        (\S+)                      # Unknown
    ''', re.VERBOSE)

    result = []
    for match in token_pattern.finditer(text):
        token = match.group(0)
        token_type = classify_token(token)
        result.append((token, token_type))
    return result, symbol_table
