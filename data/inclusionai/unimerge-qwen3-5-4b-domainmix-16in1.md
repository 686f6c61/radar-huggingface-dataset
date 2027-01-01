# inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-4B-DomainMix-16in1 es un modelo multimodal de tipo image-text-to-text desarrollado por inclusionAI (vinculado al grupo Ant) que fusiona 16 especialistas de código abierto sobre una única checkpoint base, Qwen/Qwen3.5-4B, mediante la técnica CADS-Flow. El resultado es un único modelo en bfloat16 que combina 10 expertos generales y 6 verticales (LLM y MLLM) sin reentrenamiento ni sobrecoste de inferencia, abarcando dominios como OCR de documentos, código, matemáticas, razonamiento espacial, medicina, comercio electrónico y multilingüismo.

La propuesta es relevante porque demuestra que el model merging permite agregar capacidades complementarias en un modelo de 4B de escala compacta, con mejoras declaradas por el autor de +28,6 puntos en MATH-500, +26,0 en MMLU, +18,7 en GSM8K y +15,9 en MMMU frente al modelo base. El repositorio incluye pesos BF16 en la raíz, builds GGUF oficiales con `imatrix` (Q8_0 y Q4_K_M) más un `mmproj-F16.gguf` sin pérdida, y está disponible en variantes de 0.8B, 2B y 9B dentro de la colección Uni-Merge.

El modelo se distribuye bajo licencia "other" y soporta inglés, chino y multilingüe declarado, con pipeline image-text-to-text y compatibilidad con transformers y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; el mecanismo interno de fusión es CADS-Flow |
| Parametros totales | 4B (según la nomenclatura del checkpoint base Qwen3.5-4B; el recuento oficial no está verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información disponible (se menciona una evaluación "16K Thinking", pero no se declara la ventana oficial) |
| Tipos de cuantizacion | BF16 (raíz), GGUF Q8_0, GGUF Q4_K_M con `imatrix`, y `mmproj-F16.gguf` |
| Idiomas soportados | en, zh, multilingual |
| Licencia | other |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de un transformer multimodal Qwen3.5-4B y aplica una fusión de pesos de 16 checkpoints especializados todos derivados del mismo base. Los 10 expertos generales cubren LLM (código 3D, matemáticas y razonamiento, salida estructurada, tool use, código) y MLLM (OCR de documentos); los 6 verticales cubren MLLM y LLM en dominios como OCR, medicina, comercio electrónico y multilingüismo. El método declarado, CADS-Flow (paper arXiv:2612.38977), realiza la fusión sin reentrenamiento posterior y sin coste añadido de inferencia.

No se dispone en la información proporcionada de detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO sobre el modelo fusionado; los especialistas individuales provienen de sus respectivos repos. Los benchmarks reportados incluyen evaluaciones con modo de razonamiento ("16K Thinking") y métricas específicas como MATH-500 y LiveCodeBench.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (image-text-to-text).
- OCR y análisis de documentos: evaluación en olmOCR-Bench y extracción documental (dependiente de los expertos OCRia-1 y LightOnOCR-3-4B).
- Razonamiento matemático y general: MATH-500, GSM8K, MMLU, BBH.
- Generación y razonamiento sobre código: LiveCodeBench y HumanEval+ evaluados por los expertos de código.
- Razonamiento espacial y 3D: evaluado en vstar y EmbSpatial.
- Tool calling / salida estructurada: expertos de tool use (NeoHorse-1-4B) y structured output (h2o-lightning-4b).
- Dominio médico/sanitario: VQA-RAD, MedMCQA.
- Dominio comercio electrónico: Chinese-EcomQA.
- Multilingüismo: inglés, chino y multilingüe declarado, con evaluaciones en AfriMMLU y BLUEX.
- Modo de razonamiento extendido ("16K Thinking") usado en las evaluaciones de MATH-500 y LiveCodeBench.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Automatización de extracción documental: el modelo integra dos especialistas de OCR (OCRia-1 y LightOnOCR-3-4B) y se evalúa en olmOCR-Bench, por lo que resulta adecuado para pipelines de digitalización de facturas, formularios y contratos con salida estructurada.
- Atención al cliente multilingüe: acepta inglés, chino y multilingüe, y combina especialistas de salida estructurada y tool use, útil para asistentes que deban consultar APIs y responder en varios idiomas.
- Generación de código en producción: los expertos de código (OCC-4B, NeoHorse-1-4B, Qwen3.5-4B-3D-Coder) y la evaluación en HumanEval+ y LiveCodeBench lo hacen apto para asistencia de código y generación de scripts en pipelines CI/CD.
- Análisis de imágenes médicas asistido: con VQA-RAD y MedMCQA evaluados, puede apoyar tareas de descripción y preguntas sobre imágenes clínicas como apoyo, no como diagnóstico.
- Razonamiento matemático con modo thinking: la mejora de +28,6 en MATH-500 en modo "16K Thinking" lo orienta a resolución de problemas matemáticos y razonamiento paso a paso.
- Procesamiento de catálogo de comercio electrónico: el especialista WeMM-Ecom-4B y la evaluación en Chinese-EcomQA lo hacen útil para describir productos, generar fichas y responder consultas sobre imágenes de producto.
- Despliegue en local de bajo coste: al ofrecer GGUF Q4_K_M y Q8_0 con `imatrix`, puede ejecutarse con llama.cpp, Ollama o LM Studio en hardware consumer para prototipado y aplicaciones on-premise.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---|---|---|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |
| MATH-500 (16K Thinking) | 50,40 | 79,00 | +28,60 |
| LiveCodeBench (16K Thinking) | 28,00 | 30,86 | +2,86 |

Medias agregadas reportadas por el autor: Common-8 Improved Avg 67,04 → 73,92 (+6,88); Specialist Improved Avg sobre 15 benchmarks 58,53 → 67,03 (+8,50). No se dispone de comparación numérica con modelos externos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible de forma oficial; con 4B de parámetros se puede estimar aproximadamente 8-9 GB en BF16, 4-5 GB en Q8_0 y 2,5-3,5 GB en Q4_K_M, más el consumo del proyector multimodal `mmproj-F16.gguf` (estimación propia, no verificada por el autor).
- GPU recomendadas: no indicadas por el autor; por tamaño, cabe razonablemente en GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090) con cuantizaciones GGUF, y en A100/H100 con holgura (no verificado).
- Cabe en consumer GPU: sí, presumiblemente en GPUs de 8 GB o más usando Q4_K_M y el mmproj F16.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (builds GGUF oficiales). No se menciona soporte específico de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | Sí | other | HF, GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Sí | no disponible en la información | HF |
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | Sí | other | HF |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | Sí | other | HF |
| UniMerge-Qwen3.5-0.8B-DomainMix-16in1 | 0,8B | no disponible | Sí | other | HF |
| UniMerge-Qwen3.5-4B-General-10in1 | 4B | no disponible | Sí | other | HF |

La comparación directa con modelos de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se reportan medidas específicas de calibración ni tasas de alucinación; HallusionBench mejora a 74,34 pero sigue lejos de valores altos, lo que indica margen de error en tareas de percepción y alucinación visual.
- Licencia "other": las condiciones concretas de uso comercial no están detalladas en la información disponible; es necesario revisar los términos completos antes de uso en producción.
- Idiomas: se declaran en, zh y multilingüe, pero no se garantiza el rendimiento en otros idiomas fuera de los evaluados (AfriMMLU y BLUEX sí están evaluados).
- Longitud de contexto oficial no declarada; las evaluaciones "16K Thinking" sugieren utilización de hasta 16K tokens, pero no se confirma la ventana máxima.
- El modelo es una fusión de pesos sin reentrenamiento; el comportamiento puede variar frente a un modelo entrenado específicamente y algunos dominios muestran mejoras marginales (por ejemplo, MedMCQA +0,30 y LiveCodeBench +2,86).
- El recuento de parámetros es inferido de la nomenclatura del checkpoint base y no está verificado oficialmente.
- Los datos de benchmarks son declarados por el autor y no se han validado de forma independiente en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
