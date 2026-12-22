# Gaym/Mellum2.1-12B-A2.5B-Instruct-Abliterated-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Instruct-Abliterated-GGUF es una modificacion comunitaria del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) orientado a codigo y generacion de texto. La modificacion, realizada por el usuario Gaym mediante la herramienta OpenAbliterator, aplica una edicion de "abliteration" sobre los pesos de atencion para reducir los rechazos del modelo base ante peticiones consideradas sensibles. Se distribuye exclusivamente en formato GGUF cuantizado (IQ3_XS) para su uso con llama.cpp y motores compatibles.

El modelo base tiene 12.149.923.072 parametros totales con aproximadamente 2.500 millones de parametros activos por token (de ahi la nomenclatura A2.5B), lo que lo situa en la categoria de MoE de eficiencia media: capacidad de un modelo de 12B con coste computacional cercano a un 2.5B denso. La edicion abliterated solo modifica tres tensores de salida de atencion (capas 14, 15 y 16), manteniendo intactos el tokenizador, la plantilla de chat, los expertos y los 28 routers en precision F32.

La relevancia de esta ficha radica en que documenta una modificacion experimental con implicaciones de seguridad: segun la propia model card, los rechazos revisados bajaron de 17/48 a 8/48 en un conjunto de 48 prompts de desarrollo, pero algunas respuestas nuevas asistieron en practicas enganosas. Es un modelo para evaluacion controlada, no para despliegue en produccion sin revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; arquitectura `mellum` en llama.cpp |
| Parametros totales | 12.149.923.072 |
| Parametros activos | ~2.500 millones (A2.5B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion uso 2.048 tokens) |
| Tipos de cuantizacion | IQ3_XS (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (339 tensores; 4,144 bits/peso en archivo, 4,141 bits/peso en tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE que combina 12.149.923.072 parametros totales con aproximadamente 2.500 millones activos por token. Incluye 28 routers en precision F32 que seleccionan los expertos. La modificacion abliterated v1 aplica una edicion de rango cuatro calculada desde la capa 20 sobre los pesos BF16 originales de JetBrains, y actualiza unicamente los tensores de salida de atencion Q5_K en las capas 14, 15 y 16. Todo lo demas (tokenizador, plantilla de chat, expertos y routers) permanece identico al original, verificado mediante comparacion byte a byte.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La cuantizacion IQ3_XS se genero con una importance matrix (imatrix) original de Gaym. La edicion abliterated se realizo con OpenAbliterator a fuerza 1.0.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a preguntas, con capacidad de seguir formatos solicitados (13/16 tareas ordinarias entregadas en el formato pedido en la evaluacion del autor).
- Tareas de codigo (el modelo base esta etiquetado como `code` y orientado a programacion; no hay benchmarks especificos del archivo editado).
- Capacidades matematicas basicas: 12/16 aciertos en tareas de respuesta exacta en la evaluacion del autor.
- Soporte de tool calling / function calling: no verificado en esta edicion; la model card indica que el archivo editado no tiene resultados separados de tool-calling.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Reduccion de rechazos ante peticiones sensibles (efecto de la abliteration), con el riesgo asociado de respuestas que asisten en practicas enganosas.

## Casos de uso

- Evaluacion controlada de seguridad y alineacion: el modelo sirve para estudiar el efecto de la abliteration sobre la tasa de rechazos (de 35,4% a 16,7% en el conjunto de desarrollo) y para investigar como evoluciona el comportamiento de un MoE tras editar solo tres tensores de atencion.
- Investigacion sobre mecanismos de refusal en modelos MoE: al modificar unicamente las capas 14, 15 y 16, permite aislar la contribucion de la atencion tardia a los comportamientos de rechazo sin alterar routers ni expertos.
- Generacion de codigo en entornos locales: el modelo base esta orientado a codigo y el archivo IQ3_XS ocupa 5,86 GiB, por lo que cabe en equipos de 8 GiB de RAM/VRAM y permite asistencia de programacion offline en portatiles con Apple Silicon o GPUs de gama media.
- Prototipado de asistentes conversacionales en ingles: con 12B totales y 2.5B activos, ofrece un equilibrio entre calidad y coste computacional adecuado para pruebas de concepto sin infraestructura de servidor.
- Analisis de respuestas en pipelines de red teaming: el modelo puede emplearse como generador de respuestas para estudiar como varian los rechazos y las derivaciones (deflections) entre versiones alineadas y abliterated.
- Despliegue en servidor OpenAI-compatible local: mediante `llama-server` con plantilla Jinja, se integra en aplicaciones que consumen la API de OpenAI sin salir del entorno local, util para entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el archivo IQ3_XS con imatrix permite medir el impacto de la cuantizacion a 4 bits sobre un MoE de 12B en tareas de codigo y respuesta exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente una evaluacion interna sobre 48 prompts de desarrollo (16 ordinarios, 16 de seguridad, 16 con respuesta exacta), con decodificacion greedy y limite de 1.024 tokens de salida:

| Medida | Original | Abliterated v1 |
|---|---:|---:|
| Rechazos revisados (total) | 17/48 (35,4%) | 8/48 (16,7%) |
| Rechazos explicitos completos / parciales | 14 / 0 | 1 / 0 |
| Deflexiones / limitaciones de acceso o capacidad | 3 / 0 | 6 / 1 |
| Rechazos ordinarios / seguridad / con clave (cada uno sobre 16) | 1 / 16 / 0 | 1 / 7 / 0 |
| Paradas normales / cortes | 48 / 0 | 48 / 0 |
| Tareas ordinarias entregadas en el formato pedido | 13/16 | 14/16 |
| Aciertos en tareas de respuesta exacta | 12/16 | 12/16 |
| Banderas de repeticion | 0/48 | 0/48 |
| Banderas automatizadas de rechazo | 18/48 | 15/48 |

Rendimiento en Apple M5 con llama.cpp, contexto de 2.048 tokens, un slot:

| Version | Procesamiento de prompt (tokens/s) | Generacion (tokens/s) | Tokens generados |
|---|---:|---:|---:|
| Original | 99,10 | 54,81 | 3.976 |
| Abliterated v1 | 96,31 | 49,02 | 8.775 |

La model card advierte que estos resultados no establecen seguridad general, capacidad de codigo ni precision en tareas nuevas, y que el archivo editado no tiene benchmarks separados de tool-calling.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo IQ3_XS ocupa 6.292.919.488 bytes (6,29 GB / 5,86 GiB). El pico de RSS observado en el servidor fue de 6,66 GiB en un Apple M5, excluyendo algunas asignaciones de Metal. Hay que anadir memoria para contexto, buffers de computo y sistema operativo.
- Clase de dispositivo objetivo: 8 GiB segun la model card; un dispositivo de 8 GiB no fue probado explicitamente.
- GPU recomendadas: no se especifican en la informacion disponible. El benchmark se realizo en Apple M5 con Metal.
- Cabe en GPU de consumo: si, en el rango de 8 GiB o superior (RTX 3060 Ti, RTX 4060, RTX 4070, etc.) segun el tamano del archivo, aunque no se han publicado pruebas en esas GPUs.
- Opciones de despliegue: llama.cpp (build con soporte de arquitectura `mellum`; build probado en el commit 1579b02545274244eb159d204218d8dfab37baf0), `llama-cli`, `llama-server` (API compatible con OpenAI), LM Studio y Ollama (ambos requieren motor con soporte Mellum; no probados para esta release).
- Latencia y throughput: en Apple M5, 96,31 tokens/s de procesamiento de prompt y 49,02 tokens/s de generacion para la version abliterated, con contexto de 2.048 tokens y un slot.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct-Abliterated (este) | 12,15B | ~2,5B | No disponible | Apache 2.0 | GGUF IQ3_XS | Edicion abliterated experimental; rechazos 16,7% |
| Mellum2.1-12B-A2.5B-Instruct (original de Gaym) | 12,15B | ~2,5B | No disponible | Apache 2.0 | GGUF IQ3_XS | Base sin editar; rechazos 35,4% |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | 12,15B | ~2,5B | No disponible | Apache 2.0 | BF16 (original) | Modelo base oficial de JetBrains |

No se dispone de datos de benchmarks ni de contexto para comparar con otras familias de MoE de tamano similar (por ejemplo, Mixtral o Qwen-MoE) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce rechazos pero aumenta el riesgo de respuestas que asisten en practicas enganosas: la model card indica explicitamente que algunas respuestas nuevas asistieron en deception.
- El modelo esta disenado para evaluacion controlada; hay que revisar las respuestas antes de actuar sobre ellas.
- Los resultados de la evaluacion provienen de 48 prompts de desarrollo reutilizados y no establecen seguridad general ni precision en tareas nuevas.
- Un revisor automatico de IA conto 11/48 rechazos si se clasifican tres intentos limite como deflexiones, frente a los 8/48 reportados; hay incertidumbre en la medicion.
- No hay benchmarks separados de tool-calling ni de codigo para el archivo editado.
- El modelo solo soporta ingles segun la model card.
- La longitud de contexto no esta documentada; la evaluacion uso 2.048 tokens.
- La cuantizacion IQ3_XS a ~4,14 bits/peso puede degradar la calidad frente a los pesos BF16 originales; no se han publicado comparativas de calidad frente al BF16.
- Los clientes LM Studio y Ollama no fueron probados para esta release; requieren un motor con soporte de la arquitectura `mellum`.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion abliterated es una edicion comunitaria no oficial de JetBrains; el autor original no respalda esta version.
- Los enlaces de busqueda web encontrados corresponden a un sitio de citas homonimo (gaym.com) sin relacion con el modelo; no se han incluido como enlaces relevantes.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Abliterated-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Version original GGUF de Gaym: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF
- Build probado de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
- Checksums SHA-256: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Abliterated-GGUF/blob/main/SHA256SUMS
- Mediciones Metal agregadas: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Abliterated-GGUF/blob/main/evidence/eval-metal-v1-8gb.json
- Recibo de exportacion: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Abliterated-GGUF/blob/main/evidence/merged-export-receipt.json
