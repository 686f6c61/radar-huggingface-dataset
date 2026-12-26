# inclusionAI/UniMerge-Qwen3.5-4B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un modelo multimodal (image-text-to-text) de 4,66 mil millones de parámetros desarrollado por inclusionAI que fusiona diez especialistas open source —cinco LLM y cinco MLLM— todos ellos fine-tuned sobre el mismo checkpoint base, Qwen/Qwen3.5-4B. La fusión se realiza mediante CADS-Flow, una técnica de model merging que no requiere reentrenamiento ni añade sobrecoste de inferencia, y produce un único modelo en bfloat16 con capacidades generalistas combinadas.

El problema que resuelve es la dispersión de capacidades: en lugar de desplegar varios modelos especializados (OCR de documentos, extracción estructurada, grounding de GUI, razonamiento espacial, código y matemáticas), un solo checkpoint de 4B reúne todas esas habilidades. Las ganancias declaradas frente al base son notables: MATH-500 pasa de 50,4 a 80,4 (+30,0), MMLU de 57,0 a 80,3 (+23,4), MMMU de 40,4 a 60,7 (+20,2) y GSM8K de 75,4 a 94,2 (+18,9).

Es relevante ahora porque demuestra que el merging de especialistas derivados de un mismo base puede superar al modelo original en benchmarks generales y de especialista simultáneamente, con retención del 113,73 % en el grupo Common-8 y una absorción global de especialistas del 95,47 %. El modelo soporta inglés y chino, y se publica bajo licencia "other".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), resultante de fusión CADS-Flow de 10 especialistas |
| Parámetros totales | 4.659.865.088 (4,66 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks de código se evalúan con 16K, etiqueta "16K Thinking") |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; no se listan GGUF ni AWQ) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de fusionar diez especialistas que comparten el mismo checkpoint base, Qwen/Qwen3.5-4B. Los cinco expertos LLM son ccore/Qwen3.5-4B-3D-Coder (código 3D y razonamiento), empero-ai/Qwen3.8-4B-Distill (matemáticas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada), TokenRhythm/NeoHorse-1-4B (tool use y código) y occ-ai/OCC-4B (código). Los cinco expertos MLLM son llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B (OCR de documentos), numind/NuExtract3 (extracción documental), tencent/WePocketModel1.0-4B (grounding de GUI y OCR) e inclusionAI/ZoomGain-4B (razonamiento espacial).

La técnica de fusión es CADS-Flow, descrita en el paper arXiv:2612.38977, que combina los pesos de los expertos sin reentrenamiento y sin penalización de latencia en inferencia. El resultado es un modelo único en bfloat16 que conserva y agrega las capacidades de los diez especialistas: la retención en el grupo Common-8 es del 113,73 % (68,95 → 75,68), lo que indica que el modelo fusionado rinde por encima del base en el conjunto general, mientras que la absorción de los benchmarks de especialista alcanza el 95,47 % (94,92 % en LLM general y 96,03 % en MLLM general). No se especifican detalles sobre el dataset de entrenamiento de los especialistas, número de tokens ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, con mejoras declaradas en MMLU, BBH y ARC-Challenge.
- Razonamiento matemático y resolución de problemas: MATH-500 (80,4) y GSM8K (94,2).
- Generación y razonamiento de código, incluyendo evaluación en LiveCodeBench con ventana de 16K.
- Comprensión de imágenes y texto (image-text-to-text): MMMU, MMStar, MMBench-EN.
- OCR y parsing de documentos: olmOCR-Bench, HR-Bench-4K.
- Extracción estructurada de documentos (NuExtract3) y salida estructurada (h2o-lightning).
- Grounding de GUI y ScreenSpot-Pro (WePocketModel).
- Razonamiento espacial y zoom-in visual: ZoomBench, vstar.
- Tool calling y function calling (experto NeoHorse).
- Capacidad de razonamiento con ventana de 16K en modo thinking.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Procesamiento de documentos en producción: OCR y extracción estructurada de facturas, contratos o formularios usando las capacidades heredadas de OCRia-1, LightOnOCR-3 y NuExtract3, con un solo modelo en lugar de tres pipelines separados.
- Automatización de tareas GUI: grounding de elementos de interfaz para agentes de navegación o RPA, aprovechando las capacidades de WePocketModel evaluadas en ScreenSpot-Pro.
- Asistente matemático y de razonamiento: resolución paso a paso de problemas con MATH-500 y GSM8K como referencia, adecuado para tutores o validadores de ejercicios.
- Generación de código asistida: completado y razonamiento sobre código en entornos con contexto de hasta 16K, integrable en editores o pipelines de revisión.
- Agente conversacional multimodal: atención al cliente que recibe capturas, documentos o imágenes junto con texto y responde con razonamiento multi-turno, gracias a la combinación LLM+MLLM en un único checkpoint.
- Análisis de documentos con layout complejo: extracción de tablas y contenido estructurado en páginas de 4K mediante las capacidades de HR-Bench-4K y NuExtract3.
- Razonamiento espacial para robótica o visión por computador: evaluación de relaciones espaciales y detalle visual (ZoomGain, vstar) en tareas de inspección.
- Despliegue de bajo coste: un único modelo de 4,66 B en bfloat16 (~9,3 GB) sustituye a varios especialistas, simplificando la infraestructura de inferencia.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| MMLU | 56,98 | 80,35 | +23,37 |
| GSM8K | 75,36 | 94,24 | +18,88 |
| Jev-Decisions | 56,00 | 70,80 | +14,80 |
| ZoomBench | 46,56 | 52,96 | +6,40 |
| olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| vstar | 79,58 | 81,68 | +2,10 |
| HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| MATH-500 | 50,40 | 80,40 | +30,00 |
| LiveCodeBench | 28,00 | 33,71 | +5,71 |

Resúmenes agregados: Common-8 Improved Avg (7 benchmarks) 67,04 → 75,51 (+8,47); Specialist Improved Avg (9 benchmarks) 56,67 → 68,58 (+11,92). Retención Common-8: 113,73 %; absorción de especialistas: 95,47 % global (94,92 % LLM, 96,03 % MLLM).

## Requisitos de hardware

- VRAM estimada: ~9,3 GB para los pesos en bfloat16 (tamaño del repo), más memoria para KV cache y overhead de inferencia; no se publican cifras de cuantización.
- GPU recomendadas: no disponible de forma explícita; por tamaño, una GPU con al menos 16 GB (RTX 4090, A100 40/80 GB, H100) permite inferencia cómoda en bfloat16 con margen para contexto.
- Consumer GPU: cabe en GPUs de 12–16 GB en bfloat16 con gestión de contexto; con cuantización no publicada, no se puede confirmar viabilidad a 8 GB.
- Opciones de despliegue: soporte oficial vía transformers (`AutoModelForImageTextToText` y `AutoProcessor` con `device_map="auto"`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Compatible con endpoints: la ficha del Hub incluye la etiqueta `endpoints_compatible`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4,66 B | no disponible (eval 16K) | MMLU 80,35; GSM8K 94,24; MATH-500 80,40; MMMU 60,67 | other | Hugging Face (inclusionAI) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | MMLU 56,98; GSM8K 75,36; MATH-500 50,40; MMMU 40,44 | no disponible | Hugging Face |
| Uni-Merge-Qwen3.5-9B-General-10in1 | ~9 B | no disponible | no disponible en esta ficha | other | Hugging Face (inclusionAI) |
| Uni-Merge-Qwen3.5-2B-General-10in1 | ~2 B | no disponible | no disponible en esta ficha | other | Hugging Face (inclusionAI) |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | ~0,8 B | no disponible | no disponible en esta ficha | other | Hugging Face (inclusionAI) |

La variante 4B supera claramente al base Qwen3.5-4B en todos los benchmarks listados. Las variantes de 9B, 2B y 0,8B permiten escalar según presupuesto de hardware dentro de la misma familia de fusión. No se dispone de datos comparativos con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan términos de uso comercial; es necesario revisar la licencia antes de desplegar en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no confirmada: los benchmarks de código se evalúan con 16K, pero no se especifica la ventana máxima oficial, lo que introduce incertidumbre para cargas con contexto largo.
- Riesgo de alucinación inherente a modelos de 4B; los benchmarks de percepción visual (MMStar 68,07, HallusionBench 74,03) muestran que aún hay margen en fiabilidad de imágenes.
- Al ser una fusión por pesos de diez especialistas, pueden aparecer interferencias inter-especialista no capturadas por la absorción media del 95,47 %.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que complica el despliegue en GPU consumer con poca VRAM.
- No se documentan datos de entrenamiento, composición del dataset ni alineación (RLHF/DPO) de los especialistas, lo que limita la evaluación del riesgo de sesgos.
- LiveCodeBench en 33,71 todavía es modesto frente a modelos de mayor tamaño; el modelo no es apto como sustituto de modelos frontier en tareas de código complejas sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0,8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Contacto: yanhong.sjtu@gmail.com
- Expertos: ccore/Qwen3.5-4B-3D-Coder, empero-ai/Qwen3.8-4B-Distill, h2oai/h2o-lightning-4b, TokenRhythm/NeoHorse-1-4B, occ-ai/OCC-4B, llamaindex/OCRia-1, lightonai/LightOnOCR-3-4B, numind/NuExtract3, tencent/WePocketModel1.0-4B, inclusionAI/ZoomGain-4B (todos en huggingface.co)
