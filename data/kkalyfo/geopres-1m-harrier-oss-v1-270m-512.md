# kkalyfo/geopres-1m-harrier-oss-v1-270m-512

## Resumen
Proyección lineal post-hoc publicada en Hugging Face por el usuario kkalyfo (autor del proyecto GeoPres) que reduce de 640 a 512 dimensiones los embeddings generados por el backbone congelado `microsoft/harrier-oss-v1-270m`. No es un modelo de lenguaje independiente, sino una matriz `W` de tamaño 512 x 640 entrenada para preservar distancias euclídeas por pares entre los embeddings originales, es decir, para mantener la geometría del espacio de representación tras comprimirlo.

La técnica subyacente se describe en el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, aceptado en EACL 2027) y se implementa en la librería `geopres`, disponible en PyPI. Es relevante para desarrolladores que gestionan índices vectoriales a gran escala, porque reduce el coste de almacenamiento y el tiempo de búsqueda aproximadamente un 20 % en dimensiones sin reentrenar el codificador.

La ficha corresponde a la variante entrenada con 1 millón de puntos de datos, no los 10 millones usados en el artículo original, lo que el autor advierte explícitamente en la model card. El repositorio tiene actualmente 0 descargas y 0 likes, y su tamaño es de 0,0 GB en los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal post-hoc (matriz densa 512 x 640) sobre embeddings congelados de `microsoft/harrier-oss-v1-270m` |
| Parametros totales | No aplica como modelo de lenguaje; la matriz contiene 327.680 pesos (512 x 640) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el backbone no se incluye en este repositorio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible en los metadatos del repositorio |

## Arquitectura y entrenamiento
El componente entrenado es una única transformación lineal `W` de 512 x 640 que asigna embeddings de dimensión 640 producidos por `microsoft/harrier-oss-v1-270m` a un espacio comprimido de 512 dimensiones. El objetivo de entrenamiento es preservar las distancias euclídeas por pares entre muestras, no reconstruir los vectores originales; se trata por tanto de una reducción dimensional geométricamente fiel. El backbone permanece congelado y no forma parte del repositorio: la inferencia se reduce a una única multiplicación matricial.

El dataset de entrenamiento consistió en 1 millón de puntos, frente a los 10 millones empleados en la publicación original. Según la model card, el autor no documenta en el repositorio la composición del corpus, la función de pérdida exacta, el esquema de normalización previo ni hiperparámetros de optimización más allá de la referencia a la técnica GeoPres y a su implementación pública en GitHub. Para reproducir la geometría del entrenamiento, los embeddings de entrada deben calcularse con el mismo pooling, normalización y prefijos que se usaron durante el entrenamiento de la proyección, según se indica en la model card.

## Capacidades
- Reducción de dimensionalidad de embeddings de texto: transforma vectores de 640 a 512 dimensiones.
- Preservación de distancias euclídeas por pares, útil para búsqueda por similitud y agrupamiento.
- Dos modos de uso: `GeoPres` (codifica texto con el backbone y proyecta el resultado) y `Projection` (proyecta embeddings ya calculados sin descargar el backbone).
- Integración con pipelines externos: acepta matrices `(n, 640)` producidas por TEI, una base de datos vectorial o un trabajo por lotes.
- Inferencia de una sola multiplicación matricial, sin lógica de atención ni gestión de secuencias.
- No incorpora generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso
- Compresión de índices vectoriales en producción: aplicar `Projection.project` sobre embeddings ya almacenados o recién generados reduce un 20 % las dimensiones y, con ello, el espacio en disco y la memoria del índice, además de abaratar la distancia lucrativa del vecino más cercano al ser un producto matricial de 512 x 640.
- Servicio de recuperación semántica con TEI: en lugar de servir el modelo de 640 dimensiones, se encadena el backbone `harrier-oss-v1-270m` con esta proyección y se mantiene la geometría relativa entre documentos para el reordenamiento por similitud.
- Deduplicación y agrupamiento de corpus grandes: la preservación de distancias euclídeas por pares permite aplicar clustering (por ejemplo k-means o HDBSCAN) sobre los 512 dims con menos coste de memoria por hogar de documentos.
- Sistemas RAG con memoria limitada en GPU: los 512 dims reducen el tamaño de la caché de embeddings en memoria y pueden ejecutarse junto al backbone en una GPU de consumo sin reentrenar ningún componente.
- Evaluación de deriva de embeddings entre versiones del backbone: se puede proyectar los embeddings a un espacio común y medir cambios de geometría sin comparar directamente el backbone original, siempre que el pooling y la normalización sean idénticos.
- Experimentación académica en reducción dimensional: la matriz y la fórmula del artículo permiten reproducir experimentos de compresión post-hoc con un millón de puntos y comparar el efecto de la cantidad de datos de entrenamiento frente a los 10 millones del artículo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica en la model card que la proyección se entrenó con 1 millón de puntos en lugar de los 10 millones usados en el artículo. No se documenta ningún valor de retención de precisión (recall@k, correlación de distancias, etc.) para esta variante concreta.

## Requisitos de hardware
- El repositorio de la proyección pesa 0,0 GB en los metadatos publicados y solo contiene la matriz 512 x 640 (327.680 pesos); cabe en cualquier dispositivo, incluido CPU.
- La matriz se usa como multiplicación matricial de una sola capa: no requiere GPU, aunque para conjuntos grandes de cientos de miles de embeddings conviene una GPU o un tensor de BLAS en CPU.
- Si se usa el modo `GeoPres` completo, los requisitos vienen determinados por el backbone `microsoft/harrier-oss-v1-270m`, cuyos requisitos no se detallan en la información disponible.
- Opciones de despliegue: la librería `geopres` (modo `GeoPres` o `Projection`) mediante `pip install geopres`. No consta implementación nativa para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| `kkalyfo/geopres-1m-harrier-oss-v1-270m-512` | Proyección lineal post-hoc | 512 | No disponible | No disponible |
| `microsoft/harrier-oss-v1-270m` (backbone original) | Modelo de embeddings completo | No disponible en esta ficha | No disponible | No disponible |
| PCA como reducción post-hoc | Método estadístico clásico | 512 (arbitrario) | No aplica | Implementado en scikit-learn |
| Reducción aleatoria (Johnson-Lindenstrauss) | Método estadístico | 512 (arbitrario) | No aplica | Implementado en scikit-learn |

No se han identificado modelos de proyección GeoPres alternativos específicos con los que comparar. Los métodos estadísticos (PCA, proyección aleatoria) son alternativas generales, pero no son modelos entrenados sobre el backbone concreto ni buscan preservar distancias por pares con una matriz optimizada.

## Limitaciones y advertencias
- Solo es válida para embeddings de `microsoft/harrier-oss-v1-270m`; aplicar la matriz a salidas de otro modelo invalida la preservación de distancias.
- Los embeddings de entrada deben calcularse con el mismo pooling, normalización y prefijos que el entrenamiento; la model card lo advierte explícitamente.
- Variante entrenada con 1 millón de puntos, no con los 10 millones del artículo: el rendimiento en retención de precisión puede diferir y no se publican métricas de esta variante.
- No hay información de licencia en el repositorio, por lo que no se recomienda uso comercial sin consultar al autor.
- La compresión de 640 a 512 dimensiones introduce inevitablemente una pérdida de información; no se cuantifica en la información disponible.
- Riesgo de sesgo y alucinación: el componente no genera texto, pero cualquier sesgo del backbone original se traslada a la geometría proyectada.
- Ningún dato de contexto, idiomas o cuantización está publicado, lo que limita la evaluación de integración en pipelines existentes.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-270m-512
- Backbone congelado: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Artículo: https://arxiv.org/abs/2612.29450
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
