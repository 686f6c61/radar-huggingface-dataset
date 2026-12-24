# dleemiller/AbsoluteZero-v2-l

## Resumen

AbsoluteZero-v2-l es un modelo cross-encoder de tipo sentence-transformers desarrollado por dleemiller, diseñado como un modelo universal zero-shot para tareas de clasificación de texto, NLI, similitud semántica, reranking y evaluación automática (LLM-judge). Se construye sobre el backbone dmis-lab/UltraBERT-380M (377.540.611 parámetros) y se presenta como la versión compacta "L" de la familia AbsoluteZero v2, destilada a partir de AbsoluteZero-v2-xl y de un profesor v2 de 27B parámetros.

El modelo está entrenado con más de 1.5B tokens de datos curados que cubren NLI, STS, reranking, QA y datos de preferencia para LLM-judge. Su relevancia actual radica en que ofrece, en un único cross-encoder de ~378M parámetros, un abanico de capacidades que normalmente requerirían varios modelos especializados o un LLM de gran tamaño, reduciendo drásticamente el coste de inferencia en pipelines de recuperación, moderación y evaluación.

La arquitectura es un cross-encoder basado en UltraBERT, publicado bajo licencia Apache 2.0, con soporte únicamente en inglés y con pesos en formato safetensors y código personalizado (custom_code) requerido para su carga en sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer bi-codificado como encoder conjunto de pares) sobre UltraBERT-380M |
| Parametros totales | 377.540.611 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin variantes GGUF publicadas en la información) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.5 GB) |

## Arquitectura y entrenamiento

AbsoluteZero-v2-l es un cross-encoder que toma pares o conjuntos de textos (premisa-hipótesis, consulta-documento, respuesta-referencia) y produce una puntuación o etiqueta. Se apoya en el backbone UltraBERT-380M de dmis-lab, con pesos de 377.540.611 parámetros, y expone una API de alto nivel integrada en sentence-transformers con las funciones `similarity()`, `rank()`, `judge()`, además de tareas de NLI, clasificación y moderación.

El entrenamiento se realizó sobre más de 1.5B tokens de datos curados que combinan NLI, STS, reranking, QA y datos de preferencia (LLM-judge). El modelo L se ha destilado a partir de AbsoluteZero v2 XL y de un profesor v2 de 27B parámetros, mediante knowledge distillation. La model card menciona que los pesos liberados incluyen un ajuste/calibración específico para OpenNLI (temperatura de calibración), lo que explica que las métricas de NLI reportadas estén directamente alineadas con ese benchmark. No se detallan en la información disponible el número exacto de tokens por tarea, la composición porcentual del dataset ni si hubo etapas de RLHF o DPO más allá de los datos de preferencia empleados para el entrenamiento de LLM-judge.

## Capacidades

- Inferencia de relaciones textuales (NLI): clasificación entailment/neutral/contradiction mediante `nli()`.
- Reranking de documentos: reordenación de candidatos recuperados por BM25 u otro retriever mediante `rank()`.
- Similitud semántica entre frases: puntuación de pares mediante `similarity()`.
- Respuesta a preguntas en modo cross-encoder: evaluación de correspondencia entre pregunta y pasaje (`ask()`).
- Clasificación zero-shot de textos.
- Evaluación automática tipo LLM-judge: comparación de respuestas, grading y detección de calidad mediante `judge()`.
- Grading de respuestas y comprobaciones de seguridad/moderación.
- Soporte de pipeline `text-classification` en Hugging Face.
- Capacidad de funcionar como filtro en pipelines de recuperación aumentada (RAG) y de evaluación de outputs de LLMs.
- Requiere `trust_remote_code=True` (custom_code) para su carga en sentence-transformers.
- No dispone de modo de generación de texto libre ni de capacidades multimodales o de audio.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con BM25 o embeddings, se usa `rank()` para reordenar los top-100 candidatos y elevar la precisión del contexto aportado al LLM generador, aprovechando sus métricas de nDCG@10 en NanoBEIR.
- Moderación de contenido en producción: mediante la tarea `moderate()`/seguridad (67,8 de accuracy en Safety en RewardBench 2), se filtra y clasifica contenido sensible en foros, comentarios y respuestas generadas.
- Evaluación automática de respuestas de LLM: con `judge()` se puntúan salidas frente a referencias o preferencias, reduciendo la dependencia de jueces basados en APIs propietarias por el coste mucho menor del modelo.
- Detección de alucinaciones mediante NLI: se utiliza la inferencia de entailment entre la respuesta generada y el contexto recuperado para marcar afirmaciones no soportadas.
- Clasificación zero-shot de tickets y correos: se etiquetan mensajes entrantes en categorías definidas en tiempo de ejecución sin entrenamiento adicional.
- Búsqueda semántica y deduplicación: con `similarity()` se calculan pares de alta similitud para deduplicar corpus o construir vecinos de consulta (Pearson 0,918 en STS-B).
- Grading de respuestas en plataformas educativas: se compara la respuesta del estudiante con la referencia y se asigna una puntuación de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por terceros):

| Benchmark | Metrica | Valor |
|---|---|---|
| OpenNLI Leaderboard v0.3.2 | Skill Index (overall) | 56,2 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: NLI | 60,9 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Reasoning | 51,4 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Grounding | 52,7 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Summarization | 54,2 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Domain | 61,7 |
| STS Benchmark (test) | Pearson | 0,918 |
| STS Benchmark (test) | Spearman | 0,919 |
| RewardBench 2 | Mean accuracy | 51,9 |
| RewardBench 2 | Factuality | 36,4 |
| RewardBench 2 | Precise IF | 42,5 |
| RewardBench 2 | Math | 49,2 |
| RewardBench 2 | Safety | 67,8 |
| RewardBench 2 | Focus | 90,9 |
| RewardBench 2 | Ties | 24,4 |
| NanoBEIR (mean) | nDCG@10 | 0,672 |
| NanoBEIR: ClimateFEVER | nDCG@10 | 0,296 |
| NanoBEIR: DBPedia | nDCG@10 | 0,692 |
| NanoBEIR: FEVER | nDCG@10 | 0,855 |
| NanoBEIR: FiQA2018 | nDCG@10 | 0,529 |
| NanoBEIR: HotpotQA | nDCG@10 | 0,879 |
| NanoBEIR: MSMARCO | nDCG@10 | 0,649 |
| NanoBEIR: NFCorpus | nDCG@10 | 0,562 |
| NanoBEIR: NQ | nDCG@10 | 0,674 |
| NanoBEIR: QuoraRetrieval | nDCG@10 | 0,950 |
| NanoBEIR: SCIDOCS | nDCG@10 | 0,492 |
| NanoBEIR: SciFact | nDCG@10 | 0,809 |

Nota: los valores proceden de la model card (self-reported). No se han publicado métricas verificadas por terceros en la información disponible.

## Requisitos de hardware

- El modelo tiene 377.540.611 parámetros, lo que en FP16 supone aproximadamente 0,75 GB de pesos; el repositorio completo ocupa 1,5 GB.
- Con FP32 se requieren aproximadamente 1,5 GB de VRAM, más el coste de activaciones por par de entrada.
- Cabe con holgura en GPU consumer: RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en GPUs profesionales A100 y H100.
- También es viable su ejecución en CPU para lotes pequeños, aunque con mayor latencia.
- Opciones de despliegue: sentence-transformers (biblioteca nativa), Hugging Face Transformers con `trust_remote_code=True`, y potencialmente servidores de inferencia estándar de transformers; vLLM, llama.cpp, Ollama o TGI no se citan en la información disponible.
- Latencia y throughput estimados: no se han publicado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AbsoluteZero-v2-l | 377.540.611 | No disponible | Apache 2.0 | Hugging Face | Cross-encoder multi-tarea con judge y reranking |
| AbsoluteZero-v2-xl | No disponible | No disponible | Apache 2.0 (según familia) | Hugging Face | Versión mayor del que este modelo se destila |
| dmis-lab/UltraBERT-380M | 380M (aprox.) | No disponible | No disponible | Hugging Face | Backbone base sobre el que se construye |
| Profesor v2 27B | 27B | No disponible | No disponible | No disponible | Profesor citado en el proceso de destilación |

No se dispone en la información proporcionada de benchmarks públicos comparativos frente a otras alternativas de la misma categoría (como cross-encoders de reordenación de uso común).

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para castellano.
- La longitud máxima de contexto no está indicada en la información disponible, por lo que se desconoce su comportamiento con entradas largas.
- Riesgo de alucinación en tareas generativas no aplica al no generar texto, pero sí existe riesgo de clasificaciones erróneas o sesgos en inferencia de NLI y judge, especialmente en dominios fuera del entrenamiento.
- En RewardBench 2, las subcategorías Factuality (36,4) y Ties (24,4) muestran un rendimiento bajo; conviene revisar su uso como judge en tareas de factualidad y empates.
- Los resultados de benchmarks son self-reported y no verificados por organismos independientes.
- El pipeline requiere código personalizado (`custom_code`), lo que añade una dependencia de seguridad en `trust_remote_code=True` al cargar el modelo.
- Licencia Apache 2.0 permite uso comercial; revisar el cumplimiento respecto al modelo base UltraBERT-380M y a los datos de entrenamiento.
- El ajuste de calibración incluido está pensado para OpenNLI; otras tareas pueden requerir temperatura específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dleemiller/AbsoluteZero-v2-l
- AbsoluteZero v2 XL: https://huggingface.co/dleemiller/AbsoluteZero-v2-xl
- Modelo base UltraBERT-380M: https://huggingface.co/dmis-lab/UltraBERT-380M
- OpenNLI Leaderboard (Space): https://huggingface.co/spaces/dleemiller/open-nli-leaderboard
- Dataset OpenNLI Leaderboard: https://huggingface.co/datasets/dleemiller/OpenNLI-Leaderboard
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Dataset NanoBEIR-en: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
- Dataset STS Benchmark: https://huggingface.co/datasets/sentence-transformers/stsb
