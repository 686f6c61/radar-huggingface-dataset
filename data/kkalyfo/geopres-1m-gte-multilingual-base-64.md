# kkalyfo/geopres-1m-gte-multilingual-base-64

## Resumen
`kkalyfo/geopres-1m-gte-multilingual-base-64` es una matriz de proyección lineal (64 x 768) entrenada con el método GeoPres para reducir la dimensionalidad de los embeddings generados por `Alibaba-NLP/gte-multilingual-base` (768 dimensiones) a 64 dimensiones, preservando las distancias euclídeas por pares. No es un modelo de lenguaje autónomo: es un artefacto de post-procesamiento que se aplica sobre embeddings ya calculados por el backbone congelado, que no se incluye en el repositorio.

Lo publica el usuario `kkalyfo` dentro del proyecto GeoPres, asociado al artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). La ficha corresponde a una variante entrenada con 1 millón de puntos de datos, frente a los 10 millones empleados en el artículo original, lo que debe tenerse en cuenta al interpretar su calidad frente a la configuración de referencia.

Su relevancia práctica es directa: reducir de 768 a 64 dimensiones (una compresión de 12x) abarata almacenamiento en bases de datos vectoriales, acelera la búsqueda por similitud y reduce los costes de memoria, manteniendo la geometría del espacio original siempre que se aplique exactamente sobre embeddings del backbone indicado con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 64 x 768) sobre un backbone congelado (Alibaba-NLP/gte-multilingual-base) |
| Parametros totales | 49.152 pesos en la matriz de proyección (64 x 768); el backbone no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone, no especificada en la información disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en el repositorio; hereda los del backbone gte-multilingual-base, no detallados en la información proporcionada |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0,0 GB; carga mediante la librería `geopres`) |

## Arquitectura y entrenamiento
La pieza publicada es un mapa lineal `W` de dimensión 64 x 768 entrenado con GeoPres para conservar las distancias euclídeas por pares entre embeddings de `Alibaba-NLP/gte-multilingual-base`. El procedimiento es de reducción de dimensionalidad post-hoc: el backbone permanece congelado y la inferencia se reduce a una única multiplicación de matrices sobre el vector de 768 dimensiones.

El entrenamiento de esta variante concreta usó 1 millón de puntos, mientras que el artículo de referencia emplea 10 millones, según advierte el propio autor en la model card. No se detallan en la información disponible la composición del dataset, los hiperparámetros de entrenamiento ni funciones de pérdida concretas más allá del objetivo declarado de preservación de distancias. La matriz debe aplicarse a embeddings calculados con el mismo pooling, normalización y prefijos usados durante el entrenamiento; de lo contrario, la preservación de distancias no está garantizada.

## Capacidades
- Proyección de embeddings de 768 a 64 dimensiones mediante una única multiplicación de matrices, con coste computacional despreciable frente al encoding.
- Preservación de distancias euclídeas por pares entre vectores del backbone `Alibaba-NLP/gte-multilingual-base`.
- Dos modos de uso: `GeoPres.from_pretrained(...)` encoda texto y reduce en un paso, y `Projection.from_pretrained(...)` proyecta embeddings ya existentes sin descargar el backbone.
- Integrable en pipelines de embeddings generados por TEI, bases de datos vectoriales o procesos por lotes.
- No genera texto, no razona, no ejecuta tool calling ni dispone de modo de pensamiento: es exclusivamente un transformador geométrico de vectores.

## Casos de uso
- Indexación vectorial a gran escala: proyectar con `Projection.project` embeddings de 768 dimensiones a 64 antes de insertarlos en una base de datos vectorial reduce el almacenamiento unas 12x por vector y acelera la búsqueda por similitud, siempre que los vectores de consulta se proyecten con la misma matriz.
- Búsqueda semántica en memoria limitada: en despliegues donde el índice completo debe residir en RAM o en GPU, la reducción a 64 dimensiones permite multiplicar el número de documentos indexables por el mismo presupuesto de memoria.
- Re-ranking y deduplicación de documentos: la preservación de distancias euclídeas permite calcular distancias entre documentos ya vectorizados en un pipeline de re-ranking o de deduplicación sin reencodear el texto.
- Preprocesado de datasets para clustering: proyectar un corpus ya embebido con el backbone GTE a 64 dimensiones y aplicar KMeans o HNSW sobre el resultado, reduciendo el coste de las operaciones geométricas.
- Reutilización de embeddings existentes: si un sistema ya almacena vectores de `Alibaba-NLP/gte-multilingual-base`, la matriz se aplica en carga sin volver a llamar al modelo de encoding, como indica la model card para embeddings procedentes de TEI, bases vectoriales o trabajos por lotes.
- Ahorro de ancho de banda y latencia en servicios de embeddings: en arquitecturas servidor-cliente donde el índice es la parte más pesada, transmitir y almacenar vectores de 64 dimensiones reduce costes de red y disco en comparación con los 768 originales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para la proyección en sí: despreciable; la matriz de 64 x 768 ocupa una fracción de megabytes y la inferencia es una multiplicación de matrices.
- VRAM para el proceso completo: depende únicamente del backbone `Alibaba-NLP/gte-multilingual-base`, cuyos embeddings de 768 dimensiones deben calcularse antes de proyectar; no se especifican requisitos concretos en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; en la práctica, cualquier GPU que pueda ejecutar el backbone GTE o incluso CPU para la proyección aislada.
- Despliegue: la librería oficial es `geopres` (`pip install geopres`), con las clases `GeoPres` y `Projection`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; al tratarse de una única multiplicación de matrices sobre vectores de 768 dimensiones, el coste de la proyección es marginal frente al encoding del backbone.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables ni resultados de rendimiento frente a otras técnicas de reducción de dimensionalidad (PCA, truncado de dimensiones, Matryoshka).

## Limitaciones y advertencias
- Aplicabilidad estricta: la proyección solo es válida para embeddings de `Alibaba-NLP/gte-multilingual-base` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; usar otro backbone o configuración invalida la preservación de distancias.
- Variante reducida del entrenamiento: según la propia model card, esta matriz se entrenó con 1 millón de puntos en lugar de los 10 millones del artículo, por lo que su calidad puede diferir de la configuración publicada en el paper.
- Licencia no disponible: no se especifica la licencia del repositorio ni la del backbone, dato necesario antes de cualquier uso comercial en producción.
- Idiomas no declarados: el repositorio no lista idiomas soportados; las capacidades multilingües dependen íntegramente del backbone GTE, no verificadas en la información disponible.
- Compresión con pérdida: reducir de 768 a 64 dimensiones es una compresión de 12x que, aunque optimizada para conservar distancias, no es una transformación exacta; no se publican métricas de degradación en recuperación para esta variante.
- Repositorio sin actividad: 0 descargas, 0 likes y un tamaño de repo de 0,0 GB en la información proporcionada, lo que sugiere un artefacto recién creado y sin validación comunitaria.
- Sin benchmarks publicados: no hay evidencia numérica de rendimiento en tareas downstream (recuperación, clasificación, clustering) para esta proyección concreta.

## Enlaces
- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-gte-multilingual-base-64
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Artículo: https://arxiv.org/abs/2612.29450 (EACL 2027)
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
