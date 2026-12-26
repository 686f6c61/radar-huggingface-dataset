# CarpChoi/ettin-reranker-32m

## Resumen

ettin-reranker-32m es un cross-encoder de reordenamiento (reranker) ultraligero de 32,0 millones de parametros, desarrollado por el usuario CarpChoi sobre el encoder `jhu-clsp/ettin-encoder-32m` de la Universidad Johns Hopkins. Su funcion es puntuar pares consulta-documento para reordenar los resultados de una primera fase de recuperacion (tipicamente BM25 o busqueda densa) en sistemas de recuperacion de informacion.

El modelo emplea la arquitectura ModernBERT, con embeddings posicionales RoPE y activaciones GeGLU, y se ha entrenado mediante una combinacion de destilacion de conocimiento con dos profesores (gte-reranker-modernbert-base y mxbai-rerank-base-v1) y aprendizaje para ordenar ponderado por rango (Hybrid KD-LTR). Su relevancia radica en que ofrece generalizacion zero-shot competitiva en 13 dominios de NanoBEIR-en con solo 32 millones de parametros, lo que permite desplegarlo en CPU o en GPU de consumo con una huella de memoria minima.

El modelo esta orientado exclusivamente al ingles, se distribuye bajo licencia Apache 2.0 y esta integrado en el ecosistema `sentence-transformers` como `CrossEncoder`, ademas de ser compatible con `transformers` y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE y GeGLU), configurado como cross-encoder |
| Parametros totales | 32.031.361 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens o superior (la model card indica soporte de contexto largo de 512+ tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ettin-reranker-32m es un cross-encoder basado en la arquitectura ModernBERT del modelo `jhu-clsp/ettin-encoder-32m`. A diferencia de los BERT o MiniLM clasicos, ModernBERT incorpora embeddings posicionales rotatorios (RoPE) y activaciones GeGLU, lo que segun la model card evita la degradacion tipica de los modelos de 512 tokens en consultas de longitud parrafo. El modelo recibe un par (consulta, pasaje) de forma conjunta y produce una puntuacion de relevancia escalar mediante una cabeza de clasificacion de secuencias.

El entrenamiento se realizo mediante una metodologia denominada Hybrid KD-LTR, que combina destilacion de conocimiento con dos profesores de distinta arquitectura (Alibaba-NLP/gte-reranker-modernbert-base, de 149,6 millones de parametros, y mixedbread-ai/mxbai-rerank-base-v1) con calibracion Z-score entre profesores, divergencia KL listwise multi-temperatura (Soft-ListNet), regresion de margenes pairwise Smooth-L1 ponderada por NDCG y suavizado de pesos mediante EMA. El autor reporta que una auditoria empirica de los negativos duros minados de MS MARCO revelo que el 82,81 % de los elementos en rango 1 y el 53,96 % en rango 3 eran falsos negativos sin etiquetar, motivo por el que se diseno el objetivo de destilacion blando. Los datasets empleados incluyen msmarco-co-condenser-margin-mse-sym-mnrl-mean-v1, msmarco-bm25, natural-questions, hotpotqa y gooaq.

## Capacidades

- Reordenamiento de pares consulta-documento (text ranking / cross-encoding) para recuperacion de informacion en dos fases.
- Puntuacion de relevancia escalar apta para integrarse en pipelines de busqueda BM25 o densa.
- Generalizacion zero-shot en dominios muy diversos: el autor reporta resultados en 13 benchmarks de NanoBEIR-en (ClimateFEVER, DBPedia, FEVER, FiQA2018, HotpotQA, MSMARCO, NFCorpus, NQ, QuoraRetrieval, SCIDOCS, ArguAna, SciFact y Touche2020).
- Integracion nativa con `sentence-transformers` mediante la clase `CrossEncoder` (metodos `rank` y `predict`).
- Integracion con `transformers` como `AutoModelForSequenceClassification`.
- Compatible con text-embeddings-inference y con endpoints del Hub.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un modelo de puntuacion de relevancia.

## Casos de uso

- Reordenamiento en motores de busqueda empresarial: tras una recuperacion inicial con BM25 o embeddings densos, el modelo puntua los 100 mejores candidatos y devuelve los 10 mas relevantes, mejorando el NDCG@10 con una huella de 32 millones de parametros.
- Sistemas RAG (retrieval-augmented generation): reordenar los fragmentos recuperados antes de pasarlos al LLM generador reduce el contexto irrelevante y los costes de tokens; su tamano permite ejecutarlo en la misma maquina que el generador.
- Busqueda en documentacion tecnica y wikis internas: el modelo puede desplegarse en CPU con latencias bajas para entornos sin GPU, al no requerir hardware especializado.
- Reordenamiento de resultados en aplicaciones de preguntas y respuestas sobre corpus especificos, como articulos cientificos o registros de soporte, aprovechando su generalizacion zero-shot sin fine-tuning adicional.
- Moderacion y deteccion de duplicados en pipelines de contenido: puntuar la similitud relevancia entre una consulta o articulo y un conjunto de candidatos puede reutilizarse para tareas de agrupacion y priorizacion.
- Evaluacion offline de sistemas de recuperacion: dado su bajo coste computacional, puede usarse como baseline o como reranker de referencia en experimentos de investigacion sobre MTEB y NanoBEIR.
- Servicio de reordenamiento como microservicio con text-embeddings-inference, expuesto mediante API HTTP compatible con los endpoints del Hub.

## Benchmarks y rendimiento

Resultados declarados por el autor (campo model-index, no verificados) en 13 benchmarks de NanoBEIR-en, evaluados en dos fases con BM25 Top-100 y reordenamiento a Top-10 mediante `CrossEncoderNanoBEIREvaluator`:

| Metrica | Valor |
|---|---|
| Mean NDCG@10 (13 benchmarks, macro media) | 0,6129 |
| Mean MRR@10 | 0,6726 |
| Mean MAP | 0,5346 |

Desglose por dominio (NDCG@10):

| Dominio | NDCG@10 |
|---|---|
| NanoClimateFEVER | 0,3386 |
| NanoDBPedia | 0,6369 |
| NanoFEVER | 0,8986 |
| NanoFiQA2018 | 0,4929 |
| NanoHotpotQA | 0,9072 |
| NanoMSMARCO | 0,6267 |
| NanoNFCorpus | 0,3164 |
| NanoNQ | 0,6794 |
| NanoQuoraRetrieval | 0,9030 |
| NanoSCIDOCS | 0,3400 |
| NanoArguAna | 0,4742 |
| NanoSciFact | 0,7737 |
| NanoTouche2020 | 0,5801 |

La model card compara algunos dominios con BM25, con `ms-marco-MiniLM-L6-v2` (22,7 millones de parametros) y con el profesor `gte-reranker-modernbert-base` (149,6 millones). Por ejemplo, en NanoFEVER el modelo obtiene 0,8986 frente a 0,8094 de BM25 y 0,8935 del profesor; en NanoDBPedia 0,6369 frente a 0,6831 de MiniLM-L6-v2 y 0,6905 del profesor. El autor tambien reporta una mejora de +25,72 puntos de NDCG@10 zero-shot respecto a entrenamiento con entropia cruzada binaria estandar sobre el mismo backbone.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el modelo ocupa aproximadamente 128 MB de pesos (32 millones de parametros); en fp16/bf16, unos 64 MB. La memoria total durante la inferencia depende del tamano de lote y de la longitud de las secuencias, pero se mantiene muy por debajo de 1 GB.
- GPU recomendadas: al ser un modelo de 32 millones de parametros, funciona en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y tambien en Apple Silicon (MPS). En entornos de servidor, A100 o H100 solo serian necesarias para throughput a gran escala con lotes grandes.
- Cabe en GPU consumer con enorme margen: es apto para CPU (entornos sin GPU) con un throughput manejable dado su tamano.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), `transformers`, text-embeddings-inference (TGI para embeddings), y por tanto cualquier orquestador compatible con endpoints del Hub. La model card no menciona vLLM, llama.cpp ni Ollama, y al no ser un modelo generativo no aplican forrmatos GGUF.
- Latencia y throughput estimados: no disponibles; no hay cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (NDCG@10 NanoBEIR-en) |
|---|---|---|---|---|---|
| **ettin-reranker-32m** | 32,0 M | 512+ tokens | Apache 2.0 | Hugging Face, sentence-transformers | 0,6129 (media 13 dominios) |
| ms-marco-MiniLM-L6-v2 | 22,7 M | 512 tokens (BERT clasico) | Apache 2.0 | Hugging Face, sentence-transformers | Segun la model card: 0,3268 en NanoClimateFEVER, 0,6831 en NanoDBPedia, 0,8984 en NanoFEVER, 0,4767 en NanoFiQA2018; media global no disponible en la informacion |
| gte-reranker-modernbert-base (profesor) | 149,6 M | 8192 tokens (ModernBERT) | Apache 2.0 | Hugging Face | Segun la model card: 0,3470 en NanoClimateFEVER, 0,6905 en NanoDBPedia, 0,8935 en NanoFEVER, 0,5348 en NanoFiQA2018; media global no disponible en la informacion |
| mxbai-rerank-base-v1 (profesor) | no disponible | no disponible | no disponible | Hugging Face | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles: todos los benchmarks y datasets de entrenamiento son en ingles; el rendimiento en otros idiomas no esta evaluado.
- Ventana de contexto efectiva de 512 tokens en los ejemplos de uso; aunque la model card afirma soporte de contexto largo, no se especifica un maximo exacto superior a 512.
- Riesgo de alucinacion no aplica en sentido generativo (no genera texto), pero las puntuaciones del cross-encoder pueden verse afectadas por falsos negativos en el corpus de recuperacion inicial, aunque el entrenamiento esta disenado precisamente para mitigarlos.
- Los resultados de benchmarks son declarados por el autor y figuran con `verified: false`; no han sido verificados de forma independiente.
- Licencia Apache 2.0: uso comercial permitido con obligaciones de atribucion y mantencion del aviso de licencia.
- El modelo no tiene descargas ni likes en el momento de consulta (0 descargas, 0 likes) y fue creado el 26 de diciembre de 2026, por lo que no existe aun validacion de la comunidad.
- Es un modelo de reordenamiento de segunda fase: no sustituye a un retriever de primera fase y requiere un corpus candidato previo.
- No dispone de funcionalidades de generacion, agentes, tool calling ni multimodalidad; no debe emplearse para esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarpChoi/ettin-reranker-32m
- Modelo base (ettin-encoder-32m): https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Profesor 1 (gte-reranker-modernbert-base): https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Profesor 2 (mxbai-rerank-base-v1): https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v1
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.
