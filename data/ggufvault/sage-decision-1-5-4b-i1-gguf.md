# ggufvault/Sage-Decision-1.5-4B-i1-GGUF

## Resumen

Sage-Decision-1.5-4B-i1-GGUF es una cuantización GGUF del modelo internlm/Sage-Decision-1.5-4B, publicada por el usuario ggufvault. El modelo base es un derivado de Qwen/Qwen3.5-4B, con arquitectura Qwen3_5ForConditionalGeneration, orientado a toma de decisiones (decision-making), predicción estructurada y tareas multimodal image-text-to-text. Esta variante concreta aplica cuantización no lineal IQ4_XS con protección de tensores de salida y embeddings en Q8_0, generada con llama.cpp e imatrix.

El modelo tiene 4.205.751.296 parámetros según los metadatos del Hub (la model card indica 4,54B), una ventana de contexto no disponible en la información proporcionada, y licencia Apache 2.0. Su relevancia actual radica en que ofrece un modelo de 4B con capacidades de decisión estructurada, tool calling y visión, empaquetado en GGUF para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

La cuantización está pensada para reducir el tamaño del repositorio a 2,7 GB manteniendo calidad en tareas de chat, tool calling, razonamiento matemático y código, gracias a un corpus de calibración híbrido (bartowski_v6) que combina datos de chat multi-turno, funciones, GSM8K y código Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 4.205.751.296 (4,54B según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en safetensors/transformers |
| Modelo base | internlm/Sage-Decision-1.5-4B |
| Linaje upstream | Qwen/Qwen3.5-4B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Tamano del repo | 2,7 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal de la familia Qwen3.5 adaptado por InternLM para tareas de decisión. El modelo base incorpora capacidad image-text-to-text, como se deduce de la plantilla Jinja2 con marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y de los tags "multimodal" e "image-text-to-text". No se dispone de detalles sobre número de capas, dimensión de atención, mecanismo de atención (estándar o linear) ni si emplea decodificación especulativa.

El entrenamiento del modelo base no está documentado en la información disponible: no se indica el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineación. Lo que sí se documenta es el proceso de cuantización: se aplicó IQ4_XS con imatrix sobre un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de cuantización protege tensores de salida y embeddings en Q8_0 (kaggle_27b_q8, referencia bartowski_v6). La plantilla de chat es ChatML con soporte para modo thinking y tool calling.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Toma de decisiones estructurada (decision-making, structured-prediction), según los tags del modelo.
- Razonamiento multimodal imagen-texto (image-text-to-text), con soporte de imágenes en mensajes de usuario mediante marcadores de visión.
- Tool calling / function calling con formato `<tool_call>` JSON documentado en la model card.
- Modo thinking (la plantilla se declara "Thinking-Ready").
- Razonamiento matemático y generación de código: el corpus de calibración incluye GSM8K y Python code instructions, lo que indica exposición a estas tareas.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el tool calling y el modo thinking lo habilitan parcialmente.

## Casos de uso

- Automatización de decisiones estructuradas: el modelo está especializado en decision-making y structured-prediction, por lo que puede usarse para clasificar solicitudes, enrutar tickets o seleccionar acciones en flujos de negocio con salida JSON validable.
- Agentes con tool calling en local: la plantilla ChatML con bloque `<tool_call>` permite integrar el modelo en pipelines de agentes que invocan APIs o funciones, desplegado con Ollama o llama.cpp en una máquina de desarrollo.
- Asistente multimodal de escritorio: al soportar image-text-to-text, puede procesar capturas de pantalla o imágenes junto a texto en aplicaciones locales (LM Studio, Open WebUI) para tareas de descripción, extracción o decisión sobre contenido visual.
- Generación de código asistida en IDE: el modelo ha sido calibrado con instrucciones de código Python y GSM8K, por lo que es adecuado para autocompletado y resolución de problemas de programación en entornos con recursos limitados.
- Chatbot de atención al cliente con contexto multi-turno: la plantilla ChatML y el calibrado con OpenHermes-2.5 lo hacen apto para conversaciones multi-turno, aunque la longitud de contexto no está documentada y debe verificarse antes de producción.
- Evaluación y prototipado de modelos de decisión: al ser una cuantización de 2,7 GB, permite comparar el rendimiento del modelo base frente a otras alternativas en hardware consumer antes de invertir en despliegues mayores.
- Razonamiento matemático en entornos educativos o de validación: la inclusión de GSM8K en la calibración sugiere capacidad para problemas aritméticos de varios pasos, útil en asistentes de estudio offline.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden al modelo base internlm/Sage-Decision-1.5-4B antes de la cuantización, copiados de su model card. No se han publicado resultados específicos de esta cuantización IQ4_XS.

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47,34 | 59,89 | 31,34 | 51,06 | 49,37 | 68,05 | 37,13 |
| Microsoft Decision 1.1 | 60,78 | 68,71 | 50,32 | 63,51 | 65,28 | 75,90 | 44,07 |
| Gemini Decision 1 | 60,82 | 73,34 | 51,06 | 63,50 | 65,93 | 75,87 | 41,37 |
| Jev 1.14 | 60,70 | 74,08 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| Intern-Decision-0.8B | 8,45 | 38,82 | 6,87 | 9,92 | 1,56 | 16,67 | 7,48 |
| Intern-Decision-2B | 14,99 | 53,40 | 11,50 | 18,98 | 10,81 | 19,33 | 14,17 |
| Intern-Decision-4B | 25,48 | 61,83 | 22,94 | 36,29 | 11,43 | 28,15 | 27,35 |
| Sage-Decision-1.5-0.8B | 50,82 | 58,71 | 26,50 | 53,51 | 66,14 | 71,82 | 37,64 |
| Sage-Decision-1.5-2B | 59,18 | 68,62 | 35,42 | 61,96 | 69,75 | 82,26 | 50,05 |
| **Sage-Decision-1.5-4B** | **68,63** | **75,61** | **51,59** | **71,58** | **74,28** | **88,20** | **58,00** |
| Sage-Decision-1.5-9B | 70,60 | 76,24 | 55,79 | 73,39 | 75,26 | 88,29 | 60,04 |
| Sage-Decision-1.5-27B | 73,76 | 79,35 | 62,99 | 76,03 | 76,14 | 89,01 | 63,11 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio IQ4_XS ocupa 2,7 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de VRAM o RAM unificada, dependiendo de la longitud de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090) es suficiente; en datacenter, A100 o H100 son sobredimensionadas pero válidas.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp si el throughput no es crítico.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Public Decision Index 0.3 | Vision Decision Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (este, IQ4_XS) | 4,54B | no disponible | 68,63 (base) | 75,61 (base) | Apache 2.0 | GGUF en HF |
| Sage-Decision-1.5-2B | no disponible | no disponible | 59,18 | 68,62 | Apache 2.0 | HF |
| Sage-Decision-1.5-9B | no disponible | no disponible | 70,60 | 76,24 | Apache 2.0 | HF |
| Intern-Decision-4B | no disponible | no disponible | 25,48 | 61,83 | no disponible | HF |

El modelo de 4B supera claramente a la generación anterior Intern-Decision-4B en todas las métricas de decisión (+43 puntos en Public Decision Index) y se sitúa por encima de modelos propietarios como GPT-6 Luna en la misma métrica, aunque por debajo de Microsoft Decision 1.1 y Gemini Decision 1 en Knowledge y Language. Frente a Sage-Decision-1.5-2B y 9B, el 4B ofrece un equilibrio entre rendimiento y tamaño, con un coste de cuantización de 2,7 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un derivado de Qwen3.5, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado; el modelo está orientado a decisión estructurada, pero no se han publicado tasas de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; debe validarse antes de producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base internlm/Sage-Decision-1.5-4B y el upstream Qwen/Qwen3.5-4B deben verificarse por si añaden condiciones adicionales.
- Caveats para producción: esta es una cuantización IQ4_XS, por lo que puede haber pérdida de calidad frente al modelo base en tareas sensibles; los benchmarks mostrados son del modelo base, no de la cuantización. El repo tiene 594 descargas y 0 likes, lo que indica poca validación comunitaria. La fecha de creación (2026-12-21) y los nombres de modelos comparados (GPT-6 Luna, Microsoft Decision 1.1, Gemini Decision 1) no son verificables en la información disponible y deben tratarse con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Corpus Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
