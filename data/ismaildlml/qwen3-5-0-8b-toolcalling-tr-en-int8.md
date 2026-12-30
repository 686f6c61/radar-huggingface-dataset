# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 es un checkpoint cuantizado a 8 bits del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ismaildlml. Se obtuvo fusionando un adaptador LoRA (rank 16) orientado a tool calling bilingue turco-ingles sobre los pesos originales y aplicando despues cuantizacion en INT8 con bitsandbytes. El objetivo es especializar un modelo pequeno de 0,8B en la seleccion y argumentacion de llamadas a funciones en turco e ingles, tarea en la que el modelo base rinde muy por debajo (25,60 % en BFCL TR frente a 66,80 % tras el ajuste).

El checkpoint es relevante para quienes despliegan agentes de baja latencia en hardware modesto: reduce la memoria residente a unos 970 MiB en una NVIDIA L4, aunque a costa de una caida fuerte de velocidad de generacion (de 22,62 a 6,49 tokens/s en decodificacion con batch 1). El autor documenta tambien trade-offs de precision en tareas de pares de comandos en turco, donde la cuantizacion INT8 pierde 6 puntos porcentuales frente a BF16.

El modelo cuenta con 752.792.960 parametros, dispone de soporte explicito para tool calling y function calling, y trabaja con los idiomas turco e ingles. La licencia del checkpoint no esta declarada, aunque los pesos base son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text`), no disponible el detalle de capas/attention |
| Parametros totales | 752.792.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (bitsandbytes), checkpoint derivado de un adaptador LoRA en BF16; el autor referencia tambien un checkpoint W4W8 comparativo |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | no disponible en el checkpoint; los pesos base Qwen3.5-0.8B son Apache-2.0 |
| Formato de pesos | safetensors (repo de 1.0 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B, un modelo de lenguaje de 0,8B de la familia Qwen3.5. Sobre ese base se aplico un adaptador LoRA de rank 16 entrenado con 2.080 ejemplos (1.633 unicos, 70 % en turco) que mezclan datos sinteticos bilingues con tres fuentes publicas: `bilalabic/turkish-tool-calling` (CC BY 4.0), `Dbmaxwell/turkish-function-calling` (MIT) y el subconjunto de function calling de `NousResearch/hermes-function-calling-v1` (Apache-2.0). Tras el entrenamiento se fusionaron los pesos del adaptador y se cuantizo a INT8 con bitsandbytes.

No se detalla en la informacion disponible la composicion exacta de la arquitectura interna (numero de capas, atencion, etc.), la longitud de contexto nativa ni si hubo etapas de RLHF o DPO. El autor indica que algunas pruebas locales se usaron para la seleccion del checkpoint, lo que introduce un sesgo de seleccion en las metricas reportadas.

## Capacidades

- Generacion de texto en turco e ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos validos (el ejemplo de la model card usa `cancel_order` con un `order_id`).
- Soporte explicito de modo pensamiento desactivable (el autor usa `enable_thinking=False` en la plantilla de chat); la model card menciona etiquetas think.
- Razonamiento de multiples pasos en contextos de uso de herramientas (los tests "mixed tool use" evaluan este escenario).
- Seguimiento de instrucciones evaluado con IFEval.
- Comprension lectora y QA evaluada con XQuAD y Belebele en turco e ingles.
- Conocimiento y gramatica en turco evaluados con TurkishMMLU y TurBLiMP.
- Razonamiento matematico basico (GSM8K).
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Agentes conversacionales bilingues de atencion al cliente en turco e ingles: con 752M de parametros y cuantizacion INT8 cabe en una GPU pequeña y puede resolver intenciones como cancelar pedidos, consultar estado o agendar citas invocando funciones tipadas. Es adecuado por su bajo consumo de memoria (970 MiB residentes en L4) y su entrenamiento especifico en tool calling.
- Automatizacion de back-office con prohibiciones y negaciones: el autor prueba pares de comandos como `iptal et` frente a `iptal etme` (cancelar / no cancelar), un patron habitual en asistentes de reservas o gestion de incidencias. Hay que validar los argumentos antes de ejecutar la llamada.
- Enrutado de intenciones en pipelines RAG: usar el modelo como componente de seleccion de herramienta (que API llamar y con que parametros) antes de consultar una base vectorial o un microservicio.
- Despliegue en entornos con GPU modesta (L4, T4, consumer con 8 GB): con batch 8 y 512 tokens de entrada el modelo alcanza 49,33 tokens/s de decodificacion total y 550,96 ms al primer token, lo que permite servir varias peticiones concurrentes en una sola tarjeta.
- Prototipado academico de tool calling en lenguas de bajos recursos: es una referencia util para investigadores que necesitan un baseline turco-ingles cuantizado y reproducible en Transformers + bitsandbytes.
- Evaluacion de cuantizacion: el autor compara BF16, INT8 y W4W8 sobre el mismo adaptador, por lo que este checkpoint sirve como material de estudio para medir perdidas de precision frente a ahorro de memoria.
- Clasificacion de instrucciones y extraccion estructurada en ingles: los tests Belebele EN (64,00 %) e IFEval (56,19 % en INT8) sugieren un rendimiento aceptable para tareas de formato controlado.

## Benchmarks y rendimiento

Resultados reportados por el autor (todas las cifras en %, salvo la ultima fila donde menor es mejor):

| Tarea | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Uso mixto de herramientas · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Uso mixto de herramientas · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| Dominios nuevos · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| Dominios nuevos · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Pares de comandos · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Llamadas no deseadas · TR (↓) | 83,50 | 43,50 | 49,00 | 43,00 |
| TurBLiMP · gramatica | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matematicas | 51,10 | 53,30 | 51,55 | 30,33 |

Rendimiento de inferencia en NVIDIA L4 (checkpoint INT8):

| Batch × tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificacion (tokens/s) |
|---|---:|---:|---:|---:|
| 1 × 128 | 970,27 | 1.007,71 | 201,28 | 6,49 |
| 8 × 512 | 970,30 | 1.628,51 | 550,96 | 49,33 |

BFCL y los tests de uso mixto cubren 250 ejemplos por idioma. Los pares turcos evaluan 200 prohibiciones. El throughput de decodificacion es el total del batch.

## Requisitos de hardware

- VRAM estimada: alrededor de 970 MiB residentes y 1.007 MiB de pico con batch 1 × 128 en L4; 1.628 MiB de pico con batch 8 × 512. Cabe holgadamente en GPUs consumer con 8 GB (RTX 3060, RTX 4060, RTX 4070) y en cualquier tarjeta de centro de datos.
- GPU recomendadas: el autor valida en NVIDIA L4; para servir con mayor concurrencia se puede usar A10, A100 o H100, aunque el cuello de botella segun las cifras del autor es la velocidad de decodificacion (6,49 tokens/s con batch 1).
- Despliegue: la model card proporciona un ejemplo con Transformers 5.21.0, Accelerate y bitsandbytes 0.51.0 sobre CUDA con BF16. No se mencionan integraciones con vLLM, TGI, llama.cpp u Ollama; bitsandbytes en INT8 hace que las rutas habituales de llama.cpp/GGUF no sean directamente aplicables a este checkpoint sin reconvertir.
- Latencia: 201,28 ms hasta el primer token con batch 1 × 128 en L4; 550,96 ms con batch 8 × 512.
- Throughput: 6,49 tokens/s en decodificacion con batch 1 y 49,33 tokens/s totales con batch 8; el autor señala que BF16 alcanzaba 22,62 tokens/s en el mismo hardware, por lo que INT8 reduce ~71 % la velocidad de decodificacion pese a ahorrar un tercio de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 | 752.792.960 | no disponible | Si (BFCL TR 66,80 %, EN 83,20 %) | tr, en | no disponible (base Apache-2.0) | Hugging Face, 74 descargas |
| ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN (BF16, mismo autor) | ~752 M | no disponible | Si (BFCL TR 66,80 %, EN 82,80 %) | tr, en | no disponible | Coleccion del autor en Hugging Face |
| ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN (W4W8, mismo autor) | ~752 M | no disponible | Si (BFCL TR 60,40 %, EN 74,00 %) | tr, en | no disponible | Coleccion del autor en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~752 M | no disponible | Parcial (BFCL TR 25,60 %, EN 64,40 %) | multilingue (no detallado) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de tool calling de 0,8B ajenos a esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 reduce el rendimiento en tareas turcas delicadas: en pares de comandos cae a 47,00 % frente a 53,00 % en BF16, y las llamadas no deseadas suben a 49,00 % frente a 43,50 %.
- El modelo puede confundir ordenes afirmativas con prohibiciones en turco (`iptal et` frente a `iptal etme`); el autor recomienda validar intencion y argumentos antes de ejecutar cualquier llamada.
- Riesgo de alucinacion en conocimiento factual: TurkishMMLU se queda en 23,22 %, un valor muy bajo; no conviene usarlo como fuente de datos.
- Rendimiento bajo en tareas de razonamiento matematico (GSM8K 51,55 %) y comprension lectora en turco (Belebele TR 37,44 %, XQuAD TR F1 34,47 %).
- Solo cubre turco e ingles; no hay datos de comportamiento en castellano ni en otras lenguas.
- El checkpoint tiene 74 descargas y 0 likes; no hay validacion independiente de las cifras publicadas por el autor.
- Sesgos de seleccion: el autor admite que algunas pruebas locales se usaron para elegir el checkpoint, por lo que las metricas no son una evaluacion ciega.
- Licencia no declarada en el repo del checkpoint: aunque los pesos base son Apache-2.0, hay que conservar los avisos upstream y revisar los terminos de los datasets fuente (CC BY 4.0, MIT, Apache-2.0) antes de redistribuir.
- Requiere Transformers 5.21.0, Accelerate y bitsandbytes 0.51.0; la cuantizacion tied a bitsandbytes limita las opciones de despliegue fuera de ese stack.
- El ejemplo de la model card no implementa validacion de salida: es responsabilidad del integrador validar el JSON generado antes de invocar funciones reales.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint base referenciado por el autor: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Coleccion con los tres checkpoints: https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Pagina del proyecto (turco): https://ismail-konak.com/projects/qwen-tool-calling-tr-en/
- Pagina del proyecto (ingles): https://ismail-konak.com/en/projects/qwen-tool-calling-tr-en/
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
