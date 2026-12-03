# carsondial/xembed-small-merge

## Resumen

xembed-small-merge es un modelo de embeddings de frases en ingles desarrollado por el usuario independiente carsondial. Se construye sobre ibm-granite/granite-embedding-small-english-r2, un transformer encoder de tipo ModernBERT con 47,6 millones de parametros y salida de 384 dimensiones, y se obtiene mediante destilacion relacional a partir de Qwen3-Embedding-8B seguida de una fusion lineal de pesos. El objetivo es trasladar parte de la calidad de recuperacion de un modelo profesor de 8.000 millones de parametros a un estudiante pequeno, rapido y desplegable en CPU o GPU de consumo.

La relevancia del modelo reside en su metodo: la destilacion se realiza sin datos etiquetados, usando unicamente la estructura de similitud intra-lote del profesor sobre unos 10,5 millones de textos en ingles. El resultado es un modelo que conserva la arquitectura, el tamano y la velocidad del base, con mejoras medibles en tareas de similitud semantica y recuperacion segun la model card.

Es un modelo de embeddings puro (pipeline sentence-similarity), no generativo: no produce texto ni soporta tool calling. Su uso previsto es la busqueda semantica, el clustering y la similitud de frases en ingles, con integracion directa en sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: granite-embedding-small-english-r2) |
| Parametros totales | 47.662.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Dimension de embedding | 384 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base, un encoder ModernBERT de 47,6 millones de parametros que proyecta texto a un espacio de 384 dimensiones. No se anade cabeza de proyeccion: el estudiante mantiene su propio espacio de 384 dimensiones y aprende unicamente la estructura de similitud del profesor. Las consultas se codifican con el prompt `"query: "` y los documentos y textos simetricos sin prompt; las salidas no estan normalizadas L2, por lo que debe usarse similitud coseno.

El entrenamiento consta de dos fases. Primero, destilacion relacional sobre aproximadamente 10,5 millones de textos ingleses sin etiquetar (consultas, documentos y frases simetricas del dataset carsondial/qwen-8b-embed), con objetivos de Qwen3-Embedding-8B truncados a 1024 dimensiones y las consultas codificadas con la instruccion de busqueda web del profesor (carsondial/xembed-teachers). La perdida combina un error cuadratico medio sobre la matriz de similitudes intra-lote (peso 200) y una divergencia KL entre filas de similitud tras softmax (temperatura 0,02, peso 1), aplicada tambien sobre un prefijo de 256 dimensiones. Se uso lote de 512, una epoca, ajuste fino completo y decaimiento coseno del learning rate. En segundo lugar, los pesos destilados se interpolaron linealmente con el modelo base al 50 por ciento, ya que el modelo destilado por si solo mejoraba en STS pero perdia en clustering.

## Capacidades

- Generacion de embeddings de frases y parrafos en ingles con salida de 384 dimensiones.
- Similitud semantica entre textos (tareas STS), con soporte de similitud coseno.
- Recuperacion de informacion (retrieval) consulta-documento mediante el prefijo `"query: "` en las consultas.
- Clustering de textos por similitud de embeddings.
- Clasificacion de textos mediante el clasificador sobre embeddings (evaluado en Banking77).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: es exclusivamente un modelo de embeddings.
- No dispone de modo de razonamiento ni de etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar los documentos con `encode_document` y codificar las consultas del usuario con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno; el tamano de 47,6 millones de parametros permite indexar corpus grandes con coste de inferencia bajo.
- Motor de recuperacion en pipelines RAG: generar embeddings de los fragmentos de una base de conocimiento en ingles y recuperar los candidatos mas cercanos antes de pasarlos a un modelo generativo; su reducida huella (repo de 0,1 GB) facilita el despliegue junto al generador.
- Deduplicacion y agrupacion de contenidos: calcular embeddings de articulos, tickets o resenas y aplicar clustering para agrupar textos semanticamente equivalentes, aprovechando que la fusion de pesos recupera el rendimiento de clustering del base.
- Clasificacion de tickets de soporte: entrenar un clasificador ligero sobre los embeddings para asignar categorias (la model card reporta 0,837 en Banking77), con inferencia en CPU si es necesario.
- Deteccion de similitud y plagio parafraseado: comparar pares de frases con similitud coseno en tareas tipo STS (0,786 en STSB y 0,705 en SICK-R segun el autor).
- Filtrado previo en sistemas de recomendacion de contenido: codificar el historial del usuario y los candidatos para ordenar por afinidad semantica antes de un ranking mas costoso.
- Despliegue en entornos con recursos limitados: al mantener el tamano y la velocidad del base, puede servirse en CPU o en GPU de consumo mediante text-embeddings-inference o sentence-transformers.

## Benchmarks y rendimiento

Resultados publicados en la model card (NanoBEIR mean nDCG@10 sobre 13 datasets y tareas MTEB seleccionadas, evaluados con el mismo harness para todas las filas):

| Modelo | NanoBEIR | STSB | SICK-R | SciFact | NFCorpus | ArguAna | Banking77 | 20NG clust. | MTEB mean |
|---|---|---|---|---|---|---|---|---|---|
| xembed-small-merge | 0,6283 | 0,786 | 0,705 | 0,754 | 0,377 | 0,561 | 0,837 | 0,459 | 0,6399 |
| granite-embedding-small-english-r2 (base) | 0,6226 | 0,771 | 0,689 | 0,753 | 0,371 | 0,544 | 0,837 | 0,463 | 0,6323 |
| Qwen3-Embedding-8B @1024d (profesor) | 0,6994 | 0,883 | 0,849 | 0,778 | 0,409 | 0,758 | 0,835 | 0,560 | 0,7246 |

Desglose por dataset de NanoBEIR (nDCG@10): NanoArguAna 0,6497; NanoClimateFEVER 0,3624; NanoDBPedia 0,5697; NanoFEVER 0,9380; NanoFiQA2018 0,5364; NanoHotpotQA 0,7865; NanoMSMARCO 0,5482; NanoNFCorpus 0,3538; NanoNQ 0,6597; NanoQuoraRetrieval 0,9641; NanoSCIDOCS 0,4594; NanoSciFact 0,8102; NanoTouche2020 0,5294.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (47,6 millones de parametros, repo de 0,1 GB); en la practica cabe en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 4090, una A100 o una H100; el modelo no necesita GPU de datacenter y funciona bien en GPU de consumo e incluso en CPU.
- Cabe en GPU de consumo: si, en todas las gamas actuales; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (referencia del autor), text-embeddings-inference (el modelo incluye el tag endpoints_compatible) y otros servidores compatibles con safetensors.
- Latencia y throughput: no disponibles de forma explicita; al mantener la arquitectura y el tamano del base, se espera un rendimiento equivalente al de granite-embedding-small-english-r2.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | NanoBEIR | MTEB mean | Licencia |
|---|---|---|---|---|---|---|
| xembed-small-merge | 47,6 M | 384 | no disponible | 0,6283 | 0,6399 | Apache-2.0 |
| granite-embedding-small-english-r2 | 47,6 M | 384 | no disponible | 0,6226 | 0,6323 | Apache-2.0 |
| Qwen3-Embedding-8B | 8.000 M (aprox.) | 1024 (truncado) | no disponible | 0,6994 | 0,7246 | no disponible en la informacion |

El modelo supera a su base en todas las metricas agregadas reportadas salvo en el clustering 20NG (0,459 frente a 0,463), y queda por debajo del profesor Qwen3-Embedding-8B en todas las tareas, con una diferencia especialmente marcada en ArguAna (0,561 frente a 0,758) y en el agregado MTEB (0,6399 frente a 0,7246). La ventaja practica frente al profesor es el coste: dos ordenes de magnitud menos de parametros y una huella de 0,1 GB.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para recuperacion o similitud en otros idiomas.
- Es un modelo de embeddings: no genera texto, no razona de forma explicita y no soporta tool calling ni agentes.
- Las salidas no estan normalizadas L2; usar similitud coseno o normalizar manualmente antes de comparar.
- Las consultas requieren el prefijo `"query: "`; omitirlo degrada la recuperacion asimetrica.
- Riesgo de sesgos heredados del profesor (Qwen3-Embedding-8B) y de los datos de entrenamiento; no se documentan evaluaciones de sesgo.
- El texto de entrenamiento incluye MS MARCO, cuya licencia es solo para investigacion no comercial; el autor advierte de que debe comprobarse que el uso previsto encaja con esa restriccion pese a la licencia Apache-2.0 del modelo.
- Los resultados proceden de la propia model card del autor y no de una evaluacion independiente; conviene validarlos en el dominio de uso concreto.
- La longitud de contexto no esta documentada en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/carsondial/xembed-small-merge
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Profesor: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Dataset de destilacion: https://huggingface.co/datasets/carsondial/qwen-8b-embed
- Dataset de profesores: https://huggingface.co/datasets/carsondial/xembed-teachers
