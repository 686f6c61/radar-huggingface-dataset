# fastforks/efficientformer-l3-snap-dist-in1k-fp16

## Resumen

`efficientformer-l3-snap-dist-in1k-fp16` es una conversión a precisión float16 del checkpoint `timm/efficientformer_l3.snap_dist_in1k`, un EfficientFormer-L3 de clasificación de imágenes entrenado con destilación de Snap y preentrenado en ImageNet-1k. El modelo original forma parte de la familia EfficientFormer de Snap, diseñada para obtener latencias propias de redes tipo MobileNet en GPU manteniendo la estructura de un transformer de visión. Esta versión la publica el proyecto fastforks, que aplica un plegado de las capas BatchNorm en las capas convolucionales o lineales precedentes y posteriormente convierte los pesos a float16 sin reentrenamiento.

El resultado es un fichero safetensors de 88,1 MB frente a los 126,0 MB del original float32, con nombres de claves, formas y tensores enteros sin cambios. La conversión no es una cuantización agresiva: 29 de los 208 tensores de coma flotante se almacenan en float16, mientras que el resto (estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d y matrices que float16 alteraría de forma apreciable) permanecen en float32. El autor verifica que la carga en CUDA produce tensores byte a byte idénticos a los que generaría la conversión a float16 del original.

Es relevante para quienes despliegan EfficientFormer-L3 en pipelines de inferencia con CUDA y quieren reducir el peso del checkpoint y el ancho de banda de memoria sin modificar el grafo ni reentrenar. No es un modelo generativo ni de lenguaje: es un clasificador de imágenes ImageNet, y su utilidad práctica se limita a esa tarea o a tareas derivadas mediante extracción de características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer-L3 (vision transformer con bloques de atención y convoluciones, destilado de Snap) |
| Parametros totales | no disponible (el checkpoint float16 pesa 88,1 MB; el original float32, 126,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | float16 (29 de 208 tensores en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 con tensores mixtos en float32) |

## Arquitectura y entrenamiento

El modelo base es un EfficientFormer-L3 de Snap, una arquitectura de visión que combina etapas con operaciones convolucionales y etapas con atención, optimizada para latencia en GPU. El checkpoint `timm/efficientformer_l3.snap_dist_in1k` se entrenó con destilación de un modelo Snap y preentrenamiento en ImageNet-1k para clasificación de imágenes. No se dispone en la información proporcionada de detalles sobre el número exacto de parámetros, la composición del dataset de entrenamiento ni el número de tokens o épocas.

La conversión de fastforks aplica dos transformaciones. Primero pliega 49 capas BatchNorm en la convolución o capa lineal precedente en float32, usando la fórmula `w' = w * gamma / sqrt(var + eps)` y `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y elimina los tensores BatchNorm del fichero, dejando su lista en los metadatos `fastforks_folded_bn`. Después convierte a float16 solo los tensores que no alteran el resultado de forma apreciable, manteniendo en float32 las estadísticas de normalización, los embeddings, los tensores 0-d y 1-d y las matrices de `stages.0.`, `stages.1.blocks.`, `stages.2.blocks.` y las dos capas `mlp.fc2` de `stages.3.blocks.0` y `stages.3.blocks.1`. La herramienta `tools/fp16_autokeep.py` verifica que cada plegado deja los tensores que el runner calcula bit a bit idénticos.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases).
- Extracción de características visuales a partir de un backbone EfficientFormer-L3.
- Inferencia en float16 en CUDA con soporte del runner de fastforks.
- Carga como safetensors estándar mediante `load_state_dict` (con el matiz de las BatchNorm plegadas).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en producción: el modelo asigna una de las 1.000 clases de ImageNet a una imagen de entrada; el checkpoint float16 reduce el peso en memoria y el ancho de banda frente al original float32, útil en servicios de inferencia con muchas instancias.
- Etiquetado automático de datasets visuales: se puede usar para preetiquetar imágenes en pipelines de curación de datos antes de una revisión humana, aprovechando su bajo coste de almacenamiento (88,1 MB).
- Extracción de características para búsqueda visual: el backbone puede alimentar índices de similitud o sistemas de recuperación de imágenes, aunque requiere adaptar la cabeza de clasificación.
- Filtrado rápido en dispositivos con GPU: al ser un modelo de visión optimizado para latencia, encaja en tareas de preprocesado o triaje de imágenes antes de modelos más pesados.
- Verificación de pipelines de conversión: sirve como referencia para validar que un proceso de plegado de BatchNorm y conversión a float16 reproduce la salida del modelo original, gracias a los metadatos y a los tests de fidelidad incluidos.
- Docencia y experimentación con vision transformers: su tamaño reducido y su licencia Apache-2.0 permiten usarlo en entornos académicos para estudiar arquitecturas EfficientFormer y técnicas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de la conversión, no de precisión en ImageNet.

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida de este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,001627 / 0,006221 (límite 0,0046 / 0,019) | logits: 0,001627 / 0,006221 (límite 0,0046 / 0,019) | idéntica | PASS |
| kernels | logits: 0,002192 / 0,007769 (límite 0,0046 / 0,019) | logits: 0,002192 / 0,007769 (límite 0,0046 / 0,019) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 88,1 MB en disco y los tensores en float16 reducen el espacio en memoria respecto al original.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos unos pocos cientos de MB de VRAM libres.
- Opciones de despliegue: runner de fastforks (modo portable y modo kernels), o carga directa con PyTorch mediante `load_state_dict` sustituyendo las BatchNorm plegadas por `torch.nn.Identity()`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientformer-l3-snap-dist-in1k-fp16 (este) | no disponible | no aplica | no disponible (solo métricas de fidelidad de conversión) | Apache-2.0 | Hugging Face |
| timm/efficientformer_l3.snap_dist_in1k | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Otras variantes EfficientFormer (L1, L7) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes ImageNet-1k; no genera texto ni admite instrucciones en lenguaje natural.
- No se han publicado métricas de precisión (top-1, top-5) en la información disponible; no se puede afirmar que la conversión preserve exactamente la precisión del original, solo que los tensores cargados son idénticos a los de la conversión a float16 del original.
- Sin fastforks, es necesario reemplazar cada BatchNorm listada en `fastforks_folded_bn` por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm inicializada por defecto no es la identidad y divide por `sqrt(1 + eps)`.
- La conversión de fastforks no está afiliada a los autores originales del modelo; los derechos de autor permanecen en ellos.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.
- Riesgo de sesgos y alucinación: no aplica en el sentido generativo, pero el modelo hereda los sesgos del dataset ImageNet-1k y de la destilación de Snap.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientformer-l3-snap-dist-in1k-fp16
- Modelo base: https://huggingface.co/timm/efficientformer_l3.snap_dist_in1k/tree/ca929ef48f056232098ad9226a69e4c29a00cc46
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Herramienta de conversión: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Referencia de licencia en timm: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
