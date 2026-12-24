# goodmai/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal de código abierto desarrollado por Google DeepMind que proyecta texto (incluido código), imágenes, vídeo y audio —y combinaciones de ellos— en un único espacio vectorial compartido de 768 dimensiones. El checkpoint publicado aquí, `goodmai/embeddinggemma-2`, es una réplica del modelo oficial `google/embeddinggemma-2` distribuida por el usuario goodmai junto con su herramienta Basalt para ejecución en Apple Silicon.

El modelo suma 740M de parámetros totales: un backbone de texto de 270M (130M de transformer más 140M de embedder) al que se añaden encoders modulares de visión (170M) y audio (300M) que pueden cargarse de forma selectiva según la modalidad necesaria. Con 8.192 tokens de contexto, soporte para más de 100 idiomas y Matryoshka Representation Learning (truncado nativo a 128, 256, 512 y 768 dimensiones), está diseñado para ejecutarse en hardware de consumo como portátiles o móviles, orientado a búsqueda semántica, RAG, clasificación y clustering.

Su relevancia actual radica en unificar cuatro modalidades en un mismo espacio de embeddings con un coste de almacenamiento reducible hasta 6x gracias a MRL, y en la mejora de aproximadamente un 14% en tareas de código respecto a su predecesor, EmbeddingGemma 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención GQA/MQA, ventana deslizante de 1024 tokens, relación local:global 5:1; encoders modulares de visión y audio |
| Parametros totales | 740M (backbone 130M, embedder 140M, visión 170M, audio 300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe (más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone de texto consta de 24 capas con dimensión de modelo 512, dimensión oculta 2048, 4 cabezas de atención, 2 cabezas KV locales y 1 global (relación 5:1), vocabulario de 262.144 tokens, activación GELU con FFN con compuerta, pooling por media y una capa de proyección de 512 a 768 dimensiones. Sobre él se añaden encoders de visión (170M) y audio (300M) que se cargan opcionalmente, lo que permite desplegar solo las modalidades requeridas.

Las innovaciones destacables incluyen Matryoshka Representation Learning (MRL) para truncar embeddings a 128, 256, 512 o 768 dimensiones sin reentrenar, y representaciones dirigidas por tarea mediante prefijos de instrucción en texto ligero para optimizar los embeddings según el caso de uso (búsqueda, clasificación, clustering, similitud semántica). El modelo card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Embeddings multimodales nativos de texto, imágenes, vídeo y audio en un espacio compartido de 768 dimensiones.
- Embeddings de texto y código con más de 100 idiomas y una mejora de ~14% en tareas de código respecto a EmbeddingGemma 1.
- Truncado MRL a 128d, 256d, 512d y 768d para reducir hasta 6x el coste de almacenamiento vectorial.
- Representaciones dirigidas por tarea mediante prefijos de instrucción.
- Procesamiento de minutos de audio o vídeo dentro de la ventana de 8.192 tokens.
- Extracción de características de imagen y de audio por separado (tags `image-feature-extraction` y `audio-feature-extraction`).
- Similitud semántica entre pares de entradas (`sentence-similarity`, `sentence-transformers`).
- No es un modelo generativo: no soporta tool calling, function calling ni agentes; su salida son vectores de embedding.

## Casos de uso

- Búsqueda semántica multimodal: indexar un catálogo de productos con imagen y texto en el mismo espacio vectorial y recuperar por similitud cruzada sin modelos separados.
- RAG sobre documentación técnica y código: generar embeddings de fragmentos de repositorios y consultas con la mejora del ~14% en tareas de código y 8.192 tokens de contexto.
- Detección de contenido duplicado o near-duplicate en vídeo y audio: representar minutos de material multimedia en un único vector truncado a 128 o 256 dimensiones para búsqueda aproximada de bajo coste.
- Clasificación y clustering de contenido en servidor: usar prefijos de tarea para clasificar tickets, noticias o transcripciones en más de 100 idiomas.
- Aplicaciones on-device en móviles y portátiles: el footprint de 740M en total (y 270M si solo se carga texto) permite ejecutar búsqueda local y RAG en iOS/macOS o dispositivos con recursos limitados.
- Deduplicación y moderación de conjuntos de datos de entrenamiento: reducir el tamaño de los vectores a 128d para abaratar el almacenamiento en bases vectoriales de millones de entradas.
- Ejecución en Apple Silicon sin Python: el autor distribuye Basalt v0.11.0, una app y CLI en Swift para macOS que sirve el modelo como `--embedding-model`.

## Benchmarks y rendimiento

Resultados publicados en el model card con el checkpoint de precisión completa (768d):

| Modalidad | Benchmark | Métrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB (multilingüe, v2) | Mean(Task) | 61,36 | 61,15 |
| Texto (código) | MTEB (code, v1) | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB (lite) | Mean(TaskType) | 65,67 | No disponible |

No se han publicado resultados de benchmarks de vídeo ni audio en la información disponible, pese a que el model card indica que se evaluó en esas modalidades.

## Requisitos de hardware

- El tamaño del repositorio es de 1,5 GB, coherente con los 740M parámetros en safetensors en precisión completa (fp32 rondaría 3 GB; bf16/fp16 aproximadamente 1,5 GB).
- Cabe sin problema en GPUs de consumo: cualquier GPU con 8 GB o más de VRAM puede ejecutarlo en bf16, y una RTX 4090 o similar lo ejecuta con amplio margen; incluso tarjetas de 4 GB pueden alojar la variante solo texto (270M).
- En Apple Silicon se ejecuta sin Python mediante Basalt v0.11.0 (macOS 27+, Swift 6.4).
- Opciones de despliegue: transformers (librería declarada), sentence-transformers, Basalt para Apple Silicon y endpoints compatibles (`endpoints_compatible` en los tags).
- No se dispone de datos de latencia ni throughput en la información proporcionada.
- Si solo se necesita texto, cargar únicamente el backbone de 270M reduce el consumo de forma proporcional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740M | 8.192 | Texto, imagen, vídeo, audio | Apache 2.0 | HF `google/embeddinggemma-2` |
| EmbeddingGemma 1 | No disponible | No disponible | Texto | Apache 2.0 | HF |
| Otros modelos de embeddings | No disponible | No disponible | No disponible | No disponible | No disponible |

Los únicos datos comparativos presentes en la información son los benchmarks frente a EmbeddingGemma 1 (MTEB multilingüe 61,36 frente a 61,15; MTEB code 78,68 frente a 68,76). No hay información sobre modelos de terceros con multimodalidad equivalente.

## Limitaciones y advertencias

- El modelo es exclusivamente de extracción de características: no genera texto ni responde instrucciones conversacionales.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo card tampoco detalla limitaciones idiomáticas por debajo de la cobertura general de más de 100 idiomas.
- Riesgo de alucinación: no aplica en sentido generativo, pero la calidad de los embeddings determina falsos positivos en búsqueda y recuperación; el truncado MRL a 128d o 256d introduce cierta pérdida de calidad que el model card describe como "impacto mínimo" sin cuantificar.
- El model card no especifica la composición del dataset de entrenamiento ni los datos de evaluación de vídeo y audio, por lo que no se puede verificar su rendimiento real en esas modalidades.
- Licencia Apache 2.0 en el field de la model card y en los metadatos del Hub; el enlace de licencia del model card apunta a la página de licencia de Gemma 4, lo que puede generar ambigüedad jurídica para uso comercial y conviene verificar antes de producción.
- Este repositorio concreto es una réplica de terceros (`goodmai`) con 48 descargas y 0 likes; para producción se recomienda usar el checkpoint oficial `google/embeddinggemma-2`.
- La versión de Basalt referenciada requiere macOS 27+ y Swift 6.4, lo que restringe su uso en sistemas más antiguos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/embeddinggemma-2
- Modelo oficial: https://huggingface.co/google/embeddinggemma-2
- Organización GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentación: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe técnico (arXiv): https://arxiv.org/abs/2610.37364
- Licencia (Gemma 4): https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Basalt v0.11.0 (repositorio): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (web): https://bas-alt.vercel.app
- Basalt (Space de ejecución): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fembeddinggemma-2&role=embed
