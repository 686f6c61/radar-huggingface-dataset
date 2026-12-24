# kkalyfo/geopres-1m-mdenseon-128

## Resumen

`kkalyfo/geopres-1m-mdenseon-128` no es un modelo generativo, sino una matriz de proyección lineal de 128 x 768 entrenada con el método GeoPres para reducir la dimensionalidad de los embeddings producidos por el backbone `lightonai/mDenseOn` (768 dimensiones) a 128 dimensiones, preservando las distancias euclídeas por pares. La publica el autor kkalyfo y se distribuye a través de la librería `geopres`, con un tamaño de repositorio de 0,0 GB porque el backbone no se incluye: solo se almacena la matriz de proyección.

El problema que resuelve es el coste de almacenamiento y de búsqueda vectorial cuando se trabaja con embeddings de 768 dimensiones: aplicar una única multiplicación de matrices reduce el vector a 128 dimensiones y, según el autor, conserva la geometría relativa de los embeddings. Es relevante ahora porque la reducción post-hoc de dimensionalidad se está adoptando en pipelines RAG y de búsqueda semántica para abaratar índices vectoriales, y esta ficha documenta una variante concreta asociada al artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

La ficha se basa en la model card y en los metadatos de Hugging Face, que son muy escasos: no hay pipeline declarado, ni licencia, ni idiomas, ni descargas, ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 128 x 768); el backbone `lightonai/mDenseOn` está congelado y no se incluye |
| Parametros totales | 98.304 (128 x 768 entradas en la matriz de proyección; no disponible el número de parámetros del backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone `lightonai/mDenseOn`, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (se carga mediante `geopres`; no se especifica si es safetensors u otro formato) |

## Arquitectura y entrenamiento

La pieza publicada es un mapa lineal `W` de dimensión 128 x 768 entrenado con GeoPres para preservar las distancias euclídeas por pares entre los embeddings de `lightonai/mDenseOn`. El backbone está congelado: la inferencia sobre la proyección se reduce a una multiplicación de matrices, y el modelo solo transforma vectores ya calculados. La model card describe dos modos de uso: `GeoPres.from_pretrained(...).embed([...])`, que codifica texto y proyecta, y `Projection.from_pretrained(...).project(embeddings)`, que aplica únicamente la matriz sobre embeddings calculados en otro sitio (TEI, base de datos vectorial, proceso por lotes) sin descargar el backbone.

La model card advierte de que esta proyección se entrenó con 1 millón de puntos de datos en lugar de los 10 millones empleados en el artículo de referencia, por lo que no es una réplica exacta de la configuración publicada. No se detallan la composición del dataset de entrenamiento, el método de optimización ni si hubo fases de ajuste adicionales.

## Capacidades

- Reducción de dimensionalidad de embeddings: proyecta vectores de 768 dimensiones de `lightonai/mDenseOn` a 128 dimensiones.
- Preservación de distancias: el objetivo declarado de GeoPres es conservar las distancias euclídeas por pares entre embeddings.
- Aplicación independiente del backbone: `Projection.project(embeddings)` acepta un array (n, 768) y devuelve (n, 128) sin codificar texto ni descargar el modelo base.
- Integración con la librería `geopres`: carga directa con `from_pretrained` y uso en dos líneas de código.
- No es un modelo de generación de texto: no tiene capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni audio.
- Capacidades multilingües: no disponible (no se declaran idiomas).

## Casos de uso

- Compresión de índices vectoriales en producción: aplicar `Projection.project` sobre embeddings ya almacenados reduce la dimensión de 768 a 128, lo que rebaja el espacio en disco de un índice de millones de vectores y el coste de memoria durante la búsqueda, siempre que los embeddings de entrada provengan de `lightonai/mDenseOn` con el mismo pooling, normalización y prefijos que los datos de entrenamiento.
- Pipelines RAG con presupuesto de memoria ajustado: si el sistema de recuperación corre en una máquina con RAM limitada, la proyección permite cargar el índice en 128 dimensiones y mantener una huella menor por vector.
- Re-ranking o deduplicación rápida de documentos: como GeoPres preserva distancias euclídeas por pares, la proyección es adecuada para calcular similitud y detectar duplicados o documentos muy cercanos con un coste de cálculo inferior.
- Post-procesado de embeddings generados por TEI o por lotes: el modo `Projection` está pensado para escenarios donde los embeddings ya se han calculado (Text Embeddings Inference, una base de datos vectorial o un job por lotes) y solo se necesita la transformación matricial, sin volver a codificar texto.
- Evaluación comparativa de métodos de reducción de dimensionalidad: investigadores que reproducen el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" pueden usar esta proyección de 1 millón de puntos como punto de comparación frente a la configuración de 10 millones del paper y frente a alternativas como PCA.
- Prototipado de búsqueda semántica con bajo coste de descarga: al no incluir el backbone, el repositorio ocupa 0,0 GB y se puede integrar en un proyecto que ya tenga los embeddings de `lightonai/mDenseOn`, sin descargar de nuevo el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de preservación de distancias, recall en búsqueda ni comparaciones numéricas con otras técnicas de reducción de dimensionalidad.

## Requisitos de hardware

- VRAM estimada para inferencia de la proyección: despreciable; la matriz de 128 x 768 tiene 98.304 entradas, es decir, menos de 0,4 MB en float32 y unas 0,2 MB en float16.
- VRAM del backbone: no disponible en la model card; depende de `lightonai/mDenseOn`, que no se incluye en este repositorio. Con el modo `Projection` no es necesario cargarlo.
- GPU recomendadas: no aplica para la proyección; cualquier CPU o GPU puede ejecutar una multiplicación de matrices de 768 x 128. Para calcular los embeddings de entrada, la GPU necesaria vendrá determinada por el backbone.
- Cabe en cualquier GPU de consumo: sí, la proyección por sí sola no requiere GPU; el backbone no está cuantificado ni evaluado en la información disponible.
- Opciones de despliegue: librería `geopres` (`pip install geopres`), que a su vez depende de `lightonai/mDenseOn` solo cuando se usa el modo `embed`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la inferencia de la proyección es una multiplicación de matrices.

## Comparativa con modelos similares

| Aspecto | `kkalyfo/geopres-1m-mdenseon-128` | `lightonai/mDenseOn` (backbone) | PCA de 768 a 128 |
|---|---|---|---|
| Tipo | Proyección lineal post-hoc | Modelo de embeddings | Proyección lineal estadística |
| Parámetros | 98.304 en la matriz | No disponible | No disponible (se ajusta a los datos) |
| Dimensión de salida | 128 | 768 | 128 |
| Datos de entrenamiento | 1 millón de puntos | No disponible | Los del propio corpus |
| Licencia | No disponible | No disponible | No aplica |
| Preservación de distancias | Objetivo declarado de GeoPres | No aplica | Optimiza varianza explicada, no distancias |
| Disponibilidad | Hugging Face, vía `geopres` | Hugging Face | Librerías estándar (scikit-learn) |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo válido para embeddings de `lightonai/mDenseOn`. La model card exige que la entrada se haya calculado con el mismo pooling, normalización y prefijos que los datos de entrenamiento; usar embeddings de otro modelo o con otro preprocesado produce resultados sin garantía.
- Entrenado con 1 millón de puntos en lugar de los 10 millones del artículo, por lo que no equivale a la configuración publicada y puede degradar las distancias menos vistas.
- Licencia no declarada: no se puede asumir uso comercial sin confirmación del autor.
- Idiomas no declarados: se desconoce la cobertura lingüística de los datos de entrenamiento.
- Riesgo de pérdida de información al comprimir de 768 a 128 dimensiones: la preservación de distancias es un objetivo, no una garantía, y no se publican métricas que la cuantifiquen.
- Sin benchmarks, sin pipeline declarado y con 0 descargas y 0 likes en el momento de la consulta: el modelo no tiene validación externa publicada.
- No es un sustituto de un modelo de embeddings: no codifica texto por sí solo en el modo `Projection` y no ofrece capacidades generativas.
- Alucinación: no aplica en sentido estricto, pero sí existe riesgo de falsos negativos o positivos en búsqueda si la proyección distorsiona vecindades.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-mdenseon-128
- Backbone: https://huggingface.co/lightonai/mDenseOn
- Repositorio GeoPres: https://github.com/konstantinoskalyfommatos/geopres
- PyPI: https://pypi.org/project/geopres/
- Paper: https://arxiv.org/abs/2612.29450 (On Post-Hoc Dimensionality Reduction of Text Embeddings, EACL 2027)
