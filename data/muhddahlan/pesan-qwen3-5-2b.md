# muhddahlan/Pesan-Qwen3.5-2B

## Resumen

Pesan-Qwen3.5-2B es un ajuste fino (fine-tune) de Qwen/Qwen3.5-2B, publicado por el usuario muhddahlan, especializado en extraccion de informacion estructurada a partir de mensajes de pedido escritos en indonesio, ingles o una mezcla de ambos. El modelo recibe texto libre (por ejemplo, un mensaje de cliente que pide "2 kaos hitam 85rb...") y devuelve un JSON con items, cantidades, precios unitarios, total, metodo de pago y ciudad. El nombre proviene de *pesan*, que en indonesio significa "pedido".

El modelo tiene 2.213.241.664 parametros y se distribuye en formato safetensors con licencia Apache 2.0. Se presenta como una primera version experimental: el autor advierte explicitamente de que comete errores y de que no ha sido probado con conversaciones reales de clientes. Su relevancia practica radica en que demuestra que un ajuste fino de 20 minutos sobre una GPU de consumo (RTX 3080 de 10 GB) puede superar ampliamente a la prompt engineering con ejemplos en una tarea de extraccion JSON en dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura de Qwen3.5-2B; detalles finos no disponibles) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica que aun no hay GGUF) |
| Idiomas soportados | Indonesio (id), ingles (en) y mezclas de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-2B, un modelo de 2.200 millones de parametros de la familia Qwen3.5. La model card no detalla la arquitectura interna mas alla de que se carga con `AutoModelForImageTextToText` de transformers, lo que sugiere que el modelo base admite entradas de imagen y texto, aunque esta ficha y sus ejemplos se centran en extraccion desde texto. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

El entrenamiento se realizo sobre una unica GPU RTX 3080 de 10 GB en 20 minutos. Los datos de entrenamiento se generaron mediante un script (el generador, el script de entrenamiento y los conjuntos de test estan publicados en el repositorio open-model-lab, experimento E002). El modelo se entreno con un system prompt especifico (`system_prompt.txt` del repositorio) y con el modo de razonamiento desactivado (`enable_thinking=False`). Existe tambien una version LoRA del mismo ajuste (Pesan-Qwen3.5-2B-LoRA).

## Capacidades

- Extraccion de informacion estructurada: convierte mensajes de pedido en JSON con campos `items`, `total`, `payment` y `city`.
- Procesamiento de mensajes en indonesio, ingles y mezclas de ambos idiomas.
- Extraccion de cantidades, precios unitarios (con abreviaturas como "85rb" para 85.000 rupias) y ciudades (con abreviaturas como "bdg" para Bandung).
- Clasificacion del metodo de pago en `cod`, `transfer`, `ewallet` o `null`.
- Generacion de texto conversacional basica, heredada del modelo base.
- No soporta tool calling ni function calling de forma documentada.
- No soporta conversaciones multi-turno: procesa un mensaje cada vez.
- No calcula totales: solo extrae lo que aparece escrito.
- Capacidad multimodal (imagen-texto) heredada del modelo base, sin documentar su uso en esta tarea.

## Casos de uso

- Extraccion de pedidos desde WhatsApp o chat de cliente: el modelo recibe el mensaje del cliente y devuelve un JSON que un backend puede insertar directamente en un sistema de gestion de pedidos, eliminando la lectura manual de mensajes.
- Preprocesado para e-commerce en Indonesia: los mensajes con abreviaturas locales ("85rb", "bdg", "cod") se normalizan a campos estructurados, lo que reduce el trabajo de operadores humanos en tiendas online.
- Automatizacion de toma de pedidos por chat: un bot puede pedir al modelo que extraiga el pedido y luego mostrar una confirmacion al cliente; el modelo solo hace la extraccion y el sistema externo valida.
- Clasificacion de metodo de pago y ciudad para logistica: los campos `payment` y `city` permiten enrutar pedidos a la pasarela de pago o a la ruta de envio correspondiente.
- Pipeline de extraccion por lotes: al ser un modelo de 2.200 millones de parametros, puede ejecutarse en una GPU de consumo para procesar cientos de mensajes en local sin coste de API.
- Base para fine-tunes adicionales en otros dominios: el autor publica el generador de datos y el script de entrenamiento, de modo que el mismo flujo (20 minutos en RTX 3080) puede replicarse para otros idiomas o tipos de pedido.
- Prototipado de agentes de extraccion: el JSON de salida puede alimentar un agente posterior que valide stock, calcule envio o responda al cliente.

## Benchmarks y rendimiento

La model card reporta la siguiente evaluacion (un mensaje cuenta como correcto solo si todos los campos son correctos):

| Conjunto de test | Qwen3.5-2B base | Base con 8 ejemplos en el prompt | Este modelo |
|---|---|---|---|
| Final: 100 mensajes escritos para ser dificiles | 27 | 32 | 84 |
| Holdout: 100 mensajes | 32 | 37-42 | 96 |
| Dev: 211 mensajes (usados durante la mejora de datos) | 34% | No ejecutado | 89% |

El autor senala que la fila "Final" es la que debe citarse, que los mensajes de test fueron escritos por el propio autor y que los datos de entrenamiento se generaron con un script, por lo que no se ha probado con conversaciones reales de clientes. Tambien advierte de que una version anterior obtuvo 99 en holdout y solo 69 en el conjunto final.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB (2.213 millones de parametros a 2 bytes por parametro mas overhead de activaciones).
- Cabe en GPU de consumo: si, en RTX 3080 (10 GB, la usada para el entrenamiento), RTX 4090, RTX 3060 de 12 GB y similares. En GPUs de 8 GB puede requerir cuantizacion, que no esta disponible en formato GGUF segun el autor.
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; RTX 4090 para despliegue de bajo volumen.
- Opciones de despliegue: transformers (metodo documentado en la model card), vLLM y TGI deberian funcionar al ser un modelo de arquitectura Qwen3.5 estandar, aunque no estan documentados por el autor. No hay GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversion.
- Latencia y throughput estimados: no disponibles.
- El modelo se carga con `AutoModelForImageTextToText.from_pretrained(..., dtype="bfloat16", device_map="cuda")` y se recomienda decodificacion greedy (`do_sample=False`) con `max_new_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en extraccion JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pesan-Qwen3.5-2B | 2.213 M | No disponible | 84/100 en test final propio | Apache 2.0 | Hugging Face (22 descargas) |
| Qwen/Qwen3.5-2B (base) | 2.213 M | No disponible | 27/100 en el mismo test | Apache 2.0 (heredada) | Hugging Face |
| Pesan-Qwen3.5-2B-LoRA | Adaptador LoRA sobre Qwen3.5-2B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de extraccion de informacion en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- Puede equivocarse en numeros sin avisar: el ejemplo conocido es "order lele 2 kilo, 28rb sekilo", que produce un segundo item con cantidad 28000. Un precio despues de una coma es un disparador frecuente del fallo.
- A veces omite un pedido que tambien contiene una pregunta, y a veces interpreta una queja como un pedido.
- Procesa un mensaje cada vez: no mantiene conversaciones multi-turno.
- Solo extrae lo que esta escrito: nunca calcula el total.
- El metodo de pago solo admite `cod`, `transfer`, `ewallet` o `null`; QRIS y tarjetas de credito salen como `null`.
- El autor recomienda que una persona revise cada pedido antes de cobrar o enviar nada.
- No se ha probado con conversaciones reales de clientes; los datos de entrenamiento son sinteticos y los tests fueron escritos por el autor.
- No hay version GGUF publicada, lo que limita el despliegue en entornos sin GPU.
- El contexto maximo no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero la fiabilidad del modelo en produccion no esta garantizada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhddahlan/Pesan-Qwen3.5-2B
- Version LoRA: https://huggingface.co/muhddahlan/Pesan-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio con reglas, script de entrenamiento, generador de datos, tests y scorer: https://github.com/admud/open-model-lab/tree/main/experiments/e002
