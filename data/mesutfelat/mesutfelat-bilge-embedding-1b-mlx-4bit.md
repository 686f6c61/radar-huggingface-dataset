# mesutfelat/mesutfelat-Bilge-embedding-1B-MLX-4bit

## Resumen

mesutfelat-Bilge-embedding-1B-MLX-4bit es una conversion comunitaria a formato MLX con cuantizacion de 4 bits del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. El modelo base es un encoder bidireccional de tipo Llama orientado a la generacion de embeddings de texto con prioridad al turco, y esta conversion lo adapta para ejecutarse en Apple Silicon sin necesidad de PyTorch, reduciendo el peso del repositorio a 0,7 GB.

El modelo resuelve tareas de similitud semantica, recuperacion de informacion (retrieval), clasificacion y clustering mediante embeddings densos de 2048 dimensiones normalizados en L2. Su relevancia actual radica en que permite desplegar un modelo de embeddings turco-ingles de 1.268 millones de parametros en hardware de consumo de Apple, manteniendo una alta fidelidad respecto al modelo original: la similitud coseno media con los embeddings originales es de 0,98559 y el solapamiento del top-5 de documentos recuperados es del 92%.

La conversion es independiente y no esta respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM. Se distribuye bajo la licencia bilge-community-1.0, que incorpora la Apache 2.0 con terminos adicionales de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo Llama (sin mascara causal), mean pooling y normalizacion L2 |
| Parametros totales | 1.268.058.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (las entradas mas largas se truncan) |
| Tipos de cuantizacion | 4 bits, group size 64 (capas lineales y token embedding) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Apache 2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato MLX (repositorio de 0,7 GB) |
| Dimension del embedding | 2048 |
| Libreria | mlx |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional derivado de la arquitectura Llama, adaptado para generar embeddings de frases. La implementacion MLX sustituye el fichero de modelado PyTorch por `bilge_embedding_mlx.py`, que reproduce la misma logica: ausencia de mascara causal, mean pooling sobre la secuencia y normalizacion L2 del vector resultante. La cuantizacion a 4 bits con group size 64 se aplica tanto a las capas lineales como al token embedding, mientras que el tokenizador, los prompts de tarea y los ficheros de licencia se mantienen sin cambios respecto al original.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El modelo soporta prompts de tarea especificos (`query`, `document`, `sts`, `classification`, `clustering`) y permite instrucciones personalizadas mediante el parametro `prompt`. La validacion de la conversion reporta coincidencia exacta de token ids con el tokenizador original en todos los textos evaluados.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones con normalizacion L2 para similitud coseno.
- Recuperacion de informacion (retrieval) en turco e ingles mediante codificacion diferenciada de consultas y documentos.
- Similitud semantica de frases (STS) con prompts de tarea dedicados.
- Clasificacion de texto mediante embeddings como caracteristicas de entrada.
- Clustering de documentos mediante embeddings.
- Soporte de prompts de tarea predefinidos (`query`, `document`, `sts`, `classification`, `clustering`) e instrucciones personalizadas.
- Procesamiento de entradas de hasta 8192 tokens con truncado automatico.
- Ejecucion sin PyTorch en Apple Silicon mediante MLX.
- Capacidad multilingue limitada a turco e ingles.

## Casos de uso

- Busqueda semantica en corpus turcos: el modelo permite indexar documentos y recuperar los mas relevantes para una consulta en turco, con un rendimiento de 86,40 nDCG@10 en el dataset tquad, adecuado para motores de busqueda internos o bases documentales.
- Sistemas de preguntas y respuestas sobre documentacion: la codificacion separada de consultas y documentos con prompts de tarea permite construir pipelines RAG (generacion aumentada por recuperacion) sobre textos largos de hasta 8192 tokens.
- Clasificacion de noticias y contenidos: con una precision del 96,80 en el dataset news-cat, los embeddings sirven como entrada a clasificadores logisticos para categorizar articulos o tickets de soporte.
- Agrupacion de documentos similares: el modelo obtiene un V-measure de 81,05 en el dataset 75haber, util para deduplicacion, organizacion de corpus o analisis exploratorio de tematicas.
- Deteccion de duplicados y near-duplicates: la similitud coseno entre embeddings permite identificar textos casi identicos en grandes colecciones turcas o inglesas.
- Desarrollo local en macOS: al ejecutarse con MLX en Apple Silicon sin PyTorch, es adecuado para prototipado e inferencia en portatiles y equipos de sobremesa con chip Apple, sin necesidad de GPU dedicada.
- Filtrado de pares de frases (NLI, parafrasis): con un average precision de 65,42 en xnli_tr, puede emplearse para tareas de inferencia textual y deteccion de contradicciones.

## Benchmarks y rendimiento

Resultados sobre siete datasets publicos de la coleccion TR-MTEB (puntuaciones multiplicadas por 100). La columna bfloat16 corresponde a los pesos sin cuantizar ejecutados con el mismo codigo MLX.

| Tarea | Dataset | Metrica | Este modelo (4 bits) | bfloat16 |
|---|---|---|---:|---:|
| STS | trmteb/stsb-tr | Spearman | 84,04 | 84,04 |
| Retrieval | trmteb/tquad | nDCG@10 | 86,40 | 86,42 |
| Retrieval | mteb/TurHistQuadRetrieval | nDCG@10 | 49,76 | 50,14 |
| Retrieval | trmteb/scifact-tr | nDCG@10 | 65,43 | 65,68 |
| Classification | trmteb/news-cat | accuracy | 96,80 | 96,80 |
| Clustering | trmteb/75haber | V-measure | 81,05 | 80,85 |
| Pair classification | trmteb/xnli_tr | average precision | 65,42 | 65,39 |

Fidelidad respecto al modelo original PyTorch (float32, CPU) sobre 157 textos turcos, ingleses, de codigo y casos limite, incluidos inputs en el limite de 8192 tokens:

| Medida | Valor |
|---|---:|
| Similitud coseno con el embedding original, media | 0,98559 |
| Similitud coseno con el embedding original, peor texto | 0,96361 |
| Mayor cambio en una puntuacion de similitud consulta-documento | 0,0350 |
| Mismo documento en primera posicion (20 consultas, 60 documentos) | 100% |
| Solapamiento del top-5 de documentos | 92% |

Advertencia del autor: las filas de clasificacion y clustering usan un protocolo mas simple que MTEB (una regresion logistica sobre el split de entrenamiento completo; k-means promediado sobre 30 semillas), por lo que no deben compararse con un leaderboard. El conjunto de clustering tiene solo 75 documentos, de modo que diferencias de uno o dos puntos son ruido. El modelo original PyTorch no fue evaluado en estos datasets.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,7 GB para los pesos en 4 bits, mas el overhead de la libreria MLX y de las activaciones durante la inferencia.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; el modelo esta disenado especificamente para MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: MLX con el loader incluido en el repositorio (`bilge_embedding_mlx.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mesutfelat-Bilge-embedding-1B-MLX-4bit | 1.268 M | 8192 | tr, en | bilge-community-1.0 | MLX safetensors 4 bits |
| BILGEM-AI/Bilge-embedding-1B (original) | 1.268 M | 8192 | tr, en | bilge-community-1.0 | PyTorch safetensors |
| Alternativas de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo original del que deriva, que comparte arquitectura, parametros y contexto pero se distribuye en formato PyTorch y sin cuantizar. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria independiente: no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- La cuantizacion a 4 bits introduce pequenas desviaciones respecto al original (similitud coseno media de 0,98559, peor caso de 0,96361, cambio maximo de 0,0350 en puntuaciones de similitud).
- Las entradas superiores a 8192 tokens se truncan, lo que puede perder informacion en documentos largos.
- El soporte de idiomas se limita a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Las puntuaciones de clasificacion y clustering usan un protocolo distinto al de MTEB y no son comparables con leaderboards; el conjunto de clustering es muy pequeno (75 documentos).
- Los resultados de benchmarks miden fidelidad y rendimiento en tareas turcas, no calidad de recuperacion en dominios especificos ni en produccion.
- La licencia bilge-community-1.0 incorpora terminos de uso aceptable que se aplican tambien a esta conversion; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- El codigo de carga (`bilge_embedding_mlx.py`) se importa desde el propio repositorio; conviene auditarlo antes de ejecutarlo, como cualquier codigo descargado.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al ser un modelo de embeddings, pero los sesgos del corpus de entrenamiento del modelo base pueden reflejarse en la similitud semantica; no se documentan sesgos especificos.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no hay soporte documentado para otras plataformas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-embedding-1B-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Coleccion TR-MTEB (datasets de evaluacion): https://huggingface.co/trmteb
- Dataset mteb/TurHistQuadRetrieval: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
