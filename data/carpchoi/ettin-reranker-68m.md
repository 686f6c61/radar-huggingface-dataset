# CarpChoi/ettin-reranker-68m

## Resumen
ettin-reranker-68m es un modelo de reranking (cross-encoder) de arquitectura ModernBERT desarrollado por CarpChoi, construido a partir del encoder jhu-clsp/ettin-encoder-68m. Con 68,4 millones de parametros, su proposito es reordenar pasajes candidatos recuperados en una primera fase (por ejemplo, mediante BM25) para mejorar la precision de sistemas de recuperacion de informacion. Es un modelo exclusivamente en ingles, con licencia Apache 2.0 y pesos en formato safetensors, y se distribuye a traves de sentence-transformers y text-embeddings-inference.

El modelo se entrena con una combinacion de destilacion de conocimiento con dos profesores (gte-reranker-modernbert-base y mxbai-rerank-base-v1) y aprendizaje de ranking ponderado por posicion, una tecnica que el autor denomina Hybrid KD-LTR. Su interes actual radica en que un modelo de menos de 70 millones de parametros obtiene un NDCG@10 medio de 0,6474 en los 13 benchmarks de NanoBEIR-en, superando en varios dominios a modelos mas grandes como su propio profesor de 149,6 millones de parametros, lo que lo hace atractivo para despliegues de bajo coste en produccion.

La motivacion central del trabajo es el problema de los falsos negativos en los conjuntos de datos de retrieval: el autor audita los negativos duros de MS MARCO y encuentra que un 82,81 % de los pasajes en la posicion 1 de ranking son falsos negativos no etiquetados, un 53,96 % en la posicion 3. Frente a la funcion de perdida binaria clasica, el objetivo listwise y pairwise propuesto mejora el NDCG@10 de dominio cruzado en 29,17 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (encoder de dos torres fusionadas, RoPE, activaciones GeGLU) |
| Parametros totales | 68.407.809 (68,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (soporta 512+ segun la model card; max_length configurado en los ejemplos a 512) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones GGUF/INT8 oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-ranking (cross-encoder reranker) |
| Biblioteca | sentence-transformers (compatible con text-embeddings-inference y endpoints) |
| Modelo base | jhu-clsp/ettin-encoder-68m |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura ModernBERT, que sustituye las codificaciones posicionales aprendidas del BERT clasico por embeddings posicionales rotatorios (RoPE), incorpora activaciones GeGLU y esta disenada para manejar contextos largos sin degradacion. Es un cross-encoder: recibe pares (consulta, pasaje) y produce una puntuacion de relevancia. El autor destaca que, a diferencia de BERT/MiniLM clasicos, mantiene rendimiento en consultas de tipo parrafo de 512 tokens.

El entrenamiento combina destilacion de conocimiento entre dos profesores de distinta arquitectura (Alibaba-NLP/gte-reranker-modernbert-base y mixedbread-ai/mxbai-rerank-base-v1) con calibracion Z-score de sus puntuaciones, una divergencia KL Soft-ListNet a multiples temperaturas y una regresion de margen Smooth-L1 ponderada por NDCG sobre todos los pares, con suavizado EMA de pesos. Los conjuntos de datos utilizados incluyen msmarco-co-condenser-margin-mse-sym-mnrl-mean-v1, msmarco-bm25, natural-questions, hotpotqa y gooaq.

## Capacidades
- Reranking de pasajes para tareas de recuperacion de informacion (information retrieval), con puntuacion de relevancia por pares consulta-documento.
- Evaluacion en dominios fuera de distribucion: los 13 benchmarks de NanoBEIR-en cubren FEVER, HotpotQA, MS MARCO, NQ, Quora y otros.
- Manejo de consultas extensas de tipo parrafo gracias a la arquitectura ModernBERT.
- Integracion directa con `sentence_transformers.CrossEncoder` (metodos `rank`, `predict`) y con `transformers.AutoModelForSequenceClassification`.
- Compatibilidad con text-embeddings-inference y endpoints gestionados.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: su unica salida es una puntuacion de relevancia.

## Casos de uso
- Reranking en pipelines RAG: tras la recuperacion por BM25 o un retriever denso, el modelo reordena los 100 candidatos y selecciona los 10 mejores; su tamano de 68 M permite gestionar miles de consultas por segundo en CPU/GPU modestas.
- Motores de busqueda corporativa: colocar un cross-encoder ligero como segunda etapa mejora el NDCG@10 de dominios como FEVER (0,9106) o Quora (0,9311) frente a BM25 sin el coste de un reranker grande.
- Busqueda en documentos cientificos o medicos: los benchmarks NanoSciFact (0,8022) y NanoNFCorpus (0,3584) muestran capacidad en dominios especializados, util en sistemas de apoyo a la busqueda de literatura.
- Preguntas y respuestas sobre bases de conocimientos: la combinacion de recuperacion por BM25 seguida de reranking con este modelo es el flujo de dos etapas estandar para QA extractivo y sobre documentos largos.
- Evaluacion de sistemas de recuperacion: el modelo sirve como referencia barata en pruebas A/B de pipelines de busqueda, dado que su inferencia puede ejecutarse en CPU gracias al tamano reducido.
- Filtrado de resultados en e-commerce o directorios: ordenar descripciones de producto frente a una consulta con un modelo de 68 M es viable en entornos sin GPU, aunque sólo en ingles.
- Investigacion academica sobre distilacion y learning-to-rank: el repositorio documenta la metodologia completa (auditoria de falsos negativos, objetivos listwise y pairwise), sirviendo como base reproductible.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (dos etapas: BM25 Top-100 -> Top-10; evaluador `CrossEncoderNanoBEIREvaluator` con `rerank_k=100`, `at_k=10`). Los valores no estan verificados por un tercero.

| Metrica / dominio | BM25 | ms-marco-MiniLM-L6-v2 (22,7 M) | ettin-reranker-68m (68,4 M) | gte-reranker-modernbert-base (149,6 M) |
|---|---:|---:|---:|---:|
| Media NDCG@10 (13 dominios) | — | — | 0,6474 | — |
| Media MRR@10 | — | — | 0,7139 | — |
| Media MAP | — | — | 0,5645 | — |
| NanoFEVER | 0,8094 | 0,8984 | 0,9106 | 0,8935 |
| NanoDBPedia | 0,6144 | 0,6831 | 0,7118 | 0,6905 |
| NanoQuoraRetrieval | — | — | 0,9311 | — |
| NanoHotpotQA | — | — | 0,9067 | — |
| NanoNQ | — | — | 0,6912 | — |
| NanoMSMARCO | — | — | 0,6684 | — |
| NanoSciFact | — | — | 0,8022 | — |
| NanoArguAna | — | — | 0,5745 | — |
| NanoFiQA2018 | 0,4374 | 0,4767 | 0,5326 | 0,5348 |
| NanoSCIDOCS | — | — | 0,4051 | — |
| NanoNFCorpus | — | — | 0,3584 | — |
| NanoClimateFEVER | 0,3177 | 0,3268 | 0,3314 | 0,3470 |
| NanoTouche2020 | — | — | 0,5921 | — |

Ademas, el autor afirma que la funcion de perdida propuesta (listwise + pairwise con ponderacion por rango) mejora el NDCG@10 de dominio cruzado en +29,17 puntos frente a entropia cruzada binaria sobre la misma arquitectura base.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,15 GB en fp16 para los pesos (68,4 M parametros); en la practica, la memoria de inferencia la dominan las activaciones de batche. En fp32, aproximadamente 0,27 GB de pesos. Cabe en cualquier GPU consumer, incluida VRAM integrada.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con rendimiento aceptable para reranking de 100 pasajes por consulta.
- Opciones de despliegue: sentence-transformers (`CrossEncoder`), transformers (`AutoModelForSequenceClassification`), text-embeddings-inference, endpoints compatibles de Hugging Face. No hay GGUF oficial documentado, por lo que llama.cpp/Ollama no estan soportados de serie.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 68 M de parametros y 512 tokens de entrada, el coste por par es bajo, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 medio NanoBEIR-en | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| ettin-reranker-68m | 68,4 M | 512+ | 0,6474 | Apache 2.0 | HF, sentence-transformers |
| ms-marco-MiniLM-L6-v2 | 22,7 M | 512 | No disponible (solo valores por dominio) | Apache 2.0 | HF, sentence-transformers |
| gte-reranker-modernbert-base | 149,6 M | 512+ | No disponible (solo valores por dominio) | Apache 2.0 | HF |
| mxbai-rerank-base-v1 | No disponible | 512 | No disponible | No disponible | HF |

Comparaciones directas por dominio disponibles en la model card: en NanoFEVER, ettin-reranker-68m (0,9106) supera a gte-reranker (0,8935) y a MiniLM (0,8984); en NanoDBPedia, ettin (0,7118) supera a gte (0,6905) y a MiniLM (0,6831); en NanoFiQA2018, ettin (0,5326) supera a MiniLM (0,4767) y queda practicamente empatado con gte (0,5348).

## Limitaciones y advertencias
- Solo ingles: no se han entrenado ni evaluado capacidades en castellano ni en otros idiomas.
- Contexto limitado a 512 tokens; documentos mas largos deben dividirse en pasajes, lo que puede degradar la relevancia global.
- Entrenado en datos de recuperacion en ingles (MS MARCO, Natural Questions, HotpotQA, GooAQ); el rendimiento en dominios muy especializados puede caer (NanoNFCorpus 0,3584, NanoClimateFEVER 0,3314).
- Riesgo de alucinacion no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones altas a pasajes irrelevantes si el dominio no se parece a los datos de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); pueden variar segun configuracion y hardware.
- No dispone de cuantizacion GGUF disponible: el despliegue en llama.cpp/Ollama requiere conversion manual.
- Modelo de 0 descargas y 0 likes en el momento de la ficha; el soporte y mantenimiento no estan garantizados a largo plazo.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero el autor no ofrece garantias ni soporte.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CarpChoi/ettin-reranker-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Profesor de destilacion 1: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Profesor de destilacion 2: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v1
- Conjunto de datos MS MARCO (co-condenser): https://huggingface.co/datasets/sentence-transformers/msmarco-co-condenser-margin-mse-sym-mnrl-mean-v1
- Conjunto de datos MS MARCO BM25: https://huggingface.co/datasets/sentence-transformers/msmarco-bm25
- Conjunto de datos Natural Questions: https://huggingface.co/datasets/sentence-transformers/natural-questions
- Conjunto de datos HotpotQA: https://huggingface.co/datasets/sentence-transformers/hotpotqa
- Conjunto de datos GooAQ: https://huggingface.co/datasets/sentence-transformers/gooaq
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
