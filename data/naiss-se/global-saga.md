# naiss-se/global-saga

## Resumen

`naiss-se/global-saga` es un modelo de embeddings de texto de 27.000 millones de parametros, desarrollado por NAISS (Suecia) sobre el modelo base `microsoft/harrier-oss-v1-27b` (licencia MIT). Su objetivo es cubrir simultaneamente recuperacion de informacion multilingue global y especializacion en las lenguas nordicas (sueco, danes y noruego), un nicho habitualmente desatendido por los grandes modelos de embeddings comerciales.

El modelo se entrena mediante LoRA en `bf16` (r=64, alpha=128) con entrenamiento contrastivo Matryoshka (dimensiones de salida 5376, 2048, 1024 y 512) sobre un corpus de 831.625 tripletas con mezcla 50/50 de "Global Replay" y "Nordic Specialization", todo con licencias abiertas (MIT, Apache-2.0, CC0, CC-BY-4.0) y filtrado contra contaminacion de MTEB. Tras el entrenamiento se aplica un merge conservador en el espacio de pesos (alpha=0.25).

Su relevancia actual radica en que, segun la model card, alcanza el primer puesto global en el benchmark interno `NAISS-SweEmbed v1` (media de 88,23 en 10 tareas con prompts oficiales de Harrier), superando a `Qwen3-Embedding-8B` (86,41), y mantiene un rendimiento competitivo en 130 tareas activas de `MTEB(Multilingual, v2)` (72,13 de media por tarea).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (etiqueta `gemma3_text` en el Hub), modelo de embeddings con Matryoshka |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (segun la evaluacion de MTEB, `max_seq_length=2048`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Multilingue global, con especializacion en sueco (sv), danes (da), noruego (no) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `sentence-transformers`) |

Datos adicionales del Hub: tamano del repositorio 54,1 GB, 57 descargas, 0 likes, creado el 14 de diciembre de 2026 y actualizado el 16 de diciembre de 2026. Etiquetas relevantes: `text-embeddings-inference`, `endpoints_compatible`, `mteb`, `matryoshka`.

## Arquitectura y entrenamiento

El modelo parte de `microsoft/harrier-oss-v1-27b` y se ajusta con LoRA en precision `bf16` sobre GPU NVIDIA H200 (Berzelius Hopper, NAISS), con rango r=64 y alpha de LoRA 128. El entrenamiento es contrastivo con soporte Matryoshka, lo que permite truncar el vector de embedding a 2048, 1024 o 512 dimensiones sin reentrenar, manteniendo una calidad razonable para aplicaciones con restricciones de memoria o almacenamiento vectorial.

El corpus de entrenamiento consta de 831.625 tripletas con una mezcla 50/50 entre "Global Replay" (preservar capacidades multilingues generales) y "Nordic Specialization" (mejorar el rendimiento en lenguas nordicas). Todos los datos tienen licencias abiertas (MIT, Apache-2.0, CC0, CC-BY-4.0), se filtraron por margen de reranker y se descontaminaron frente a MTEB. Tras el ajuste LoRA se realiza un merge conservador en el espacio de pesos con alpha=0.25, lo que limita el desplazamiento respecto al modelo base y reduce el olvido catastrofico de capacidades globales.

La evaluacion emplea `InstructSentenceTransformerModel` con el formato de instruccion `Instruct: {instruction}\nQuery: ` y un diccionario de prompts por tarea de 131 entradas (heredado de Harrier) para las 23 tareas sensibles a instrucciones (Clustering, MultilabelClassification e InstructionReranking).

## Capacidades

- Generacion de embeddings de texto para similitud semantica, recuperacion (retrieval), reranking, clasificacion, clustering y bitext mining.
- Soporte multilingue global con especial refuerzo en sueco, danes y noruego.
- Embeddings Matryoshka: permite truncar a 5376, 2048, 1024 o 512 dimensiones.
- Soporte de instrucciones por tarea (`Instruct: ... \nQuery: ...`) con prompts especificos por tipo de tarea.
- Compatible con `sentence-transformers>=4.0,<5.0` y con `text-embeddings-inference` (etiqueta `endpoints_compatible`).
- No es un modelo generativo: no realiza tool calling, agentes, razonamiento multi-paso ni generacion de codigo o matematicas. Su salida es un vector de embedding.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en corpus nordicos: el modelo obtiene 91,17 en `WikipediaRetrievalMultilingual` (sueco) y 90,26 en `SweRiksdagQARetrieval`, lo que lo hace adecuado para motores de busqueda documental en sueco, danes y noruego con consultas en lenguaje natural.
- Sistemas RAG multilingues: al mantener 72,13 de media en 130 tareas de `MTEB(Multilingual, v2)` y 76,09 en Retrieval, puede usarse como codificador de documentos y consultas en pipelines RAG que combinen contenido nordico y global.
- Clasificacion de textos y analisis de sentimiento: con 95,34 en `SwedishSentimentClassification.v2` y 80,52 en `SweRecClassification.v2`, es util para moderacion de contenido, enrutado de tickets y etiquetado automatico en sueco.
- Deduplicacion y clustering de documentos: 80,59 en `SweAcademicClustering` y 58,75 de media en Clustering de MTEB permiten agrupar articulos academicos, noticias o registros administrativos por similitud semantica.
- Bitext mining y alineacion de corpus: 86,16 de media en BitextMining y 93,71 en `NorwegianCourtsBitextMining` lo hacen apto para construir corpus paralelos entre lenguas nordicas e ingles.
- Reranking de resultados de busqueda: 68,86 de media en Reranking y 97,14 en `OpusparcusPC` permiten reordenar candidatos recuperados por un buscador lexico o por un retriever mas ligero.
- Sistemas de recomendacion basados en contenido: 80,52 en `SweRecClassification.v2` y la capacidad de generar embeddings truncados a 512 dimensiones facilitan indexar catalogos grandes con menor coste de almacenamiento.

## Benchmarks y rendimiento

Evaluacion en `bf16` sobre NVIDIA H200 con `mteb 2.28.6`. La tabla compara el modelo con su base `microsoft/harrier-oss-v1-27b`:

| Metrica | Base harrier-oss-v1-27b | global-saga (alpha=0.25) | Delta |
|---|---:|---:|---:|
| Media 10 tareas `NAISS-SweEmbed v1` | 83,15 | 84,64 | +1,49 |
| Media 4 tareas Swedish Retrieval | 86,65 | 90,13 | +3,48 |
| `WikipediaRetrievalMultilingual` (sv) | 83,35 | 91,17 | +7,82 |
| `BelebeleRetrieval` (swe) | 91,44 | 94,29 | +2,85 |
| `SweFaqRetrieval` | 82,56 | 84,80 | +2,24 |
| `SweRiksdagQARetrieval` (NDCG@10) | 89,23 | 90,26 | +1,03 |
| `SweAcademicClustering` (media S2S/P2P) | 79,69 | 80,59 | +0,90 |
| `SwedishSentimentClassification.v2` | 94,04 | 95,34 | +1,30 |
| `SweRecClassification.v2` | 78,32 | 80,52 | +2,20 |
| `OpusparcusPC` (sv) | 96,63 | 97,14 | +0,51 |
| `STSBenchmark` (ingles) | 82,65 | 86,07 | +3,42 |

Con prompts oficiales de Harrier, la model card reporta una media de 88,23 en 10 tareas de `NAISS-SweEmbed v1` (primer puesto entre 14 modelos evaluados, +1,82 sobre `Qwen3-Embedding-8B` con 86,41), 91,92 en 4 tareas de Swedish Retrieval, 94,66 en Classification, 87,21 en `SweFaqRetrieval`, 98,20 en `SwedishSentimentClassification.v2` y 97,53 en `OpusparcusPC`.

Regresiones declaradas por el autor: en `SIB200ClusteringS2S` sin prompt obtiene 41,65 frente a 45,19 del base, y en `NordicLangClassification` 90,67 frente a 91,06.

Pan-Nordic `MTEB(Scandinavian, v1)` (tareas internas sin prompt): media macro 73,16; sueco 84,64 (10 tareas), danes 70,95 (8 tareas), noruego 63,90 (13 tareas). Destacan `SNLRetrieval` 97,17, `TV2Nordretrieval` 96,37, `NorwegianCourtsBitextMining` 93,71, `NordicLangClassification` 90,72 y `BornholmBitextMining` 54,36.

`MTEB(Multilingual, v2)` (130 tareas activas, `max_seq_length=2048`, con prompts por tarea en 23 tareas sensibles a instrucciones):

| Tipo de tarea | Tareas | global-saga |
|---|---:|---:|
| BitextMining | 13 | 86,16 |
| PairClassification | 11 | 85,49 |
| STS (`STSBenchmark`: 91,14) | 16 | 79,57 |
| Retrieval | 18 | 76,09 |
| Classification | 43 | 73,92 |
| Reranking | 6 | 68,86 |
| Clustering | 15 | 58,75 |
| MultilabelClassification | 5 | 36,67 |
| InstructionReranking | 3 | 5,69 |
| Media por tarea (130 tareas) | 130 | 72,13 |
| Media por tipo de tarea (9 tipos) | 9 | 63,47 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 27B parametros en `bf16` (2 bytes por parametro) el peso del modelo ronda los 54 GB, lo que exige al menos 60-80 GB de VRAM para cargar los pesos completos sin cuantizar. El tamano del repositorio en el Hub es de 54,1 GB, coherente con esa cifra.
- GPU recomendadas: NVIDIA H200 (usada por el autor para entrenamiento y evaluacion). Para inferencia en `bf16` se requiere una GPU con 80 GB (H100, A100 80GB, H200) o repartir el modelo en varias GPU.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en `bf16`. Solo seria viable mediante cuantizacion agresiva o descarga en CPU/offload, opciones no documentadas en la informacion disponible.
- Opciones de despliegue: `sentence-transformers>=4.0,<5.0` (con `trust_remote_code=True` y `torch_dtype=torch.bfloat16`), `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub). No se documentan recetas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/global-saga` | 27B | 2048 tokens | 88,23 en `NAISS-SweEmbed v1` (con prompts); 72,13 en `MTEB(Multilingual, v2)` | MIT | Hugging Face (57 descargas) |
| `microsoft/harrier-oss-v1-27b` | 27B | No disponible | 83,15 en `NAISS-SweEmbed v1` sin prompt; es el modelo base | MIT | Hugging Face |
| `Qwen3-Embedding-8B` | 8B | No disponible | 86,41 en `NAISS-SweEmbed v1` (con prompts), segun la model card de global-saga | No disponible en la informacion proporcionada | Hugging Face |
| `naiss-se/nordic-saga-large` | 4,0B | No disponible | Familia NAISS Saga, base `Qwen/Qwen3-Embedding-4B` | Apache 2.0 | Hugging Face |
| `naiss-se/nordic-embed-saga-v2` | 404M | No disponible | Familia NAISS Saga, base `SagaEmbed/saga-embed_v1` | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks cruzados con otros modelos de embeddings de 27B fuera de los citados.

## Limitaciones y advertencias

- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni agentes, y no debe usarse para tareas generativas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al entrenarse con datos abiertos filtrados por reranker, pueden persistir sesgos propios de las fuentes originales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir similitudes semanticas erroneas en dominios muy especializados o con vocabulario fuera de distribucion.
- Limitaciones de contexto: la evaluacion se realiza con `max_seq_length=2048`; textos mas largos deben truncarse o dividirse en fragmentos, lo que puede degradar la calidad de recuperacion en documentos extensos.
- Limitaciones de idioma: la especializacion cubre sueco, danes y noruego; el rendimiento en otras lenguas nordicas (islandes, finlandes) o en lenguas no europeas no esta documentado. El autor declara regresiones en `SIB200ClusteringS2S` (41,65 frente a 45,19) y `NordicLangClassification` (90,67 frente a 91,06) respecto al base.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia. El modelo base `microsoft/harrier-oss-v1-27b` tambien es MIT.
- Caveat de produccion: el benchmark `NAISS-SweEmbed v1` es una propuesta interna del autor (pendiente de merge upstream en `mteb#6144` y `mteb#6284`), por lo que sus cifras no son directamente comparables con benchmarks MTEB oficiales. Las cifras de "primer puesto global" proceden de la propia model card y no de una evaluacion independiente.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisar el codigo antes de desplegarlo en produccion.
- El despliegue en `bf16` exige hardware de gama alta (80 GB de VRAM); no se documentan recetas de cuantizacion para reducir requisitos.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/global-saga
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-27b
- Paper tecnico (PDF): `paper/paper.pdf` dentro del repositorio del modelo
- Fuente LaTeX del paper: `paper/paper.tex` dentro del repositorio del modelo
- Modelo compacto 404M: https://huggingface.co/naiss-se/nordic-embed-saga-v2
- Modelo compacto 404M (sueco): https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo large 4,0B: https://huggingface.co/naiss-se/nordic-saga-large
- Issues de MTEB relacionados: `mteb#6144` y `mteb#6284` (propuesta de `MTEB(swe, v1)`)
