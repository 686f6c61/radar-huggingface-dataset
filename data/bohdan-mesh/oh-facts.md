# bohdan-mesh/oh-facts

## Resumen

`bohdan-mesh/oh-facts` es un modelo de generacion de texto de 134,5 millones de parametros, afinado a partir de `HuggingFaceTB/SmolLM2-135M-Instruct`, que actua como enrutador de consultas factuales. Su tarea no es responder preguntas, sino reescribir una pregunta del usuario en una expresion de busqueda estructurada con el formato `fact(topic; aspect)`, por ejemplo `fact(Eiffel Tower; built)` a partir de "bro when was the eiffel tower built".

El modelo forma parte del proyecto `oh`, un asistente que impone una gramatica al decodificador, localiza el articulo correspondiente en un indice local de Wikipedia (o via API) y cita la frase que responde a la pregunta. De este modo, el modelo nunca enuncia un hecho por si mismo: su unica funcion es normalizar la consulta en un par (tema, aspecto) verificable.

Es relevante porque demuestra un patron de diseno util para sistemas factibles de verificar con modelos muy pequenos: delegar la generacion libre en un indice documental y reducir el rol del LLM a la extraccion de una clave de busqueda. Con 134,5 M de parametros y un repositorio de 0,3 GB, puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace adecuado para despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos se distribuyen en safetensors y admiten cuantizacion posterior con herramientas estandar |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de `SmolLM2-135M-Instruct` y se ha afinado mediante fine-tuning supervisado sobre 8.000 ejemplos sinteticos, sin datos de peticiones reales de `oh` (0 ejemplos reales). El entrenamiento se realizo durante 3 epocas con una tasa de aprendizaje de 5e-05 y un tamano de batch de 32, fijado en el commit `c6259b46` del repositorio de entrenamiento, con el prompt y la gramatica correspondientes al commit `93ff62982eb9` de `oh`.

El prompt de sistema es fijo y en formato ChatML, sin ejemplos few-shot: instruye al modelo a reescribir la pregunta como `fact(topic; aspect)`, donde `topic` es el titulo del articulo de Wikipedia en ingles y `aspect` es una o dos palabras en minusculas que nombran la propiedad consultada (`who`, `what`, `capital`, `population`, `born`, `died`, `built`, `founded`, `location`, `height`, `area`, `author`, `language`, `currency`, `leader`, `date`, u otras como `spouse`, `children`, `coordinates`, `elevation`, `headquarters` o `director`). En produccion, `oh` restringe la salida con una gramatica, de modo que el formato `fact(...)` esta garantizado.

## Capacidades

- Reescritura de preguntas factuales en expresiones `fact(topic; aspect)` para busqueda en Wikipedia.
- Normalizacion de preguntas informales o coloquiales (por ejemplo, con muletillas como "bro") a un par estructurado.
- Clasificacion implicita del aspecto consultado entre un conjunto predefinido de propiedades y propiedades abiertas.
- Generacion de texto en ingles con el formato de chat ChatML.
- Integracion con decodificacion restringida por gramatica en el pipeline de `oh`.
- No dispone de tool calling nativo, modo de razonamiento, vision, audio ni capacidades de agente mas alla de la reescritura de la consulta.

## Casos de uso

- Asistente factual verificable en local: el modelo convierte la pregunta del usuario en `fact(topic; aspect)`, `oh` busca el articulo en un indice local de Wikipedia y cita la frase relevante, de forma que la respuesta siempre va acompanada de la fuente consultada.
- Busqueda documental sobre un corpus propio: si se sustituye el indice de Wikipedia por una base de articulos o fichas internas, el modelo actua como capa de normalizacion de consultas hacia claves (entidad, atributo) indexables.
- Chatbot de preguntas y respuestas con trazabilidad: al no generar el hecho, se elimina el riesgo de que el LLM invente cifras o fechas; el sistema muestra el articulo citado para que el usuario lo compruebe.
- Enrutamiento de consultas en pipelines RAG: la salida `fact(topic; aspect)` puede usarse como clave de recuperacion determinista antes de pasar el contexto a un modelo mayor, reduciendo coste y latencia.
- Despliegue en dispositivos con recursos limitados: con 134,5 M de parametros y 0,3 GB de repositorio, cabe en CPU o en GPUs de consumo para asistentes offline de consulta enciclopedica.
- Prototipado de asistentes conversacionales en ingles: sirve como componente de bajo coste para extraer la intencion factual en conversaciones multi-turno antes de invocar el indice o la API de Wikipedia.
- Evaluacion de tecnicas de decodificacion con gramatica: el par modelo + gramatica es un caso de estudio reproducible para medir cuanto mejora la validez de la salida al restringir el decodificador.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy y sin gramatica (en `oh` se anade la gramatica, por lo que la precision real solo puede ser mayor). `facts_data_test` es un conjunto sintetico del mismo generador que los datos de entrenamiento, por lo que constituye una cota superior; `history_test` son peticiones reales reservadas de `oh`, aunque muy pocas.

| Conjunto | Categoria | n | Valor correcto | Misma expresion | Valido |
|---|---|---|---|---|---|
| facts_data_test | all | 500 | 69,2 % | 66,8 % | 97,8 % |
| facts_data_test | who | 64 | 68,8 % | 64,1 % | 100,0 % |
| facts_data_test | what | 45 | 66,7 % | 60,0 % | 97,8 % |
| facts_data_test | capital | 20 | 95,0 % | 95,0 % | 100,0 % |
| facts_data_test | population | 24 | 83,3 % | 83,3 % | 100,0 % |
| facts_data_test | born | 34 | 85,3 % | 82,4 % | 100,0 % |
| facts_data_test | died | 34 | 76,5 % | 73,5 % | 100,0 % |
| facts_data_test | built | 15 | 73,3 % | 66,7 % | 100,0 % |
| facts_data_test | founded | 23 | 73,9 % | 69,6 % | 100,0 % |
| facts_data_test | location | 36 | 69,4 % | 66,7 % | 100,0 % |
| facts_data_test | height | 15 | 66,7 % | 66,7 % | 100,0 % |
| facts_data_test | area | 9 | 77,8 % | 77,8 % | 100,0 % |
| facts_data_test | author | 19 | 63,2 % | 57,9 % | 100,0 % |
| facts_data_test | language | 14 | 78,6 % | 78,6 % | 100,0 % |
| facts_data_test | currency | 8 | 100,0 % | 100,0 % | 100,0 % |
| facts_data_test | leader | 23 | 82,6 % | 82,6 % | 100,0 % |
| facts_data_test | date | 25 | 44,0 % | 36,0 % | 100,0 % |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,54 GB solo de pesos, mas overhead de activaciones y tokenizador; en bf16/fp16, alrededor de 0,27 GB.
- Con cuantizacion de 8 bits o 4 bits (via `bitsandbytes` o conversion a GGUF), el modelo puede ocupar por debajo de 0,2 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 1-2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo y en equipos sin GPU; es apto para despliegue en portatiles y entornos edge.
- Opciones de despliegue: `transformers` (uso mostrado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub) y, por el formato del modelo base, conversion a GGUF para `llama.cpp` u Ollama, aunque no se documenta en la ficha.
- Latencia y throughput estimados: no disponibles. Con 134,5 M de parametros y `max_new_tokens=32` en el ejemplo de uso, la generacion es de decenas de tokens por segundo incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bohdan-mesh/oh-facts | 134,5 M | no disponible | Reescritura de preguntas a `fact(topic; aspect)` | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | 8.192 tokens (segun la ficha del modelo base) | Instrucciones generales en ingles | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun la ficha del modelo base) | Instrucciones generales en ingles | Apache 2.0 | Hugging Face |

`oh-facts` es un fine-tuning especializado de `SmolLM2-135M-Instruct`: frente al modelo base, gana consistencia en el formato `fact(topic; aspect)` y en la extraccion de entidades y aspectos, pero pierde la capacidad conversacional general. Frente a `SmolLM2-360M-Instruct`, ofrece menor huella de memoria a cambio de una tarea mucho mas restringida. No se dispone de comparativas publicadas con otros modelos de reescritura de consultas.

## Limitaciones y advertencias

- Modelo pequeno: las peticiones largas o inusuales pueden producir busquedas incorrectas; `oh` muestra el articulo citado para que el usuario pueda comprobarlo.
- Entrenado mayoritariamente en ingles y sobre datos sinteticos (8.000 ejemplos), sin peticiones reales de `oh` en el conjunto de entrenamiento.
- El rendimiento en `facts_data_test` es una cota superior al provenir del mismo generador que los datos de entrenamiento; la evaluacion con peticiones reales (`history_test`) es muy reducida.
- La categoria `date` obtiene solo un 44,0 % de valor correcto, y `author` un 63,2 %, por lo que estos aspectos son poco fiables sin la gramatica de `oh`.
- No debe usarse como modelo generativo de conocimiento: su proposito es producir una clave de busqueda, no afirmar hechos.
- Solo soporta ingles; las preguntas en otros idiomas no estan cubiertas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base y de los datos de Wikipedia citados por `oh`.
- El modelo tiene 0 descargas y 1 like en el Hub, por lo que la validacion comunitaria es practicamente inexistente.
- La model card no documenta la longitud de contexto efectiva ni cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohdan-mesh/oh-facts
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del proyecto `oh`: https://github.com/Bohdan-Meshcheriakov/oh
