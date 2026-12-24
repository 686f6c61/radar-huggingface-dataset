# kkalyfo/geopres-1m-mdenseon-256

## Resumen

`kkalyfo/geopres-1m-mdenseon-256` es una proyección lineal de dimensionalidad reducida (matriz `W` de 256 x 768) entrenada con la librería GeoPres para preservar distancias euclídeas por pares entre embeddings del backbone congelado `lightonai/mDenseOn` (768 dimensiones). No es un modelo generativo: es un adaptador de compresión que reduce la huella de almacenamiento y el coste de búsqueda en sistemas de recuperación vectorial.

Lo desarrolla el autor de GitHub `konstantinoskalyfommatos`, asociado al paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027, arXiv:2612.29450). La relevancia es práctica: permite pasar de 768 a 256 dimensiones (reducción del 66% en almacenamiento y coste de distancia) sin reentrenar el encoder, mediante una única multiplicación de matrices en inferencia.

La variante publicada se entrenó con 1 millón de puntos en lugar de los 10 millones usados en el paper, lo que conviene tener en cuenta al evaluar la fidelidad de preservación de distancias. El repositorio pesa 0,0 GB (solo contiene la matriz), no tiene descargas ni likes, y la licencia e idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 256 x 768) sobre embeddings congelados de `lightonai/mDenseOn` |
| Parametros totales | 196.608 (256 x 768) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; hereda la del backbone, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (depende del backbone `lightonai/mDenseOn`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (librería `geopres`, matriz W) |

## Arquitectura y entrenamiento

La arquitectura es una proyección lineal post-hoc: una matriz `W` de 256 x 768 que transforma embeddings de 768 dimensiones en vectores de 256 dimensiones. El backbone `lightonai/mDenseOn` permanece congelado y no se distribuye con este repositorio; la inferencia consiste en una única multiplicación de matrices. La entrada debe ser embeddings de `lightonai/mDenseOn` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

El entrenamiento se realizó con GeoPres, optimizando la preservación de distancias euclídeas por pares entre los embeddings originales y los proyectados. Esta variante usó 1 millón de puntos de entrenamiento frente a los 10 millones del paper de referencia. No se dispone de información sobre composición del dataset, normalización aplicada, ni sobre técnicas de regularización o validación empleadas.

## Capacidades

- Reducción de dimensionalidad de embeddings de texto de 768 a 256 dimensiones mediante una proyección lineal entrenada.
- Preservación de distancias euclídeas por pares (objetivo de entrenamiento de GeoPres), orientada a mantener la calidad de búsqueda por similitud.
- Modo de embedding completo: `GeoPres.from_pretrained(...)` descarga el backbone y proyecta en una sola llamada (`model.embed([...])`).
- Modo proyección aislada: `Projection.from_pretrained(...)` aplica únicamente la matriz sobre embeddings ya calculados (por TEI, base de datos vectorial o batch job), sin descargar el backbone.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas ni tool calling.
- No soporta agentes, multi-step reasoning, visión ni audio.
- Capacidades multilingües: no disponibles; dependen del backbone.

## Casos de uso

- Compresión de almacenamiento en bases de datos vectoriales: sustituir embeddings de 768 por 256 dimensiones reduce a un tercio el espacio de los índices (por ejemplo, HNSW o IVF) sin reentrenar el encoder, aplicando la matriz con `Projection.project`.
- Búsqueda semántica a gran escala: al reducir dimensiones, baja el coste por operación de distancia y el uso de memoria en los índices, útil en corpus con millones de fragmentos.
- Pipelines de RAG con presupuesto de memoria limitado: comprimir los embeddings almacenados permite cargar más vectores en RAM o GPU y ampliar la profundidad de recuperación.
- Re-proyección de embeddings existentes en producción: si ya se sirven embeddings de `lightonai/mDenseOn` desde TEI o un batch job, basta aplicar la matriz sin recomputar los vectores.
- Reducción de coste en transferencia y caché de vectores: pasar de 768 a 256 floats implica un 66% menos de bytes por vector en colas de mensajes, cachés o transferencias entre servicios.
- Evaluación de técnicas de reducción post-hoc: como caso de estudio reproducible para comparar proyección lineal preservadora de distancias frente a PCA o truncados agresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de recuperación (Recall@k, nDCG), de correlación de distancias (Spearman/Pearson) ni comparativas frente a PCA o MRL. La única referencia es el paper arXiv:2612.29450 (EACL 2027), cuyos resultados corresponden a la variante de 10 millones de puntos, no a esta de 1 millón.

## Requisitos de hardware

- VRAM estimada para la proyección aislada: negligible; la matriz de 256 x 768 ocupa unos 0,75 MB en float32 (0,4 MB en float16). Ejecuta en CPU sin problema.
- VRAM para el modo embedding completo: dominada por el backbone `lightonai/mDenseOn`, no declarado en la ficha; consultar su model card para el cálculo de memoria.
- GPU recomendadas: cualquier CPU o GPU para la proyección aislada; para embeddings completos, dependerá del backbone (GPU consumer como RTX 4090 o RTX 3080 suelen ser suficientes para embeddings de 768 dimensiones; A100/H100 para lotes masivos).
- Cabe en consumer GPU: sí, la proyección aislada no requiere GPU; el embedding completo depende del backbone.
- Opciones de despliegue: librería `geopres` (`pip install geopres`), integración en pipelines propios, TEI o bases de datos vectoriales para generar los embeddings previos.
- Latencia y throughput estimados: no disponibles; para la proyección aislada, latencia de una multiplicación de matrices (microsegundos por vector en CPU, mayor throughput en lotes).

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kkalyfo/geopres-1m-mdenseon-256` | Proyección lineal post-hoc | 256 | no disponible | no disponible | HF, librería geopres |
| PCA truncada sobre `lightonai/mDenseOn` | Reducción estadística | configurable (p. ej., 256) | no disponible | no disponible | Implementable con scikit-learn |
| `lightonai/mDenseOn` (backbone original) | Modelo de embeddings | 768 | no disponible | no disponible en esta ficha | HF |
| Matryoshka Representation Learning (referencia) | Embeddings con truncado nativo | configurable | no disponible | no disponible en esta ficha | Varios modelos en HF |

La diferencia principal de GeoPres frente a PCA es que optimiza explícitamente la preservación de distancias euclídeas por pares, y frente a MRL, que no requiere reentrenar el backbone. No hay datos de rendimiento publicado para esta variante concreta.

## Limitaciones y advertencias

- Es una reducción con pérdida: la proyección de 768 a 256 dimensiones no es exacta y puede degradar la calidad de recuperación; no hay métricas en la ficha para cuantificar el impacto.
- Entrenado con 1 millón de puntos en lugar de los 10 millones del paper, por lo que la preservación de distancias puede ser inferior a la reportada en el artículo.
- Solo válido para embeddings de `lightonai/mDenseOn` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; usarlo con otro backbone invalida la proyección.
- Backbone no incluido: en modo `Projection` no se descarga; en modo `GeoPres` se descarga adicionalmente y su licencia e idiomas no están declarados aquí.
- Licencia no declarada en la ficha del repositorio: riesgo legal para uso comercial hasta consultar la licencia del backbone y del código de GeoPres.
- Sin sesgos documentados en la información disponible, pero hereda los sesgos y limitaciones del backbone.
- Riesgo de alucinación no aplicable en sentido generativo, aunque puede haber falsos positivos en la recuperación por la pérdida de fidelidad de distancias.
- Estado del repositorio: 0 descargas y 0 likes; el proyecto es muy reciente (creado el 24 de diciembre de 2026) y sin validación comunitaria.
- La etiqueta `arxiv:2612.29450` corresponde a un paper aceptado en EACL 2027 según la model card; verificar disponibilidad y revisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-mdenseon-256
- Paper: https://arxiv.org/abs/2612.29450 (EACL 2027)
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Backbone congelado: https://huggingface.co/lightonai/mDenseOn
