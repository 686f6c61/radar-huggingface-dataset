# bartlomein/lupa-68m

## Resumen

Lupa 68M es un cross-encoder de reranking especializado en recuperacion de codigo, desarrollado por el usuario bartlomein y publicado en Hugging Face. Su tarea es puntuar fragmentos de codigo segun su relevancia para una consulta en lenguaje natural: un informe de bug, una traza de pila o una descripcion funcional. Parte del modelo base cross-encoder/ettin-reranker-68m-v1, de arquitectura ModernBERT, y se ha afinado para el dominio de busqueda de codigo orientada a agentes de programacion.

El modelo resuelve un cuello de botella habitual en pipelines de agentes de codigo: la recuperacion inicial (por ejemplo, con BM25) devuelve decenas de candidatos ruidosos, y un reranker ligero permite reordenarlos antes de enviar solo los mas relevantes al agente. Con 68 millones de parametros y una ventana de evaluacion de hasta 1024 tokens (y hasta 7999 en tareas de recuperacion de contexto largo), Lupa apunta a un coste de inferencia bajo manteniendo una precision competitiva en benchmarks SWE.

Es relevante ahora porque la recuperacion precisa de codigo es un componente critico en agentes de programacion automatica: los resultados declarados en el model-index muestran un Recall@10 de 0,74075 en SWEbenchVerifiedRR y un nDCG@10 de 0,42346 en SWEBenchLiveRetrieval, con licencia Apache 2.0 y compatibilidad con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 68.144.640 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en tareas de reranking; 7999 tokens en tareas de recuperacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lupa 68M es un cross-encoder basado en ModernBERT, afinado a partir de cross-encoder/ettin-reranker-68m-v1. Al ser un cross-encoder, procesa conjuntamente la consulta y el fragmento de codigo candidato y produce una puntuacion de relevancia, en lugar de generar representaciones separadas como un bi-encoder. Esta arquitectura permite capturar interacciones finas entre la consulta y el codigo (identificadores, nombres de funciones, mensajes de error), a costa de requerir una pasada por cada par consulta-documento.

El afinamiento se ha realizado sobre datasets de ingenieria de software: nebius/SWE-rebench-V2 y SWE-bench/SWE-smith, orientados a tareas de resolucion de issues y generacion de parches. El model-index declara resultados en numerosos benchmarks SWE del ecosistema MTEB, tanto de reranking (SWEbenchVerifiedRR, SWEbenchLiteRR, MultiSWEbenchRR, SWEbenchMultilingualRR, LocBenchRR, SWEPolyBenchRR) como de recuperacion de contexto largo (SWEPolyBenchRetrieval, SWEBenchLiveRetrieval, SWEBenchPlusPlusRetrieval, SwingBenchRetrieval). No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reranking de fragmentos de codigo frente a consultas en lenguaje natural (descripciones de bug, trazas de pila, preguntas funcionales).
- Recuperacion de codigo en ventanas de hasta 1024 tokens para tareas de reranking y hasta 7999 tokens en tareas de recuperacion de contexto largo.
- Integracion con pipelines de busqueda de codigo para agentes de programacion (por ejemplo, reordenando resultados de BM25 antes de pasarlos a un agente).
- Puntuacion de relevancia consulta-documento mediante cross-encoder.
- Soporte de ingles y codigo fuente.
- Compatibilidad con la libreria sentence-transformers y con text-embeddings-inference.
- No dispone de generacion de texto, razonamiento generativo, vision, audio ni tool calling: es exclusivamente un modelo de ranking.

## Casos de uso

- Busqueda de codigo para agentes de programacion: dado un informe de bug, el modelo reordena los fragmentos candidatos recuperados por BM25 y coloca en primer lugar las funciones relevantes (el ejemplo de la model card muestra como `elapsed()` pasa del puesto decimo al segundo para una barra de progreso atascada). Es adecuado porque su bajo coste permite aplicarlo a decenas de candidatos por consulta.
- Resolucion automatica de issues en CI/CD: integrado en un pipeline que, ante un fallo de test o una traza de pila, recupera los archivos probablemente implicados y los presenta al agente o al desarrollador para su correccion.
- Asistentes de IDE con recuperacion semantica de contexto: el modelo selecciona los fragmentos de codigo mas relevantes para la consulta del usuario antes de construir el prompt enviado al LLM principal, reduciendo el ruido y el consumo de contexto.
- Auditoria y navegacion de bases de codigo grandes: para consultas en lenguaje natural sobre donde se implementa una funcionalidad o donde se gestiona un error concreto, el reranker ordena los resultados de la busqueda inicial.
- Analisis de trazas de pila en produccion: ante una excepcion, el reranker prioriza los fragmentos de codigo que probablemente originan el fallo, facilitando el triaje y la asignacion al equipo responsable.
- Construccion de indices de busqueda de codigo multilingue: aunque el modelo se evalua principalmente en ingles, dispone de resultados en SWEbenchMultilingualRR (Recall@10 de 0,56979), por lo que puede usarse como etapa de reordenacion en busquedas sobre repositorios con varios lenguajes de programacion.
- Evaluacion de pipelines de recuperacion: al estar integrado en el ecosistema MTEB, sirve como baseline o componente de reranking en estudios comparativos de recuperacion de codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| SWEbenchVerifiedRR | Code reranking (1024 tokens) | Recall@10 | 0,74075 |
| SWEbenchLiteRR | Code reranking (1024 tokens) | Recall@10 | 0,72932 |
| MultiSWEbenchRR | Code reranking (1024 tokens) | Recall@10 | 0,66812 |
| SWEbenchMultilingualRR | Code reranking (1024 tokens) | Recall@10 | 0,56979 |
| LocBenchRR | Code reranking (1024 tokens) | Recall@10 | 0,652 |
| SWEPolyBenchRR | Code reranking (1024 tokens) | Recall@10 | 0,55971 |
| SWEPolyBenchRetrieval | Code reranking (7999 tokens) | nDCG@10 | 0,40608 |
| SWEBenchLiveRetrieval | Code reranking (7999 tokens) | nDCG@10 | 0,42346 |
| SWEBenchPlusPlusRetrieval | Code reranking (7999 tokens) | nDCG@10 | 0,38372 |
| SwingBenchRetrieval | Code reranking (7999 tokens) | nDCG@10 | 0,37726 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 68 millones de parametros en precision completa (fp32) serian aproximadamente 0,27 GB solo de pesos, y en fp16 unos 0,14 GB, a lo que hay que sumar memoria de activaciones, que no se detalla.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: por el tamano del modelo (68M de parametros, repositorio de 0,3 GB), es esperable que quepa en GPU de consumo, aunque la informacion disponible no lo confirma explicitamente ni indica modelos concretos.
- Opciones de despliegue: la model card indica compatibilidad con sentence-transformers (version 6.3.0) y con text-embeddings-inference. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lupa 68M | 68,1M | 1024 / 7999 tokens | Recall@10 0,74075 en SWEbenchVerifiedRR; nDCG@10 0,42346 en SWEBenchLiveRetrieval (declarados por el autor, no verificados) | Apache 2.0 | Hugging Face |
| cross-encoder/ettin-reranker-68m-v1 | 68M (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas de reranking de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar Lupa 68M con su modelo base, del que no constan datos de rendimiento ni licencia en la informacion proporcionada. No se dispone de datos de otros rerankers de codigo comparables.

## Limitaciones y advertencias

- Es un modelo exclusivamente de ranking: no genera texto, no razona de forma generativa y no admite tool calling. Debe usarse como componente de un pipeline de recuperacion, no como asistente autonemo.
- Los resultados de benchmarks declarados en el model-index estan marcados como no verificados (`verified: false`); conviene validarlos en el dominio de uso propio.
- Cobertura de idiomas limitada: ingles y codigo fuente. El rendimiento en consultas en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: al ser un cross-encoder de puntuacion, no inventa texto generativamente, pero puede ordenar mal fragmentos irrelevantes si la consulta es ambigua o el codigo usa identificadores poco descriptivos.
- Puede heredar sesgos del modelo base y de los datasets de afinamiento (SWE-rebench-V2 y SWE-smith); no se documentan analisis de sesgo.
- La ventana de contexto para reranking es de 1024 tokens, lo que limita el tamano de los fragmentos de codigo que se pueden puntuar en esa configuracion.
- Licencia Apache 2.0: permisiva para uso comercial, aunque conviene revisar las condiciones de los datasets de entrenamiento empleados.
- En produccion, el coste de un cross-encoder escala linealmente con el numero de candidatos: es necesario limitar la lista de entrada (por ejemplo, top 60 tras BM25, como en el ejemplo de la model card) para controlar la latencia.
- El modelo tiene un numero bajo de descargas (241) y ningun like en el momento de la consulta, lo que sugiere una adopcion limitada y menos validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bartlomein/lupa-68m
- Demo: https://huggingface.co/spaces/bartlomein/lupa-demo
- Repositorio Oko: https://github.com/bartlomein/oko
- Blog del autor: https://tyrpien.com/blog/lupa
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Resultados MTEB (PR #979): https://github.com/embeddings-benchmark/results/pull/979
- Resultados MTEB (PR #985): https://github.com/embeddings-benchmark/results/pull/985
- Resultados MTEB (PR #986): https://github.com/embeddings-benchmark/results/pull/986
- Paper referenciado en tags (arxiv:2606.07297): https://arxiv.org/abs/2606.07297
