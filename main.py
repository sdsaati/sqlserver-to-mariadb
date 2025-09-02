# Example using Python with pyodbc and mysql-connector
import pyodbc
import mariadb

# Extract from SQL Server
def extract_data():
    conn = pyodbc.connect('DRIVER={SQL Server};SERVER=your_server;DATABASE=your_db;UID=user;PWD=password')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM old_table")
    return cursor.fetchall()

# Transform and Load to MariaDB
def load_data(transformed_data):
    try:
        conn = mariadb.connect(
            host='localhost',
            database='new_db',
            user='user',
            password='password'
        )
        cursor = conn.cursor()
        
        for row in transformed_data:
            # Transform data here
            transformed_row = transform_row(row)
            
            cursor.execute("""
                INSERT INTO new_table (col1, col2, col3) 
                VALUES (%s, %s, %s)
            """, transformed_row)
        
        conn.commit()
    except mariadb.Error as e:
        print(f"Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def transform_row(old_row):
    # Your transformation logic here
    return (old_row[0], old_row[1], old_row[2])