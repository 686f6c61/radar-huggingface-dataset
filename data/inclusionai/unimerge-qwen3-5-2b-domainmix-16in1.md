# inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal de 2.000 millones de parámetros publicado por inclusionAI, resultado de fusionar (model merging) 16 especialistas de código abierto —10 generales y 6 verticales— construidos todos sobre el mismo checkpoint base, Qwen/Qwen3.5-2B. La fusión se realiza mediante ModuleFit, una técnica de merge modular que no requiere reentrenamiento ni añade sobrecoste de inferencia, y produce un único modelo en bfloat16 que conserva las capacidades de sus componentes sin ensamblar un conjunto de expertos.

El problema que resuelve es la dispersión de capacidades en modelos pequeños: los especialistas individuales rinden muy bien en su nicho (OCR, SQL, parsing de documentos, oftalmología, ecommerce, traducción) pero fallan fuera de él. El modelo fusionado agrega esas habilidades en un único VLM de 2B con pipeline image-text-to-text, con mejoras notables sobre la base en razonamiento matemático (GSM8K de 20,70 a 80,97), conocimiento (MMLU de 33,47 a 65,33) y evaluación multimodal (MMMU de 36,00 a 43,44).

Es relevante porque demuestra que un VLM de 2B ejecutable en GPU de consumo puede cubrir simultáneamente tareas de OCR multilingüe, agentes GUI, parsing de documentos, atención sanitaria y razonamiento con modo de pensamiento, algo habitualmente reservado a modelos de 7B o superiores. El autor publica pesos BF16, GGUF con `imatrix` (Q8_0, Q4_K_M y mmproj-F16) y un artículo técnico en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-2B (LLM + proyección de visión), fusionado mediante ModuleFit |
| Parametros totales | 2B (según la denominación del modelo; alcance del recuento no verificado por el Hub) |
| Parametros activos | no aplica (no es MoE; el merge no añade parámetros) |
| Longitud de contexto | no disponible explícitamente; algunos benchmarks se evalúan a 16K ("16K Thinking") |
| Tipos de cuantizacion | BF16 (raíz), GGUF Q8_0, GGUF Q4_K_M con `imatrix`, mmproj-F16 |
| Idiomas soportados | inglés (en), chino (zh) y multilingüe (benchmarks en tailandés, turco y africanas/afrikáans vía especialistas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento nuevo: todos los especialistas parten de Qwen/Qwen3.5-2B, de modo que sus tensores son compatibles y ModuleFit puede combinar módulos selectivamente según su contribución funcional. La arquitectura subyacente es la de Qwen3.5-2B: un transformer multimodal con torre de visión y proyección hacia el espacio de embeddings del LLM, procesando entradas de imagen y texto en un pipeline image-text-to-text.

Los 16 componentes fusionados son 10 generales (razonamiento matemático, código, SQL, seguimiento de instrucciones, agente) y 6 verticales (OCR tailandés y turco, parsing de documentos, atención clínica, oftalmología/VQA médica, ecommerce y traducción, entre otros). No hay datos de número total de tokens de entrenamiento ni de composición de dataset del merge, ya que cada especialista aporta su propio entrenamiento previo; el modo de razonamiento con etiquetas think está presente en los benchmarks etiquetados como "16K Thinking". La innovación técnica destacable es ModuleFit combinada con el toolkit Uni-Merge que permite fusionar especialistas heterogéneos sin retraining ni overhead de inferencia.

## Capacidades

- Generación de texto con razonamiento multi-paso en modo de pensamiento (etiquetas think) con contexto extendido.
- Razonamiento matemático y de conocimiento general: GSM8K, MATH-500, MMLU y GPQA-Diamond.
- Programación y SQL: LiveCodeBench, HumanEval+, generación de consultas SQL a partir de esquemas.
- Visión y multimodalidad: comprensión de imágenes y texto, MMMU, MMStar, MMBench-EN.
- OCR multilingüe (tailandés, turco, inglés, chino) y parsing de documentos (olmOCR-Bench).
- VQA médico y clínico (VQA-RAD, PathVQA, MedMCQA), con especialistas OpenMed de salud.
- Agente GUI y grounding visual (ScreenSpot-Pro).
- Ecommerce y comprensión multilingüe (Chinese-EcomQA).
- Embodied AI / razonamiento espacial (EmbSpatial).
- Soporte multilingüe más allá de inglés y chino vía los especialistas fusionados.
- Compatibilidad con `transformers` y con el formato GGUF para `llama.cpp`, Ollama y LM Studio.
- Soporte de tool calling / function calling: no se documenta explícitamente en la información disponible.

## Casos de uso

- Parsing de documentos en producción: el modelo puede recibir PDFs escaneados o imágenes de facturas y extraer campos estructurados, aprovechando las mejoras en olmOCR-Bench y en los benchmarks de OCR multilingüe (tailandés y turco) que lo hacen útil en flujos documentales internacionales.
- Atención sanitaria y VQA clínica: con especialistas médicos fusionados, sirve para describir radiografías, responder preguntas en patología (PathVQA +6,5) y clasificar preguntas médicas (MedMCQA +3,7) en un tamaño desplegable en hospitales locales.
- Tutor matemático y razonador: el salto en GSM8K (20,70 a 80,97) y MATH-500 (12,00 a 57,80) permite usarlo como asistente de resolución de problemas paso a paso en educativos y entornos offline.
- Asistente de datos y SQL: con los especialistas de SQL y código, traduce preguntas de negocio a consultas SQL y valida resultados, integrándose en pipelines BI para análisis autogenerado.
- Automatización de interfaces (agente GUI): ScreenSpot-Pro y la comprensión visual permiten localizar elementos en pantallas y guiar acciones en automatización de software de escritorio o móvil.
- Traducción y atención al cliente multilingüe: los especialistas de traducción (incluido afrikáans/africano) y ecommerce (Chinese-EcomQA) habilitan gestión de pedidos y consultas en varios idiomas con un único modelo de 4 bits.
- Razonamiento con contexto largo en agentes: el pipeline de 16K tokens permite mantener historiales largos en agentes conversacionales o generar código con dependencias de contexto extendido (LiveCodeBench a 16K).

## Benchmarks y rendimiento

| Categoría | Benchmark | Base | UniMerge | Δ |
|---|---|---:|---:|---:|
| General (Common-8) | MMMU | 36,00 | 43,44 | +7,44 |
|  | BBH | 37,78 | 42,67 | +4,89 |
|  | C-Eval | 54,09 | 57,73 | +3,64 |
|  | MMBench-EN | 82,30 | 84,90 | +2,60 |
|  | MMStar | 59,73 | 62,27 | +2,54 |
|  | ARC-Challenge | 80,46 | 81,14 | +0,68 |
|  | HallusionBench | 68,03 | 68,66 | +0,63 |
|  | Media Common-8 (7 bench.) | 59,77 | 62,97 | +3,20 |
| LLM General | GSM8K | 20,70 | 80,97 | +60,27 |
|  | MMLU | 33,47 | 65,33 | +31,86 |
| LLM Vertical | MedMCQA | 47,80 | 51,50 | +3,70 |
| MLLM General | ThaiOCRBench | 28,33 | 42,46 | +14,13 |
|  | olmOCR-Bench | 46,96 | 49,56 | +2,60 |
|  | TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
|  | ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| MLLM Vertical | VQA-RAD | 49,67 | 56,32 | +6,65 |
|  | PathVQA | 32,50 | 39,00 | +6,50 |
|  | Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
|  | EmbSpatial | 64,70 | 68,50 | +3,80 |
| 16K Thinking | MATH-500 | 12,00 | 57,80 | +45,80 |
|  | GPQA-Diamond | 4,55 | 21,21 | +16,66 |
|  | LiveCodeBench | 1,71 | 13,71 | +12,00 |
| Media Specialist (14 bench.) | — | 36,83 | 51,83 | +15,00 |

## Requisitos de hardware

- VRAM estimada en BF16: ~4 GB para pesos y ~1–2 GB adicionales para activaciones y KV cache con contexto medio, total ~5–6 GB.
- VRAM estimada en GGUF Q4_K_M: ~1,5–2 GB de pesos, más la torre de visión mmproj-F16 (~300–500 MB) si se usa multimodal; total ~2–3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, A100, H100 (cualquier GPU con 4 GB + contexto).
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti 4 GB en Q4_K_M (solo texto), RTX 3050 6 GB, RTX 3060, Apple Silicon con 8–16 GB de memoria unificada.
- Opciones de despliegue: `transformers` (BF16), `llama.cpp` y Ollama / LM Studio con los GGUF oficiales (`Q8_0`, `Q4_K_M`, `mmproj-F16`), vLLM/TGI no documentados salvo compatibilidad general de Qwen3.5-2B.
- Latencia y throughput estimados: no disponibles; para un 2B en Q4 en RTX 4090 se espera throughput muy alto pero sin datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | 2B | 16K (según benchmarks) | Apache 2.0 | VLM general + 16 dominios | HF: BF16 + GGUF |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | Apache 2.0 | Solo especialistas generales | HF |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | Apache 2.0 | Misma mezcla a 4B | HF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | VLM base sin especializar | HF |

Frente a la base, el modelo fusionado gana 15 puntos de media en los 14 benchmarks especialistas y 3,2 en la media general; frente a otros tamaños de la misma familia (0.8B, 4B, 9B) ofrece el mejor equilibrio entre capacidades y huella de memoria. Alternativas como los especialistas individuales iluminan menos dominios pero no compiten en amplitud.

## Limitaciones y advertencias

- El merge no introduce nuevos datos de entrenamiento: las capacidades dependen por completo de la calidad y cobertura de los 16 especialistas, y pueden degradarse en dominios no cubiertos.
- El alcance del recuento de parámetros está marcado como no verificado: el tamaño de la ficha (2B) es nominal y el repo pesa 8,8 GB por incluir múltiples cuantizaciones y formatos.
- Riesgo de alucinación estándar en un 2B; en OCR y documentos conviene post-procesar y validar campos.
- Contexto largo: aunque se menciona evaluación a 16K en modo de pensamiento, la longitud máxima oficial no está documentada; puede haber degradación real por encima.
- Idiomas: la ficha declara en, zh y multilingüe, pero la cobertura más allá de inglés y chino depende de especialistas (tailandés, turco, africano) y no hay garantía uniforme.
- Licencia Apache 2.0 permite uso comercial, pero cada especialista de origen puede arrastrar sus propios términos; conviene revisar las licencias de los 16 modelos base.
- El modo de pensamiento (etiquetas think) puede aumentar el coste de inferencia y la longitud de la salida; no hay datos de latencia publicados.
- El uso médico está indicado por los benchmarks, pero no es un dispositivo médico validado; no debe usarse en decisiones clínicas sin supervisión.
- Compatibilidad de despliegue fuera de `transformers`/`llama.cpp` no está garantizada; la integración multimodal en GGUF requiere el `mmproj-F16`.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- Carpeta GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Hermano 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Hermano 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Hermano 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Hermano General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Contacto: yanhong.sjtu@gmail.com
