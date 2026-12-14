# baiz-tech/dinov2-vitl-wush

## Resumen

DINOv2 ViT-L "wush" es un modelo de visión por computador publicado por el usuario baiz-tech en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del conocido DINOv2 ViT-Large de Meta AI, un transformer de visión entrenado con aprendizaje autosupervisado que produce representaciones visuales densas de alta calidad sin necesidad de etiquetas. El sufijo "wush" sugiere un ajuste específico del autor, aunque la model card no documenta qué datos ni qué tarea se han utilizado para el ajuste.

El modelo cuenta con aproximadamente 168 millones de parámetros y un tamaño de repositorio de 0,2 GB, lo que es coherente con pesos en precisión de 8 bits (el tag `8-bit` aparece en los metadatos). No se especifica la longitud de contexto visual (número de parches), el vocabulario de idiomas ni la tarea de destino. La información disponible es muy escasa: la model card solo contiene la declaración de licencia, sin sección de uso, entrenamiento o evaluación.

Su relevancia radica en que DINOv2 es un backbone de referencia para tareas de visión (segmentación, detección, recuperación de imágenes, clasificación lineal), y este checkpoint puede servir como extractor de características con pesos ya cuantizados a 8 bits, lo que reduce el coste de despliegue. No obstante, al carecer de documentación y de métricas publicadas, debe tratarse como un artefacto experimental y validarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT-Large, base DINOv2) |
| Parametros totales | 168.314.880 (≈168 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del número de parches de entrada) |
| Tipos de cuantizacion | Pesos en 8 bits según tag del Hub; safetensors |
| Idiomas soportados | No disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de tipo Large (ViT-L), el backbone empleado por DINOv2 de Meta AI. DINOv2 se entrena con una combinación de autodestilación (self-distillation) e imágenes aumentadas, más objetivos de imagen y parche, sobre un corpus curado de imágenes sin etiquetas. El resultado son embeddings que funcionan bien como características congeladas para clasificación lineal, segmentación semántica y recuperación visual.

En el caso de este checkpoint concreto, la model card no aporta información sobre el proceso de ajuste: no se indica el conjunto de datos, el número de pasos, la función de pérdida ni si se ha realizado fine-tuning supervisado o continuado autosupervisado. Tampoco se documenta la resolución de entrada ni el tamaño de parche. La única información técnica disponible es el recuento de parámetros y el formato de pesos.

## Capacidades

- Extracción de características visuales: genera embeddings densos por imagen y por parche, útiles para clasificación, segmentación y recuperación.
- Clasificación lineal con características congeladas: adecuado para transferencia a tareas con pocas etiquetas.
- Segmentación semántica y de instancias: las características por parche permiten cabezas de segmentación ligeras.
- Recuperación de imágenes (image retrieval): los embeddings globales sirven para búsqueda por similitud.
- Detección de objetos como backbone: puede integrarse en pipelines tipo DETR o similares.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo puramente visual.
- Capacidades multilingües: no aplica (no procesa texto).
- Modo thinking, visión generativa o audio: no disponibles.

## Casos de uso

- Búsqueda visual en catálogos de producto: usar los embeddings globales del modelo para indexar imágenes y recuperar las más similares mediante similitud coseno; el tamaño de 168 M y los pesos en 8 bits permiten indexar grandes volúmenes con coste moderado.
- Segmentación semántica en imágenes médicas o industriales: congelar el backbone y entrenar una cabeza ligera sobre las características por parche para delimitar regiones de interés.
- Control de calidad visual en líneas de producción: extraer características de cada imagen capturada y compararlas con un banco de referencia para detectar anomalías o desviaciones.
- Clasificación de imágenes con pocas etiquetas: entrenar un clasificador lineal sobre los embeddings congelados cuando no hay presupuesto para anotar miles de ejemplos.
- Deduplicación de datasets de imágenes: calcular embeddings y agrupar imágenes casi idénticas para limpiar corpus de entrenamiento.
- Backbone para modelos de detección o segmentación personalizados: sustituir el extractor de características de un pipeline existente por este ViT-L preentrenado y ajustar las cabezas.
- Recuperación multimodal (con un codificador de texto aparte): proyectar los embeddings visuales a un espacio común con texto para búsqueda imagen-texto, aunque requiere entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en 8 bits, el modelo ocupa aproximadamente 0,17 GB; sumando activaciones y memoria de trabajo, cabe holgadamente en GPUs con 4-6 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna con al menos 6 GB (RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100). Para lotes grandes o alta resolución, se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; incluso en GPUs integradas con suficiente memoria compartida para inferencia puntual.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, TensorRT, TorchScript; para servicio HTTP, FastAPI o Triton Inference Server. No aplica llama.cpp/Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles; dependerán de la resolución de entrada y del hardware. Como referencia cualitativa, un ViT-L a 224×224 procesa decenas de imágenes por segundo en una RTX 4090, pero no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| baiz-tech/dinov2-vitl-wush | ≈168 M | No disponible | Apache 2.0 | Hugging Face |
| facebook/dinov2-large | ≈300 M (ViT-L) | 224×224 típico | Apache 2.0 | Hugging Face |
| facebook/dinov2-base | ≈86 M | 224×224 típico | Apache 2.0 | Hugging Face |
| google/vit-large-patch16-224 | ≈307 M | 224×224 | Apache 2.0 | Hugging Face |

Nota: el recuento de parámetros de este checkpoint (168 M) no coincide exactamente con el ViT-L estándar de DINOv2 (≈300 M), lo que sugiere que puede tratarse de una variante recortada, un ajuste con cabezas eliminadas o un checkpoint parcial. No hay información que lo confirme.

## Limitaciones y advertencias

- Documentación mínima: la model card solo declara la licencia; no hay información sobre datos de entrenamiento, tarea de ajuste ni evaluación, lo que impide conocer su comportamiento real.
- Riesgo de sesgos: al derivar de DINOv2, hereda los sesgos de su corpus de imágenes (representación desigual de géneros, etnias y geografías), no documentados aquí.
- Alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios alejados del entrenamiento.
- Limitaciones de idioma: no procesa texto; cualquier uso multimodal requiere un codificador de texto adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del DINOv2 original y de los datos de ajuste, no documentados.
- Caveat para producción: al no haber benchmarks ni validación publicada, no se recomienda desplegarlo sin una evaluación propia en el dominio objetivo; el tag `8-bit` implica posible pérdida de precisión frente a los pesos originales en fp32/fp16.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/baiz-tech/dinov2-vitl-wush
- DINOv2 original (Meta AI): https://github.com/facebookresearch/dinov2
- Modelo DINOv2 Large en Hugging Face: https://huggingface.co/facebook/dinov2-large
- Paper DINOv2: https://arxiv.org/abs/2304.07193
