# antdigital-ai/LingDT-Decision-Extract-4B-FP8

## Resumen

LingDT-Decision-Extract-4B-FP8 es la version cuantizada en FP8 de LingDT-Decision-Extract-4B, un modelo compacto de 4.205.968.896 parametros desarrollado por Ant Digital Technologies sobre el backbone Qwen3.5-4B. El modelo unifica cuatro capacidades nativas en una sola red: extraccion de informacion (Information Extract), seleccion de opcion unica (Choice), juicio booleano (Noul) y puntuacion de candidatos (Score).

Su rasgo diferencial es que no genera respuestas de forma autorregresiva: predice directamente la salida estructurada (nombres de campo, fragmentos de texto y offsets de caracteres) mediante un esquema de prediccion no autorregresivo. Esto lo orienta a tareas de extraccion guiada por esquema y enrutamiento de agentes, donde la latencia y la fidelidad del span extraido importan mas que la fluidez generativa.

La relevancia actual radica en que ofrece una alternativa de 4B parametros que, segun la evaluacion interna del autor, supera a lineas base generativas como Qwen-4B y Qwen-27B en F1 de extraccion, con un formato de pesos FP8 pensado para despliegue eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso no autorregresivo (tag `qwen3_5_text`), prediccion estructurada |
| Parametros totales | 4.205.968.896 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (esta variante); no se detallan otras en la informacion disponible |
| Idiomas soportados | Ingles y chino (`en`, `zh`); el tag incluye `ar` pero la model card solo declara `en` y `zh` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LingDT-Decision-Extract-4B se construye sobre el backbone Qwen3.5-4B como un transformer denso de aproximadamente 4.206 millones de parametros. La innovacion central es el enfoque no autorregresivo: en lugar de generar tokens secuencialmente, el modelo realiza una prediccion directa de la salida estructurada, lo que abarca tanto la extraccion de informacion (con campo, span de texto y offset de caracteres) como las tareas de decision estructurada (Choice, Noul, Score).

El entrenamiento combina un esquema de aprendizaje multi-granularidad unificado con un post-entrenamiento especifico denominado Structured Decision Post-Training (SDPT), descrito en el informe tecnico asociado (arXiv:2612.26357). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La variante FP8 es una cuantizacion del modelo base, sin cambios arquitectonicos indicados; la model card remite a la documentacion de uso para la integracion con Transformers y plugins de vLLM/SGLang.

## Capacidades

- Extraccion de informacion nativa guiada por esquema: devuelve nombres de campo, fragmentos de texto extraidos y offsets de caracteres.
- Seleccion de opcion unica (Choice) entre alternativas.
- Juicio booleano (Noul) sobre afirmaciones o condiciones.
- Puntuacion de candidatos (Score).
- Prediccion estructurada no autorregresiva, orientada a baja latencia y salida directamente parseable.
- Soporte multilingue en ingles y chino.
- Capacidad de routing de agentes segun los tags del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Extraccion de campos financieros en documentos: extraer importes, fechas y contrapartes mediante definiciones de campo en lenguaje natural, devolviendo spans con offsets; es adecuado por su F1 de 85.50 en FinSlot.
- Procesamiento de registros financieros y facturas en pipelines de back-office, aprovechando la salida estructurada directamente consumible por sistemas posteriores.
- Extraccion de argumentos de eventos y entidades (NER, slot filling, relation y event extraction) sobre corpus en ingles y chino.
- Analisis de dialogos orientados a tareas: extraccion de slots en conversaciones de servicios (F1 de 84.60 en RiSAWOZ).
- Limpieza de transcripciones con ruido de reconocimiento de voz: extraccion robusta en entradas ASR (F1 de 81.23 en CATSLU-ASR).
- Enrutamiento de agentes: usar la capacidad Choice para decidir la siguiente accion o herramienta entre un conjunto de opciones.
- Validacion booleana de condiciones en flujos de decision automatizados (Noul) y ranking de candidatos mediante Score.
- Filtrado y puntuacion de resultados en sistemas de recuperacion, ordenando candidatos con la capacidad Score.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre el modelo base; mayor es mejor. La model card indica que los resultados corresponden al modelo original, no a la variante FP8.

| Capacidad | Suite | Metrica | Puntuacion |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77.39% |
| Information Extract | 10 benchmarks | Micro F1 | 74.76% |
| Single-choice | 15 benchmarks | Macro accuracy | 80.94% |

Resultados destacados por benchmark de extraccion: FinSlot 85.50 F1, RiSAWOZ 84.60, CATSLU-ASR 81.23.

Comparativas declaradas por el autor: +31.29 puntos de Macro F1 sobre Qwen-4B, +12.32 puntos sobre Qwen-27B (ambos como lineas base generativas) y +30.68 puntos sobre ScaleDown Extract. El modelo queda primero entre nueve modelos evaluados en Macro y Micro F1, liderando en 8 de 10 benchmarks. Las tablas detalladas completas (9 modelos, 10 y 15 benchmarks) no estan reproducidas en la informacion disponible.

## Requisitos de hardware

- La variante FP8 almacena 4.205.968.896 parametros en 8 bits, con un tamano de repositorio de 4.9 GB; la VRAM de inferencia estimada parte de roughly 5-6 GB solo para pesos, mas overhead de activaciones y KV cache.
- Cabe en GPUs consumer con soporte FP8 nativo o emulado; el modelo base de 4B en precision completa requeriria aproximadamente 16 GB en bf16/fp16, por lo que en FP8 es viable en tarjetas de 8-12 GB.
- GPU recomendadas: no especificadas en la model card; por tamano, tarjetas con soporte FP8 (serie H100/H200, L40S) ofrecen mejor rendimiento, con alternativas en RTX 4090 para FP8 emulado o precision reducida.
- Opciones de despliegue: Transformers (con ejemplo en USAGE.md), plugins de vLLM y SGLang, y llama.cpp/Ollama/TGI: no confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B-FP8 | 4.206 M | No disponible | Macro F1 77.39 / Micro F1 74.76; Choice 80.94% | apache-2.0 | Hugging Face |
| Qwen-4B (linea base generativa) | ~4B | No disponible | Macro F1 31.29 puntos por debajo | No disponible | No disponible en la informacion |
| Qwen-27B (linea base generativa) | ~27B | No disponible | Macro F1 12.32 puntos por debajo | No disponible | No disponible en la informacion |
| ScaleDown Extract | No disponible | No disponible | Macro F1 30.68 puntos por debajo | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Los benchmarks son de evaluacion interna del autor; no hay verificacion independiente en la informacion disponible.
- Los resultados publicados corresponden al modelo base LingDT-Decision-Extract-4B, no a esta variante FP8; la cuantizacion puede introducir degradacion no cuantificada.
- La tarea de extraccion guiada por esquema depende de definiciones de campo claras; esquemas ambiguos o mal definidos pueden producir spans incorrectos.
- Idiomas declarados limitados a ingles y chino; el tag del Hub incluye `ar`, lo que introduce incertidumbre sobre el soporte real en arabe.
- No es un modelo generativo generalista: el modelo no esta disenado para generacion libre de texto, conversacion abierta ni razonamiento de multiples pasos, por lo que su uso fuera de las cuatro capacidades nativas es arriesgado.
- Riesgo de alucinacion en la seleccion o puntuacion no cuantificado; la prediccion directa reduce pero no elimina errores de asignacion de campo.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribucion habituales.
- Longitud de contexto no documentada: limita la planificacion de documentos o dialogos largos.
- La model card no documenta sesgos conocidos, ni detalla el dataset de entrenamiento ni el proceso de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-FP8
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe tecnico: https://arxiv.org/abs/2612.26357
- Documentacion de uso: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-FP8/blob/main/USAGE.md
