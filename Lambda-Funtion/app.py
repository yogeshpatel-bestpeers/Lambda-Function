import json

def lambda_handler(event, context):
   
    print(f"Received event: {json.dumps(event)}")
    
    name = event.get('name', 'Stranger')
    
    return {
        'statusCode': 200,
        'body': json.dumps(f'Hello {name}, greetings from AWS Lambda!')
    }