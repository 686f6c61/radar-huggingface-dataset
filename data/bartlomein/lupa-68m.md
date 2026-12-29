# bartlomein/lupa-68m

## Resumen

Lupa 68M es un reranker (cross-encoder) de 68,1 millones de parametros especializado en ordenar fragmentos de codigo segun su relevancia para una consulta en ingles (preguntas, informes de errores o mensajes de error). Lo desarrolla el autor independiente bartlomein y se distribuye bajo licencia Apache-2.0, con pesos de 273,6 MB y arquitectura ModernBERT derivada por fine-tuning de `cross-encoder/ettin-reranker-68m-v1`.

El modelo resuelve el paso de reranking dentro de pipelines de busqueda de codigo y agentes de programacion: recupera candidatos mediante busqueda por palabras clave (por ejemplo con Oko) y Lupa los reordena con una puntuacion conjunta consulta-documento. Es relevante porque ofrece un reranker local, sin clave de API, de muy bajo coste de computo y con contexto declarado de 1024 y 7999 tokens segun la tarea evaluada.

Dispone de resultados declarados en MTEB sobre conjuntos de reranking tipo SWE-bench (SWEbenchVerifiedRR, SWEbenchLiteRR, MultiSWEbenchRR, SWEbenchMultilingualRR, LocBenchRR, SWEPolyBenchRR y cuatro conjuntos de recuperacion de 7999 tokens), con Recall@10 de hasta 0,74075 y nDCG@10 de hasta 0,42346. El autor reporta ademas unos 0,72932 de Recall@10 en SWE-bench Lite frente a 0,508 del modelo base Ettin, y aproximadamente un segundo para ordenar 60 fragmentos en un M2 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (fine-tuning de `cross-encoder/ettin-reranker-68m-v1`) |
| Parametros totales | 68.144.640 (68M), ~273,6 MB de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (tareas de reranking) y 7999 tokens (tareas de retrieval evaluadas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se detallan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles y codigo (en, code) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lupa 68M es un cross-encoder: evalua conjuntamente consulta y fragmento de codigo y devuelve una puntuacion de relevancia, en lugar de generar embeddings independientes. Se construye por fine-tuning del reranker `cross-encoder/ettin-reranker-68m-v1`, de arquitectura ModernBERT y 68M de parametros. La model card y los tags indican uso mediante `sentence-transformers` con pipeline `text-ranking`.

El fine-tuning se apoya en los datasets `nebius/SWE-rebench-V2` y `SWE-bench/SWE-smith`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion de producto, la model card describe el uso de Lupa junto a Oko (busqueda por palabras clave del repositorio) y una guia de busqueda corta dentro de opencode; en el experimento declarado con GPT-6.2 Sol el ahorro reportado es del 33 % de tokens, manteniendo 399 de 495 bugs resueltos en SWE-bench Verified frente a 400 sin la combinacion.

## Capacidades

- Reranking de fragmentos de codigo frente a consultas en ingles (preguntas, bug reports, mensajes de error).
- Busqueda de codigo en repositorios como fase de reordenacion tras una recuperacion lexica o densa.
- Soporte de agentes de programacion (integracion en flujos tipo opencode con herramientas de busqueda).
- Evaluacion de relevancia en tareas de recuperacion de codigo con ventanas de 7999 tokens.
- Uso local sin clave de API, apto para despliegue en unidad de consumo.
- Compatible con `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles.
- No es un modelo generativo: no produce texto, no tiene tool calling generativo ni modo de razonamiento interno.
- No soporta vision ni audio.

## Casos de uso

- Localizacion de codigo para agentes de programacion: dado un mensaje de error o un bug report en ingles, Lupa reordena los 20-100 fragmentos recuperados por palabra clave y coloca en las primeras posiciones los ficheros relevantes; el Recall@10 declarado de 0,74075 en SWEbenchVerifiedRR mide precisamente esta utilidad.
- Busqueda de codigo en IDE o herramienta de desarrollo: integrado tras un indice lexico, reduce el numero de resultados que el usuario debe revisar y evita enviar contexto irrelevante al LLM.
- Recuperacion de contexto para asistentes de revision de pull requests: selecciona las funciones afectadas por un cambio para incluirlas en el prompt sin superar la ventana del modelo generativo.
- Deteccion de la causa raiz en triaje de incidencias: a partir de un stack trace en ingles, rankea los fragmentos que probablemente originan el fallo antes de que un ingeniero o un LLM investigue.
- Reranking en pipelines RAG sobre documentacion tecnica y codigo: como etapa final de reordenacion de candidatos antes de construir el contexto de un LLM.
- Evaluacion de calidad de busqueda interna: usar sus puntuaciones como senal para medir y depurar el recall del indice de un repositorio grande.
- Despliegue en entornos aislados o sin conectividad: 273,6 MB en disco y 68M de parametros permiten ejecutarlo en una maquina de desarrollo con CPU o GPU de consumo.
- Procesamiento por lotes de consultas en repositorios multilingues: las tareas SWEbenchMultilingualRR evalúan su comportamiento cuando el codigo combina lenguajes, con Recall@10 declarado de 0,56979.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (MTEB). Todos figuran con `verified: false`.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Code reranking (1024 tokens) | SWEbenchVerifiedRR | Recall@10 | 0,74075 |
| Code reranking (1024 tokens) | SWEbenchLiteRR | Recall@10 | 0,72932 |
| Code reranking (1024 tokens) | MultiSWEbenchRR | Recall@10 | 0,66812 |
| Code reranking (1024 tokens) | SWEbenchMultilingualRR | Recall@10 | 0,56979 |
| Code reranking (1024 tokens) | LocBenchRR | Recall@10 | 0,652 |
| Code reranking (1024 tokens) | SWEPolyBenchRR | Recall@10 | 0,55971 |
| Code reranking (7999 tokens) | SWEPolyBenchRetrieval | nDCG@10 | 0,40608 |
| Code reranking (7999 tokens) | SWEBenchLiveRetrieval | nDCG@10 | 0,42346 |
| Code reranking (7999 tokens) | SWEBenchPlusPlusRetrieval | nDCG@10 | 0,38372 |
| Code reranking (7999 tokens) | SwingBenchRetrieval | nDCG@10 | 0,37726 |

Comparacion declarada por el autor con el modelo base: 72,9 % frente a 50,8 % de Recall@10 en 274 preguntas de SWE-bench Lite. No se han publicado en la informacion disponible resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K, dado que el modelo es exclusivamente de reranking.

## Requisitos de hardware

- Pesos en precision completa (safetensors): ~273,6 MB, con un total de 68,14M de parametros; la VRAM en inferencia con batch pequeno ronda 1-2 GB segun longitud de secuencia.
- Cabe en cualquier GPU de consumo reciente, incluidas RTX 3060/4060 y superiores, y tambien en ejecucion CPU, al tratarse de un cross-encoder de 68M.
- GPU de datacenter (A100, H100, L40S) no son necesarias; solo tienen sentido para lotes masivos de reranking o como etapa dentro de un servicio de busqueda de alto trafico.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints compatibles con TEI, y frameworks ONNX/safetensors; no se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia declarada: aproximadamente 1 segundo para ordenar 60 fragmentos en un Apple M2 Max.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento indicado | Licencia | Estado |
|---|---|---|---|---|---|
| Lupa 68M | 68M | 1024 y 7999 tokens en las tareas evaluadas | Recall@10 de 0,74075 en SWEbenchVerifiedRR; 0,72932 en SWEbenchLiteRR | Apache-2.0 | Publicado en 2026, 152 descargas |
| Ettin reranker 68M v1 (`cross-encoder/ettin-reranker-68m-v1`) | 68M | No disponible en la informacion | 50,8 % de Recall@10 en 274 preguntas de SWE-bench Lite segun el autor | No disponible en la informacion | Modelo base |
| Otros rerankers de codigo de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, generar codigo ni ejecutar razonamiento; solo puntua y ordena fragmentos.
- Entrenado y evaluado con consultas en ingles; el soporte de idiomas listado es `en` y `code`, sin garantias para consultas en castellano.
- Todos los resultados del model-index estan marcados con `verified: false` y proceden de envios a MTEB realizados por el autor.
- Riesgo de sesgo hacia los patrones presentes en SWE-rebench-V2 y SWE-smith, que pueden no representar repositorios corporativos privados ni otros dominios de codigo.
- El rendimiento en tareas de recuperacion de 7999 tokens es sensiblemente inferior en nDCG@10 (0,377-0,423) a los valores de Recall@10 en reranking corto; conviene no extrapolar metricas entre configuraciones.
- Requiere una fase previa de recuperacion (por ejemplo, busqueda lexica con Oko); la calidad final depende de que los fragmentos relevantes lleguen a los candidatos.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y conservacion del aviso de licencia.
- El repositorio es muy reciente (creado el 22-12-2026 y actualizado el 29-12-2026) y cuenta con 152 descargas y 0 likes en el momento de la consulta, por lo que el ecosistema y la validacion independiente son limitados.
- No se documentan cuantizaciones oficiales ni formatos alternativos a safetensors, lo que puede complicar el despliegue en entornos que exijan GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bartlomein/lupa-68m
- Resultados JSON de benchmarks: https://huggingface.co/bartlomein/lupa-68m/blob/main/benchmarks.json
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Oko (busqueda por palabras clave en repositorios): https://github.com/bartlomein/oko
- Blog del autor sobre Lupa: https://tyrpien.com/blog/lupa
- Envio MTEB #979: https://github.com/embeddings-benchmark/results/pull/979
- Envio MTEB #985: https://github.com/embeddings-benchmark/results/pull/985
- Envio MTEB #986: https://github.com/embeddings-benchmark/results/pull/986
- Tarea SWEbenchVerifiedRR en el leaderboard de MTEB: https://leaderboard.mteb.org/tasks/SWEbenchVerifiedRR
- Datasets de entrenamiento: https://huggingface.co/datasets/nebius/SWE-rebench-V2 y https://huggingface.co/datasets/SWE-bench/SWE-smith
