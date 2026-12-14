# alphaedge-ai/granite-embedding-107m-ita-16384

## Resumen

`alphaedge-ai/granite-embedding-107m-ita-16384` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-107m-multilingual` de IBM, especializado para el idioma italiano mediante la técnica de *trimming* de vocabulario. El proceso reduce el vocabulario original de 250.002 tokens a solo 16.384, lo que rebaja el número de parámetros de 106.994.304 a 17.284.992, es decir, un 83,84 % menos de peso y un 93,45 % menos de vocabulario. El resultado es un modelo mucho más ligero y rápido de desplegar, pensado para tareas de búsqueda semántica y recuperación de información en italiano.

La arquitectura subyacente es la del modelo base de IBM, un transformer de tipo XLM-RoBERTa adaptado a embeddings. Este derivado conserva la capacidad de generar embeddings de consulta y de documento por separado (`encode_query` / `encode_document`), una funcionalidad propia de los modelos de la familia Granite Embedding orientada a recuperación asimétrica. El autor del modelo es `alphaedge-ai`, que lo publica bajo licencia Apache 2.0.

Su relevancia práctica es la eficiencia: un modelo de embeddings de 17 millones de parámetros con licencia permisiva y formato `safetensors` listo para `sentence-transformers` y `text-embeddings-inference` permite montar un servicio de búsqueda semántica en italiano con una huella de memoria mínima (el repositorio pesa 0,1 GB), algo atractivo para despliegues en CPU o GPU de gama baja. La contrapartida es que, al haber recortado el vocabulario, el modelo pierde cobertura multilingüe y solo debe usarse en italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (XLM-RoBERTa, derivado de granite-embedding-107m-multilingual) |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado por *trimming* del `granite-embedding-107m-multilingual` de IBM. La técnica de trimming consiste en analizar un corpus representativo del idioma objetivo y eliminar del vocabulario del tokenizador los tokens que no aparecen o son muy poco frecuentes, reindexando después las filas correspondientes de la matriz de embeddings. En este caso se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens conservar. El vocabulario final de 16.384 tokens explica la reducción del 93,45 % en tamaño de vocabulario y del 83,84 % en parámetros totales.

No se dispone de información sobre el número de tokens de entrenamiento adicional, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste fino, RLHF o DPO tras el trimming. La model card indica que el modelo recortado "debería comportarse de forma similar al original" en italiano, pero advierte que puede rendir mal en otros idiomas porque se han eliminado tokens no habituales en la lengua seleccionada. El modelo base procede de la familia Granite Embedding de IBM, descrita en el paper arXiv:2502.20204.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información en italiano.
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`), adecuada para recuperación asimétrica.
- Cálculo de similitudes entre embeddings para ranking de documentos.
- Compatible con `sentence-transformers` y con `text-embeddings-inference` (tag `text-embeddings-inference` y `endpoints_compatible`).
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: solo italiano de forma fiable.

## Casos de uso

- Búsqueda semántica en italiano: indexar un corpus de documentos italianos y recuperar los fragmentos más relevantes para una consulta mediante similitud de embeddings, aprovechando el bajo coste de almacenamiento de vectores de un modelo de 17 M de parámetros.
- Motor de preguntas y respuestas sobre documentación (RAG): usar el modelo como recuperador en un pipeline de generación aumentada, codificando los chunks en italiano y la pregunta del usuario para seleccionar el contexto que se pasa al LLM generador.
- Deduplicación y clustering de textos italianos: agrupar noticias, reseñas o tickets de soporte por similitud semántica para detectar duplicados o temas recurrentes.
- Clasificación de textos por similitud: comparar la representación de un texto con la de etiquetas o prototipos de categoría para asignar clases sin entrenar un clasificador dedicado.
- Moderación y filtrado de contenido: comparar mensajes de usuario con embeddings de referencia de contenido no deseado para detectar coincidencias semánticas en italiano.
- Búsqueda interna en empresas italianas: desplegar el modelo en CPU o GPU modesta para un buscador semántico sobre correos, wikis o bases de conocimiento en italiano, con huella de memoria mínima (repositorio de 0,1 GB).
- Sistemas de recomendación basados en contenido: representar artículos o productos en italiano y recomendar elementos similares a partir de la similitud de sus embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las métricas de reducción de tamaño (vocabulario y parámetros) y no incluye evaluaciones de MTEB ni de recuperación en italiano.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17,3 M de parámetros en fp32 el modelo ocupa aproximadamente 70 MB, y en fp16 unos 35 MB, más el overhead del runtime.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada son suficientes.
- Cabe en cualquier GPU de consumo e incluso en CPU: el repositorio completo pesa 0,1 GB.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el tag lo indica como compatible), y en general cualquier servidor de embeddings compatible con Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-ita-16384 | 17,3 M | no disponible | italiano | Apache 2.0 | Derivado trimmed, muy ligero |
| ibm-granite/granite-embedding-107m-multilingual | 107,0 M | no disponible | multilingue | Apache 2.0 | Modelo base original, mayor cobertura |
| Otros modelos de embeddings italianos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparación directa más relevante es con su modelo base: el derivado sacrifica cobertura multilingüe y potencialmente algo de calidad en favor de un tamaño 83,84 % menor. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo debe usarse en italiano: el trimming elimina tokens de otros idiomas y la model card advierte explícitamente de que puede rendir mal fuera de la lengua objetivo.
- No es un modelo generativo; no puede responder preguntas ni producir texto, solo embeddings.
- No hay benchmarks publicados que confirmen que el rendimiento en italiano se mantiene respecto al modelo base; la afirmación de "comportamiento similar" es una expectativa del autor, no un resultado medido.
- Riesgo de degradación en dominios con vocabulario especializado (jurídico, médico, técnico) si esos tokens fueron eliminados del vocabulario durante el trimming.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de IBM y del dataset utilizado para el mining.
- El modelo tiene muy pocas descargas (25) y ningún "like", por lo que no hay validación comunitaria de su calidad.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar el tamaño de los chunks en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-ita-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de mining: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-embedding-107m-16384.png
