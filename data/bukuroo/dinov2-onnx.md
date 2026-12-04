# bukuroo/DINOv2-ONNX

## Resumen

DINOv2-ONNX es una redistribución en formato ONNX de los pesos de DINOv2 con registros (DINOv2-with-registers), la familia de modelos de visión auto-supervisados desarrollada por Meta AI (Facebook AI Research). El repositorio, publicado por el usuario bukuroo, no introduce cambios en los grafos ni en los pesos: se limita a republicar los ficheros ONNX de precisión completa generados por la organización onnx-community, renombrados con la convención de nombres de la herramienta ezonnx.

El modelo resuelve el problema de obtener representaciones visuales densas y de propósito general sin necesidad de etiquetas: los embeddings resultantes sirven como backbone para clasificación de imágenes, segmentación semántica, detección, recuperación por similitud o estimación de profundidad, entre otras tareas. DINOv2 se entrena con un objetivo auto-supervisado combinado de destilación de auto-atención y pérdida tipo DINO, lo que produce características que funcionan bien en transferencia con pocos ejemplos.

La relevancia de esta publicación es práctica: ofrece los cuatro tamaños de la variante con registros (small, base, large y giant) ya exportados a ONNX en precisión completa, lo que facilita su despliegue en runtimes de inferencia compatibles con ONNX (ONNX Runtime, ezonnx, etc.) sin tener que ejecutar la conversión desde PyTorch. El repositorio ocupa 6,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) auto-supervisado, variante con tokens de registro |
| Parametros totales | Cuatro variantes: small, base, large y giant (cifras exactas no disponibles en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada por parche, no disponible) |
| Tipos de cuantizacion | No disponible; los ficheros publicados son de precisión completa (FP32) |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

DINOv2 es un transformer de visión (ViT) entrenado de forma auto-supervisada, sin etiquetas, combinando una pérdida de destilación de auto-atención con una pérdida tipo DINO sobre las salidas del modelo estudiante y del profesor. La variante publicada aquí incorpora tokens de registro (registers), un añadido posterior que reserva posiciones adicionales en la secuencia de entrada para absorber artefactos de alta norma en los mapas de atención, lo que mejora la calidad de las representaciones densas y de las segmentaciones.

El repositorio no aporta información sobre el número de tokens de entrenamiento, la composición del dataset (el trabajo original de DINOv2 emplea un corpus curado de imágenes a gran escala, LVD-142M, según la literatura pública) ni sobre procesos de RLHF o ajuste por preferencias, que no aplican a un modelo de visión. La innovación relevante en este artefacto es la exportación a ONNX en precisión completa de los cuatro tamaños, con grafos y pesos idénticos a los publicados por onnx-community.

## Capacidades

- Extracción de características visuales densas y de propósito general (embeddings por imagen y por parche).
- Clasificación de imágenes mediante cabezas lineales o fine-tuning ligero sobre los embeddings congelados.
- Segmentación semántica y de instancias a partir de los mapas de atención y características por parche.
- Recuperación de imágenes por similitud (image retrieval) usando los embeddings globales.
- Estimación de profundidad monocular y otras tareas densas mediante sondas ligeras.
- Detección de objetos cuando se combina con cabezas o arquitecturas aguas abajo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un encoder visual.
- No tiene capacidades multilingües ni de audio.

## Casos de uso

- Búsqueda visual y recuperación por similitud: los embeddings globales del modelo permiten indexar un catálogo de imágenes y recuperar las más parecidas a una consulta, sin necesidad de etiquetas ni de entrenamiento adicional.
- Segmentación semántica en pipelines de visión: las características por parche sirven de entrada a cabezas ligeras para separar clases en imágenes aéreas, médicas o de escenas urbanas.
- Clasificación con pocos ejemplos: al congelar el backbone y entrenar un clasificador lineal sobre los embeddings, se obtienen resultados razonables con muy pocas muestras por clase, útil en dominios con datos escasos.
- Preprocesado para sistemas de inspección visual: detección de anomalías comparando embeddings de imágenes de referencia frente a imágenes nuevas en líneas de producción.
- Estimación de profundidad y reconstrucción: usar las características densas como base para modelos de profundidad monocular en robótica o conducción asistida.
- Indexación multimodal en buscadores: generar embeddings visuales que se alineen con embeddings de texto en sistemas de búsqueda imagen-texto, actuando como torre visual.
- Despliegue en entornos con ONNX Runtime: al estar ya exportado a ONNX, se integra en servicios de inferencia en C++, C# o Python sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 6,2 GB e incluye las cuatro variantes. La variante small es la más ligera y la giant la más pesada; los pesos en FP32 ocupan aproximadamente el cuádruple de su número de parámetros en bytes.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, las variantes small y base son aptas para GPU de consumo; large y giant requieren GPU con más memoria (gama profesional o de centro de datos).
- Compatibilidad con GPU de consumo: probable para small y base; no confirmada para large y giant en la información disponible.
- Opciones de despliegue: ONNX Runtime, ezonnx (según la convención de nombres del repositorio) y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2-ONNX (este repo) | Cuatro variantes (small a giant) | Imagen (resolución no disponible) | Apache 2.0 | ONNX | Hugging Face |
| facebook/dinov2-with-registers-* | Mismas cuatro variantes | Imagen | Apache 2.0 | PyTorch (safetensors) | Hugging Face |
| onnx-community/dinov2-with-registers-* | Mismas cuatro variantes | Imagen | Apache 2.0 | ONNX | Hugging Face |
| CLIP (ViT) | Variantes B/32, B/16, L/14 | Imagen + texto | MIT / Apache 2.0 según variante | PyTorch, ONNX | Hugging Face |

## Limitaciones y advertencias

- Es un encoder visual: no genera texto, no razona y no soporta instrucciones ni tool calling.
- Los sesgos del modelo heredan los del dataset de entrenamiento original de DINOv2 (LVD-142M), que puede infrarrepresentar ciertas culturas, demografías o dominios visuales.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí puede producir representaciones poco fiables en dominios muy alejados de los datos de entrenamiento (imágenes médicas, satelitales especializadas, etc.).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream de Meta y de los ficheros ONNX de onnx-community, ya que este repositorio es una redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card detallada ni ejemplos de uso; la validación corre a cargo del usuario.
- No se especifican en la información disponible la resolución de entrada, el tamaño de parche ni los detalles de preprocesado, que deben tomarse de la documentación de los modelos upstream.
- La fecha de creación indicada (2026-12-03) es futura respecto a la redacción habitual de fichas; conviene tratarla con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bukuroo/DINOv2-ONNX
- Modelo upstream small: https://huggingface.co/facebook/dinov2-with-registers-small
- Modelo upstream base: https://huggingface.co/facebook/dinov2-with-registers-base
- Modelo upstream large: https://huggingface.co/facebook/dinov2-with-registers-large
- Modelo upstream giant: https://huggingface.co/facebook/dinov2-with-registers-giant
- ONNX upstream small: https://huggingface.co/onnx-community/dinov2-with-registers-small
- ONNX upstream base: https://huggingface.co/onnx-community/dinov2-with-registers-base
- ONNX upstream large: https://huggingface.co/onnx-community/dinov2-with-registers-large
- ONNX upstream giant: https://huggingface.co/onnx-community/dinov2-with-registers-giant
