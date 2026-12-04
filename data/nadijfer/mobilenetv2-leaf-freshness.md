# nadijfer/MobileNetV2-Leaf-Freshness

## Resumen

MobileNetV2-Leaf-Freshness es un clasificador de imágenes basado en MobileNetV2 con transfer learning, desarrollado por nadijfer (Nadhif Rif'at Rasendriya) en el marco de un proyecto final de la asignatura de Procesamiento de Imágenes Digitales y Visión por Computador (PCD-CV / CIF61339) de la Facultad de Ciencias de la Computación de la Universidad de Brawijaya (Indonesia). El modelo clasifica hojas de plantas en tres estados fisiológicos: sana (Sehat), amarilleando (Menguning) y seca (Kering).

El modelo se distribuye en formato nativo de Keras (`.keras`) y trabaja sobre recortes de región de interés (ROI) de 224×224×3 píxeles en RGB, obtenidos tras un pipeline de preprocesamiento propio (redimensionado con lado largo 800, corrección de gamma adaptativa sobre el canal L*, filtro bilateral, ecualización adaptativa de histograma con límites —CLAHE— y segmentación de ROI mediante Otsu). No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagen cerrado, de tamaño reducido y orientado a un dominio muy específico.

La relevancia del modelo es limitada fuera de su contexto académico: se publica con licencia MIT, cuenta con cero descargas y cero likes en el momento de la consulta, y el repositorio ocupa 0.0 GB. Resulta útil como referencia reproducible de un pipeline completo de visión clásica más transfer learning, y como punto de partida para tareas de clasificación de estado foliar en agricultura de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 con transfer learning (Keras) |
| Parametros totales | no disponible (MobileNetV2 base: aproximadamente 3,5 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224×3) |
| Tipos de cuantizacion | no disponible (pesos en formato `.keras`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en, id (etiquetas de clase en indonesio: Sehat, Menguning, Kering) |
| Licencia | MIT |
| Formato de pesos | `.keras` (TensorFlow/Keras); fichero `best_mobilenetv2_C2_fold3.keras` |
| Resolucion de entrada | 224 × 224 × 3 RGB |
| Clases de salida | 3 (Sehat, Menguning, Kering) |
| Preprocesamiento | PCD v2 (long_side=800, gamma adaptativa L* target_l=0.716, filtro bilateral, CLAHE, recorte ROI Otsu) + `mobilenet_v2.preprocess_input` |
| Checkpoint publicado | fold 3 (validación cruzada por folds) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional con bloques residuales invertidos y convoluciones separables en profundidad, empleada aquí mediante transfer learning sobre Keras. La entrada es un recorte ROI de hoja de 224×224 píxeles en RGB, al que se aplica el preprocesamiento estándar de `mobilenet_v2.preprocess_input` (reescalado de los valores de píxel al rango esperado por la red). La cabeza de clasificación se ha adaptado a tres clases de salida.

El entrenamiento se realizó sobre un conjunto de datos primario recogido en el campus de la Universidad de Brawijaya, con imágenes segmentadas mediante un pipeline de visión clásica (corrección de gamma adaptativa sobre el canal L*, filtro bilateral, CLAHE y recorte de ROI por umbralización de Otsu). El checkpoint publicado corresponde al fold 3 de un esquema de validación cruzada, lo que sugiere que se entrenaron varios modelos y se seleccionó el mejor. No se especifican en la información disponible el número de imágenes, la composición exacta del dataset, el número de épocas, la estrategia de congelación de capas ni si se aplicó aumento de datos. Tampoco se documenta el uso de técnicas de ajuste fino selectivo, destilación o regularización más allá de lo implícito en el transfer learning.

## Capacidades

- Clasificación de imágenes de hojas de plantas en tres estados: sana (Sehat), amarilleando (Menguning) y seca (Kering).
- Salida de probabilidades por clase mediante softmax, apta para umbralización o análisis de confianza.
- Funcionamiento sobre recortes ROI de 224×224 píxeles en RGB, con preprocesamiento específico documentado.
- Inferencia ligera en CPU o GPU de gama baja, dado el reducido tamaño de MobileNetV2.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües en sentido estricto: las etiquetas están en indonesio y la model card en inglés.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.
- No es un modelo multimodal: solo procesa imágenes y emite una etiqueta de clase.

## Casos de uso

- Monitorización de salud foliar en cultivos de interior: el modelo puede clasificar recortes de hojas capturados con cámara RGB y alertar de forma temprana cuando una hoja pasa de sana a amarilleando, permitiendo ajustar riego o nutrientes antes de que se seque.
- Automatización de inventario en viveros: integrado en una aplicación móvil, permite al personal fotografiar hojas y registrar su estado sin introducir datos manualmente, reduciendo errores de catalogación.
- Investigación agronómica de campo: como clasificador de referencia reproducible para comparar pipelines de preprocesamiento (gamma adaptativa, CLAHE, Otsu) frente a alternativas, dado que el autor documenta el pipeline completo.
- Docencia y reproducción académica: sirve como ejemplo completo de transfer learning con MobileNetV2 en Keras, con código de inferencia listo para ejecutar y validación cruzada por folds.
- Sistemas de alerta temprana en invernadero: desplegado sobre una Raspberry Pi o dispositivo edge con TensorFlow Lite (previa conversión), puede procesar imágenes periódicas y emitir alertas cuando la proporción de hojas secas supera un umbral.
- Etiquetado asistido de datasets: el modelo puede pre-anotar grandes colecciones de imágenes de hojas para revisión humana posterior, acelerando la construcción de datasets agronómicos.
- Control de calidad en jardinería urbana: ayuntamientos o empresas de mantenimiento pueden clasificar el estado del arbolado a partir de fotografías tomadas por operarios, priorizando intervenciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de accuracy, F1, matriz de confusión ni comparación con otros modelos. Tampoco se documentan curvas de entrenamiento ni resultados por fold más allá de la selección del fold 3 como mejor checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamaño reducido de MobileNetV2 (aproximadamente 3,5 millones de parámetros en la base). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3050, RTX 4060, GTX 1650 o superiores son más que suficientes. En A100 o H100 el modelo estará limitado por el ancho de banda y el overhead de TensorFlow, no por cómputo.
- CPU: la inferencia en CPU es viable gracias a las convoluciones separables en profundidad de MobileNetV2; un procesador moderno de 4 núcleos puede procesar imágenes individuales en decenas de milisegundos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer de los últimos diez años, e incluso en aceleradores edge (Coral, Jetson Nano, Raspberry Pi 4/5 previa conversión a TensorFlow Lite).
- Opciones de despliegue: TensorFlow Serving, TensorFlow Lite (previa conversión), Keras directamente, ONNX Runtime (previa conversión), o integración en aplicaciones Python con `huggingface_hub` para la descarga del checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera throughput alto en lote y latencia de pocos milisegundos por imagen en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| MobileNetV2-Leaf-Freshness (este) | no disponible (base ~3,5 M) | 224×224×3 | 3 (estado foliar) | MIT | Clasificación de frescura de hojas, dominio académico |
| MobileNetV2 (ImageNet, Keras) | ~3,5 M | 224×224×3 | 1000 | Apache 2.0 (pesos) | Clasificación general de imágenes |
| EfficientNet-B0 (ImageNet) | ~5,3 M | 224×224×3 | 1000 | Apache 2.0 (pesos) | Clasificación general, mayor precisión a coste similar |
| ResNet-50 (ImageNet) | ~25,6 M | 224×224×3 | 1000 | Apache 2.0 (pesos) | Clasificación general, referencia clásica |

La comparación con modelos de propósito general es limitada: este modelo está especializado en un dominio muy concreto y no compite en tareas generales de clasificación. Frente a MobileNetV2 de ImageNet, la diferencia principal es la cabeza de clasificación adaptada a tres clases y el pipeline de preprocesamiento específico. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo distingue tres estados foliares y fue entrenado con imágenes del campus de la Universidad de Brawijaya; su generalización a otras especies, condiciones de iluminación o cámaras no está documentada.
- Dependencia fuerte del preprocesamiento: la inferencia requiere aplicar el pipeline PCD v2 (gamma adaptativa, filtro bilateral, CLAHE, recorte ROI por Otsu) antes de la imagen de 224×224; usar imágenes sin ese preprocesamiento puede degradar gravemente las predicciones.
- Sin métricas publicadas: no hay accuracy, F1 ni matriz de confusión, por lo que no es posible evaluar su fiabilidad antes de desplegarlo.
- Riesgo de sesgo: el dataset procede de un único entorno geográfico y probablemente de un número limitado de especies; el modelo puede fallar sistemáticamente en condiciones no representadas.
- Riesgo de alucinación en sentido amplio: como todo clasificador, siempre emitirá una de las tres etiquetas con una probabilidad, incluso ante imágenes que no sean hojas o que estén fuera de distribución; es necesario aplicar umbrales de confianza y detección de out-of-distribution.
- Limitaciones de idioma: las etiquetas están en indonesio, lo que exige mapeo a otros idiomas en producción.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; conviene revisar la procedencia del dataset primario, que no se documenta.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Formato `.keras` únicamente: no se publican versiones GGUF, ONNX ni TensorFlow Lite, por lo que el despliegue en entornos no-TensorFlow requiere conversión manual.
- Fecha de creación futura (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de confiar en él para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nadijfer/MobileNetV2-Leaf-Freshness
- MobileNetV2 (paper original, Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Documentación de MobileNetV2 en Keras: https://keras.io/api/applications/mobilenet/
- Documentación de `preprocess_input` de MobileNetV2: https://www.tensorflow.org/api_docs/python/tf/keras/applications/mobilenet_v2/preprocess_input
- Repositorio de TensorFlow: https://github.com/tensorflow/tensorflow
- Repositorio de Keras: https://github.com/keras-team/keras
- Documentación de `huggingface_hub` para descarga de modelos: https://huggingface.co/docs/huggingface_hub
- OpenCV (usado en el pipeline de preprocesamiento): https://opencv.org/
