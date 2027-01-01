# inclusionAI/UniMerge-Qwen3.5-4B-General-10in1

## Resumen

UniMerge-Qwen3.5-4B-General-10in1 es un modelo multimodal (image-text-to-text) de 4B parámetros publicado por inclusionAI (Ant Group) el 22 de diciembre de 2026. No es un modelo entrenado desde cero, sino una fusión por *model merging* de diez especialistas open source (5 LLM y 5 MLLM) derivados del mismo checkpoint base Qwen/Qwen3.5-4B, combinados mediante la técnica CADS-Flow descrita en el paper arXiv:2612.38977. El resultado es un único modelo de pesos bf16 que conserva un solo conjunto de parámetros sin coste adicional de inferencia ni reentrenamiento.

El problema que resuelve es la consolidación de capacidades dispersas en modelos pequeños: en lugar de desplegar diez checkpoints especializados (OCR, extracción de documentos, grounding de GUI, razonamiento espacial, código 3D, matemáticas, tool use, salida estructurada y Lightning reasoning), UniMerge integra todas ellas en un modelo de 4B. Según la model card, las ganancias sobre el base son notables en tareas de razonamiento y percepción: MATH-500 pasa de 50,40 a 80,40 (+30,00), MMLU de 56,98 a 80,35 (+23,37), MMMU de 40,44 a 60,67 (+20,23) y GSM8K de 75,36 a 94,24 (+18,88).

Es relevante ahora porque demuestra que el merging multimodelo con CADS-Flow puede aproximarse al rendimiento de especialistas individuales en un único checkpoint de tamaño consumer-friendly, algo útil para despliegues en producción con limitaciones de VRAM. El repositorio se distribuye en safetensors (bf16) y GGUF oficial con cuantizaciones imatrix Q8_0 y Q4_K_M más un proyector visual mmproj-F16.gguf, con 5.578 descargas y 11 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal, Qwen3.5-4B (merge de 10 especialistas) |
| Parámetros totales | 4B (etiqueta de modelo; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el benchmark LiveCodeBench se evalúa a 16K) |
| Tipos de cuantización | BF16, GGUF Q8_0, GGUF Q4_K_M, mmproj-F16.gguf |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | safetensors, gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer multimodal de 4B parámetros. UniMerge no reentrena: aplica *model merging* mediante CADS-Flow sobre diez checkpoints derivados del mismo base, cinco de ellos orientados a LLM (ccore/Qwen3.5-4B-3D-Coder, empero-ai/Qwen3.8-4B-Distill, h2oai/h2o-lightning-4b, TokenRhythm/NeoHorse-1-4B, occ-ai/OCC-4B) y cinco a MLLM (llamaindex/OCRia-1, lightonai/LightOnOCR-3-4B, numind/NuExtract3, tencent/WePocketModel1.0-4B, inclusionAI/ZoomGain-4B). Cada especialista cubre un dominio: código 3D, matemáticas y razonamiento, salida estructurada, tool use, código, OCR documental, extracción de documentos, grounding de GUI y razonamiento espacial.

El procedimiento de fusión combina los parámetros de los diez checkpoints en un único modelo bf16, manteniendo la topología del base y sin incrementar el coste de inferencia. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: esos datos corresponden a los especialistas originales y no se publican en esta ficha. No se especifican innovaciones de entrenamiento propias (decodificación especulativa, atención lineal, etc.) más allá de la propia técnica CADS-Flow documentada en el paper arXiv:2612.38977.

## Capacidades

- Generación de texto multilingüe en inglés y chino.
- Razonamiento matemático (MATH-500, GSM8K) y razonamiento general (MMLU, BBH).
- Generación y razonamiento sobre código, incluyendo código 3D (HumanEval+, LiveCodeBench a 16K).
- Percepción visual: OCR documental, extracción de documentos, grounding de interfaz gráfica (GUI) y razonamiento espacial.
- Comprensión multimodal image-text-to-text (MMMU, MMStar, MMBench-EN).
- Soporte de salida estructurada (benchmark Jev-Decisions indica especialización en structured output).
- Tool use y function calling (heredado de NeoHorse y OCC, orientados a tool use y código).
- Razonamiento multi-paso y modo thinking: la model card reporta resultados en el bloque "16K Thinking" (MATH-500, LiveCodeBench a 16K); la presencia de etiquetas think en el base Qwen3.5-4B es presumible pero no se detalla en la información disponible.
- Conversacional multi-turno en inglés y chino.
- Capacidad de despliegue en endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Digitalización de documentos en producción: el modelo hereda las capacidades de tres especialistas OCR (OCRia-1, LightOnOCR-3-4B, NuExtract3) y puede procesar documentos escaneados, extraer tablas y devolver campos estructurados en un único checkpoint, evitando el coste de orquestar tres modelos separados.
- Automatización de agentes con tool calling: al fusionar NeoHorse-1-4B y OCC-4B sobre el mismo base, el modelo conserva capacidad de invocar herramientas y generar código, lo que permite construir agentes autónomos dentro de 4B parámetros y un solo proceso de inferencia.
- Interacción con interfaces gráficas: las capacidades de GUI grounding de WePocketModel1.0-4B permiten al modelo localizar botones, campos y elementos de interfaz a partir de capturas de pantalla, útil para agentes RPA o automatización de escritorio.
- Generación de código asistida en entornos con VRAM limitada: los benchmarks LiveCodeBench (+5,71 en thinking 16K) y la herencia de OCC-4B/ccore 3D-Coder permiten usarlo como asistente de código local para autocompletado, generación de tests o generación de código 3D sin GPU de gran formato.
- Razonamiento matemático en entornos educativos o de análisis: MATH-500 80,40 y GSM8K 94,24 lo sitúan como candidato para tutores de matemáticas o pipelines de resolución de problemas en castellano técnico o chino, con la cautela del límite de idiomas en, zh.
- Percepción visual para análisis de imágenes de alta resolución: vstar (+2,10) y HR-Bench-4K (+1,63) lo hacen utilizable para responder preguntas sobre imágenes grandes o capturas complejas en un despliegue de 4B.
- Razonamiento espacial en robótica o AR: la herencia de ZoomGain-4B (ZoomBench 52,96) le permite interpretar relaciones espaciales y relocalización visual, escenario típico en visión por computador.
- Salida estructurada para pipelines de datos: la especialización de h2o-lightning-4b en structured output (Jev-Decisions 70,80) lo hace adecuado para generar JSON validable en ETLs y clasificación de documentos.

## Benchmarks y rendimiento

**General benchmarks (Common-8)**

| Benchmark | Base | UniMerge | Δ vs Base |
| :--- | ---: | ---: | ---: |
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| Common-8 (media de 7) | 67,04 | 75,51 | +8,47 |

**Specialist benchmarks**

| Categoría | Benchmark | Base | UniMerge | Δ vs Base |
| :--- | :--- | ---: | ---: | ---: |
| LLM general | MMLU | 56,98 | 80,35 | +23,37 |
| LLM general | GSM8K | 75,36 | 94,24 | +18,88 |
| LLM general | Jev-Decisions | 56,00 | 70,80 | +14,80 |
| MLLM general | ZoomBench | 46,56 | 52,96 | +6,40 |
| MLLM general | olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| MLLM general | vstar | 79,58 | 81,68 | +2,10 |
| MLLM general | HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| Thinking 16K | MATH-500 | 50,40 | 80,40 | +30,00 |
| Thinking 16K | LiveCodeBench | 28,00 | 33,71 | +5,71 |
| Specialist (media de 9) | — | 56,67 | 68,58 | +11,92 |

Los resultados comparan contra el base Qwen/Qwen3.5-4B, no contra otros modelos de la misma categoría. No se han publicado tablas cruzadas con alternativas en la información disponible.

## Requisitos de hardware

- VRAM estimada para BF16: el tamaño del repo es 17,6 GB, lo que sugiere pesos en bf16 del orden de 8–9 GB más componentes adicionales; no se especifica desglose.
- GGUF Q8_0: rango típico esperado en 4B a 8 bits, no disponible en la información proporcionada.
- GGUF Q4_K_M: rango típico esperado en 4B a 4 bits, no disponible en la información proporcionada.
- GPU recomendadas: no disponible. Dado el tamaño de 4B, cabría esperar compatibilidad con GPUs de 16–24 GB en cuantización Q8_0 o Q4_K_M, pero la model card no lo confirma.
- Cabe en GPU consumer: no disponible. La disponibilidad de GGUF Q4_K_M y Q8_0 sugiere compatibilidad con equipos de consumo, pero sin confirmación explícita.
- Opciones de despliegue: transformers (librería declarada), llama.cpp, Ollama y LM Studio (mencionados en la model card para los GGUF); tag `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-4B-General-10in1 | 4B | no disponible (eval. 16K) | image-text-to-text | other | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | image-text-to-text | según base | Hugging Face |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | image-text-to-text | other | Hugging Face |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | image-text-to-text | other | Hugging Face |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8B | no disponible | image-text-to-text | other | Hugging Face |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | image-text-to-text | other | Hugging Face |

Frente al base Qwen3.5-4B, UniMerge reporta las ganancias ya tabuladas en benchmarks. Frente a los hermanos Uni-Merge (9B, 2B, 0.8B, DomainMix-16in1) no se publican comparativas cruzadas en la información disponible.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés y chino (en, zh); no se anuncia soporte de castellano ni de otras lenguas. Cualquier uso en castellano debe validarse empíricamente.
- Licencia: se declara "other" sin detalle en la información disponible; no está claro si permite uso comercial, y cualquier despliegue en producción requiere revisar los términos de la licencia base Qwen3.5-4B y de los diez especialistas fusionados.
- Conocimiento de los especialistas: los benchmarks se reportan como mejora sobre el base, pero no se desglosa la retención por especialista ni hay tabla completa de "Retention & Absorption" en la información proporcionada.
- Riesgo de alucinación: los modelos fusionados heredan el comportamiento del base y de los especialistas; no se documentan mitigaciones específicas ni tasas de alucinación.
- Contexto: la ventana no está anunciada explícitamente; se infiere al menos 16K por el bloque "16K Thinking", pero no se confirma.
- Sesgos: la model card no documenta sesgos conocidos; al ser un merge de modelos con datasets no públicos, el análisis de sesgos es opaco.
- Tarea multimodal: el pipeline es image-text-to-text; no se documenta audio ni vídeo.
- Despliegue: el tag `endpoints_compatible` indica compatibilidad con endpoints, pero no se detalla qué proveedor ni formato.
- Recuento de parámetros no verificado: la etiqueta 4B no está confirmada y no debe inferirse el tamaño de pesos ni la VRAM a partir de ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
- Carpeta GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1/tree/main/gguf
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermano 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Hermano 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Hermano 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante DomainMix 16in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Especialista ccore/Qwen3.5-4B-3D-Coder: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Especialista empero-ai/Qwen3.8-4B-Distill: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Especialista h2oai/h2o-lightning-4b: https://huggingface.co/h2oai/h2o-lightning-4b
- Especialista TokenRhythm/NeoHorse-1-4B: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Especialista occ-ai/OCC-4B: https://huggingface.co/occ-ai/OCC-4B
- Especialista llamaindex/OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Especialista lightonai/LightOnOCR-3-4B: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Especialista numind/NuExtract3: https://huggingface.co/numind/NuExtract3
- Especialista tencent/WePocketModel1.0-4B: https://huggingface.co/tencent/WePocketModel1.0-4B
- Especialista inclusionAI/ZoomGain-4B: https://huggingface.co/inclusionAI/ZoomGain-4B
- Contacto: mailto:yelan.lj@antgroup.com, mailto:yanhong.sjtu@gmail.com
