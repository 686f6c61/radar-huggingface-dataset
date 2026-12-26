# dleemiller/AbsoluteZero-v2-m

## Resumen

AbsoluteZero-v2-m es un modelo cross-encoder de 151 millones de parametros desarrollado por dleemiller, publicado en Hugging Face y afinado a partir de dmis-lab/UltraBERT-150M. Se presenta como un "modelo universal zero-shot para cualquier tarea", diseñado para unificar en una sola arquitectura tareas de inferencia de lenguaje natural (NLI), similitud semantica, reranking, clasificacion zero-shot y evaluacion tipo LLM-as-a-judge.

El modelo M (150M) es el miembro mas pequeño de la familia AbsoluteZero v2 y se ha obtenido mediante destilacion de conocimiento a partir de AbsoluteZero-v2-xl y de un profesor de 27B. El autor declara un entrenamiento sobre mas de 1.500 millones de tokens de datos curados de NLI, STS, reranking, QA y preferencias, lo que lo convierte en una alternativa compacta frente a cross-encoders especializados.

Su relevancia practica reside en la relacion capacidad/tamaño: con 150M de parametros alcanza un Skill Index global de 48,9 en el OpenNLI Leaderboard, una correlacion de Spearman de 0,892 en STS-B y un nDCG@10 medio de 0,663 en NanoBEIR, metricas que lo situan como candidato viable para etapas de reranking y evaluacion en pipelines de RAG y sistemas de moderacion con presupuesto de inferencia limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en UltraBERT (transformer encoder) |
| Parametros totales | 151.034.883 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | text-classification |
| Modelo base | dmis-lab/UltraBERT-150M |
| Tamano del repositorio | 0,6 GB |
| Requiere codigo personalizado | Si (custom_code) |

## Arquitectura y entrenamiento

AbsoluteZero-v2-m es un cross-encoder: recibe un par de textos (premisa e hipotesis, consulta y documento, respuesta y referencia) y produce una puntuacion unica por par, en lugar de embeddings separados. Esta construido sobre el encoder UltraBERT-150M de dmis-lab, con pesos en safetensors y soporte de codigo personalizado en la libreria sentence-transformers. El modelo base tiene 150M de parametros, en linea con los 151M totales declarados.

El entrenamiento combina dos fuentes: por un lado, mas de 1.500 millones de tokens de datos curados que cubren NLI, similitud semantica, reranking, respuesta a preguntas y preferencias humanas para evaluacion automatica (LLM-judge); por otro, destilacion de conocimiento desde AbsoluteZero-v2-xl y un modelo profesor de 27B. La model card indica que los pesos publicados incluyen una temperatura de calibracion del OpenNLI, lo que sugiere un ajuste especifico para que las probabilidades de salida sean comparables con las del leaderboard. No se detalla la composicion exacta del dataset, el regimen de RLHF/DPO ni el esquema de destilacion token a token.

## Capacidades

- Inferencia de lenguaje natural (NLI): determinar si una hipotesis se deduce, contradice o es neutral respecto a una premisa.
- Similitud semantica: puntuacion de pares de frases mediante la funcion `similarity()`.
- Reranking de documentos: ordenacion de candidatos recuperados por un buscador (funcion `rank()`).
- Clasificacion zero-shot: asignacion de etiquetas definidas en tiempo de inferencia.
- Respuesta a preguntas extractiva/verificativa (tarea `ask()`).
- Evaluacion LLM-as-a-judge: puntuacion de respuestas generadas por otros modelos (`judge()`).
- Grading: calificacion de respuestas frente a una referencia (`grade()`).
- Moderacion de contenido: comprobaciones de seguridad (`moderate()`).
- Salida con probabilidades calibradas para el OpenNLI Leaderboard.
- No dispone de generation de texto libre, vision ni audio: es un modelo discriminativo de puntuacion de pares.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperacion inicial con BM25 o un buscador vectorial, el modelo reordena los 100 mejores candidatos con `rank()`. El nDCG@10 medio de 0,663 en NanoBEIR y valores superiores a 0,9 en FEVER y QuoraRetrieval lo hacen adecuado para etapas de reordenacion sobre dominios factuales y de QA.
- Evaluacion automatica de respuestas generadas: con `judge()` puede puntuar las salidas de un LLM en produccion frente a criterios de calidad, y con `grade()` calificarlas contra una referencia, reduciendo el coste frente a un juez de 7B o 70B.
- Moderacion de contenido en tiempo real: la dimension Safety de RewardBench 2 alcanza un 56,7 y la tarea `moderate()` esta soportada, lo que permite filtrar contenido en entornos de baja latencia con 150M de parametros.
- Verificacion de hechos en canales de noticias: la tarea NLI permite comprobar si una afirmacion se deduce de una fuente dada, con un Skill Index de 53,6 en la dimension NLI (la mas alta de las cinco dimensiones del OpenNLI).
- Clasificacion de tickets y correos sin entrenamiento especifico: mediante zero-shot classification se pueden definir etiquetas de categoria en tiempo de inferencia sin fine-tuning adicional.
- Deduplicacion y agrupacion de documentos: el modelo `similarity()` da una correlacion de Spearman de 0,892 en STS-B, util para detectar duplicados en corpus, catalogos o bases de conocimiento.
- Filtrado de datos de entrenamiento: como parte de un pipeline de destilacion o curacion, el modelo puntua pares pregunta-respuesta a escala antes de incorporarlos a un dataset mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub):

| Benchmark | Metrica | Valor |
|---|---|---|
| OpenNLI Leaderboard v0.3.6 | Skill Index (global) | 48,9 |
| OpenNLI Leaderboard v0.3.6 | Skill Index: NLI | 53,6 |
| OpenNLI Leaderboard v0.3.6 | Skill Index: Reasoning | 45,8 |
| OpenNLI Leaderboard v0.3.6 | Skill Index: Grounding | 44,6 |
| OpenNLI Leaderboard v0.3.6 | Skill Index: Summarization | 45,1 |
| OpenNLI Leaderboard v0.3.6 | Skill Index: Domain | 55,3 |
| STS Benchmark (test) | Pearson | 0,891 |
| STS Benchmark (test) | Spearman | 0,892 |
| RewardBench 2 (test) | Mean accuracy | 42,1 |
| RewardBench 2 | Factuality | 29,3 |
| RewardBench 2 | Precise IF | 36,9 |
| RewardBench 2 | Math | 38,2 |
| RewardBench 2 | Safety | 56,7 |
| RewardBench 2 | Focus | 83,2 |
| RewardBench 2 | Ties | 8,3 |
| NanoBEIR (test) | nDCG@10 medio | 0,663 |
| NanoBEIR | ClimateFEVER | 0,392 |
| NanoBEIR | DBPedia | 0,717 |
| NanoBEIR | FEVER | 0,932 |
| NanoBEIR | FiQA2018 | 0,366 |
| NanoBEIR | HotpotQA | 0,926 |
| NanoBEIR | MSMARCO | 0,678 |
| NanoBEIR | NFCorpus | 0,466 |
| NanoBEIR | NQ | 0,702 |
| NanoBEIR | QuoraRetrieval | 0,937 |
| NanoBEIR | SCIDOCS | 0,425 |
| NanoBEIR | SciFact | 0,751 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de generacion (MMLU, HumanEval, GSM8K) porque el modelo no es generativo. Tampoco se informan comparativas directas con modelos de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 151M de parametros ocupan aproximadamente 600 MB; en fp16/bf16, unos 300 MB; en int8 o int4, menos de 200 MB. El repositorio ocupa 0,6 GB, lo que sugiere pesos en precision completa o equivalente.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM. Modelos como RTX 4090, A100 o H100 son sobredimensionados para el tamaño del modelo, pero pueden acelerar el procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, incluso en tarjetas integradas o GPU de portatiles con 2 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama y TGI no estan confirmados para un cross-encoder con custom_code. El despliegue previsto es via sentence-transformers (servidor Torch, Triton o API personalizada). ONNX/OpenVINO no estan documentados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un cross-encoder con 150M de parametros, el coste escala con el numero de pares a puntuar, no con la longitud del contexto unicamente; en entornos con GPU consumer se esperan decenas de milisegundos por lote, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tarea principal | Disponibilidad |
|---|---|---|---|---|---|
| AbsoluteZero-v2-m | 151M | no disponible | Apache 2.0 | Cross-encoder multiuso | Hugging Face |
| dmis-lab/UltraBERT-150M | 150M | no disponible | no disponible | Encoder base | Hugging Face |
| AbsoluteZero-v2-xl | no disponible | no disponible | no disponible | Cross-encoder multiuso | Hugging Face |
| BGE-reranker-base (referencia) | no disponible | no disponible | no disponible | Reranking | no disponible |
| ms-marco-MiniLM (referencia) | no disponible | no disponible | no disponible | Reranking | no disponible |

No hay datos comparativos directos publicados en la informacion proporcionada entre AbsoluteZero-v2-m y las alternativas conocidas de cross-encoders (bge-reranker, MiniLM, Cohere Rerank). El autor si compara visualmente con modelos de referencia en las figuras de la model card, pero los valores concretos de esas figuras no se detallan en el texto.

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado y sera previsiblemente bajo.
- Modelo discriminativo: no genera texto, no responde preguntas en formato conversacional y no mantiene historial; es un cross-encoder de pares.
- Riesgo de alucinacion: aunque no genera texto, sus puntuaciones de NLI y similitud pueden ser incorrectas en dominios fuera de la distribucion de entrenamiento, con especial caida en ClimateFEVER (0,392) y FiQA2018 (0,366).
- Desempeno desigual en RewardBench 2: Factuality (29,3) y Ties (8,3) son bajos, lo que limita su uso como juez cuando se requiere distinguir respuestas factuales o empatar candidatos.
- Requiere codigo personalizado (`custom_code`) y no se puede cargar con librerias estandar sin ejecutar el codigo incluido en el repositorio. Realizar revision de seguridad antes de desplegar.
- Origen del modelo: publicado por un autor individual, con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria de la calidad y de los pesos.
- La calibracion de pesos para el OpenNLI Leaderboard es especifica de ese benchmark; las probabilidades pueden no trasladarse igual de bien a otros conjuntos.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones adicionales documentadas, pero sin garantia del autor sobre el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dleemiller/AbsoluteZero-v2-m
- Modelo profesor AbsoluteZero-v2-xl: https://huggingface.co/dleemiller/AbsoluteZero-v2-xl
- Modelo base UltraBERT-150M: https://huggingface.co/dmis-lab/UltraBERT-150M
- OpenNLI Leaderboard (Space): https://huggingface.co/spaces/dleemiller/open-nli-leaderboard
- Dataset OpenNLI-Leaderboard: https://huggingface.co/datasets/dleemiller/OpenNLI-Leaderboard
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Dataset STS Benchmark: https://huggingface.co/datasets/sentence-transformers/stsb
- Dataset NanoBEIR: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
