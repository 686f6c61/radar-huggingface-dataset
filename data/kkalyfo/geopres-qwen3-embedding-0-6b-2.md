# kkalyfo/geopres-qwen3-embedding-0.6b-2

## Resumen

GeoPres Qwen3 Embedding 0.6B a 2 dimensiones es una matriz de proyección lineal de tamaño 2 x 1024 entrenada por kkalyfo (Konstantinos Kalyfommatos) para reducir los embeddings de 1024 dimensiones de Qwen/Qwen3-Embedding-0.6B a solo 2 dimensiones, preservando las distancias euclídeas por pares. No es un modelo de lenguaje generativo ni un modelo de embeddings completo: el backbone (Qwen3-Embedding-0.6B) está congelado y no se incluye en el repositorio; el artefacto publicado es únicamente la transformación lineal W.

El objetivo es dar soporte a la técnica GeoPres, presentada en el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), que estudia cómo comprimir embeddings de texto a posteriori manteniendo la estructura geométrica original. El caso bidimensional es un extremo pensado para visualización: permite proyectar corpus codificados con Qwen3-Embedding-0.6B a un plano de dos ejes manteniendo la topología relativa de las distancias.

Es relevante ahora porque cuantifica con precisión el coste de una reducción tan agresiva: según la model card, la retención de MTEB se desploma a aproximadamente el 35–38 % del modelo completo, lo que lo convierte en una herramienta útil para exploración y visualización, pero no para recuperación semántica o búsqueda vectorial en producción. El repositorio tiene 40 descargas y 0 likes, y ocupa 0.0 GB, coherente con contener solo una matriz de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 2 x 1024) sobre embeddings congelados de Qwen/Qwen3-Embedding-0.6B |
| Parametros totales | 2048 pesos (2 x 1024); el backbone no está incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3-Embedding-0.6B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefacto gestionado por la librería geopres; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto es una única transformación lineal W de 2 x 1024 entrenada con el paquete GeoPres para minimizar la distorsión de las distancias euclídeas por pares entre los embeddings originales de Qwen/Qwen3-Embedding-0.6B y sus proyecciones bidimensionales. El backbone está congelado y no se entrena ni se redistribuye: la inferencia consiste en una única multiplicación de matrices.

Según la model card, el entrenamiento se realizó sobre representaciones de Qwen/Qwen3-Embedding-0.6B calculadas con el mismo pooling, normalización y prefijos que los datos de entrenamiento; por tanto, cualquier uso de la matriz requiere reproducir exactamente ese preprocesado. El artículo asociado (arXiv:2612.29450, aceptado en EACL 2027) describe el método general de reducción dimensional post-hoc y dedica su Sección 6 al caso de 2 dimensiones aquí publicado.

## Capacidades

- Proyección de embeddings de 1024 a 2 dimensiones mediante `Projection.project`, aplicable a embeddings ya calculados (de TEI, una base de datos vectorial o un proceso batch) sin descargar el backbone.
- Codificación y proyección en un solo paso mediante `GeoPres.embed`, que descarga el backbone Qwen/Qwen3-Embedding-0.6B y devuelve tensores de forma (n, 2).
- Preservación de distancias euclídeas por pares, útil para obtener una representación 2D fiel a la geometría del espacio original.
- No incluye generación de texto, razonamiento, tool calling, agentes, visión, audio ni capacidades multilingües propias: depende íntegramente del backbone.
- No tiene modo de pensamiento ni etiquetas think: es una operación de álgebra lineal, no un modelo autoregresivo.

## Casos de uso

- Visualización exploratoria de corpus: proyectar documentos codificados con Qwen3-Embedding-0.6B a un plano 2D para inspeccionar agrupamientos, solapamientos entre temas y valores atípicos en un diagrama de dispersión interactivo.
- Detección visual de duplicados y derivas: al conservar las distancias relativas, dos documentos casi idénticos caen próximos en el plano, lo que permite revisar manualmente duplicados o cambios de distribución en un panel.
- Análisis de dominios temáticos en investigación: mapear conjuntos de datos académicos o encuestas abiertas a 2D para estudiar la separación entre categorías antes de aplicar clustering formal.
- Debug de pipelines de embeddings: verificar visualmente que el pooling, la normalización y los prefijos usados en producción coinciden con los del entrenamiento, detectando desviaciones por una nube mal formada.
- Educación y depuración de modelos: ilustrar en artículos o notebooks cómo se degrada la retención de MTEB al reducir a 2 dimensiones, sirviendo como caso extremo reproducible.
- Exploración interactiva en aplicaciones web ligeras: desplegar un visor 2D que reciba embeddings ya calculados en servidor y aplique solo la matriz de proyección, con un coste de inferencia mínimo (una multiplicación de 2.048 operaciones por vector).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, a 2 dimensiones, la retención de MTEB cae a aproximadamente el 35–38 % del modelo completo (Sección 6 del artículo), sin desglosar tareas individuales.

## Requisitos de hardware

- VRAM para la proyección: despreciable; la matriz W ocupa 2.048 pesos, apenas unos kilobytes en float32.
- VRAM para la ruta `GeoPres.embed`: dominada por el backbone Qwen3-Embedding-0.6B (aproximadamente 1,2 GB en float16), más el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4070, 4090) basta tanto para el backbone como, por supuesto, para la matriz; en la ruta `Projection.project` no se requiere GPU.
- Cabe en cualquier GPU consumer e incluso en CPU; la proyección sola se ejecuta en CPU sin problemas.
- Opciones de despliegue: el paquete `geopres` (`pip install geopres`) para ambas rutas; la matriz puede integrarse manualmente en cualquier servicio junto a embeddings precalculados por TEI, vLLM o un proceso batch. No se documentan integraciones nativas con llama.cpp, Ollama o TGI.
- Latencia y throughput: no se han publicado mediciones; la proyección es una multiplicación de 2.048 operaciones por vector y el coste real recae en el backbone cuando se usa `GeoPres.embed`.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoPres Qwen3 Embedding 0.6B a 2D | Proyección lineal post-hoc | 2 | No disponible | Hugging Face (kkalyfo) |
| Qwen/Qwen3-Embedding-0.6B | Modelo de embeddings completo | 1024 (configurable) | No disponible en esta ficha | Hugging Face |
| PCA ajustado a mano sobre los mismos embeddings | Reducción lineal clásica | Configurable | N/A | Implementación propia |
| UMAP / t-SNE sobre los mismos embeddings | Reducción no lineal | 2 | N/A | Librerías estándar |

No se dispone de datos de rendimiento público para comparar directamente GeoPres 2D frente a PCA, UMAP o t-SNE en la información proporcionada; el artículo citado es la referencia adecuada para esa comparación.

## Limitaciones y advertencias

- Retención de MTEB muy baja: aproximadamente el 35–38 % del modelo completo según la model card, lo que desaconseja su uso para búsqueda semántica, RAG, clasificación o cualquier tarea de recuperación en producción.
- No es un modelo de embeddings autónomo: requiere que la entrada provenga de Qwen/Qwen3-Embedding-0.6B con el mismo pooling, normalización y prefijos que los datos de entrenamiento; entradas de otro modelo u otro preprocesado producen proyecciones sin sentido.
- El backbone no está incluido en el repositorio; para la ruta `GeoPres.embed` se descarga por separado.
- Licencia no disponible: no puede asumirse uso comercial sin contactar al autor.
- Sesgos y riesgo de alucinación: no aplican directamente a una proyección lineal, pero hereda los sesgos de representación del backbone Qwen3-Embedding-0.6B.
- Idiomas y contexto: no especificados; dependen íntegramente del backbone.
- Repositorio con muy poca tracción (40 descargas, 0 likes) y creado en noviembre de 2026; no hay señales de mantenimiento verificables más allá de la actualización de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-2
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper: https://arxiv.org/abs/2612.29450
- Repositorio del código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
