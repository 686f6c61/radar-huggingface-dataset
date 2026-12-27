# lansing/MegaDetector-V6-yolov10-c-ONNX-int8

## Resumen

MegaDetector V6 (YOLOv10-C) en formato ONNX INT8 es una version cuantizada del detector de objetos de fauna salvaje MegaDetector, desarrollado originalmente por Microsoft. Este repositorio, publicado por el usuario lansing, exporta el modelo a ONNX con cuantizacion INT8 (perfil QDQ blanket sobre Conv, Add y MaxPool, pesos simetricos por canal, con exclusiones en las capas model.0, model.10 y model.23) calibrado sobre una muestra del dataset original de camaras trampa.

El modelo resuelve la deteccion de tres clases sobre imagenes de camaras trampa: `animal`, `person` y `vehicle`. Su relevancia practica radica en que la cuantizacion INT8 reduce el tamano y acelera la inferencia en CPU y dispositivos de borde, algo clave para procesar grandes volumenes de imagenes de camaras trampa en campo o en servidores sin GPU. La arquitectura subyacente es YOLOv10-C, una red convolucional de deteccion en una sola etapa orientada a objetos pequenos y medianos en escenas naturales.

El repositorio ocupa aproximadamente 0,1 GB e incluye doce variantes ONNX que cubren dos formatos de entrada (uint8 NHWC y float32 NCHW), tres resoluciones (320, 448 y 640) y dos formatos de salida (`det` y `v9`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10-C (red convolucional de deteccion en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 QDQ (per-channel symmetric weights) |
| Idiomas soportados | no aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo deriva de MegaDetector V6 con backbone YOLOv10-C, una arquitectura convolucional de deteccion en una sola etapa disenada para equilibrar precision y coste computacional. La salida se ofrece en dos layouts: `det` (formato compacto de 6 columnas por deteccion) y `v9` (layout estilo YOLOv9 con tensor de forma [1, 7, 300]). El numero maximo de detecciones por imagen es 300. Las tres clases son `0=animal`, `1=person` y `2=vehicle`.

La cuantizacion aplicada es INT8 QDQ con un perfil blanket sobre las operaciones Conv, Add y MaxPool, con pesos simetricos por canal y exclusiones explicitas en las capas model.0, model.10 y model.23. La calibracion se realizo sobre una muestra del dataset original de camaras trampa. No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica), la composicion exacta del dataset ni si el modelo base empleo tecnicas de RLHF o DPO. El modelo fue exportado con la herramienta megadetector-v6-engine (revision f81148f).

## Capacidades

- Deteccion de objetos en imagenes mediante YOLOv10-C en una sola etapa.
- Tres clases: animal, persona y vehiculo.
- Hasta 300 detecciones por imagen.
- Salida en dos formatos: `det` (formato compacto [1, 300, 6]) y `v9` (layout YOLOv9).
- Doce variantes que cubren dos tipos de entrada (uint8 NHWC y float32 NCHW) y tres resoluciones (320, 448 y 640).
- No soporta texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Monitorizacion de fauna con camaras trampa: procesar lotes de imagenes para contar y localizar animales, personas y vehiculos, con las variantes de 640 para maximizar la precision en objetos pequenos.
- Triage automatico de grandes volumenes de imagenes en campo: usar la variante uint8 NHWC de 320 para filtrar imagenes con detecciones antes de pasar las candidatas a resolucion mayor.
- Deteccion de intrusiones humanas en areas protegidas: la clase `person` permite alertar de presencia humana en zonas de conservacion.
- Seguimiento de vehiculos en pistas y accesos rurales: la clase `vehicle` sirve para inventariar trafico no autorizado en zonas de camaras trampa.
- Despliegue en dispositivos de borde sin GPU: la cuantizacion INT8 y el formato ONNX permiten inferencia en CPU o aceleradores ligeros (NCS, Jetson, CPU ARM) en estaciones remotas.
- Integracion en pipelines de investigacion ecologica: usar el formato `v9` o `det` para alimentar bases de datos de biodiversidad y analisis estadisticos.
- Aplicaciones en tiempo real en camaras conectadas: la variante de 320 reduce latencia para clasificar flujos de video o imagenes periodicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona que `manifest.json` contiene tamano por archivo, SHA-256 y resultados de validacion, pero no se incluyen cifras concretas de precision ni latencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 0,1 GB y cada variante ONNX individual es significativamente menor.
- GPU recomendadas: no especificadas por el autor; el modelo es sensiblemente mas ligero que modelos de lenguaje de gran tamano, por lo que cualquier GPU consumer de gama media o superior (por ejemplo RTX 3060 o RTX 4090) es mas que suficiente, y tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquiera; el cuello de botella principal es la resolucion de entrada (320/448/640), no la VRAM.
- Opciones de despliegue: ONNX Runtime, TensorRT (conversion desde ONNX), OpenVINO, YOLOv10 utilities basadas en ONNX, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| MegaDetector V6 YOLOv10-C ONNX INT8 (este) | ONNX INT8 | animal, person, vehicle | AGPL-3.0 | Hugging Face (lansing) |
| MegaDetector V6 YOLOv10-C ONNX (base) | ONNX | animal, person, vehicle | no disponible en la informacion | Hugging Face (lansing) |
| MegaDetector original (microsoft/megadetector) | varios (PyTorch/TF) | animal, person, vehicle | no disponible en la informacion | GitHub de Microsoft |

No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada, por lo que no se ofrece comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo se entrena sobre un dataset de camaras trampa del que no se detallan caracteristicas.
- Riesgo de alucinacion: como detector de objetos, puede producir falsos positivos y falsos negativos, especialmente en objetos pequenos o parcialmente ocultos.
- Limitaciones de idioma: no aplica (modelo de vision).
- Restricciones de licencia: la licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; para uso comercial cerrado puede requerirse revisar compatibilidad o negociar licencia con el autor del modelo base.
- Las salidas deben interpretarse segun el formato elegido (`det` o `v9`); las coordenadas las `det` estan en pixeles de la imagen de entrada.
- No se ofrecen cifras de precision ni validacion en la model card fuera de la referencia a `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX-int8
- Modelo base: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX
- Upstream MegaDetector: https://github.com/microsoft/megadetector
- Exportador megadetector-v6-engine: https://github.com/lansing/megadetector-v6-engine
