# dleemiller/AbsoluteZero-v2-l

## Resumen

AbsoluteZero-v2-l es un modelo cross-encoder de tipo sentence-transformers desarrollado por dleemiller, orientado a tareas de inferencia de lenguaje natural (NLI), reranking, similitud semántica, clasificación zero-shot y evaluación automática de respuestas generadas (LLM-judge). Se construye sobre el modelo base dmis-lab/UltraBERT-380M, con aproximadamente 377,5 millones de parámetros, y se distribuye bajo licencia Apache 2.0.

El modelo destaca por su enfoque "universal zero-shot": en lugar de ajustarse por tarea, emplea un único cross-encoder entrenado sobre más de 1.500 millones de tokens de datos curados de NLI, STS, reranking, QA y preferencias, y se destila a partir del modelo XL más grande y de un profesor de 27B parámetros. Esto permite usar una sola arquitectura pequeña para múltiples tareas de evaluación y clasificación.

Su relevancia actual reside en que ofrece una alternativa ligera (378M) y con licencia permisiva para tareas de evaluación, moderación y reranking, donde los LLM-judge de miles de millones de parámetros resultan costosos. Los resultados autoinformados incluyen Skill Index 56,0 en OpenNLI, correlación de 0,920 en STS-B y 0,707 nDCG@10 en NanoBEIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en UltraBERT (transformer), para clasificación de pares de texto |
| Parametros totales | 377.540.611 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors en precision completa; no se declaran variantes GGUF o cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,0 GB; requiere custom_code) |
| Pipeline | text-classification (librería: sentence-transformers) |
| Modelo base | dmis-lab/UltraBERT-380M |
| Fecha de creacion / actualizacion | 2026-12-23 / 2026-12-25 |

## Arquitectura y entrenamiento

AbsoluteZero-v2-l es un cross-encoder: recibe un par de textos (consulta/documento, premisa/hipótesis, pregunta/respuesta) y produce una puntuación de relación. Está construido sobre UltraBERT-380M de dmis-lab, un transformer de 377,5 millones de parámetros, y se distribuye como sentence-transformers con código personalizado (custom_code), lo que implica que requiere confiar en el código remoto para cargarse.

El entrenamiento se realizó sobre más de 1.500 millones de tokens de datos curados que cubren NLI, similitud semántica (STS), reranking, control de calidad de respuestas y preferencias (LLM-judge). El modelo L se destila a partir de AbsoluteZero-v2-xl y de un profesor v2 de 27B parámetros, mediante destilación de conocimiento. Los pesos publicados incluyen una temperatura de calibración de OpenNLI, según se indica en la model card.

## Capacidades

- Inferencia de lenguaje natural (NLI): relación de implicación, contradicción o neutralidad entre premisa e hipótesis.
- Reranking de documentos: ordenación de candidatos recuperados por un sistema de búsqueda, evaluada con nDCG@10 sobre NanoBEIR.
- Similitud semántica de frases: puntuación de similitud mediante `similarity()`.
- Clasificación zero-shot de textos.
- LLM-judge y reward modeling: evaluación de respuestas generadas mediante `judge()`, incluyendo dimensiones de veracidad (factuality), instrucciones precisas, matemáticas, seguridad, foco y empate (ties).
- Question answering de tipo "Ask" y grading de respuestas.
- Moderación y controles de seguridad (tag "moderate").
- Capacidad multilingüe: no disponible; solo declarado inglés.

## Casos de uso

- Reranking en pipelines de recuperación aumentada (RAG): integrar el modelo con `rank()` sobre los 100 mejores candidatos de un recuperador BM25 o denso para reordenar documentos antes de pasarlos al LLM generador; sus resultados en FEVER (0,924) y HotpotQA (0,948) lo hacen especialmente adecuado para dominios de hechos y preguntas multi-salto.
- Evaluación automática de respuestas de LLM (LLM-judge): usar `judge()` para puntuar salidas de modelos generativos en actividades de evaluación, con dimensiones de seguridad (67,6%) y foco (90,9%) como señales fiables; reduce coste frente a evaluadores basados en LLM grandes.
- Moderación de contenido y detección de riesgo: aplicar la dimensión de seguridad para filtrar respuestas o contenidos generados en producción.
- Detección de alucinaciones mediante NLI: comprobar si las afirmaciones de un texto están implicadas por una fuente de referencia (grounding), usando el Skill Index de grounding (52,2) como indicador orientativo.
- Clasificación zero-shot en pipelines de análisis documental: etiquetar documentos sin entrenamiento específico, aprovechando la capacidad de clasificación zero-shot declarada.
- Grading educativo o de calidad en QA: usar `grade()` para evaluar automáticamente la corrección de respuestas abiertas en plataformas de evaluación o tutorización.
- Filtrado de candidatos en búsqueda semántica: descartar pares con baja similitud mediante `similarity()` antes de etapas de razonamiento más costosas.

## Benchmarks y rendimiento

Datos autoinformados por el autor (sin verificación independiente):

| Tarea / Dataset | Metrica | Valor |
|---|---|---|
| OpenNLI Leaderboard v0.3.4 | Skill Index (overall) | 56,0 |
| OpenNLI | Skill Index: NLI | 60,7 |
| OpenNLI | Skill Index: Reasoning | 51,1 |
| OpenNLI | Skill Index: Grounding | 52,2 |
| OpenNLI | Skill Index: Summarization | 54,4 |
| OpenNLI | Skill Index: Domain | 61,4 |
| STS Benchmark (test) | Pearson | 0,920 |
| STS Benchmark (test) | Spearman | 0,920 |
| RewardBench 2 (test) | Mean accuracy | 51,6 |
| RewardBench 2 | Factuality | 35,8 |
| RewardBench 2 | Precise IF | 40,6 |
| RewardBench 2 | Math | 50,3 |
| RewardBench 2 | Safety | 67,6 |
| RewardBench 2 | Focus | 90,9 |
| RewardBench 2 | Ties | 24,2 |
| NanoBEIR (reranking) | nDCG@10 (mean) | 0,707 |
| NanoBEIR | ClimateFEVER | 0,371 |
| NanoBEIR | DBPedia | 0,734 |
| NanoBEIR | FEVER | 0,924 |
| NanoBEIR | FiQA2018 | 0,549 |
| NanoBEIR | HotpotQA | 0,948 |
| NanoBEIR | MSMARCO | 0,655 |
| NanoBEIR | NFCorpus | 0,581 |
| NanoBEIR | NQ | 0,724 |
| NanoBEIR | QuoraRetrieval | 0,959 |
| NanoBEIR | SCIDOCS | 0,506 |
| NanoBEIR | SciFact | 0,827 |

## Requisitos de hardware

- VRAM estimada: un modelo de 377,5M parámetros en fp32 ocupa aproximadamente 1,5 GB; en fp16/bfloat16, unos 0,75-0,8 GB; con cuantización a 8 bits, alrededor de 0,4 GB. El tamaño del repositorio (3,0 GB) incluye artefactos adicionales.
- Cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria); también puede ejecutarse en CPU con latencias mayores.
- GPU recomendadas para alto rendimiento en batching: A100, H100 o L40S para procesar grandes volúmenes de pares en reranking o evaluación.
- Opciones de despliegue: la librería sentence-transformers es el camino natural; su uso con vLLM o llama.cpp no está documentado para este modelo. Para producción masiva puede servirse mediante un endpoint de inferencia personalizado que cargue el modelo con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por su tamaño (378M) y su naturaleza de cross-encoder (clasificación de pares), se espera mayor coste que un bi-encoder al requerir una pasada por par consulta-documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (auto.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbsoluteZero-v2-l | 377,5M | no disponible | OpenNLI 56,0 / STS-B 0,920 / NanoBEIR 0,707 | Apache 2.0 | Hugging Face (dleemiller) |
| AbsoluteZero-v2-xl | no disponible | no disponible | no disponible | no disponible | Hugging Face (dleemiller) |
| dmis-lab/UltraBERT-380M | 380M | no disponible | no disponible | no disponible | Hugging Face (dmis-lab) |
| Profesor v2 (27B) | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables de terceros (p. ej. cross-encoders de NLI o reranking de tamaño similar) en la información proporcionada; la comparativa se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son autoinformados por el autor y marcados como "verified: false" en el model-index; no hay validación independiente.
- Solo está soportado el inglés; no se declara rendimiento multilingüe.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar usos con documentos largos.
- En RewardBench 2, la dimensión de factuality (35,8%) y precise IF (40,6%) muestran margen de mejora; no conviene usar el modelo como juez único en tareas de veracidad o seguimiento preciso de instrucciones.
- En NanoBEIR destaca un rendimiento bajo en ClimateFEVER (0,371) y SCIDOCS (0,506), lo que sugiere peor comportamiento en dominios científicos y de verificación de afirmaciones climáticas.
- El modelo requiere `custom_code` (`trust_remote_code=True`), lo que implica ejecutar código no auditado del autor al cargarlo; conviene revisar el código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Riesgo de alucinación: al ser un modelo de puntuación/ranking y no generativo, no produce texto, pero sus puntuaciones pueden ser erróneas en dominios fuera de su distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dleemiller/AbsoluteZero-v2-l
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Modelo XL de la misma familia: https://huggingface.co/dleemiller/AbsoluteZero-v2-xl
- OpenNLI Leaderboard: https://huggingface.co/spaces/dleemiller/open-nli-leaderboard
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Dataset STS Benchmark: https://huggingface.co/datasets/sentence-transformers/stsb
- Dataset NanoBEIR: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
