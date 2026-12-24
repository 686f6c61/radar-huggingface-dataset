# kkalyfo/geopres-gte-multilingual-base-2

## Resumen

GeoPres projection es una matriz de proyección lineal de 2x768 entrenada con el método GeoPres para reducir las representaciones del modelo de embeddings Alibaba-NLP/gte-multilingual-base (768 dimensiones) a solo 2 dimensiones, preservando las distancias euclídeas por pares entre embeddings. Lo publica el autor de la librería geopres, kkalyfo, y forma parte del trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

No es un modelo de lenguaje sino un artefacto de reducción de dimensionalidad post-hoc: no codifica texto por sí mismo, sino que proyecta embeddings ya calculados con el backbone congelado gte-multilingual-base. Su relevancia radica en que permite llevar embeddings de 768 dimensiones a 2D con una única multiplicación matricial, para visualización o almacenamiento extremadamente compacto.

El caso de 2 dimensiones es deliberadamente extremo (pensado para visualización) y, según la model card, en este tamaño la retención en MTEB cae al 35-38% respecto al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 2 x 768) sobre embeddings congelados de Alibaba-NLP/gte-multilingual-base |
| Parametros totales | 1536 parámetros en la matriz (2 x 768); el backbone no está incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone gte-multilingual-base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en esta ficha (el backbone es multilingüe según su nombre) |
| Licencia | No disponible |
| Formato de pesos | Pesos de la librería geopres; repo de 0.0 GB (solo la matriz) |

## Arquitectura y entrenamiento

El artefacto es una proyección lineal W de forma (2 x 768) entrenada mediante el método GeoPres para preservar distancias euclídeas por pares entre embeddings del backbone Alibaba-NLP/gte-multilingual-base. El backbone se mantiene congelado y no se incluye en el repositorio.

No hay información proporcionada sobre el volumen de datos de entrenamiento, composición del dataset, ni técnicas de ajuste adicionales. La model card indica que los embeddings de entrada deben calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento. La inferencia consiste en una única multiplicación matricial.

## Capacidades

- Proyección de embeddings de 768 a 2 dimensiones preservando distancias euclídeas por pares.
- Dos modos de uso: codificar texto directamente con `GeoPres.from_pretrained(...).embed(...)` (descarga el backbone) o proyectar embeddings ya calculados con `Projection.from_pretrained(...).project(...)` sin descargar el backbone.
- Proyección post-hoc sobre embeddings procedentes de TEI, una base de datos vectorial o un job por lotes.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades de visión o audio.
- Capacidad multilingüe indirecta: depende del backbone gte-multilingual-base, cuyos idiomas no se detallan en la información disponible.

## Casos de uso

- Visualización de colecciones de documentos: proyectar embeddings de un corpus a 2D para trazar diagramas de dispersión que revelen agrupaciones temáticas o solapamientos de clústeres, aprovechando que el método preserva distancias euclídeas por pares.
- Exploración interactiva de bases vectoriales: reducir a 2D embeddings almacenados en una base de datos para crear mapas de navegación sobre los que el usuario inspeccione relaciones semánticas.
- Detección visual de duplicados y outliers: al proyectar un lote de documentos a 2D, los puntos aislados señalan contenidos atípicos y los puntos superpuestos sugieren duplicados, gracias a la preservación de distancias.
- Almacenamiento extremadamente compacto en escenarios de bajo recurso: representar cada documento con dos valores por embedding cuando el espacio de almacenamiento es crítico, aceptando la pérdida de rendimiento en MTEB (35-38% de retención).
- Integración en pipelines de análisis de datos: proyectar embeddings generados por un servidor TEI o un batch job sin descargar el backbone, usando únicamente la matriz de proyección.
- Prototipado y docencia: ilustrar conceptos de espacios vectoriales y pérdida de información al pasar de 768D a 2D con un ejemplo reproducible en pocas líneas de código (`pip install geopres`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card indica únicamente que, en 2 dimensiones, la retención en MTEB cae a aproximadamente el 35-38% respecto al modelo completo (sección 6 del paper).

## Requisitos de hardware

- La matriz de proyección (2 x 768) es mínima: puede ejecutarse en CPU sin problemas y sin requisitos de VRAM apreciables; el repo pesa 0.0 GB.
- Si se usa el modo `GeoPres` completo, el coste lo determina el backbone Alibaba-NLP/gte-multilingual-base (768 dimensiones), que sí requiere recursos equivalentes a ese modelo de embeddings.
- La proyección en sí cabe en cualquier GPU consumer o incluso en CPU; no requiere A100, H100 ni RTX 4090.
- Despliegue: mediante la librería geopres (`pip install geopres`) en Python; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; la operación es una sola multiplicación matricial por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de salida | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-gte-multilingual-base-2 | Proyección lineal sobre embeddings | 2 | 1536 (matriz) | No disponible | Hugging Face |
| Alibaba-NLP/gte-multilingual-base | Modelo de embeddings | 768 | No disponible | No disponible | Hugging Face |
| Proyección PCA post-hoc | Reducción de dimensionalidad clásica | Configurable | No aplica | No aplica | Librerías estándar |
| UMAP / t-SNE | Reducción no lineal (visualización) | 2 típicamente | No aplica | Librerías open source | Librerías estándar |

Nota: no se dispone de datos de rendimiento de estos modelos comparables en la información proporcionada; la comparativa se limita a tipo, dimensionalidad y disponibilidad.

## Limitaciones y advertencias

- La reducción a 2 dimensiones es un caso extremo orientado a visualización; la retención en MTEB cae al 35-38% del modelo completo, por lo que no es adecuada para tareas de recuperación o similitud semántica en producción.
- Los embeddings de entrada deben provenir de Alibaba-NLP/gte-multilingual-base y calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento; de lo contrario, la proyección no será válida.
- Al ser una proyección lineal, no puede recuperar información semántica perdida en la reducción.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Los idiomas soportados no están detallados; dependen del backbone.
- Repo de 0.0 GB: no incluye pesos del backbone; quien use el modo `GeoPres` deberá descargar gte-multilingual-base aparte.
- Riesgo de interpretar visualizaciones 2D como representaciones fieles: la pérdida del ~60-65% en MTEB debe tenerse en cuenta al extraer conclusiones.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-2
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper: https://arxiv.org/abs/2612.29450
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete: https://pypi.org/project/geopres/
