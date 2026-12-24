# kkalyfo/geopres-1m-harrier-oss-v1-0.6b-64

## Resumen

GeoPres es una proyección lineal (matriz `W` de 64 x 1024) entrenada sobre el modelo de embeddings `microsoft/harrier-oss-v1-0.6b` para reducir sus representaciones de 1024 a 64 dimensiones preservando distancias euclídeas entre pares. No es un modelo de lenguaje completo, sino un componente de post-procesado que se aplica a los embeddings ya calculados con el backbone congelado.

El desarrollo corresponde a la metodología GeoPres del artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y al repositorio `konstantinoskalyfommatos/geopres`. Resuelve un problema práctico de ingeniería de recuperación de información: reducir el coste de almacenamiento y de búsqueda vectorial sin degradar significativamente la estructura de distancias del espacio de embeddings original.

Es relevante porque permite mantener la calidad del modelo `harrier-oss-v1-0.6b` mientras se reduce 16 veces la dimensionalidad (de 1024 a 64), lo que abarata bases de datos vectoriales y acelera búsquedas de similitud. La advertencia principal es que esta versión concreta se entrenó con 1 millón de puntos en lugar de los 10 millones empleados en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz 64 x 1024); el backbone es `microsoft/harrier-oss-v1-0.6b` (congelado, no incluido) |
| Parametros totales | No disponible (el fichero de pesos no se detalla; la matriz de proyección sería 64 x 1024 = 65.536 entradas) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (depende del backbone `microsoft/harrier-oss-v1-0.6b`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (todo apunta a un formato de checkpoint de la librería `geopres`, sin confirmar) |

## Arquitectura y entrenamiento

El componente es una proyección lineal `W` de dimensiones 64 x 1024, entrenada con la librería GeoPres para preservar las distancias euclídeas entre pares de embeddings producidos por `microsoft/harrier-oss-v1-0.6b`. No contiene un backbone propio: la instrucción indica que el backbone se mantiene congelado y no se incluye en el repositorio, y que la inferencia consiste esencialmente en un producto matriz-vector.

El entrenamiento se realizó con 1 millón de puntos de datos, mientras que el artículo de referencia utiliza 10 millones; el autor lo indica explícitamente como nota. La función objetivo es la preservación de distancias euclídeas por pares. No se especifican datos de entrenamiento adicionales (composición del dataset, duración, tokens). El input debe ser embeddings de `microsoft/harrier-oss-v1-0.6b` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

## Capacidades

- Reducción de dimensionalidad de embeddings: transforma vectores de 1024 a 64 dimensiones mediante una sola multiplicación de matrices.
- Preservación de distancias euclídeas por pares, orientada a tareas de similitud y recuperación.
- Uso independiente de la matriz de proyección: permite procesar embeddings ya calculados externamente (TEI, base de datos vectorial, trabajos por lotes) sin descargar el backbone.
- Integración con el flujo de encodeo completo mediante la clase `GeoPres`, que encadena backbone y proyección.
- Compatibilidad con librería `geopres` instalable vía `pip`.
- No realiza generación de texto, razonamiento, código ni matemáticas por sí misma.
- No dispone de soporte de tool calling, agentes ni capacidades multimodales.
- Capacidades multilingües: no disponibles explícitamente (dependen del backbone).

## Casos de uso

- Búsqueda semántica a gran escala: se aplican los embeddings de `harrier-oss-v1-0.6b`, se proyectan a 64 dimensiones y se indexa en una base de datos vectorial, reduciendo el espacio de almacenamiento 16 veces y acelerando el cálculo de similitudes.
- Clustering de documentos: la preservación de distancias euclídeas permite agrupar documentos con técnicas basadas en distancia (k-means, k-NN) con vectores de menor tamaño y menor coste de memoria.
- Deduplicación de contenidos: la proyección mantiene la estructura de distancias, de modo que pares casi idénticos permanecen cercanos en 64 dimensiones, abaratando la detección de duplicados masivos.
- Sistemas de recomendación basados en contenido: reducción de la huella de los embeddings de artículos o ítems para calcular similitudes en línea con menor carga de memoria.
- Reclasificación de candidatos recuperados por un motor vectorial: se proyectan las embeddings ya almacenadas para una segunda fase de ordenación con menor coste por operación.
- Migración y compactación de índices existentes: al usar la clase `Projection`, se pueden reproyectar embeddings previamente generados sin volver a ejecutar el backbone, útil en procesos de mantenimiento por lotes.
- Componente de pipelines de anonimización o privacidad por reducción: la menor dimensionalidad limita la cantidad de información por vector almacenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al consistir la proyección en una única multiplicación de matrices, los requisitos propios del componente son mínimos (del orden de unos pocos KiB para la matriz de 64 x 1024), si bien la generación de embeddings con el backbone `microsoft/harrier-oss-v1-0.6b` tiene sus propios requisitos, no especificados aquí.
- GPU recomendadas: no disponibles. Por el tamaño del backbone citado (0.6B), sería viable en GPUs consumer, pero no se confirma en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí para la proyección (por su tamaño mínimo); no confirmado para el backbone.
- Opciones de despliegue: librería `geopres` (instalable por pip), con las clases `GeoPres` y `Projection`; no se listan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la descripción indica que la inferencia es una única multiplicación de matrices, lo que sugiere coste computacional bajo, pero no aporta medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de salida | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPres (este) | Proyección lineal | 64 | `microsoft/harrier-oss-v1-0.6b` | No disponible | Hugging Face (repo sin fecha de verificación) |
| GeoPres versión del paper | Proyección lineal | No especificada | `microsoft/harrier-oss-v1-0.6b` | No disponible | Metodología en paper (EACL 2027) |
| PCA / reducción clásica post-hoc | Proyección lineal | Configurable | Genérico | No aplica | Implementaciones estándar |
| Embedded original `microsoft/harrier-oss-v1-0.6b` | Modelo de embeddings | 1024 | Propio | No disponible | Hugging Face |

No se dispone de más modelos comparables en la información proporcionada; el detalle de rendimiento comparado no está disponible.

## Limitaciones y advertencias

- Sesgos: no disponibles; dependen del backbone y de los datos de entrenamiento no publicados.
- Riesgo de alucinación: no aplica de forma directa, ya que no es un modelo generativo, pero el uso incorrecto de los vectores proyectados para tareas fuera de similitud/recuperación puede producir resultados engañosos.
- Limitación crítica de compatibilidad: el input debe ser embeddings de `microsoft/harrier-oss-v1-0.6b` con el mismo pooling, normalización y prefijos usados en el entrenamiento; cualquier desviación invalida la proyección.
- Esta versión se entrenó con 1M de puntos en lugar de los 10M del paper, por lo que la preservación de distancias puede ser inferior a la reportada en el artículo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio o al autor.
- El backbone no está incluido en el repositorio (tamaño 0.0 GB), por lo que es necesario descargarlo por separado si se usa la clase `GeoPres`.
- Idiomas y contexto no disponibles: no se confirma su comportamiento en castellano ni en otros idiomas.
- No se dispone de benchmarks publicados que respalden la fidelidad de la reducción a 64 dimensiones.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-0.6b-64
- Backbone: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Paper: https://arxiv.org/abs/2612.29450
- Repositorio de código: https://github.com/konstantinoskalyfommatos/geopres
- PyPI: https://pypi.org/project/geopres/
