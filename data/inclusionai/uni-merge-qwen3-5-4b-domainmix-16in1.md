# inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1

## Resumen
Uni-Merge-Qwen3.5-4B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 4B parámetros desarrollado por inclusionAI (Ant Group) mediante la fusión de 16 modelos especialistas derivados todos del checkpoint base Qwen/Qwen3.5-4B. La fusión se realiza con la técnica CADS-Flow, sin reentrenamiento y sin sobrecoste de inferencia: los 16 expertos se combinan en un único modelo en bfloat16 que integra capacidades generales (matemáticas, razonamiento, código, tool use, salida estructurada) y verticales (OCR y parseo de documentos, razonamiento espacial, ecommerce, medicina, multilingüismo, 3D y GUI).

El modelo responde al problema de consolidar en un solo checkpoint el conocimiento disperso en múltiples fine-tunes de dominio sobre una misma base, evitando mantener 16 despliegues separados o perder rendimiento por routing. Según la model card, las mejoras frente a la base son notables en benchmarks de razonamiento y matemáticas: MATH-500 pasa de 50,4 a 79,0 (+28,6), MMLU de 57,0 a 83,0 (+26,0), GSM8K de 75,4 a 94,0 (+18,7) y MMMU de 40,4 a 56,3 (+15,9).

Es relevante ahora porque incluye pesos oficiales en GGUF con imatrix (Q8_0 y Q4_K_M, con mmproj-F16 para la torre visual), lo que permite ejecutarlo en llama.cpp, Ollama y LM Studio en hardware de consumidor, y porque pertenece a una familia más amplia de versiones merged (0,8B, 2B, 4B, 9B y variantes General-10in1) publicadas con paper asociado (arXiv:2612.38977).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (LLM + torre visual), modelo fusionado mediante CADS-Flow sobre Qwen3.5-4B |
| Parámetros totales | 4B (según denominación del modelo; recuento de parámetros no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card evalúa razonamiento en modo thinking con 16K tokens; no especifica la ventana máxima) |
| Tipos de cuantización | BF16 completo (raíz), GGUF Q8_0, GGUF Q4_K_M con imatrix, mmproj-F16 |
| Idiomas soportados | inglés, chino y multilingüe (incluye evaluación en AfriMMLU y BLUEX) |
| Licencia | other |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Modelo multimodal basado en la familia Qwen3.5-4B con stack de transformers (`qwen3_5`, pipeline `image-text-to-text`). Sobre ese checkpoint base se han fine-tuneado 16 especialistas independientes (10 generales y 6 verticales) que posteriormente se fusionan en espacio de pesos mediante CADS-Flow, un método de model merging por flujo de tareas/dominios que no requiere datos de entrenamiento adicionales ni añade coste en inferencia. Los 16 expertos fusionados son: ccore/Qwen3.5-4B-3D-Coder (código 3D), empero-ai/Qwen3.8-4B-Distill (matemáticas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada), TokenRhythm/NeoHorse-1-4B (tool use y código), occ-ai/OCC-4B (código), llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B (OCR documental), numind/NuExtract3 (extracción), tencent/WePocketModel1.0-4B y tencent/WeMM-Ecom-4B (ecommerce), inclusionAI/ZoomGain-4B (razonamiento visual espacial), charcot-ai/crs-4b (razonamiento clínico), McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (multilingüismo), maritaca-ai/S5-nano (multilingüe portugués), adidukrembzuai/MedChain-R1-4B (medicina) y YijiaFan/CaPtain-4B (espacial).

No se detalla en la información disponible el número de tokens de entrenamiento de los expertos originales (proceden de sus respectivos autores), ni detalles de RLHF/DPO; el proceso de fusión en sí no añade etapas de alineamiento. La innovación principal es el propio CADS-Flow: fusionar 16 modelos de dominio sobre la misma base sin retraining y sin overhead de inferencia (sin routing ni mezcla de expertos en runtime), preservando mejoras en conjuntos de benchmarks generales y verticales simultáneamente. Se distribuye con builds GGUF imatrix oficiales, lo que también indica soporte de cuantización optimizada para preservar la calidad de los pesos fusionados.

## Capacidades
- Generación de texto y razonamiento avanzado, incluyendo modo thinking con contexto de 16K tokens (MATH-500: 79,0; LiveCodeBench 16K: 30,86).
- Matemáticas y razonamiento lógico: GSM8K 94,01, MMLU 83,02, BBH 62,81.
- Generación y análisis de código, con soporte de código 3D y evaluación en HumanEval+/LiveCodeBench según los expertos fusionados.
- Tool calling, function calling y agentes: el experto NeoHorse-1-4B está orientado a tool use, y h2o-lightning-4b a salida estructurada (Jev-Decisions 65,6).
- Capacidades multimodales (visión y texto): MMMU 56,33, MMStar 68,07, MMBench-EN 89,90, ARC-Challenge 92,75.
- OCR y parseo de documentos: olmOCR-Bench 47,89 y HR-Bench-4K 75,62, con expertos específicos de OCR (OCRia-1, LightOnOCR-3-4B).
- Extracción estructurada de información (NuExtract3).
- Razonamiento visual espacial: EmbSpatial 79,60, vstar 80,63, ZoomBench 50,95.
- Capacidades verticales: medicina (MedMCQA 66,20; VQA-RAD 56,32), ecommerce en chino (Chinese-EcomQA 79,19) y dominio 3D (Jev-Decisions 65,60).
- Multilingüismo: inglés, chino y evaluación en benchmarks de idiomas africanos (AfriMMLU 44,00) y portugués (BLUEX 72,60).
- Capacidades conversacionales y modo thinking implícito mediante etiquetas think heredadas de Qwen3.5.

## Casos de uso
- OCR y digitalización documental: para pipelines de extracción sobre PDFs, facturas y documentos escaneados, con evaluación directa en olmOCR-Bench y HR-Bench-4K; el modelo fusiona dos expertos de OCR y puede procesar imagen y texto en una sola pasada con GGUF y mmproj-F16 en local.
- Atención al cliente multimodal: para bots que reciben capturas, tickets y consultas escritas, con capacidad de salida estructurada (Jev-Decisions) y tool calling para integración con sistemas backend (tickets, CRM).
- Asistentes de programación y revisión de código: para autocompletado y generación en Python/otros lenguajes y código 3D, con LiveCodeBench 30,86 y HumanEval+ (según modelos base), integrable vía API o llama.cpp en entornos de CI.
- Extracción de datos de documentos y facturas en backoffice: usando NuExtract3 integrado y salida en JSON estructurado, para alimentar bases de datos y sistemas ERP; útil en operaciones de ecommerce y logística.
- Asistencia clínica y triaje documental: para resúmenes de informes médicos y VQA sobre radiografías (VQA-RAD 56,32, MedMCQA 66,20), con caveats importantes por licencia y no sustituir criterio profesional.
- Ecommerce multilingüe: generación de descripciones de producto, moderación de contenido y QA sobre imágenes de catálogo (Chinese-EcomQA 79,19), en inglés y chino, con despliegue on-premise en GGUF.
- Razonamiento espacial para robótica/GUI: interpretación de capturas de pantalla o escenas 3D (EmbSpatial 79,60, vstar 80,63) para agents de automatización de interfaces y navegación visual.
- Asistentes multilingües para mercados emergentes: cobertura de inglés, chino, idiomas africanos y portugués evaluados (AfriMMLU, BLUEX), útil para despliegues en regiones con recursos lingüísticos limitados.

## Benchmarks y rendimiento

| Benchmark | Base Qwen3.5-4B | Uni-Merge | Δ |
|---|---:|---:|---:|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| MATH-500 | 50,40 | 79,00 | +28,60 |
| LiveCodeBench (16K) | 28,00 | 30,86 | +2,86 |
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

Medias publicadas en la model card: Common-8 improved avg 67,04 → 73,92 (+6,88) en 7 benchmarks; Specialist improved avg 58,53 → 67,03 (+8,50) en 15 benchmarks. No se han publicado resultados de benchmarks frente a modelos externos de 4B fuera de la comparación con la base Qwen3.5-4B.

## Requisitos de hardware
- VRAM estimada para inferencia: el dato de VRAM no se ha publicado y el recuento de parámetros no está verificado; como referencia orientativa, un modelo de 4B en BF16 ronda los 8 GB de pesos y en Q4_K_M alrededor de 2,5-3 GB, más el tamaño de la torre visual (mmproj-F16) y el overhead de KV cache, que dependen de la ventana de contexto.
- GPU recomendadas: cualquier GPU con memoria suficiente para la cuantización elegida; para BF16 se requiere una GPU con al menos 16 GB (p. ej. RTX 4080/4090, A100/H100 en batch grande). Para Q4_K_M cabe en GPUs consumer de 6-8 GB.
- Cabe en GPU consumer: sí con GGUF Q4_K_M o Q8_0, según el contexto y si se decodifican imágenes. Con BF16 completo no en GPUs de <16 GB.
- Opciones de despliegue: transformers con safetensors (raíz), llama.cpp, Ollama y LM Studio mediante GGUF oficial con mmproj-F16; endpoints compatibles integrados (tag `endpoints_compatible`). No se detalla soporte explícito de vLLM o TGI en la card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Modo | Contexto | Licencia | Notas |
|---|---:|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | Fusión de 16 especialistas sobre Qwen3.5-4B | no disponible | other | MMMU 56,33; MMLU 83,02; GSM8K 94,01; incluye GGUF oficial |
| Qwen/Qwen3.5-4B (base) | 4B | Modelo base multimodal | no disponible | no disponible | Base de todos los expertos; MMMU 40,44, MMLU 56,98, GSM8K 75,36 |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | Misma técnica de fusión en tamaño menor | no disponible | other | Variante de la misma familia, menor huella de memoria |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | Misma técnica de fusión en tamaño mayor | no disponible | other | Variante de la misma familia, mayor capacidad |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | Fusión de 10 especialistas generales | no disponible | other | Variante menos vertical (sin dominio médico/ecommerce/OCR) |

No se dispone de datos publicados de benchmarks frente a alternativas de otros fabricantes de 4B multimodal en la información disponible; la comparativa con los modelos de la propia familia es la única posible con datos.

## Limitaciones y advertencias
- Licencia "other": deben revisarse los términos completos de la licencia antes de uso comercial o producción; no se especifica si es permisiva.
- Riesgo de alucinación: como modelo multimodal con modos thinking y uso de imágenes, puede generar contenido plausible no verificado; en dominios médicos y documentos sensibles requiere validación humana.
- Capacidades de dominio limitadas por la calidad heredada de cada experto: MedMCQA solo mejora +0,30 y VQA-RAD +1,55, por lo que el soporte clínico es marginal frente a especialistas dedicados.
- Idiomas: la model card solo declara inglés, chino y multilingüe; el comportamiento en castellano no está evaluado de forma explícita en los benchmarks publicados.
- El resultado de fusión depende de la alineación entre especialistas sobre la misma base; si se usa con adaptadores o prompts distintos a los esperados por cada experto, el rendimiento puede degradarse.
- La ventana de contexto máxima no está documentada: el uso de evaluaciones con 16K tokens no implica que esa sea la ventana límite del modelo.
- El recuento de parámetros y el tamaño real de pesos no están verificados (la propia card emite una advertencia al respecto); el tamaño del repo (17,6 GB) incluye múltiples formatos y cuantizaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Directorio GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1/tree/main/gguf
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
