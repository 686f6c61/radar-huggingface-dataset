# JibayAi/jibay-embedding-1-medium

## Resumen

Jibay Embedding 1 Medium es un modelo de embeddings de texto desarrollado por JibayAI, un equipo independiente de desarrollo de IA. Convierte texto en vectores densos de 256 dimensiones normalizados con L2, pensados para busqueda semantica, similitud entre frases y recuperacion de informacion. El modelo se presenta como la version intermedia de la familia Jibay Embedding 1, entre un Mini ya publicado y un Large en desarrollo.

La arquitectura es un encoder Transformer propio ("Jibay Transformer Encoder") de 4 capas, con atencion bidireccional, 4 cabezas de atencion de 64 dimensiones, red feed-forward SwiGLU de 1.024 dimensiones, RMSNorm y codificacion posicional RoPE. El modelo totaliza 8.404.224 parametros (8,4 M) y emplea un vocabulario Byte-Level BPE de 16.384 tokens con una longitud maxima de secuencia de 512 tokens. El pooling es masked mean pooling sobre la salida del encoder.

Su relevancia es limitada pero concreta: se distribuye con licencia Apache-2.0, formato safetensors y compatibilidad con sentence-transformers y con la infraestructura de Hugging Face, lo que facilita su integracion en pipelines de RAG y busqueda semantica. Su punto diferencial declarado es el soporte bilingue ingles-persa con alineamiento cross-lingue, un nicho poco cubierto por los modelos de embeddings multilingues genericos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jibay Transformer Encoder (encoder bidireccional, 4 capas) |
| Parametros totales | 8.404.224 (8,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere configuration_jibay.py y modeling_jibay.py) |
| Dimension del embedding | 256 |
| Tamano del vocabulario | 16.384 (Byte-Level BPE) |
| Hidden size | 256 |
| Cabezas de atencion | 4 (dimension por cabeza: 64) |
| Dimension feed-forward | 1.024 (SwiGLU) |
| Normalizacion | RMSNorm |
| Codificacion posicional | RoPE |
| Pooling | Masked mean pooling + normalizacion L2 |
| Framework | PyTorch / Hugging Face Transformers / sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer disenado especificamente para representaciones semanticas densas. La pila consta de 4 capas con atencion multi-cabeza bidireccional (4 cabezas de 64 dimensiones), una red feed-forward SwiGLU de 1.024 dimensiones, RMSNorm como normalizacion y RoPE como codificacion posicional. La salida se agrega mediante masked mean pooling y se normaliza con L2 para producir vectores de 256 dimensiones comparables por similitud coseno. El tokenizador es un BPE a nivel de byte con un vocabulario de 16.384 entradas.

La model card no proporciona informacion sobre el corpus de entrenamiento: no se especifica el numero de tokens, la composicion del dataset, si hubo entrenamiento contrastivo, destilacion, RLHF o ajuste fino con pares de frases. Tampoco se documentan tecnicas como decodificacion especulativa (no aplicable a un encoder) ni innovaciones de atencion mas alla del uso de RoPE y SwiGLU. La unica evaluacion reportada son pruebas funcionales de inferencia con similitud coseno entre frases persas e inglesas (0,8474 en programacion, 0,7419 en meteorologia, 0,7288 en automocion y 0,2795 entre frases persas no relacionadas), que el propio autor califica como preliminares y no estandarizadas.

## Capacidades

- Generacion de embeddings de texto de 256 dimensiones normalizados con L2, listos para similitud coseno y busqueda por producto interno.
- Busqueda semantica y recuperacion de informacion sobre documentos y bases de conocimiento.
- Similitud entre frases y deteccion de duplicados.
- Alineamiento cross-lingue entre ingles y persa, segun las pruebas funcionales reportadas por el autor.
- Clustering de textos a partir de representaciones vectoriales.
- Soporte para RAG (retrieval-augmented generation) como modelo de recuperacion.
- Compatibilidad con sentence-transformers y con la pipeline `feature-extraction` de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un encoder de embeddings.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica bilingue ingles-persa: indexar documentos en ambos idiomas y recuperar por similitud coseno con consultas en cualquiera de los dos, aprovechando el alineamiento cross-lingue declarado.
- RAG sobre bases de conocimiento en persa: usar el modelo como retriever para alimentar un LLM generativo con fragmentos relevantes, con vectores de 256 dimensiones que reducen el coste de almacenamiento en indices vectoriales.
- Deteccion de duplicados y near-duplicates: comparar embeddings de registros de una base de datos para deduplicar contenido en ingles o persa con un umbral de similitud coseno.
- Clustering de tickets de soporte: agrupar consultas de usuarios por tematica en un sistema de atencion al cliente, con un modelo de 8,4 M de parametros que se ejecuta en CPU sin GPU dedicada.
- Clasificacion de textos por similitud a prototipos: calcular el embedding de cada clase y asignar la etiqueta de mayor similitud, util para moderacion o enrutamiento de contenido en ingles y persa.
- Indexacion de documentacion tecnica para busqueda interna: generar embeddings de fragmentos de hasta 512 tokens y servirlos desde un indice vectorial ligero (FAISS, Qdrant) en entornos con recursos limitados.
- Filtrado previo en pipelines de recuperacion: como primera etapa de bajo coste antes de un reranker mas grande, reduciendo el numero de candidatos a reordenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, MTEB, etc.) en la informacion disponible. La unica evaluacion reportada son pruebas funcionales de inferencia del propio autor:

| Prueba | Similitud coseno |
|---|---:|
| Persa-Ingles, programacion | 0,8474 |
| Persa-Ingles, meteorologia | 0,7419 |
| Persa-Ingles, automocion | 0,7288 |
| Frases persas no relacionadas | 0,2795 |

Estos valores son pruebas funcionales preliminares, no puntuaciones de benchmark estandarizadas, y no permiten comparar el modelo con alternativas consolidadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (8,4 M de parametros, aproximadamente 34 MB de pesos) y del orden de decenas de MB en fp16; el cuello de botella es el vocabulario y los buffers de activacion, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo funciona correctamente en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; es adecuado para despliegue en contenedores pequenos y funciones serverless.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers con `trust_remote_code=True` (requiere los ficheros `configuration_jibay.py` y `modeling_jibay.py`), y servidores de embeddings compatibles con la pipeline `feature-extraction`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jibay Embedding 1 Medium | 8,4 M | 512 | 256 | en, fa | Apache-2.0 | Hugging Face |
| Jibay Embedding 1 Mini (mismo autor) | 31.200 | 64 | 128 | en, fa (declarado) | Apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | 384 | principalmente en | Apache-2.0 | Hugging Face, ampliamente adoptado |
| paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 128 | 384 | multilingue (50+) | Apache-2.0 | Hugging Face |

La comparacion con all-MiniLM-L6-v2 y paraphrase-multilingual-MiniLM-L12-v2 se basa en caracteristicas publicas de esos modelos; no hay datos de rendimiento comparativo del modelo de JibayAI frente a ellos en la informacion disponible. Frente al Mini del mismo autor, el Medium multiplica por 269 los parametros, cuadruplica las capas y amplia el contexto de 64 a 512 tokens y la dimension de embedding de 128 a 256.

## Limitaciones y advertencias

- No se han publicado evaluaciones estandarizadas (MTEB u otras); el rendimiento real en tareas de recuperacion es desconocido y las pruebas del autor son funcionales y no reproducibles de forma independiente.
- Solo se declaran dos idiomas (ingles y persa); el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- La longitud de contexto de 512 tokens limita el tamano de los fragmentos indexables; documentos largos requieren chunking.
- El modelo requiere `trust_remote_code=True` y la carga de codigo Python personalizado (`modeling_jibay.py`), lo que implica revisar el codigo antes de ejecutarlo en entornos de produccion.
- Riesgo de alucinacion no aplicable en sentido generativo (no genera texto), pero si de recuperaciones irrelevantes si la distribucion del dominio difiere del entrenamiento, cuyo corpus se desconoce.
- Sesgos conocidos: no documentados; al no publicarse la composicion del dataset de entrenamiento no es posible evaluar sesgos de dominio, genero o cultura.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero la ausencia de benchmarks hace recomendable una validacion propia antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el modelo se creo en diciembre de 2026; la adopcion y el soporte de la comunidad son practicamente inexistentes.
- No hay informacion sobre cuantizaciones soportadas ni sobre compatibilidad con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JibayAi/jibay-embedding-1-medium
- Version Mini del mismo autor: https://huggingface.co/JibayAi/jibay-emmbedding-1-mini
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del modelo.
