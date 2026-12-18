# kikusuka/breezy-flick-v1

## Resumen

Breezy Flick v1 es un modelo de lenguaje en ingles de 137,85 millones de parametros desarrollado por kikusuka, entrenado desde cero y afinado especificamente para responder preguntas a partir de un pasaje corto que se le proporciona. No es un chatbot: es un modelo de un solo turno disenado para extraer o resumir informacion de un texto de entrada en una a tres frases breves, o responder "No idea." cuando la respuesta no aparece en el pasaje.

El modelo emplea una arquitectura transformer decoder-only de estilo Llama (`LlamaForCausalLM`) con 18 capas, dimension oculta de 768, 12 cabezas de atencion (4 cabezas key-value, es decir, atencion con GQA) y una longitud de contexto de 2048 tokens. Su vocabulario es de 32.000 tokens con BPE a nivel de byte, orientado al ingles.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo documentado de entrenamiento desde cero con recursos muy limitados (unos 4,9B tokens en GPUs T4 gratuitas de Kaggle), lo que lo convierte en una referencia util para investigacion sobre modelos pequenos; por otro, su model card publica metricas honestas y detalladas de sus fallos, algo poco habitual. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, con conversiones GGUF disponibles para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`) |
| Parametros totales | 137,85M (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (148 MB) y Q4_K_M (89 MB); safetensors en fp16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Capas / oculta / cabezas | 18 / 768 / 12 (4 cabezas key-value) |
| Tamano MLP | 2048 (SiLU) |
| Vocabulario | 32.000 (BPE a nivel de byte, ingles) |
| Codificacion posicional | RoPE (theta 10.000) |
| Tokens especiales | `eos=1`, `context=4`, `user=5`, `assistant=6` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de estilo Llama con 18 capas, dimension oculta de 768, 12 cabezas de atencion con 4 cabezas key-value (GQA), MLP de 2048 con activacion SiLU y embeddings de entrada y salida compartidos. La codificacion posicional es RoPE con theta 10.000 y el contexto maximo es de 2048 tokens.

El entrenamiento se realizo en dos fases. La preentrenamiento partio desde cero con aproximadamente 3,0B tokens (61,6% de DCLM-baseline y 38,4% de FineWeb-Edu), alcanzando una perdida de validacion de 3,1857, seguido de una continuacion con 1,88B tokens adicionales frescos (14.323 de 15.355 pasos planificados, 131.072 tokens por paso) que bajo la perdida a 3,1701. En total, unos 4,9B tokens entrenados en fp16 sobre GPUs T4 gratuitas de Kaggle. El ajuste fino se hizo durante 2 epocas con tasa de aprendizaje 6e-5 sobre unos 15.000 ejemplos: conversaciones cortas de voz generadas por el profesor Qwen3-4B-Instruct-2507, unos 6.000 ejemplos de pregunta-respuesta anclados a un pasaje, unos 2.200 ejemplos de pasajes inventados generados por codigo, y ejemplos de aritmetica, correcciones y respuestas de cuidado. La perdida se calcula unicamente sobre la respuesta y su token de fin.

El prompt es fijo y no usa plantilla de chat ni saltos de linea: `[eos] [context] pasaje [user] pregunta [assistant]` produce `respuesta [eos]`. La decodificacion recomendada es greedy con penalizacion de repeticion de 1,05, maximo 100 tokens nuevos y parada en el token 1.

## Capacidades

- Respuesta a preguntas ancladas a un pasaje: extrae y resume informacion del texto proporcionado en una a tres frases.
- Rechazo calibrado: responde "No idea." cuando la respuesta no esta en el pasaje (50/60 en preguntas no respondibles de SQuAD 2.0).
- Generalizacion a pasajes inventados: 39/40 aciertos copiando la respuesta correcta y 40/40 rechazos cuando falta el dato.
- Aritmetica basica y correcciones puntuales, entrenadas en el ajuste fino.
- Capacidad de discrepar cuando el usuario afirma algo incorrecto (7/12 en pruebas propias).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento ni capacidades de vision o audio.
- Es estrictamente de un solo turno: ignora mensajes anteriores de la conversacion.
- Solo ingles.

## Casos de uso

- Extraccion de respuestas en sistemas RAG con capa de verificacion: el modelo recibe un fragmento recuperado y una pregunta, y devuelve una respuesta corta o "No idea.". Es adecuado porque su entrenamiento esta centrado en grounded QA y porque su rechazo calibrado permite filtrar respuestas no soportadas por el contexto.
- Clasificacion de preguntas no respondibles en pipelines documentales: dado un pasaje y una consulta, el modelo indica si la informacion esta presente, lo que permite decidir si escalar a otro modelo o a un humano.
- Investigacion sobre modelos pequenos entrenados desde cero: su model card documenta el proceso completo (datasets, hiperparametros, perdidas de validacion, metricas de fallo), lo que lo convierte en una referencia reproducible con recursos minimos.
- Despliegue en entornos con CPU: con cuantizacion Q8_0 (148 MB) rinde unos 31 tokens por segundo en una CPU debil de 2 hilos, lo que permite integrarlo en bots o servicios ligeros sin GPU.
- Pruebas de concepto de asistentes con enrutador: al ser un componente de un sistema mayor (safety check, router, lookup, answer check), sirve para validar arquitecturas de agentes donde el modelo pequeno solo resuelve la tarea de lectura.
- Educacion y demostracion de limitaciones de LLM: sus fallos medidos (invencion de hechos sin pasaje, respuestas erroneas en matematicas, chat abierto deficiente) lo hacen util como caso de estudio en formacion sobre evaluacion de modelos.
- Filtrado de contexto en aplicaciones de busqueda documental: dado un parrafo y una pregunta, decidir rapidamente si el parrafo es relevante antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Resultados de las pruebas propias del autor (el propio autor advierte que una o dos muestras son ruido):

| Prueba | Resultado |
|---|---|
| Encontro la respuesta correcta en un pasaje real | 42 / 60 |
| Dijo "No idea" aunque la respuesta estaba en el pasaje | 7 / 60 |
| Rechazo correcto en preguntas no respondibles reales (SQuAD 2.0 validacion) | 50 / 60 |
| Pasajes inventados nunca vistos: copio la respuesta correcta | 39 / 40 |
| Pasajes inventados: rechazo cuando faltaba el hecho | 40 / 40 |
| "No idea" ante preguntas personales o de actualidad desconocidas | 4 / 14 |
| Discrepo cuando el usuario estaba equivocado | 7 / 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los registros por ejecucion estan publicos en el dataset `kikusuka/breezy-runlogs`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB de pesos mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en GGUF Q8_0: 148 MB; en Q4_K_M: 89 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso GPUs de gama baja y T4; el modelo se entreno en T4 de Kaggle.
- Cabe en CPU: si, con GGUF. El autor reporta unos 31 tokens por segundo con Q8_0 en una CPU debil de 2 hilos; Q4_K_M es mas lento en sus pruebas y ligeramente menos preciso.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama mediante GGUF, y text-generation-inference (el modelo tiene el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no se han publicado datos adicionales aparte de los 31 tokens por segundo en CPU con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breezy Flick v1 | 137,85M | 2048 | QA anclado a pasaje, un turno, ingles | Apache 2.0 | Hugging Face, GGUF |
| Breezy Flick v2 | no disponible | no disponible | Chat, ingles | no disponible | Hugging Face (kikusuka/breezy-flick-v2) |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Chat e instrucciones generales | no disponible | Hugging Face (Qwen/Qwen3-4B-Instruct-2507) |

La comparativa con modelos de la misma categoria (QA anclado a pasaje de ~138M) no esta disponible en la informacion proporcionada. Flick v2 es la evolucion del mismo autor orientada a conversacion; Qwen3-4B-Instruct-2507 se uso como profesor para generar datos de ajuste fino y es un modelo generalista de mayor tamano.

## Limitaciones y advertencias

- Sin conocimiento factual de memoria: sin pasaje, el modelo inventa hechos (afirmo que una arana tiene tres patas, que una semana tiene 24 dias y que 7 mas 5 son 9).
- Chat abierto y explicaciones deficientes: explico un tokenizer como "una herramienta para escribir codigo y ganar una cantidad especifica de dinero" y respondio "hey" con "Thanks for saying that. I'm glad it helped."
- Errores numericos incluso con el pasaje correcto: el pasaje decia 28211 y respondio 50116.
- Un solo turno: ignora mensajes anteriores de la conversacion.
- Solo ingles.
- No apto para consejo medico, legal o de crisis.
- Tasa de falsos negativos del 11,7% (7/60) en pasajes reales con respuesta presente, y tasa de rechazo fallido del 71,4% (10/14) en preguntas personales o de actualidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no debe usarse solo en produccion sin una capa de verificacion, segun el propio autor.
- El autor recomienda explicitamente no usarlo como chatbot; para conversacion indica Flick v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kikusuka/breezy-flick-v1
- Breezy Flick v2: https://huggingface.co/kikusuka/breezy-flick-v2
- Registros de ejecucion: https://huggingface.co/datasets/kikusuka/breezy-runlogs
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo profesor Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
