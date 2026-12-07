# kkalyfo/geopres-all-mpnet-base-v2-128

## Resumen

GeoPres projection es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos, autor del paquete GeoPres). No es un modelo de lenguaje autonomo, sino una matriz lineal `W` de 128 x 768 entrenada para proyectar los embeddings de 768 dimensiones de `sentence-transformers/all-mpnet-base-v2` a un espacio de 128 dimensiones preservando las distancias euclideas por pares. El backbone original queda congelado y no se incluye en el repositorio.

El problema que resuelve es el coste de almacenamiento y de busqueda en sistemas de recuperacion vectorial: reducir la dimensionalidad de los embeddings de 768 a 128 disminuye aproximadamente 6x el espacio ocupado y acelera las busquedas por similitud, manteniendo la estructura geometrica del espacio original gracias al objetivo de entrenamiento de GeoPres. La inferencia consiste en una unica multiplicacion de matrices.

El artefacto esta asociado al paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y se distribuye como libreria Python (`geopres`). Su relevancia practica esta en pipelines RAG y motores de busqueda semantica que ya usan `all-mpnet-base-v2` y quieren reducir costes sin reentrenar el encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 128 x 768) sobre embeddings congelados de `all-mpnet-base-v2` |
| Parametros totales | 98.304 (128 x 768) en la proyeccion; el backbone no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone `all-mpnet-base-v2`, 384 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los del backbone `all-mpnet-base-v2`, principalmente ingles) |
| Licencia | no disponible |
| Formato de pesos | pesos de la libreria `geopres` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal `W` de 128 x 768 entrenada con GeoPres para preservar distancias euclideas por pares entre los embeddings de `sentence-transformers/all-mpnet-base-v2`. El backbone (un transformer MPNet de 12 capas y 768 dimensiones ocultas) permanece congelado y debe descargarse por separado desde Hugging Face; el repositorio de GeoPres solo contiene la matriz de proyeccion.

No se detalla en la informacion disponible el numero de pares de entrenamiento, la composicion del dataset ni si se aplico regularizacion adicional. La innovacion tecnica es el propio metodo GeoPres: en lugar de aplicar PCA o reduccion aleatoria, optimiza la matriz para minimizar la distorsion de distancias por pares, lo que permite que la busqueda por similitud en 128 dimensiones se aproxime a la del espacio original de 768.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto de 768 a 128 dimensiones mediante una unica multiplicacion de matrices.
- Preservacion de distancias euclideas por pares, lo que mantiene la utilidad de los embeddings para busqueda por similitud y clustering.
- Dos modos de uso: `GeoPres.embed()` (codifica texto y proyecta) y `Projection.project()` (proyecta embeddings ya calculados sin descargar el backbone).
- Compatible con embeddings almacenados en bases de datos vectoriales o generados por TEI (Text Embeddings Inference).
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles de forma explicita; dependen del backbone `all-mpnet-base-v2`.

## Casos de uso

- Reduccion de costes de almacenamiento en bases de datos vectoriales: proyectar de 768 a 128 dimensiones reduce el espacio por vector aproximadamente un 83 %, lo que abarata el almacenamiento en Qdrant, Weaviate, pgvector o Milvus para corpus de millones de documentos.
- Aceleracion de busqueda por similitud: con vectores de 128 dimensiones las operaciones de distancia son mas rapidas y caben mas vectores en memoria o en cache, lo que mejora la latencia en motores de busqueda semantica.
- Pipelines RAG existentes: si el sistema ya usa `all-mpnet-base-v2`, se puede aplicar la proyeccion a los embeddings indexados y a los de consulta sin cambiar el encoder ni reindexar con otro modelo.
- Deduplicacion y clustering de documentos: al preservar distancias por pares, los embeddings reducidos siguen siendo validos para agrupar textos similares con menos memoria.
- Sistemas con restricciones de memoria en el borde (edge): un vector de 128 floats (512 bytes en float32) es viable en dispositivos con poca RAM para busqueda local de similitud.
- Migracion progresiva de infraestructura: `Projection.project()` permite proyectar embeddings ya almacenados sin volver a codificar el corpus, lo que facilita la transicion sin recalcular todo el indice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la proyeccion: practicamente nula; la matriz de 128 x 768 ocupa menos de 1 MB en float32.
- VRAM para el backbone (si se usa `GeoPres.embed()`): `all-mpnet-base-v2` requiere aproximadamente 1-2 GB en fp32 y menos de 1 GB en fp16; cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- Si solo se usa `Projection.project()`, no se descarga ni ejecuta el backbone: basta con CPU y la matriz.
- Opciones de despliegue: paquete `geopres` (PyPI), integrable en pipelines de Python; el backbone puede servirse con TEI, sentence-transformers o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una multiplicacion de matrices, la proyeccion es de orden O(n x 768 x 128) por lote.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPres all-mpnet-base-v2-128 | Proyeccion lineal sobre embeddings | 128 | no disponible | no disponible | Hugging Face + PyPI |
| PCA post-hoc sobre all-mpnet-base-v2 | Reduccion lineal clasica | configurable | heredado | depende del backbone | implementacion propia |
| all-mpnet-base-v2 (sin reducir) | Encoder de frases | 768 | 384 tokens | MIT/Apache (segun model card del backbone) | Hugging Face |
| Matryoshka Embeddings (p. ej. nomic-embed-text) | Entrenamiento con dimensiones anidadas | 64-768 | 8192 tokens | Apache 2.0 | Hugging Face |

La ventaja de GeoPres frente a PCA es que optimiza explicitamente la preservacion de distancias por pares; frente a Matryoshka, no requiere reentrenar el encoder, pero depende de un backbone fijo y de menor contexto.

## Limitaciones y advertencias

- La entrada debe ser exactamente `sentence-transformers/all-mpnet-base-v2` con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; embeddings de otro modelo o con otra configuracion produciran resultados incorrectos.
- No es un modelo generativo: no responde preguntas ni produce texto, solo transforma vectores.
- La licencia no esta declarada en la informacion disponible; conviene verificar los terminos antes de uso comercial.
- El backbone `all-mpnet-base-v2` esta orientado principalmente al ingles y tiene un limite de contexto de 384 tokens, lo que restringe la longitud de los textos codificables.
- La reduccion a 128 dimensiones introduce cierta perdida de informacion; aunque GeoPres minimiza la distorsion de distancias, no es una proyeccion sin perdida.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero los errores en la recuperacion derivados de la perdida de dimensionalidad pueden propagarse a sistemas RAG.
- El repositorio tiene 0.0 GB y solo 57 descargas en el momento de la consulta, lo que indica un artefacto de investigacion con poca validacion externa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-128
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Repositorio de codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
