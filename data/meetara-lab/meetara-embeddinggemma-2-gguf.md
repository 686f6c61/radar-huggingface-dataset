# meetara-lab/meetara-embeddinggemma-2-gguf

## Resumen

meeTARA EmbeddingGemma 2 GGUF es un empaquetado en formato GGUF del modelo de embeddings google/embeddinggemma-2, publicado por meetara-lab. No es un modelo de chat ni de generacion de texto, sino un modelo de recuperacion (retrieval) que proyecta texto, imagenes, video y audio a un espacio vectorial compartido de 768 dimensiones. El modelo base de Google DeepMind tiene 740M de parametros en su configuracion multimodal completa y una ventana de entrada de 8K tokens; los pesos presentes en este repositorio suman 271.002.648 parametros, correspondientes al backbone de texto y la cabeza de embedding.

El repositorio contiene dos ficheros Q8_0 sin modificar procedentes de la conversion oficial de ggml-org: un GGUF de texto (310 MB) y un proyector multimodal separado (555 MB). Es relevante para desarrolladores que quieran desplegar recuperacion semantica local con llama.cpp, ya que permite integrar embeddings multilingues y multimodales en pipelines RAG sin depender de APIs externas. El autor no ha realizado conversion ni fine-tuning propios: el valor anadido es el renombrado y la distribucion bajo el paraguas meeTARA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (backbone de texto mas cabeza de embedding); proyector multimodal separado para imagen, audio y video |
| Parametros totales | 271.002.648 en este repositorio (backbone de texto); 740M en la configuracion multimodal completa del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada |
| Tipos de cuantizacion | Q8_0 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponibles (el modelo base se describe como multilingue) |
| Licencia | gemma (metadatos del Hub); la model card declara Apache-2.0 para el empaquetado y atribuye los pesos a Google DeepMind |
| Formato de pesos | GGUF (texto: 310 MB; proyector multimodal: 555 MB) |

## Arquitectura y entrenamiento

El modelo base es un modelo de embeddings transformer con una cabeza que produce vectores de 768 dimensiones en un espacio de recuperacion compartido entre modalidades. La version multimodal completa, de 740M de parametros, incorpora un proyector que alinea imagen, audio y video con el espacio de texto. En este repositorio solo se distribuye el backbone de texto (271M parametros) y, de forma opcional, el proyector multimodal en un GGUF independiente (`mmproj`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica explicitamente que los ficheros son Q8_0 sin modificar procedentes de la conversion oficial de ggml-org y que este repositorio no ha convertido ni ajustado los pesos. La innovacion practica del empaquetado es la separacion entre backbone de texto y proyector multimodal, que permite usar el modelo en modo solo texto sin cargar los 555 MB adicionales.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda asimetrica (query/document).
- Formato de tarea asimetrica documentado: `task: search result | query: {query}` para consultas y `title: {title} | text: {content}` para documentos (con `title: none` si no hay titulo).
- Soporte multimodal opcional (imagen, audio y video) mediante el proyector `mmproj`, sujeto a que el runtime de llama.cpp soporte el proyector y la modalidad.
- Reduccion de dimensiones de 768 a 512, 256 o 128 con re-normalizacion L2 posterior, validando la calidad de recuperacion en la dimension elegida.
- Compatibilidad con la API de SentenceTransformers del modelo base mediante `prompt_name="SearchQuery"` y `prompt_name="Document"`.
- No genera respuestas: es exclusivamente un modelo de extraccion de caracteristicas (`feature-extraction`).
- No incluye base de datos vectorial ni gestor de indices.

## Casos de uso

- RAG local en aplicaciones de escritorio: embeber documentos aprobados y turnos previos de conversacion, almacenar los vectores en un indice local y recuperar pasajes relevantes para pasarlos a un modelo de chat separado. El tamano de 310 MB en Q8_0 lo hace viable en equipos sin GPU dedicada.
- Busqueda semantica multilingue en corpus internos: usar el formato asimetrico query/document para indexar articulos, manuales o tickets y recuperar por significado en lugar de por coincidencia exacta de palabras.
- Recuperacion multimodal en archivos de medios: con el proyector `mmproj` cargado, indexar imagenes, audio y video junto a texto en el mismo espacio de 768 dimensiones y consultar con texto o con otra modalidad.
- Deduplicacion y agrupacion de documentos: generar embeddings de un lote de documentos y calcular similitud coseno para detectar duplicados o clusterizar contenido antes de ingerirlo en un pipeline de datos.
- Filtrado previo en pipelines de atencion al cliente: recuperar las entradas de base de conocimiento mas relevantes para una consulta antes de invocar un modelo generativo, reduciendo el contexto enviado y el coste por consulta.
- Recomendacion de contenido relacionado: indexar un catalogo de articulos o productos y recuperar los vecinos mas cercanos de un elemento dado para construir secciones de "contenido relacionado".
- Evaluacion de calidad de recuperacion en investigacion: usar el modelo como baseline reproducible en experimentos de retrieval con dimensiones reducidas (512, 256, 128) y medir la degradacion de recall.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 0,3 GB para el backbone de texto y unos 0,9 GB en total si se carga el proyector multimodal.
- Cabe en cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y tambien en CPU.
- GPU de datacenter (A100, H100) sobredimensionadas para este tamano; utiles solo en escenarios de indexacion masiva por lotes.
- Opciones de despliegue: llama.cpp con una build reciente que reconozca la arquitectura `gemma-embedding2`. La revision de llama.cpp incluida en meeTARA (build 9744) no reconoce esta arquitectura en su conversor/cuantizador, por lo que no se pueden generar nuevas cuantizaciones con esa build.
- Latencia y throughput estimados: no disponibles.
- El proyector multimodal no es necesario para recuperacion solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meeTARA EmbeddingGemma 2 GGUF | 271M (backbone de texto); 740M multimodal en el base | 8192 tokens | 768 (reducible a 512/256/128) | gemma / Apache-2.0 segun la fuente | GGUF en este repositorio |
| google/embeddinggemma-2 | 740M multimodal | 8192 tokens | 768 | gemma | Pesos originales en Hugging Face |
| ggml-org/embeddinggemma-2-GGUF | no disponible | 8192 tokens | 768 | gemma | GGUF oficial del que proceden estos ficheros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo devuelve vectores.
- La model card declara Apache-2.0 para el empaquetado, pero los metadatos del Hub indican licencia `gemma` y los pesos son de Google DeepMind. Conviene verificar las condiciones reales de la licencia Gemma antes de uso comercial.
- La build de llama.cpp incluida en meeTARA (build 9744) no reconoce la arquitectura `gemma-embedding2` en su conversor/cuantizador; es necesario usar una build reciente que la soporte.
- La aplicacion meeTARA todavia no crea ni consulta un indice de recuperacion con este asset; la integracion en runtime es independiente de la publicacion de los ficheros.
- El soporte multimodal depende de que el runtime de llama.cpp soporte el proyector y la modalidad concreta; no esta garantizado en todas las builds.
- Al truncar la dimension de 768 a 512, 256 o 128 hay que re-normalizar L2 y validar la calidad de recuperacion, ya que puede degradarse.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion (no aplica al no generar texto).
- El repositorio no ha convertido ni ajustado los pesos: cualquier problema del modelo base se hereda sin cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Conversion GGUF oficial: https://huggingface.co/ggml-org/embeddinggemma-2-GGUF
