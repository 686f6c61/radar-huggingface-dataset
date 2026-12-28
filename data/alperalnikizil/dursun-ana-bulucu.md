# alperalnikizil/dursun-ana-bulucu

## Resumen

Dursun ana bulucu es una copia sin modificar del detector de abejas reinas de Gratheon, publicada en Hugging Face por el usuario alperalnikizil. Se trata de un modelo de detección de objetos basado en YOLOv8n, la variante "nano" de la familia YOLOv8 de Ultralytics, entrenado para una única clase: la abeja reina (queen). El título en turco ("ana arı bulucu") significa literalmente "buscador de abejas reinas".

El modelo resuelve una tarea muy específica de visión por computador dentro del ámbito apícola: localizar la reina en imágenes de colmenas, lo que permite monitorización automatizada de colmenas y conteo o seguimiento de la reina en sistemas de apicultura digital. Al estar basado en YOLOv8n, es un detector de pequeño tamaño pensado para inferencia rápida, incluso en hardware modesto o en dispositivos de borde.

La relevancia de esta ficha es limitada: el repositorio es una réplica de terceros (licencia AGPL-3.0) con 0 descargas y 0 likes en el momento de la publicación, y no aporta documentación adicional sobre el entrenamiento, los datos ni las métricas. Todo el crédito corresponde al autor original del proyecto Gratheon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics, YOLOv8 variante nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Clases detectadas | 1 (queen) |
| Punto de operacion / tamano | 512 nokta (512 puntos), segun la model card |
| Pipeline Hugging Face | object-detection |
| Tamano del repo | 0.0 GB (no disponible metadatos reales) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLOv8n, la arquitectura convolutional de detección de objetos de Ultralytics en su variante más pequeña. Detecta una única clase, "queen", aunque la model card del repositorio no detalla la estructura interna (cabezal, backbone, número exacto de parámetros) ni el proceso de entrenamiento.

La model card indica que se trata de una copia literal del modelo original de Gratheon `models-queen-bee-detector` (versión `ff7f520`), con un archivo `best.pt` cuya suma SHA-256 se declara como `680971b933ff0581e6a3d7520e5396bbd57b84ec14aff77cf16bd2ed9c20e544`. No se documentan número de tokens (no aplica), tamaño del dataset, composición de imágenes, ni técnicas como RLHF (no aplica a un detector). El campo "512 nokta" sugiere un tamaño de imagen de entrada o de puntos de anclaje, pero no se aclara en la model card.

## Capacidades

- Detección de objetos de una sola clase: abeja reina (queen) en imágenes de colmenas.
- Localización con cajas delimitadoras, formato estándar de YOLOv8 (`boxes` con coordenadas y confianza).
- Inferencia en imagen, apta para vídeo/fotogramas en pipelines de visión por computador.
- No dispone de capacidades de texto, razonamiento, código, matemáticas ni visión general más allá de la clase entrenada.
- No soporta tool calling ni agentes multi-paso (no aplica a un modelo de detección).
- No dispone de capacidades multilingües (no aplica).
- No hay modo de pensamiento, visión multimodal ni audio más allá de la detección.

## Casos de uso

- Monitorización de colmenas en tiempo real: el modelo localiza la abeja reina en vídeo de una cámara instalada en la entrada o interior de la colmena, permitiendo alertar si la reina no aparece en un periodo.
- Apicultura digital y trazabilidad: integrar el detector en una aplicación que cuente o registre la localización de la reina por colmena, generando historial para estudios de salud de la colonia.
- Sistemas de inspección asistida: procesar fotografías de paneles de colmena tomadas por el apicultor para marcar automáticamente la posición de la reina y facilitar la revisión manual.
- Investigación apícola: automatizar la extracción de instantes clave en grabaciones de larga duración para cuantificar la actividad de la reina.
- Dispositivos de borde en campo: al ser YOLOv8n (variante nano), es viable ejecutar inferencia en Raspberry Pi con acelerador Coral, NVIDIA Jetson o Intel NCS sin necesidad de GPU de servidor.
- Prototipado rápido de pipelines de visión: el archivo `best.pt` se carga directamente con la librería `ultralytics` y se puede probar con API Python en pocas líneas.
- Integración en drones o sistemas agrícolas: detección de reinas como parte de sistemas de inventario de colmenas sobre volúmenes de imágenes capturadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para YOLOv8n en FP32 se suele requerir del orden de un par de GB de VRAM en inferencia (estimación no publicada por el autor). No se ofrecen datos de cuantización específicos.
- GPU recomendadas: cualquier GPU NVIDIA moderna; para YOLOv8n son habituales RTX 3060, RTX 4060, RTX 4090, A100 o H100 (no existen datos oficiales para este modelo concreto).
- Cabe en GPU de consumo: probable, al ser la variante nano (no confirmado en la información proporcionada).
- Opciones de despliegue: Ultralytics (`ultralytics` + `best.pt`), exportación a ONNX, TensorRT, OpenVINO o TFLite según los scripts estándar de Ultralytics (no documentado en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Estado |
|---|---|---|---|---|
| Dursun ana bulucu (este repo) | YOLOv8n | 1 (queen) | AGPL-3.0 | Copia de terceros, 0 descargas |
| Gratheon models-queen-bee-detector (original) | YOLOv8n | 1 (queen) | AGPL-3.0 | Repositorio fuente en GitHub |
| YOLOv8n base (Ultralytics) | YOLOv8n | 80 (COCO) | AGPL-3.0 | Modelo público de referencia |
| Otros detectores apícolas | no disponible | no disponible | no disponible | no disponible |

Nota: no consta ningún otro detector apícola comparable en la información proporcionada.

## Limitaciones y advertencias

- Es una copia no oficial de un modelo de terceros; no se garantiza el soporte, mantenimiento ni la correspondencia del SHA-256 declarado con el archivo realmente servido.
- La model card es mínima: no documenta dataset, hiperparámetros, métricas (mAP, precisión, recall) ni condiciones de evaluación.
- Dibujo de sesgos no documentado: la clase "queen" puede confundirse con otras abejas si no se dispone de umbral de confianza ajustado; no hay datos de errores conocidos.
- Riesgo de falsos positivos y falsos negativos en condiciones de iluminación variables, oclusión y cámaras de baja resolución, típicas de la monitorización de colmenas en campo (caveat general para detectores YOLO, no documentado específicamente).
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red, lo que puede afectar a productos comerciales que integren el modelo; hay que revisar la compatibilidad con el software propietario.
- No se declara el idioma ni metadatos adicionales; tampoco se han publicado demos ni guías de uso en el repo.
- No recomendado como único componente en producción para decisiones críticas sobre salud de colmenas sin validación local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alperalnikizil/dursun-ana-bulucu
- Repositorio original (Gratheon): https://github.com/Gratheon/models-queen-bee-detector
- Versión referenciada del original: commit `ff7f520`
- Ultralytics YOLOv8 (documentación de la arquitectura base): no se incluye enlace específico en la información proporcionada.
