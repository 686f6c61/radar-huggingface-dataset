# lansing/MegaDetector-V6-yolov10-c-ONNX-int8

## Resumen

MegaDetector V6 en su variante YOLOv10-C exportada a ONNX y cuantizada a INT8 es un detector de objetos especializado en vida silvestre, desarrollado originalmente por Microsoft (repositorio `microsoft/megadetector`) y redistribuido por el usuario `lansing` en Hugging Face. El modelo detecta tres clases: animal, persona y vehículo, una taxonomía pensada para el filtrado automático de imagenes de camaras de trampa (camera traps) en proyectos de ecologia y conservacion.

La ficha corresponde a una cuantizacion INT8 QDQ con perfil blanket sobre las operaciones Conv, Add y MaxPool, con pesos simetricos por canal y exclusiones en las capas `model.0`, `model.10` y `model.23`. Se ofrecen 12 variantes ONNX que cubren tres resoluciones de entrada (320, 448 y 640 pixeles), dos formatos de tensor (uint8 NHWC y float32 NCHW) y dos layouts de salida (formato `det` de 6 columnas y formato `v9` con eje de 7 canales).

Es relevante ahora porque permite ejecutar un detector de fauna de ultima generacion en CPU, dispositivos de borde o GPUs modestas sin sacrificar el formato de integracion esperado por los pipelines de MegaDetector, con un tamano total de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10-C (detector de objetos de una etapa, familia YOLO) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 320, 448 o 640 pixeles) |
| Tipos de cuantizacion | INT8 QDQ (perfil blanket: Conv + Add + MaxPool; pesos simetricos por canal; exclusiones `model.0`, `model.10`, `model.23`) |
| Idiomas soportados | no disponible (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12 ficheros: `uint8` NHWC y `float32` NCHW; salidas `det` y `v9`) |

Detalle de entradas y salidas por fichero:

| Variante de fichero | Entrada | Salida |
|---|---|---|
| `_det_320` / `_det_448` / `_det_640` (uint8 NHWC) | `uint8 [1, N, N, 3]` | `float32 [1, 300, 6]` |
| `_v9_320` / `_v9_448` / `_v9_640` (uint8 NHWC) | `uint8 [1, N, N, 3]` | `float32 [1, 7, 300]` |
| `_det_*` (float32 NCHW) | `float32 [1, 3, N, N]` | `float32 [1, 300, 6]` |
| `_v9_*` (float32 NCHW) | `float32 [1, 3, N, N]` | `float32 [1, 7, 300]` |

## Arquitectura y entrenamiento

El modelo base es YOLOv10-C, un detector de una etapa de la familia YOLOv10 que, en su version original, emplea entrenamiento sin NMS (non-maximum suppression) mediante asignacion dual consistente. La exportacion a ONNX conserva la cabeza de deteccion en dos layouts: `det`, con coordenadas en pixeles de entrada y 6 columnas por deteccion, y `v9`, con el layout estilo YOLOv9 de 7 canales y 300 candidatos por imagen en el eje correspondiente.

La cuantizacion es INT8 QDQ (Quantize-Dequantize) con un perfil blanket aplicado a las operaciones Conv, Add y MaxPool, pesos simetricos por canal y exclusiones explicitas en las capas `model.0`, `model.10` y `model.23`. El proceso de calibracion se realizo sobre el conjunto comprometido en el repositorio (`committed set`). El exportador utilizado es `megadetector-v6-engine` en la revision `2e1b79a`. No se disponen de datos sobre el numero de tokens, la composicion del dataset de entrenamiento original ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Deteccion de objetos en imagenes para tres clases: `0=animal`, `1=person`, `2=vehicle`.
- Salida con hasta 300 detecciones por imagen, con coordenadas en pixeles de entrada en la variante `det`.
- Compatible con dos formatos de tensor de entrada: `uint8` NHWC (tipico de pipelines con TensorFlow Lite o carga directa de imagenes) y `float32` NCHW (tipico de PyTorch/ONNX Runtime con normalizacion previa).
- Tres resoluciones de entrada seleccionables (320, 448 y 640 pixeles) para intercambiar precision por velocidad.
- Inferencia cuantizada a INT8, pensada para despliegue en CPU y dispositivos de borde.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues por su naturaleza de modelo de vision.

## Casos de uso

- Filtrado de imagenes de camaras de trampa en proyectos de conservacion: el modelo clasifica cada captura en animal, persona o vehiculo, lo que permite descartar imagenes vacias o con presencia humana antes de un analisis biologico mas profundo. La salida de hasta 300 detecciones con coordenadas en pixeles encaja directamente con los pipelines de MegaDetector existentes.
- Monitorizacion remota de fauna con hardware de bajo consumo: al estar cuantizado a INT8 y disponible en formato ONNX, se puede ejecutar en Raspberry Pi, mini-PCs o SoCs con acelerador NPU, procesando lotes de imagenes durante la noche en campo.
- Analisis de trafico en reservas naturales y parques: la clase `vehicle` permite contabilizar vehiculos en carreteras y accesos, mientras que la clase `person` permite detectar intrusiones o actividades de cazadores furtivos.
- Procesamiento por lotes en entornos sin GPU: las variantes `float32` NCHW funcionan con ONNX Runtime en CPU; la variante INT8 reduce el coste computacional para volcados de decenas de miles de imagenes.
- Integracion en pipelines de vision con OpenCV o NumPy: las variantes `uint8` NHWC aceptan tensores listos para alimentar sin conversion de tipo ni normalizacion intermedia, simplificando el preprocesado en aplicaciones de escritorio o servidor.
- Seleccion adaptativa de resolucion en produccion: para imagenes de baja calidad o campos de vision amplios se puede usar la entrada 640, mientras que para deteccion rapida a gran escala se puede emplear la entrada 320, manteniendo el mismo contrato de salida.
- Validacion y auditoria de detecciones: el layout `v9` con 300 candidatos y 7 canales permite aplicar umbrales propios de confianza o hacer NMS manual si el pipeline del usuario lo requiere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que `manifest.json` incluye resultados de validacion por fichero (tamano, SHA-256 y validacion), pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB y cada variante ONNX es un subconjunto de ese total, por lo que la huella de memoria es muy reducida y compatible con CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por la naturaleza del modelo (detector YOLO-C pequeno cuantizado a INT8), cualquier GPU consumer o de datacenter moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo con holgura.
- Compatibilidad con GPU consumer: si, el modelo cabe en cualquier GPU consumer actual y tambien en CPU; las variantes INT8 estan pensadas para entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT (a traves de la conversion desde ONNX), OpenCV DNN, y frameworks de servido que acepten formato ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MegaDetector V6 YOLOv10-C ONNX INT8 (este) | no disponible | 320 / 448 / 640 pixeles | AGPL-3.0 | Hugging Face (`lansing/MegaDetector-V6-yolov10-c-ONNX-int8`) |
| MegaDetector V6 YOLOv10-C ONNX (base, sin cuantizar) | no disponible | 320 / 448 / 640 pixeles | AGPL-3.0 | Hugging Face (`lansing/MegaDetector-V6-yolov10-c-ONNX`) |
| MegaDetector upstream (`microsoft/megadetector`) | no disponible | segun version | AGPL-3.0 | GitHub (`microsoft/megadetector`) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso del modelo en servicios en red puede obligar a liberar el codigo fuente del servicio. Revisar implicaciones antes de uso comercial.
- El modelo esta especializado en tres clases (`animal`, `person`, `vehicle`); no detecta especies concretas ni otras categorias.
- Al tratarse de una cuantizacion INT8 con perfil blanket y exclusiones en tres capas, puede haber una perdida de precision respecto al modelo en punto flotante; no se han publicado metricas de esa perdida en la informacion disponible.
- Riesgo de falsos positivos y falsos negativos en condiciones de baja iluminacion, oclusion o imagenes nocturnas, habitual en camaras de trampa; no se documentan evaluaciones especificas al respecto.
- La salida `det` con coordenadas en pixeles de entrada exige reescalar si el pipeline espera coordenadas normalizadas.
- La model card no detalla el conjunto de calibracion (`committed set`) ni si cubre condiciones de campo diversas; la reproducibilidad de la cuantizacion depende de ese conjunto.
- No se dispone de informacion sobre sesgos del modelo ni sobre evaluaciones por subpoblacion (por ejemplo, diferentes especies o vehiculos).
- La variante `v9` devuelve 7 canales por candidato; si el consumidor espera el layout `det` debe seleccionar el fichero correspondiente o transformar la salida.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX-int8
- Modelo base en Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX
- Repositorio upstream de MegaDetector: https://github.com/microsoft/megadetector
- Exportador `megadetector-v6-engine` (revision `2e1b79a`): https://github.com/lansing/megadetector-v6-engine
