# inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un checkpoint multimodal de 4B parámetros publicado por inclusionAI que fusiona diez especialistas open source (5 LLM y 5 MLLM) construidos todos sobre Qwen/Qwen3.5-4B. La fusión se realiza sin entrenamiento adicional mediante el método CADS-Flow, un algoritmo de model merging que combina los pesos de los diez modelos en un único checkpoint en bfloat16. El resultado es un modelo generalista que cubre simultáneamente dominios muy dispares: codificación 3D, matemáticas y razonamiento, OCR y parsing de documentos, extracción de información, GUI grounding y razonamiento espacial.

La relevancia del modelo reside en que evita el coste de entrenar un modelo multi-dominio desde cero: en lugar de hacer fine-tuning conjunto, agrega conocimiento especializado ya existente y preserva las capacidades generales del modelo base. Según la model card, el checkpoint alcanza un 113,73% de retención general en el conjunto Common-8 (+6,74 puntos porcentuales sobre el base) y una absorción media de especialistas del 95,47%. Está pensado para despliegues en inglés y chino, con pipeline image-text-to-text y pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, image-text-to-text) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion de razonamiento usa 16K tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parámetros que procesa texto e imagen (pipeline image-text-to-text). Sobre ese base se han fine-tuneado diez especialistas independientes, todos derivados del mismo checkpoint: cinco LLM (3D Coder, Math & Reasoning, Structured Output, Tool Use & Code, Code) y cinco MLLM (Document OCR x2, Document Extraction, GUI Grounding & OCR, Spatial Reasoning). Uni-Merge combina esos diez checkpoints mediante CADS-Flow, un método de fusión de pesos sin entrenamiento (training-free) que produce un único checkpoint en bfloat16.

No se dispone de información sobre el número de tokens de entrenamiento de los especialistas, la composición de sus datasets ni si se aplicó RLHF o DPO, ya que esos detalles pertenecen a las model cards de cada experto y no se incluyen en la información proporcionada. La innovación técnica destacable es precisamente el procedimiento de merging: CADS-Flow permite absorber capacidades de diez especialistas sin degradar el rendimiento general del base, algo que la model card cuantifica con métricas de retención (Common-8) y de absorción por especialista.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen) en inglés y chino.
- Codificación: generación de código general, código 3D y tool use, con evaluación en HumanEval+ y LiveCodeBench.
- Matemáticas y razonamiento: GSM8K, MMLU y modo de razonamiento extendido con etiquetas think (thinking mode) hasta 16K tokens.
- OCR y parsing de documentos: evaluación en olmOCR-Bench, con dos especialistas dedicados (OCRia-1 y LightOnOCR-3-4B).
- Extracción de información estructurada de documentos: evaluación en olmOCR-Bench y HR-Bench-4K.
- GUI grounding y OCR de pantallas: evaluación en ScreenSpot-Pro.
- Razonamiento espacial: evaluación en ZoomBench, vstar y HR-Bench-4K.
- Structured output y decisiones JSON: evaluación en Jev-Decisions.
- Soporte de tool calling / function calling (hereda la capacidad del base Qwen3.5-4B y del experto NeoHorse-1-4B).
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Parsing de documentos en producción: el modelo integra dos especialistas de OCR (OCRia-1 y LightOnOCR-3-4B) y uno de extracción (NuExtract3), por lo que puede convertir PDFs, facturas o formularios escaneados en texto y campos estructurados en una sola pasada, sin encadenar modelos separados.
- Automatización de interfaces gráficas (GUI agents): el experto WePocketModel1.0-4B aporta grounding sobre pantallas (ScreenSpot-Pro), lo que permite localizar botones y campos en capturas para agentes de automatización de escritorio o navegador.
- Asistente de código en IDE o CI/CD: los especialistas 3D Coder, OCC-4B y NeoHorse-1-4B cubren generación de código, código 3D y tool use; el modelo puede integrarse en pipelines que requieran llamadas a funciones y generación de parches.
- Razonamiento matemático y científico con modo thinking: con 16K tokens de razonamiento (GPQA-Diamond, MATH-500, LiveCodeBench) es adecuado para tutoría o resolución de problemas paso a paso donde se necesita traza de razonamiento.
- Análisis de imágenes con razonamiento espacial: el experto ZoomGain-4B (ZoomBench, vstar, HR-Bench-4K) permite tareas de inspección visual, conteo y localización de objetos en imágenes de alta resolución.
- Salidas estructuradas para integración con APIs: el experto h2o-lightning-4b (Jev-Decisions) facilita generar JSON válido para pipelines de extracción o clasificación.
- Atención al cliente multimodal en inglés o chino: el modelo puede gestionar conversaciones multi-turno con entrada de imagen (capturas, documentos) gracias a su naturaleza image-text-to-text, aunque la longitud exacta de contexto no está publicada.

## Benchmarks y rendimiento

La model card publica resultados agregados y por benchmark del conjunto Common-8, así como métricas de absorción de especialistas y de razonamiento a 16K.

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| General Retention (Common-8) | 68,95 | 75,68 | 113,73% (+6,74 pp) |
| LLM Specialist Absorption (4 owners) | — | — | 94,92% |
| MLLM Specialist Absorption (4 owners) | — | — | 96,03% |
| Overall Specialist Absorption (8 owners) | — | — | 95,47% |
| 16K Thinking Reasoning (3-Bench Avg) | 46,50 | 57,06 | +10,56 pp |

Resultados por benchmark del conjunto Common-8 (Base / Expert Mean / Best Expert / Merged):

| Benchmark | Modalidad | Base | Expert Mean | Best Expert | Merged | Retention (M/B) |
|---|---:|---:|---:|---:|---:|---:|
| MMStar | MLLM | 65,87 | 63,20 | 68,67 | 68,07 | 103,34% |
| MMMU | MLLM | 40,44 | 43,36 | 56,11 | 60,67 | 150,00% |
| MMBench-EN | MLLM | 87,50 | 82,74 | 90,30 | 90,20 | 103,09% |

El resto de filas por benchmark (HallusionBench, IFEval, C-Eval, ARC-Challenge, BBH) no está disponible en la información proporcionada. La evaluación de razonamiento a 16K usa GPQA-Diamond (198), MATH-500 (500) y LiveCodeBench (175) con modo thinking activado y max_tokens=16.384.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 9,3 GB, por lo que se necesitan en torno a 10-12 GB de VRAM para cargarlo completo más overhead de activaciones y KV cache. En cuantización de 8 bits bajaría a ~5-6 GB y en 4 bits a ~3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: para bfloat16 completo, A100 40GB, H100 80GB o RTX 4090 24GB. En cuantización 4/8 bits cabe en GPUs consumer como RTX 3090/4090 (24 GB) o RTX 4080 (16 GB).
- Cabe en GPU consumer: sí, en RTX 4090/3090 sin cuantizar y en GPUs de 8-16 GB con cuantización.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM y TGI para servido en producción; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Common-8 Ret. | Absorcion especialistas | 16K 3-Bench Avg | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 | ~4,66B | no disponible | 113,73% | 95,47% | 57,06 | other |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | 101,62% | 102,71% | 69,73 | other |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | 104,91% | 93,39% | 40,04 | other |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 100% (referencia) | — | 46,50 | no disponible |

Alternativas de la misma categoría (modelos multimodales de 4B) no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- La licencia es "other": no se detallan los términos exactos, por lo que conviene revisar las condiciones antes de uso comercial.
- La longitud de contexto no está publicada; la evaluación de razonamiento usa 16K tokens, pero no se garantiza ese límite como ventana oficial.
- Al ser un modelo fusionado sin entrenamiento adicional, el rendimiento en dominios no cubiertos por los diez especialistas puede degradarse respecto al base.
- Riesgo de alucinación estándar en modelos de 4B, especialmente en tareas de extracción de documentos y OCR con entradas de baja calidad.
- El checkpoint se publica únicamente en bfloat16; no hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ) en el repositorio.
- El modelo está orientado a investigación y evaluación; no se documentan salvaguardas de seguridad ni filtros de contenido.
- La absorción de especialistas es del 95,47%, lo que implica que aproximadamente un 4-5% de la capacidad especializada no se recupera respecto a los expertos originales.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
