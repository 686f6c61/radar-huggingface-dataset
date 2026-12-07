# cominder/iwin-base-patch4-window7-224-22kto1k

## Resumen

Iwin Transformer (base, patch 4, ventana 7, resolución 224) es un modelo de clasificación de imágenes desarrollado por el autor de Hugging Face `cominder` (Simin Huo y Ning Li según la cita del paper). Se trata de un transformer de visión jerárquico que prescinde de codificaciones posicionales explícitas, una elección de diseño poco habitual en la familia de vision transformers jerárquicos y que constituye la principal aportación técnica del trabajo. El checkpoint publicado está afinado sobre ImageNet-1K partiendo de un preentrenamiento en ImageNet-22K.

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases y sirve como backbone visual para tareas posteriores (detección, segmentación, recuperación) mediante extracción de características. Con 91,2 millones de parámetros se sitúa en la misma liga que DeiT-Base o Swin-Base, y reporta un top-1 de 85,5 en ImageNet-1K, un valor competitivo para esa escala. Su relevancia actual radica en que explora la eliminación de las posiciones explícitas en arquitecturas jerárquicas, un punto históricamente problemático por la necesidad de interpolar posiciones al cambiar la resolución de entrada.

La ficha se basa exclusivamente en la model card, los metadatos de Hugging Face y la referencia al paper; no se dispone de detalles de entrenamiento ni de resultados de benchmarks más allá del top-1 declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Iwin Transformer, vision transformer jerárquico sin codificación posicional explícita (patch 4, ventana 7) |
| Parametros totales | 91.241.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 224×224 píxeles |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Dataset de entrenamiento | ImageNet-22K (preentrenamiento) → ImageNet-1K (fine-tuning) |
| Resolución de entrada | 224×224 |
| Tamaño del repo | 0,7 GB |
| Requiere código remoto | Sí (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

Iwin Transformer es un vision transformer jerárquico que genera mapas de características multiescala, al estilo de Swin, pero sustituye el mecanismo de atención por ventanas desplazadas y las codificaciones posicionales por un esquema de ventanas intercaladas que aporta información de localización implícita. La ausencia de codificaciones posicionales explícitas evita la interpolación de posiciones cuando cambia la resolución de entrada, una de las fuentes habituales de degradación en modelos jerárquicos. La configuración publicada usa parches de 4×4 y ventanas de 7×7 sobre entradas de 224×224, con 91,2 millones de parámetros.

El entrenamiento sigue el régimen estándar de la literatura: preentrenamiento en ImageNet-22K y posterior fine-tuning en ImageNet-1K a 224×224. La model card no detalla el número de tokens vistos, la composición exacta del dataset, el uso de aumentación, regularización, destilación ni técnicas de alineación como RLHF (no aplicables en clasificación de imágenes). Tampoco se documentan innovaciones de inferencia como decodificación especulativa, atención lineal o fusión de parches más allá de lo implícito en el diseño de ventanas intercaladas descrito en el paper.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante la cabeza de clasificación incluida.
- Extracción de características visuales jerárquicas multiescala, aprovechables como backbone en tareas densas (detección, segmentación) y en recuperación de imágenes.
- Procesamiento de entradas de 224×224 con parches de 4×4 y ventanas de 7×7.
- Funcionamiento sin codificaciones posicionales explícitas, lo que facilita el cambio de resolución de entrada sin interpolación de posiciones.
- Integración con la API de Transformers mediante `AutoImageProcessor` y `AutoModelForImageClassification` con `trust_remote_code=True`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generación de texto.
- No dispone de capacidades multilingües, de audio ni de modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en categorías amplias para filtrar contenido no deseado; el modelo ofrece una cabeza de 1.000 clases y una latencia baja al tener 91 M de parámetros.
- Etiquetado automático de catálogos de producto: usar las predicciones de ImageNet-1K como señal inicial para asignar categorías a fotografías de e-commerce y reducir la anotación manual.
- Backbone para segmentación semántica: extraer los mapas de características jerárquicos y acoplar una cabeza de segmentación (por ejemplo, un decodificador ligero) para tareas de segmentación en imágenes médicas o de satélite.
- Recuperación de imágenes por contenido: emplear los embeddings de la penúltima capa como descriptor visual en un sistema de búsqueda por similitud sobre una base de imágenes.
- Control de calidad en líneas de producción: clasificar imágenes de inspección industrial para detectar piezas defectuosas, entrenando una cabeza nueva sobre las características extraídas.
- Investigación en arquitecturas de visión: servir como punto de comparación reproducible para estudiar el efecto de eliminar codificaciones posicionales en transformers jerárquicos, dado que el código de entrenamiento y evaluación es público.
- Preentrenamiento inicial para dominios específicos: partir de estos pesos y hacer fine-tuning en un dataset reducido de un dominio concreto (por ejemplo, imágenes aéreas o histopatología) cuando no se dispone de datos suficientes para entrenar desde cero.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 85,5 | Dato declarado en la model card; fine-tuning desde ImageNet-22K a 224×224 |

No se han publicado en la información disponible resultados de otros benchmarks (ImageNet-1K top-5, transferencia a detección o segmentación, robustez ante corrupción, etc.) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB solo para pesos (91,2 M de parámetros × 4 bytes), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- VRAM estimada en fp16/bf16: alrededor de 0,2 GB para pesos, con margen amplio para lotes grandes.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput, A100, H100, L40S o RTX 4090. Para inferencia en CPU, el modelo es viable con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y prácticamente cualquier GPU con 4 GB o más; también en iGPU con suficiente memoria compartida para lotes de 1.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; TensorRT para maximizar throughput. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa por tamaño, un modelo de 91 M de parámetros en una RTX 4090 procesa lotes de decenas de imágenes por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iwin Transformer base (este) | 91,2 M | Imagen 224×224 | ImageNet-1K top-1: 85,5 | MIT | Hugging Face, requiere `trust_remote_code` |
| DeiT-Base (referencia de la literatura) | ~86 M | Imagen 224×224 | No disponible en esta ficha | No disponible | Amplia, en Transformers core |
| Swin-Base (referencia de la literatura) | ~88 M | Imagen 224×224 | No disponible en esta ficha | No disponible | Amplia, en Transformers core |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación numérica de rendimiento no puede establecerse con rigor. La comparación se limita a escala de parámetros, resolución de entrada y condiciones de licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo realiza clasificación en las 1.000 clases de ImageNet-1K; fuera de ese vocabulario sus predicciones no son directamente utilizables sin reentrenar la cabeza.
- Riesgo de sesgo heredado de ImageNet: las clases y su distribución reflejan los sesgos del dataset original, con posibles disparidades de precisión entre categorías y grupos demográficos representados.
- Riesgo de alucinación en sentido estricto no aplicable (no genera texto), pero sí de predicciones erróneas con alta confianza en imágenes fuera de distribución o con clases ambiguas.
- Requiere `trust_remote_code=True`: la arquitectura no está en el núcleo de Transformers, lo que implica ejecutar código del repositorio y añade un riesgo de seguridad y de mantenimiento en producción.
- No se documentan limitaciones de idioma porque el modelo no procesa texto; la resolución de entrada está fijada en 224×224 y no se han publicado resultados a otras resoluciones.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas; conviene conservar el aviso de copyright.
- Sin métricas de robustez, calibración ni rendimiento en dominios distintos de ImageNet: antes de usarlo en producción conviene evaluarlo en el dominio objetivo.
- El número de descargas (33) y de likes (0) indica una adopción muy baja, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cominder/iwin-base-patch4-window7-224-22kto1k
- Colección de checkpoints Iwin Transformer: https://huggingface.co/collections/cominder/iwin-transformer
- Paper (arXiv:2507.18405): https://arxiv.org/abs/2507.18405
- Código de entrenamiento y evaluación: https://github.com/Cominder/Iwin-Transformer
