# kkalyfo/geopres-1m-gte-multilingual-base-256

## Resumen

`kkalyfo/geopres-1m-gte-multilingual-base-256` no es un modelo de lenguaje, sino una matriz de proyección lineal de 256 x 768 entrenada con el método GeoPres para reducir la dimensionalidad de los embeddings producidos por `Alibaba-NLP/gte-multilingual-base` (768 dimensiones) a 256 dimensiones, preservando las distancias euclídeas por pares entre vectores. Lo publica el autor kkalyfo en Hugging Face dentro de la biblioteca `geopres`, y su utilidad práctica es reducir el coste de almacenamiento y de búsqueda vectorial en sistemas de recuperación sin reentrenar el modelo base, que permanece congelado.

La proyección se ha entrenado con 1 millón de puntos de datos, frente a los 10 millones empleados en el artículo asociado, "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, EACL 2027). El uso previsto es doble: bien encodear texto y reducir en un solo paso, bien proyectar embeddings ya existentes mediante una simple multiplicación de matrices, sin descargar el backbone. El repositorio pesa 0,0 GB, lo que es coherente con un artefacto que solo contiene la matriz W y sus metadatos.

Su relevancia radica en que ofrece una alternativa de post-procesado de embeddings lista para usar en pipelines de búsqueda semántica y RAG, con una reducción de dimensionalidad de 3x (768 a 256) y sin necesidad de ajustar el modelo de embeddings subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 256 x 768) sobre embeddings congelados de un transformer; no es un modelo generativo |
| Parámetros totales | No disponible (la matriz de proyección tiene 256 x 768 = 196.608 pesos; el backbone no está incluido) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone gte-multilingual-base, no especificada en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone multilingüe, no especificados) |
| Licencia | No disponible |
| Formato de pesos | No disponible explícitamente; artefacto de la librería `geopres` (repositorio de 0,0 GB) |
| Dimensión de entrada | 768 |
| Dimensión de salida | 256 |
| Datos de entrenamiento | 1 millón de puntos (frente a 10 millones en el artículo) |
| Backbone de referencia | `Alibaba-NLP/gte-multilingual-base` (congelado, no incluido) |
| Librería | `geopres` (`pip install geopres`) |

## Arquitectura y entrenamiento

Técnicamente, el artefacto consiste en un mapa lineal `W` de 256 x 768 entrenado con GeoPres para preservar las distancias euclídeas por pares entre los embeddings del backbone `Alibaba-NLP/gte-multilingual-base`. El backbone se mantiene congelado y no se distribuye en este repositorio: la inferencia (en modo proyección) equivale a una única multiplicación de matrices sobre vectores de 768 dimensiones que ya han sido generados.

El entrenamiento utilizó 1 millón de puntos de datos, una décima parte de los 10 millones empleados en el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), lo que el propio autor señala explícitamente como una diferencia respecto al trabajo publicado. No se indica en la información disponible el esquema de agrupación (pooling), normalización ni prefijos usados durante el entrenamiento, aunque la model card advierte que los embeddings de entrada deben haberse calculado con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

## Capacidades

- Reduce embeddings de 768 a 256 dimensiones preservando distancias euclídeas por pares (objetivo declarado de GeoPres).
- Encodado y reducción en un solo paso mediante `GeoPres.from_pretrained(...)` y `model.embed(["texto"])`.
- Proyección de embeddings preexistentes mediante `Projection.from_pretrained(...)` y `projection.project(embeddings)`, sin descargar el backbone.
- Compatibilidad con lotes: acepta tensores de forma (n, 768) y devuelve (n, 256).
- No es un modelo generativo: no realiza generación de texto, razonamiento, código ni matemáticas.
- Soporte de tool calling, agentes y modo "thinking": no disponible.
- Capacidades multilingües: no disponibles como dato explícito (dependen del backbone `gte-multilingual-base`, cuyo soporte idioma no se detalla en la información proporcionada).
- Capacidad especial: reducción dimensional post-hoc de bajo coste computacional.

## Casos de uso

- Compactación de índices vectoriales: proyectar a 256 dimensiones los embeddings de un corpus indexado en un motor como FAISS, Qdrant o Milvus, lo que reduce el espacio de almacenamiento y el coste de memoria de la búsqueda aproximadamente a un tercio respecto a los 768 originales.
- Pipelines RAG con embeddings ya calculados: si el corpus ya está embedido con `gte-multilingual-base` (por TEI, un job por lotes o un vector store), aplicar `Projection.project(...)` sobre los vectores existentes sin reencodear el texto ni descargar el backbone.
- Búsqueda semántica a escala en entornos con memoria limitada: usar la proyección para desplegar búsqueda vectorial en hardware modesto, dado que la inferencia de la proyección es una única multiplicación de matrices.
- Deduplicación y clustering de documentos: las distancias euclídeas preservadas permiten agrupar o detectar duplicados en el espacio de 256 dimensiones con mayor eficiencia que en el original.
- Evaluación experimental de métodos de reducción: como artefacto de referencia para reproducir o comparar el método GeoPres en un tamaño de entrenamiento reducido (1M frente a 10M).
- Clasificadores posteriores sobre embeddings: servir de etapa de preprocesado para modelos ligeros (regresión logística, k-NN) que consumen representaciones de menor dimensión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas cuantitativas (por ejemplo, correlación de distancias, recall@k o degradación frente al espacio original de 768 dimensiones) para esta proyección concreta.

## Requisitos de hardware

- VRAM estimada para inferencia (solo proyección): despreciable. La matriz W tiene 256 x 768 = 196.608 pesos, del orden de menos de 1 MB en fp32, por lo que funciona en CPU sin problema.
- VRAM estimada si se encodifica texto: depende por completo del backbone `Alibaba-NLP/gte-multilingual-base`, no incluido en este repositorio; no se detalla en la información disponible.
- GPU recomendadas: cualquiera; para el modo proyección no se requiere GPU. Para el paso de encodado, las recomendaciones dependen del backbone, no disponible en la información.
- Cabe en GPU de consumo: sí, con margen amplio, en el modo proyección; para el encodado, depende del backbone.
- Opciones de despliegue: librería `geopres` (Python, `pip install geopres`), integrable en cualquier pipeline Python. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica, al no ser un modelo generativo).
- Latencia y throughput estimados: no disponibles; la model card solo indica que la inferencia es una multiplicación de matrices.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de características detalladas de los modelos comparables en la información proporcionada. A continuación se recogen los datos objetivos disponibles de las alternativas más cercanas:

| Aspecto | geopres-1m-gte-multilingual-base-256 | Alibaba-NLP/gte-multilingual-base | Métodos clásicos de reducción (PCA, proyección aleatoria) |
|---|---|---|---|
| Tipo | Matriz de proyección lineal (post-procesado) | Modelo de embeddings (backbone) | Transformaciones matemáticas genéricas |
| Dimensión de salida | 256 | 768 | Configurable (p. ej., 256) |
| Parámetros | Matriz W de 256 x 768 (backbone aparte) | No disponible en la información | No aplica (ajuste o matriz aleatoria) |
| Longitud de contexto | No disponible | No disponible | No disponible |
| Licencia | No disponible | No disponible | Depende de la implementación |
| Objetivo declarado | Preservar distancias euclídeas por pares | Generar embeddings multilingües de alta calidad | Reducir dimensionalidad genéricamente |
| Disponibilidad | Hugging Face, librería geopres | Hugging Face | Amplia, en librerías estándar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles como dato explícito; al heredar el espacio de representación del backbone, cualquier sesgo del mismo se traslada.
- Riesgo de alucinación: no aplica en sentido estricto, ya que no genera texto; el riesgo equivalente es una distorsión de las distancias por la proyección, que no está cuantificada en la información disponible.
- Dependencia estricta del backbone: la model card advierte que la entrada debe ser embeddings de `Alibaba-NLP/gte-multilingual-base` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; usar otro backbone o distinto preprocesado invalida la proyección.
- Entrenamiento reducido: la proyección se entrenó con 1M de puntos frente a los 10M del artículo, por lo que su comportamiento puede diferir del reportado en el paper.
- Licencia no especificada: la licencia del artefacto figura como "no disponible", lo que impide confirmar las condiciones de uso comercial; conviene revisar también la licencia del backbone antes de desplegar.
- Idiomas no especificados: no se documenta el conjunto de idiomas cubiertos, aunque el backbone es multilingüe.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-24 y actualizado el mismo día; es un artefacto reciente sin adopción ni validación comunitaria observada.
- Tamaño de repositorio de 0,0 GB: el artefacto es muy ligero, pero no se detallan los formatos de serialización de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-gte-multilingual-base-256
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Artículo (arXiv:2612.29450, EACL 2027): https://arxiv.org/abs/2612.29450
- Repositorio de código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
