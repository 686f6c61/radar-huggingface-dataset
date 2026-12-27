# ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF es la version cuantizada en formato GGUF (perfil IQ4_XS con iMatrix) del modelo multimodal Uni-Merge-Qwen3.5-9B-General-10in1, publicado por inclusionAI sobre la base de Qwen/Qwen3.5-9B. La cuantizacion la realiza ggufvault y esta pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo el proyector multimodal (mmproj) para tareas de imagen-texto.

El modelo es un resultado de fusion (model merging, tecnica "Uni-Merge" con flujo CADS) que combina especialistas sobre Qwen3.5-9B para mejorar el rendimiento general y de nicho: segun los datos del autor, gana +1,32 puntos de media en ocho benchmarks generales (Common-8) y +12,88 puntos de media en once benchmarks especializados frente al modelo base, con mejoras muy marcadas en GSM8K (+26,31), MMLU (+19,30), MATH-500 (+36,20) y LiveCodeBench (+21,71).

La relevancia practica reside en que ofrece capacidades multimodales (vision, OCR, GUI grounding, analisis de graficos) y de razonamiento en un unico modelo de ~9,65B de parametros, con licencia Apache 2.0 y pesos cuantizados a 4 bits (tamano de repo de 6,2 GB) que permiten ejecucion en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (perfil i1-GGUF); los K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en otro repo |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para la parte de vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). Esta cuantizacion emplea cuantizacion de pesos con iMatrix (weighted iMatrix GGUF) generada con llama.cpp, protegida por tensor con el perfil `vlm_mmproj_sota` y corpus de referencia `vlm_multimodal`. El proceso de calibracion uso `--chunks 40 --chunk 512` (~20.480 tokens) con una mezcla de VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5, orientada a prompts de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal.

El modelo base es una fusion (merge) realizada con la tecnica Uni-Merge (CADS flow) que integra diez especialistas ("General-10in1") sobre Qwen3.5-9B, buscando consolidar capacidades generales y especializadas en un solo conjunto de pesos sin perder el rendimiento multimodal. Los datos de entrenamiento originales, el numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. El GGUF incluye la plantilla de chat embebida (`tokenizer.chat_template`, 7.756 caracteres, formato ChatML compatible con thinking) y tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto y razonamiento conversacional con plantilla ChatML (compatible con modo thinking, con etiquetas think).
- Capacidades de vision-lenguaje (image-text-to-text): comprension de imagenes, OCR, analisis de graficos y grounding de coordenadas en GUI.
- Razonamiento matematico y de codigo (mejoras destacadas en MATH-500, GSM8K y LiveCodeBench segun el autor).
- Soporte de tool calling / function calling segun la plantilla de chat documentada (bloque `<tools>` y `<tool_call>` en el template).
- Dialogo multimodal multi-turno con imagenes (el template controla el conteo de imagenes y videos).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Procesamiento de documentos con OCR: extraccion de texto y layouts de imagenes o escaneos usando la parte vision y la calibracion orientada a OCR (olmOCR-Bench mejorado en +2,78).
- Analisis de graficos e informes: interpretacion de chart probes y preguntas sobre visualizaciones en entornos de business intelligence.
- Automatizacion de interfaz (GUI agents): localizacion de elementos en pantalla mediante grounding de coordenadas (ScreenSpot-Pro +3,92).
- Atencion al cliente multimodal: conversaciones en ingles o chino donde el usuario adjunta capturas o imagenes y requiere respuestas con tool calling.
- Asistente de codigo y matematicas: tareas de generacion de codigo y resolucion de problemas matematicos en local, aprovechando las mejoras en LiveCodeBench y MATH-500.
- Despliegue privado en estacion de trabajo: ejecucion con Ollama, LM Studio o llama.cpp con unos 6 GB de pesos, evitando enviar datos a la nube.
- Agentes multi-paso con function calling: integracion en pipelines que exigen llamadas a herramientas en formato ChatML.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base sin cuantizar (copiados de inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1); no se publican resultados del GGUF cuantizado.

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| Common-8 Avg (7 bench.) | 74,53 | 75,86 | +1,32 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| MMLU | 67,23 | 86,53 | +19,30 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| MATH-500 (16K thinking) | 51,20 | 87,40 | +36,20 |
| LiveCodeBench (16K) | 26,86 | 48,57 | +21,71 |
| GPQA-Diamond (16K) | 60,10 | 73,23 | +13,13 |
| Specialist Avg (11 bench.) | 56,81 | 69,69 | +12,88 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,2 GB en IQ4_XS; el peso de inferencia se situa alrededor de ese tamano mas la cache KV y la parte mmproj, por lo que se recomienda entorno a 8-12 GB de VRAM segun longitud de contexto (dato orientativo, no confirmado en la informacion).
- GPU recomendadas: RTX 4070/4080/4090, L4 o A10 para uso local; A100/H100 si se requiere contexto amplio o lotes grandes.
- GPU de consumo: cabe en tarjetas con 8 GB o mas gracias a la cuantizacion de 4 bits, aunque con margen limitado para contextos largos.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la parte de vision necesita el archivo mmproj.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 (IQ4_XS) | 9,65B | no disponible | MMLU 86,53; GSM8K 96,06; MMMU 59,56 (modelo base) | Apache 2.0 | GGUF en ggufvault |
| Qwen/Qwen3.5-9B (linea base) | 9B | no disponible | Base de la comparativa: MMLU 67,23; GSM8K 69,75 | no disponible | Hugging Face |
| K-Quants estandar del mismo merge (Q4_K_M, etc.) | 9,65B | no disponible | Mismo merge con cuantizacion estandar | Apache 2.0 | ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo sin cuantizar; la cuantizacion IQ4_XS puede degradar el rendimiento, especialmente en tareas de codigo, matematicas y vision.
- Idiomas limitados a ingles y chino: el rendimiento en castellano no esta evaluado y puede ser inferior.
- No se indica la longitud de contexto soportada; el uso con contextos largos requiere verificacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje y a fusiones de especialistas; conviene validar en tareas criticas como OCR y decisiones GUI.
- La calibracion se ha orientado a OCR/GUI/graficos, lo que puede introducir sesgo hacia ese tipo de prompts.
- Etiquetas de razonamiento (etiquetas think): el modo thinking necesita configuración adecuada de la plantilla de chat y de los tokens de parada.
- Verificar el cumplimiento de la licencia Apache 2.0 y las condiciones del modelo upstream Qwen en despliegues comerciales.
- Repo con 0 descargas y 0 likes en el momento de la consulta: modelo reciente, sin comunidad que haya validado la cuantizacion.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-i1-GGUF
- Modelo base (inclusionAI): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Linea Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- K-Quants estandar: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
