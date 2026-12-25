# lindaming861/SmolLM3-3B-Base

## Resumen

SmolLM3-3B-Base es un modelo de lenguaje de 3.075 millones de parámetros desarrollado por HuggingFaceTB (repositorio espejo subido por el usuario lindaming861) que representa la fase de preentrenamiento del modelo SmolLM3. Se trata de un transformer decoder-only con atención de consultas agrupadas (GQA) y sin codificación posicional (NoPE), entrenado sobre 11,2 billones de tokens con un currículo por fases que incluye datos web, código, matemáticas y razonamiento.

El modelo está diseñado para ofrecer rendimiento competitivo en la escala de 3B-4B parámetros manteniendo una apertura total: pesos abiertos, detalles completos de entrenamiento, mezcla de datos pública y configuraciones de entrenamiento. Soporta 6 idiomas de forma nativa (inglés, francés, español, alemán, italiano y portugués) y contexto largo de hasta 128k tokens mediante extrapolación YaRN.

Su relevancia actual radica en que demuestra que modelos pequeños bien entrenados pueden competir con alternativas más grandes en tareas de razonamiento, matemáticas y contexto largo, facilitando su despliegue en hardware de consumo y en entornos con restricciones de recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y NoPE |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens nativos; hasta 128k con YaRN (factor 2.0) |
| Tipos de cuantización | No disponible en la información proporcionada (se mencionan checkpoints cuantizados en la colección de HuggingFaceTB) |
| Idiomas soportados | Inglés, francés, español, italiano, portugués, chino, árabe y ruso (8 en metadatos); 6 nativos según la model card (inglés, francés, español, alemán, italiano y portugués) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (también compatible con transformers.js) |

## Arquitectura y entrenamiento

SmolLM3-3B-Base es un transformer decoder-only que emplea atención de consultas agrupadas (GQA) para reducir el coste de memoria de la caché KV y NoPE (sin codificación posicional explícita), lo que facilita la extrapolación de contexto. El preentrenamiento se realizó sobre 11,2 billones de tokens con un currículo por fases que combina datos web, código, matemáticas y razonamiento.

El post-entrenamiento incluyó una fase de midtraining sobre 140.000 millones de tokens de razonamiento, seguida de ajuste supervisado (SFT) y alineación mediante Anchored Preference Optimization (APO). Para contexto largo, el modelo se entrenó con 64k tokens y soporta hasta 128k mediante extrapolación YaRN, configurable modificando `max_position_embeddings` y `rope_scaling` en el `config.json`.

## Capacidades

- Generación de texto en 6 idiomas nativos (inglés, francés, español, alemán, italiano y portugués) y 8 según metadatos (incluye chino, árabe y ruso).
- Razonamiento avanzado y modo de razonamiento híbrido (la versión instruct; la base sirve como punto de partida para fine-tuning).
- Generación de código y matemáticas, con rendimiento destacado en HumanEval+, MBPP+, MATH y GSM8k.
- Procesamiento de contexto largo: hasta 65.536 tokens nativos y 128k con YaRN.
- Capacidades multilingües evaluadas en benchmarks como MLMM Hellaswag, Belebele, Global MMLU y Flores-200.
- Compatible con tool calling y function calling (heredado del ecosistema transformers y vLLM; no se detalla explícitamente en la model card de la versión base).
- Soporte de agentes y razonamiento multi-paso (la versión instruct está optimizada para razonamiento híbrido).
- Capacidades especiales: etiquetas think en la versión instruct para modo de razonamiento; la versión base no incluye estas etiquetas.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 65.536 tokens nativos (128k con YaRN), manteniendo el hilo de conversaciones extensas sin perder información relevante.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests, con un rendimiento de 30,48 en HumanEval+ y 52,91 en MBPP+.
- **Asistente de razonamiento matemático**: con 67,63 en GSM8k (5-shot) y 46,10 en MATH (4-shot), es adecuado para tutoría matemática y resolución de problemas paso a paso en entornos educativos.
- **Procesamiento de documentos largos**: su capacidad de contexto de 128k tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o artículos extensos sin truncar el contenido.
- **Traducción y localización multilingüe**: al soportar 6 idiomas nativos, puede emplearse para traducción automática y localización de contenido en inglés, francés, español, alemán, italiano y portugués.
- **Despliegue en edge y dispositivos con recursos limitados**: con 3B parámetros y formatos ONNX y transformers.js, es viable en navegadores, dispositivos móviles y CPUs, facilitando aplicaciones de inferencia local sin conexión.
- **Base para fine-tuning especializado**: al ser un modelo base con licencia Apache 2.0 y pesos abiertos, sirve como punto de partida para ajustar modelos en dominios específicos (legal, médico, técnico) con costes de entrenamiento reducidos.

## Benchmarks y rendimiento

Los resultados de evaluación de la versión base (zero-shot salvo indicación) comparados con modelos similares:

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido común | HellaSwag | **76,15** | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | **65,61** | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | **61,41** | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | **60,60** | 48,98 | 52,99 |
| Conocimiento y comprensión | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | **47,65** |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | **24,92** |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | **41,07** |
| | PIQA | **78,89** | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | **42,40** |
| | BoolQ | **78,99** | 73,61 | 75,33 | 74,46 | 74,28 |
| Matemáticas y código | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | **54,87** |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | **63,75** |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | **51,20** |
| | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | **74,14** |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | **83,98** |
| | Ruler 64k | 67,85 | 64,90 | **72,93** | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | **71,30** | 43,03 | 47,23 |

Resultados multilingües destacados (SmolLM3-3B Base frente a competidores):

| Idioma | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Francés | MLMM Hellaswag | **63,94** | 57,47 | 57,66 | 51,26 | 61,00 |
| | Belebele | 51,00 | 51,55 | 49,22 | 49,44 | **55,00** |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | **41,80** |
| | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | **65,76** |
| Español | MLMM Hellaswag | **65,85** | 58,25 | 59,39 | 52,40 | 61,85 |
| | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | **50,33** |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | **41,22** |

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 6,2 GB (3.075 millones de parámetros × 2 bytes). En cuantización de 8 bits, ~3,1 GB; en 4 bits, ~1,6 GB.
- **GPU recomendadas**: NVIDIA A100, H100 o L40S para despliegue en producción con alta concurrencia. Para desarrollo e inferencia local, RTX 4090, RTX 3090 o RTX 4080 son suficientes en FP16.
- **Cabe en GPU de consumo**: sí. En RTX 4090 (24 GB) cabe holgadamente en FP16; en GPUs de 8 GB (RTX 3070, RTX 4060) es viable con cuantización de 8 bits o 4 bits.
- **Opciones de despliegue**: vLLM (backend transformers), llama.cpp, ONNX Runtime, MLX (Apple Silicon), MLC, transformers.js (navegador) y Hugging Face TGI.
- **Latencia y throughput**: no disponible en la información proporcionada. Como referencia general para un modelo de 3B en FP16 sobre A100, se esperan decenas de tokens por segundo por petición, pero no se han publicado cifras específicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-Base | 3,075B | 65k (128k con YaRN) | Apache 2.0 | HellaSwag 76,15; GSM8k 67,63; Ruler 128k 61,03 | Pesos abiertos, ONNX, transformers.js |
| Qwen2.5-3B | 3,09B | 32k (extrapolable) | Apache 2.0 | Winogrande 61,41; HumanEval+ 34,14; GSM8k 70,13 | Pesos abiertos |
| Llama 3.2 3B | 3,21B | 128k | Llama 3.2 Community License | CommonsenseQA 60,60; Ruler 128k 71,30 | Pesos abiertos con restricciones |
| Qwen3-4B-Base | 4,02B | 32k (extrapolable) | Apache 2.0 | MMLU-CF 47,65; HumanEval+ 54,87; GSM8k 74,14 | Pesos abiertos |

SmolLM3-3B-Base destaca en razonamiento y sentido común (HellaSwag, ARC-CF, PIQA, BoolQ) frente a Qwen2.5-3B y Llama 3.2 3B, y muestra un rendimiento multilingüe superior en francés y español. Queda por detrás de Qwen3-4B-Base en matemáticas y código, y de Llama 3.2 3B en contexto largo a 128k. Su principal ventaja es la apertura total (datos y configuraciones públicas) y la licencia Apache 2.0 sin restricciones comerciales.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se detallan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede reflejar sesgos de género, raza y cultura presentes en el corpus.
- **Riesgo de alucinación**: no se han publicado métricas específicas de fidelidad; en tareas de conocimiento (MMLU-CF 44,13) el rendimiento es moderado, lo que aumenta el riesgo de respuestas incorrectas en dominios especializados.
- **Limitaciones de contexto e idioma**: el contexto nativo es de 65.536 tokens; superar esa longitud requiere configurar YaRN manualmente, lo que puede degradar la calidad. Aunque los metadatos listan 8 idiomas, la model card solo garantiza 6 nativos (inglés, francés, español, alemán, italiano y portugués); el rendimiento en chino, árabe y ruso no está evaluado en los benchmarks mostrados.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar las obligaciones de atribución.
- **Caveats para producción**: al ser un modelo base (no instruct), no está alineado para seguir instrucciones ni para conversación; requiere fine-tuning o usar la versión instruct (SmolLM3-3B). El tamaño del repositorio (38,5 GB) indica que incluye múltiples formatos y checkpoints, lo que puede complicar la gestión de versiones. La versión de transformers debe ser ≥ 4.53.0 para cargar el modelo correctamente.

## Enlaces

- Hugging Face (repositorio espejo): https://huggingface.co/lindaming861/SmolLM3-3B-Base
- Modelo instruct original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Blog post de SmolLM3: https://hf.co/blog/smollm3
- Colección de checkpoints cuantizados: https://huggingface.co/collections/HuggingFaceTB/smollm3-686d33c1fdffe8e635317e23
- Repositorio lighteval (evaluación): https://github.com/huggingface/lighteval
