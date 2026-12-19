# drokok/drokok07-bilge-yoruk-ai-embedding-GGUF

## Resumen

`drokok07-bilge-yoruk-ai-embedding-GGUF` es la conversion no oficial a formato GGUF del modelo de embeddings `Bilge-embedding-1B`, desarrollado por TÜBİTAK BİLGEM (Turquia). Se trata de un modelo de representacion de frases (sentence-similarity) orientado a tareas de recuperacion de informacion, RAG y busqueda semantica, con especial enfasis en turco y soporte secundario de ingles. El modelo base cuenta con 1.268.058.144 parametros (~1,27 mil millones), una dimension de embedding de 2048 y una ventana de entrada de hasta 8192 tokens.

La relevancia de esta ficha reside en que permite ejecutar un modelo de embeddings turco de calidad institucional en local mediante llama.cpp u Ollama, sin necesidad de GPU de datacenter. La conversion mantiene los pesos originales en BF16 almacenados como F16 (sin cuantizacion adicional), lo que preserva la fidelidad numerica respecto al modelo original; el autor indica una desviacion maxima de 0,0014 frente a los valores de similitud publicados en la model card original.

Es importante senalar que esta publicacion es una conversion comunitaria no respaldada por TÜBİTAK BİLGEM, y que la licencia `bilge-community-1.0` impone obligaciones de atribucion y nomenclatura para cualquier redistribucion o producto derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (attention no causal, `llama.attention.causal = false`), con mean pooling y salida L2-normalizada |
| Parametros totales | 1.268.058.144 (~1,27 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada (el GGUF declara un maximo de 131072, pero el modelo fue entrenado para 8192) |
| Tipos de cuantizacion | F16 (sin cuantizar; pesos BF16 originales almacenados como F16). No se publican variantes Q4/Q5/Q8 en este repo |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (basada en Apache-2.0 con terminos adicionales de nomenclatura, atribucion, no endorsement y uso aceptable) |
| Formato de pesos | GGUF (un unico archivo F16, 2,37 GiB) |
| Dimension de embedding | 2048 |
| Pooling | Mean pooling (`llama.pooling_type = 1`) |
| Normalizacion de salida | L2 normalizada |
| Tamano del repo | 2,5 GB |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo base `Bilge-embedding-1B` es un transformer bidireccional de tipo encoder, disenado especificamente para generar representaciones densas de frases. A diferencia de los modelos generativos, emplea atencion no causal (bidireccional), mean pooling sobre la secuencia y normalizacion L2 de la salida, lo que lo hace adecuado para similitud coseno. La dimension de embedding es de 2048 y la ventana de entrada de 8192 tokens, segun los metadatos del GGUF y la model card.

La conversion a GGUF se realizo con `llama.cpp` v1.2.0 mediante `convert_hf_to_gguf.py`, sin cuantizacion: los pesos BF16 del lanzamiento original se almacenan como F16. El autor documenta que fue necesario aplicar dos correcciones al conversor estandar (un buffer RoPE en cache que no se podia mapear y una entrada de pooling ausente) y que el script corregido se incluye en `scripts/`. La verificacion se realizo comparando los valores de similitud publicados en la model card original (recuperacion, clasificacion, clustering, similitud semantica y recuperacion juridica), con una desviacion maxima de 0,0014 al servir el modelo con Ollama 0.40.24 sobre una RTX 5080.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es instruction-aware: requiere anteponer una instruccion en turco con la forma `Yönerge: ...\nSorgu: ` para tareas de recuperacion, similitud semantica, clasificacion y clustering, mientras que los documentos indexados no llevan instruccion.

## Capacidades

- Generacion de embeddings densos de 2048 dimensiones, normalizados L2, para similitud coseno.
- Recuperacion de informacion (retrieval) en turco e ingles mediante instrucciones especificas para la consulta.
- Similitud semantica y NLI (inferencia de lenguaje natural) con instruccion simetrica en ambos lados.
- Clasificacion de texto por similitud con etiquetas o prototipos.
- Clustering de documentos o frases mediante agrupacion de embeddings.
- RAG (retrieval-augmented generation): indexacion de documentos y recuperacion de pasajes relevantes.
- Soporte de instrucciones en turco con el formato `Yönerge: ...\nSorgu: `; el modelo distingue entre consulta y documento.
- Capacidad multilingue limitada a turco e ingles.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- RAG sobre documentacion en turco: indexar un corpus de documentos (sin instruccion) y recuperar pasajes relevantes ante consultas con la instruccion de retrieval, usando la ventana de 8192 tokens para fragmentos largos. Es adecuado por su entrenamiento especifico en turco y su dimension de 2048, que equilibra calidad y coste de almacenamiento.
- Busqueda semantica en bases de conocimiento juridicas o administrativas: la model card original reporta evaluacion en recuperacion juridica; el modelo puede usarse para localizar articulos o normativa relevante ante consultas en lenguaje natural en turco.
- Clasificacion de tickets o correos: generar embeddings de cada mensaje con la instruccion de clasificacion y asignar la categoria mas cercana por similitud coseno con prototipos, sin necesidad de reentrenar un clasificador.
- Deduplicacion y clustering de articulos o noticias: agrupar documentos por tema mediante clustering sobre los embeddings generados con la instruccion de clustering, util en agregadores de contenido turco.
- Sistemas de recomendacion de contenido: calcular similitud entre items y consultas de usuario en tiempo real, aprovechando que el modelo cabe en GPU de consumo y puede servirse con Ollama o llama.cpp.
- Moderacion y deteccion de duplicados en foros: comparar mensajes nuevos contra una base de mensajes previos para detectar repeticiones o contenido ya respondido, con baja latencia en CPU o GPU modesta.
- Evaluacion de similitud entre respuestas de modelos: usar el modelo como juez de similitud semantica en pipelines de evaluacion de LLMs en turco, con la instruccion de similitud semantica en ambos lados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion remite a la model card del modelo original `BILGEM-AI/Bilge-embedding-1B` para los resultados del benchmark TR-TEB, pero dichos numeros no se incluyen en la informacion proporcionada. El unico dato de rendimiento disponible es la verificacion de fidelidad: desviacion maxima de 0,0014 respecto a los valores de similitud publicados en la model card original, medida con Ollama 0.40.24 sobre una RTX 5080.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en F16 (el archivo pesa 2,37 GiB), mas overhead de contexto para entradas de hasta 8192 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor verifico el modelo en una RTX 5080. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: Ollama (via Modelfile incluido o `ollama pull hf.co/drokok/drokok07-bilge-yoruk-ai-embedding-GGUF:F16`), llama.cpp (`llama-embedding`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor advierte que, si se usa Ollama sin Modelfile, el contexto se dimensiona al maximo del GGUF (131072 tokens) en lugar de los 8192 entrenados, lo que incrementa el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| drokok07-bilge-yoruk-ai-embedding-GGUF (este) | ~1,27 B | 8192 | tr, en | bilge-community-1.0 | GGUF F16 | Hugging Face (conversion comunitaria) |
| BILGEM-AI/Bilge-embedding-1B | ~1,27 B | 8192 | tr, en | bilge-community-1.0 | safetensors (BF16) | Hugging Face (oficial) |
| Otros modelos de embeddings turcos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable en la informacion disponible es el modelo original `BILGEM-AI/Bilge-embedding-1B`, del que esta publicacion es una conversion a GGUF. No se dispone de datos sobre otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta creada, respaldada ni soportada por TÜBİTAK BİLGEM; el autor lo indica explicitamente.
- Licencia restrictiva: `bilge-community-1.0` exige mostrar "Built with Bilge" con enlace a https://bilge.gov.tr/license en cualquier redistribucion o producto que use el modelo, y nombrar los derivados con su propio nombre primero.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Ventana efectiva de 8192 tokens: aunque el GGUF declara 131072, el modelo fue entrenado para 8192; usar contextos mayores puede degradar la calidad y consumir memoria innecesaria.
- Riesgo de sesgos: no se documentan analisis de sesgo en la informacion disponible; al ser un modelo entrenado principalmente en turco, puede reflejar sesgos del corpus turco.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni invocar herramientas; su unica funcion es producir embeddings.
- Requiere instrucciones especificas en turco para tareas asimetricas (retrieval); omitirlas o usar el formato incorrecto puede degradar la recuperacion.
- Sin variantes cuantizadas publicadas en este repo: solo existe F16, lo que limita el ahorro de memoria en entornos muy restringidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/drokok/drokok07-bilge-yoruk-ai-embedding-GGUF
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/blob/main/LICENSE
- Pagina de licencia Bilge: https://bilge.gov.tr/license
- Repositorio llama.cpp (herramienta de conversion y ejecucion): no se proporciona enlace en la informacion disponible
- Ollama (runtime de despliegue): no se proporciona enlace en la informacion disponible
