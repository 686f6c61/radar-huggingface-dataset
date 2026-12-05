# Mouserat/titlerat

## Resumen

titlerat v1 es un modelo de generacion de titulos para conversaciones de chat, desarrollado por Mouserat. Su funcion es leer una peticion del usuario (y opcionalmente la respuesta del asistente) y producir un titulo corto en forma de sintagma nominal que resuma el tema y el tipo de la solicitud, pensado para poblar listas de historial de conversaciones. No es un modelo conversacional: no genera respuestas, rechazos ni juicios de seguridad, sino unicamente etiquetas de titulo.

Tecnicamente es un fine-tuning de google/mt5-small, un transformer encoder-decoder con 300.168.576 parametros totales, publicado con pesos en FP32 y safetensors. El modelo se ha entrenado sobre 37.319 ejemplos procedentes de cuatro datasets publicos de instrucciones (mayoritariamente japoneses) mas datos sinteticos de rechazo y un pequeno conjunto propio, y soporta exclusivamente japones e ingles.

Su relevancia practica es acotada pero clara: cubre una necesidad muy concreta de las interfaces de chat (titulado automatico de historiales) con un modelo pequeno, de licencia Apache-2.0 y desplegable en hardware modesto. La version v1 es la primera publicacion, con 107 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, base google/mt5-small) |
| Parametros totales | 300.168.576 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en FP32; cuantizaciones posteriores no documentadas |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/mt5-small, un transformer encoder-decoder multilingue de la familia T5. La entrada se estructura con etiquetas delimitadoras especiales anadidas al tokenizer: los bloques de usuario y de asistente se envuelven en etiquetas de apertura y cierre (`<user>`, `</user>`, `<assistant>`, `</assistant>`), y es obligatorio usar el tokenizer del repositorio para que estas se reconozcan. La salida es un titulo corto en forma de sintagma nominal.

El entrenamiento se realizo sobre 37.319 ejemplos. La composicion es la siguiente: 16.179 de OysterCoreAI/SFT-General-Japanese-60K (Apache-2.0), 13.996 de lightblue/tagengo-gpt4 (Apache-2.0), 5.847 de shisa-ai/shisa-v2-sharegpt (Apache-2.0), 842 de zetavg/ShareGPT-Processed (CC0-1.0), 433 ejemplos sinteticos de rechazo y 22 ejemplos propios de dialogo sobre animales. Parte de los titulos de entrenamiento se generaron con Qwen/Qwen3.5-4B (Apache-2.0, segun la model card del distribuidor). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el dataset propio esta pendiente de publicacion.

## Capacidades

- Generacion de titulos cortos (sintagmas nominales) a partir de una peticion de usuario y, opcionalmente, de la respuesta del asistente.
- Comprension de entradas en japones e ingles.
- Clasificacion implicita del tipo de solicitud (el titulo refleja tanto el tema como la clase de peticion).
- Manejo de entradas con etiquetas especiales de usuario y asistente mediante el tokenizer propio.
- No genera respuestas conversacionales, rechazos ni evaluaciones de seguridad.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento explicito (thinking mode).
- No tiene capacidades de vision ni de audio.

## Casos de uso

- Titulado automatico de historiales de chat: tras cada conversacion, el modelo recibe la peticion y la respuesta y devuelve un titulo breve que la interfaz muestra en la lista de historial, sustituyendo titulos genericos o truncados.
- Organizacion de bandejas de soporte: en un sistema de tickets conversacionales en japones o ingles, el modelo etiqueta cada hilo con un sintagma nominal que resume el tema, facilitando el filtrado y la busqueda por parte de agentes humanos.
- Indexacion y busqueda de conversaciones: los titulos generados pueden usarse como metadatos para recuperacion semantica o para construir indices de historiales de un asistente desplegado.
- Etiquetado ligero en pipelines de datos: al procesar grandes volumenes de dialogos (por ejemplo, exportaciones de ShareGPT), el modelo puede generar titulos de forma masiva con un coste computacional bajo dado su tamano de 300 millones de parametros.
- Clasificacion tematica rapida de peticiones: el titulo generado sirve como etiqueta de tema y tipo de solicitud para enrutar consultas hacia el equipo o flujo adecuado.
- Prototipado en entornos con recursos limitados: al ser un modelo pequeno y con licencia Apache-2.0, permite integrar titulado automatico en demos o productos internos sin dependencias de APIs externas ni costes por token.
- Normalizacion de nombres de sesion en asistentes multilingues japones-ingles: el modelo cubre ambos idiomas, lo que permite un unico componente de titulado para usuarios de las dos comunidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (por ejemplo, ROUGE, BLEU ni evaluaciones humanas) para la tarea de generacion de titulos.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 1.2 GB, coherente con 300 millones de parametros en FP32.
- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para los pesos, mas memoria para activaciones y cache; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada con cuantizacion a FP16: en torno a 600 MB para los pesos; a int8, unos 300 MB. Estas cuantizaciones no estan documentadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; tambien es viable en CPU para cargas moderadas.
- Despliegue: compatible con transformers y con endpoints compatibles (segun los tags del repositorio). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI; al ser un modelo mT5, la via natural es transformers o un servidor de inferencia que soporte arquitecturas encoder-decoder.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas evaluadas en la misma tarea dentro de la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mouserat/titlerat | 300 M | no disponible | ja, en | Apache-2.0 | Fine-tuning de mT5 para titulado de chat |
| google/mt5-small (base) | 300 M | no disponible | multilingue | Apache-2.0 | Modelo base generico texto-a-texto |
| Alternativas especializadas en titulado | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- En peticiones largas aumenta la confusion de tema respecto a peticiones cortas, segun la propia model card.
- Las peticiones largas en ingles obtienen peores resultados que las largas en japones.
- Los titulos reflejan el tema de la peticion, incluidos temas daninos: si la solicitud trata un asunto sensible, ese asunto puede aparecer en el titulo.
- En idiomas no entrenados (chino, coreano, etc.) el modelo puede copiar fragmentos literales de la peticion o mezclar la salida con japones; solo estan soportados japones e ingles.
- No genera respuestas, no evalua seguridad y no decide rechazos; esas funciones corresponden al modelo conversacional del sistema.
- Los titulos son resumenes y no garantizan la veracidad del contenido.
- No se documentan sesgos especificos ni tasas de alucinacion medidas; al tratarse de un modelo de titulado, el riesgo principal es la desviacion tematica, no la fabricacion de hechos.
- La licencia Apache-2.0 permite uso comercial tanto del modelo como del base, pero el dataset propio de entrenamiento aun no se ha publicado, lo que limita la auditabilidad completa del proceso.
- Parte de los titulos de entrenamiento se generaron con un modelo de terceros (Qwen/Qwen3.5-4B), lo que introduce dependencia de las caracteristicas de ese generador.
- Es obligatorio usar el tokenizer del repositorio para que las etiquetas especiales de usuario y asistente se interpreten correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mouserat/titlerat
- Notebook de Colab indicado en la model card: https://colab.research.google.com/#fileId=https://huggingface.co/Mouserat/titlerat/blob/main/titlerat_v1_colab.ipynb
- Modelo base: https://huggingface.co/google/mt5-small
- Dataset OysterCoreAI/SFT-General-Japanese-60K: https://huggingface.co/datasets/OysterCoreAI/SFT-General-Japanese-60K
- Dataset lightblue/tagengo-gpt4: https://huggingface.co/datasets/lightblue/tagengo-gpt4
- Dataset shisa-ai/shisa-v2-sharegpt: https://huggingface.co/datasets/shisa-ai/shisa-v2-sharegpt
- Dataset zetavg/ShareGPT-Processed: https://huggingface.co/datasets/zetavg/ShareGPT-Processed
