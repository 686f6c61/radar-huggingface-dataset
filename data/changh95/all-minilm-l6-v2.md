# changh95/all-MiniLM-L6-v2

## Resumen

all-MiniLM-L6-v2 es un modelo de embeddings de frases ampliamente utilizado, desarrollado originalmente por los autores de sentence-transformers sobre la base MiniLM de Microsoft. Convierte frases y parrafos cortos en vectores densos de 384 dimensiones, pensados para busqueda semantica, clustering, deteccion de duplicados y similitud entre textos. Su tamano reducido (22,7 millones de parametros) y su baja latencia lo han convertido en una referencia de facto para pipelines de recuperacion en produccion.

La ficha que nos ocupa, sin embargo, no es el modelo original: es un port de terceros publicado por el usuario changh95 para ejecutarse sobre hardware Tenstorrent p150. Los pesos son identicos a los del repositorio oficial de sentence-transformers (commit `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`), sin modificaciones, pero el paquete incluye un servidor HTTP propio y kernels compilados para el acelerador Tensix, de modo que el encoder completo se ejecuta como un unico megakernel sobre la malla de 12 x 10 nucleos.

El interes de esta publicacion es, por tanto, de infraestructura mas que de modelado: demuestra como servir un encoder BERT de 6 capas en un acelerador no convencional manteniendo la interfaz de embeddings de OpenAI, con soporte para lotes de 1 a 32 textos y longitudes de hasta 256 tokens sin recompilar. No aporta mejoras de calidad sobre el modelo original; es una via de despliegue alternativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM), 6 capas |
| Parametros totales | 22,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 word pieces (truncado por defecto a la derecha) |
| Tipos de cuantizacion | no disponible (los pesos se usan sin cuantizar en el dispositivo) |
| Idiomas soportados | no disponibles (tokenizador WordPiece uncased, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (descargados del repo original; unos 100 MB en disco) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder BERT de 6 capas con tamano oculto 384 y 12 cabezas de atencion, entrenado por los autores de sentence-transformers sobre MiniLM de Microsoft. El pipeline de inferencia aplica tokenizacion WordPiece sin distincion de mayusculas, pooling de media sobre los tokens (incluyendo `[CLS]` y `[SEP]`) y normalizacion L2 del vector resultante, replicando exactamente el comportamiento de `SentenceTransformer.encode`. Los detalles de entrenamiento (composicion del dataset, numero de pares, objetivos de contrastive learning) no se recogen en esta model card y deben consultarse en la ficha del modelo original.

La innovacion de este port es de ejecucion: todo el encoder (LayerNorm de embeddings, las 6 capas y las sumas de pooling) se ejecuta como un megakernel unico sobre la malla Tensix de 12 x 10 del p150, con los pesos residentes en la SRAM de los nucleos entre peticiones. Existen dos variantes de programa compiladas, seleccionadas segun el tamano del lanzamiento, de forma que cualquier lote entre 1 y 32 textos y cualquier longitud corren sin recompilar. La tokenizacion, la busqueda en la tabla de embeddings y la division y normalizacion finales se ejecutan en la CPU host. El servidor agrupa peticiones concurrentes en lanzamientos compartidos sobre el dispositivo.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en 384 dimensiones, con norma unitaria por defecto.
- Similitud semantica entre textos mediante el endpoint `/similarity`, que puntua una lista de objetivos contra una fuente.
- Busqueda semantica y recuperacion aumentada por generacion (RAG) sobre corpus de documentos.
- Clustering y deteccion de duplicados a partir de los vectores normalizados.
- Pooling configurable: media (el de entrenamiento), `cls`, `max` o `none` (un vector por token).
- Control de truncado (`right`, `left`, `error`) y longitud maxima ajustable entre 2 y 256 tokens.
- API compatible con embeddings de OpenAI en `/v1/embeddings`, con `encoding_format` float o base64 y cliente Python oficial funcional.
- Endpoints auxiliares de salud (`/health`), informacion del motor (`/info`) y listado de modelos (`/v1/models`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un encoder.

## Casos de uso

- Busqueda semantica en produccion: indexar un corpus documental con los vectores de 384 dimensiones y recuperar los pasajes mas cercanos a una consulta; el modelo es adecuado por su baja latencia y su calidad consolidada en tareas de retrieval.
- Recuperacion aumentada por generacion: generar embeddings de los fragmentos de una base de conocimiento y de la pregunta del usuario para alimentar el contexto de un LLM, aprovechando el endpoint compatible con OpenAI para integrarlo en frameworks existentes.
- Deteccion de duplicados y near-duplicates: comparar pares de textos por similitud coseno gracias a la normalizacion L2 por defecto, util en moderacion de contenido o deduplicacion de tickets.
- Clustering de documentos: agrupar noticias, resenas o incidencias por tematica a partir de los vectores, con pooling de media y lotes de hasta 32 textos por lanzamiento.
- Clasificacion y enrutado por similitud: asignar consultas de atencion al cliente a la categoria o al agente adecuado comparandolas contra frases de referencia etiquetadas.
- Despliegue en hardware Tenstorrent: servir embeddings en un p150 mediante `tt serve changh95/all-MiniLM-L6-v2`, con los pesos residentes en SRAM y sin recompilar kernels entre peticiones de distinto tamano.
- Prototipado de sistemas de recomendacion basados en contenido: vectorizar descripciones de productos y calcular afinidades por similitud semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MTEB, STS) ni cifras de latencia o throughput del dispositivo; solo indica que el coste es proporcional al numero de tokens y que el servidor devuelve `timing_ms` con el desglose de tokenizacion, dispositivo y total en cada peticion.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent p150 (malla `P150`); no se contempla ejecucion en GPU convencional a traves de este paquete.
- Espacio en disco: unos 100 MB para los pesos, que se descargan una sola vez a la cache de Hugging Face y no van incluidos en la imagen del contenedor.
- Dependencias: CLI de Tenstorrent (`uv tool install tenstorrent`) y Docker; alternativa sin CLI mediante `tt-model serve`.
- VRAM estimada: no aplica; los pesos residen en la SRAM de los nucleos Tensix del p150.
- Arranque: la primera ejecucion compila los kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Despliegue: servidor HTTP propio en el puerto 20000 (o el siguiente libre), con API de embeddings compatible con OpenAI; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo expone metricas por peticion pero no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del vector | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| changh95/all-MiniLM-L6-v2 (este port) | 22,7 M | 384 | 256 tokens | Apache 2.0 | Solo Tenstorrent p150 |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 384 | 256 tokens | Apache 2.0 | CPU y GPU convencionales |
| Otros encoders de la familia MiniLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es con el modelo original: mismos pesos, misma dimension y misma licencia, pero distinto soporte hardware. El port de changh95 solo es util si se dispone de un p150; en cualquier otro caso, el repositorio oficial de sentence-transformers es la opcion practica.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por los autores de sentence-transformers, Hugging Face ni Microsoft; la responsabilidad de validacion recae en quien lo despliega.
- El modelo esta pensado para textos en ingles (tokenizador uncased de MiniLM); el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Truncado a 256 tokens: los textos mas largos pierden informacion salvo que se use `truncate: left` o se rechacen con `truncate: error`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no debe usarse como sustituto de un LLM en tareas de chat.
- El servidor expone una API propia en el puerto 20000, no una API de chat compatible con OpenAI; solo el endpoint `/v1/embeddings` sigue ese formato.
- Dependencia estricta de hardware Tenstorrent p150 y de Docker; la primera compilacion de kernels tarda varios minutos y complica el escalado elastico.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin senales de adopcion ni mantenimiento por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion del modelo original y revisar los terminos del software de Tenstorrent asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo MiniLM original de Microsoft: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Codigo oficial de sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
