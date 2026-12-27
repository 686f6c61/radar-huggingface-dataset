# lansing/MegaDetector-V6-apa-rtdetr-e-ONNX-int8

## Resumen
MegaDetector V6 `mdv6-apa-rtdetr-e` es un modelo de deteccion de objetos especializado en fauna salvaje, personas y vehiculos, exportado a ONNX y cuantizado a INT8. Lo publica el usuario de Hugging Face `lansing` como cuantizacion del modelo base `lansing/MegaDetector-V6-apa-rtdetr-e-ONNX`, que a su vez deriva del framework RT-DETR (Real-Time DEtection TRansformer) y de la familia MegaDetector, ampliamente usada en ecologia y fototrampeo (camera traps).

El modelo clasifica cada deteccion en tres clases: `0=animal`, `1=person` y `2=vehicle`, devolviendo hasta 300 cajas por imagen. El repo empaqueta 18 variantes ONNX que cubren dos formatos de entrada (uint8 NHWC y float32 NCHW) y tres resoluciones de trabajo (320, 448 y 640 px), con tres contratos de salida distintos (`native`, `det` y `v9`). Esta cuantizacion INT8 busca reducir el coste de inferencia en CPU y dispositivos de borde, algo relevante para procesar grandes volumenes de imagenes de camaras trampa sin GPU.

Es relevante ahora porque MegaDetector es el estandar de facto para automatizar el filtrado y censo de imagenes de fauna, y la disponibilidad de variantes ONNX INT8 con resoluciones multiples facilita desplegarlo en pipelines locales y entornos con recursos limitados. El repositorio ocupa 6,6 GB, dato coherente con empaquetar las 18 variantes mencionadas y el archivo `manifest.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (detector transformer con decodificador DETR), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 320, 448 o 640 px) |
| Tipos de cuantizacion | INT8 (QDQ: Conv en todo el grafo; Add y MaxPool solo en el backbone; cabezas de deteccion en float32; asimetrico por tensor con escalas recomputadas en 320 y 448) |
| Idiomas soportados | no disponible (modelo visual; clases fijas en tres categorias) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (18 ficheros discriminados por input: uint8-nhwc / fp32-nchw, y output: native / det / v9, en resolucion 320 / 448 / 640) |

## Arquitectura y entrenamiento
La arquitectura subyacente es RT-DETR, un detector basado en transformer que combina un backbone convolucional con un decodificador de tipo DETR y consultas aprendidas, produciendo hasta 300 detecciones por imagen. El pipeline de exportacion se apoya en el repositorio `lyuwenyu/RT-DETR` y en el exportador `lansing/megadetector-v6-engine` (revision `d65fe9f`). El modelo base es `lansing/MegaDetector-V6-apa-rtdetr-e-ONNX`, del cual esta ficha es una version cuantizada (relacion `quantized`).

La cuantizacion aplicada es INT8 QDQ con convoluciones cuantizadas en todo el grafo, operadores Add y MaxPool cuantizados unicamente en el backbone, y cabezas de deteccion mantenidas en float32 para preservar precision en la salida final. Las escalas de cuantizacion estan embebidas para la resolucion de 640 px y se recomputan desde el conjunto de calibracion para 320 y 448 px. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de clases ni si se aplico RLHF/DPO (no disponible).

## Capacidades
- Deteccion de objetos en imagenes en tres clases: animal, persona y vehiculo.
- Salida de hasta 300 detecciones por imagen con logits (`pred_logits`) y cajas (`pred_boxes`).
- Tres contratos de salida compatibles con distintos consumidores: `native` (dos tensores RT-DETR), `det` (matriz `[1, 300, 6]` estilo deteccion tradicional) y `v9` (layout estilo YOLOv9 `[1, 7, 300]`).
- Dos formatos de entrada: uint8 NHWC `[1, S, S, 3]` en rango 0-255, y float32 NCHW `[1, 3, S, S]` en rango 0-1.
- Trabajo a tres resoluciones fijas: 320, 448 y 640 px.
- Apropiado para imagenes de camaras trampa (camera traps) en entornos de fauna salvaje.
- No dispone de tool calling, agentes, ni capacidades de texto, audio o razonamiento: es un modelo puramente de vision por deteccion.

## Casos de uso
- Procesado masivo de imagenes de camaras trampa: aplicar la variante `uint8-nhwc` en 320 o 448 px para filtrar imagenes sin fauna y priorizar las que contienen animales, reduciendo el coste frente a resoluciones mayores.
- Censo y monitorizacion de fauna: usar la variante a 640 px con salida `det` para obtener cajas precisas y alimentar downstream conteos por especie o densidad de avistamientos.
- Deteccion de intrusiones humanas en areas protegidas: la clase `person` permite alertar cuando aparece una persona en zonas de seguimiento ecologico.
- Control de trafico de vehiculos en pistas forestales: la clase `vehicle` posibilita cuantificar paso de vehiculos en caminos de acceso monitorizados.
- Despliegue en borde en CPU: la cuantizacion INT8 con cabezas en float32 reduce el peso y el coste de inferencia, haciendo viable el analisis local en mini-PC o dispositivos embebidos con ONNX Runtime.
- Integracion en pipelines de investigacion: los tres formatos de salida (`native`, `det`, `v9`) permiten conectar el modelo con librerias existentes tipo Ultralytics o con pipelines propios que esperan el contrato RT-DETR.
- Flujos de pre-etiquetado en anotacion manual: usar las cajas generadas como borrador para revisores humanos en proyectos de etiquetado de fauna y reducir tiempo de anotacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; al ser un detector RT-DETR en ONNX INT8 conviene consultar `manifest.json` del repo, que incluye tamano y SHA-256 por fichero.
- GPU recomendadas: no se especifican. Al tratarse de un modelo ONNX, puede ejecutarse en cualquier GPU compatible con ONNX Runtime (CUDA / TensorRT) o en CPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el caracter INT8 y la entrada fija a 320/448/640 px, pero la model card no aporta requisitos de recursos.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), TensorRT y otros motores compatibles con ONNX. No se mencionan pesos GGUF, vLLM ni TGI (no aplicables a un detector visual).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Clases | Licencia | Formato |
|---|---|---|---|---|---|
| `lansing/MegaDetector-V6-apa-rtdetr-e-ONNX-int8` | RT-DETR ONNX INT8 | 320 / 448 / 640 | animal, person, vehicle | Apache 2.0 | ONNX |
| `lansing/MegaDetector-V6-apa-rtdetr-e-ONNX` (modelo base) | RT-DETR ONNX | no disponible | no disponible | Apache 2.0 | ONNX |
| Otros MegaDetector anteriores (familia V5 y anteriores) | detectores CNN (YOLO/Faster R-CNN) | no disponible | animal, person, vehicle | varía | varía |
| Otros detectores ONNX INT8 (YOLOv8/v9) | CNN | variable | variable | varía | ONNX |

Los datos de rendimiento comparativo con los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Dominio restringido: solo detecta tres clases (`animal`, `person`, `vehicle`). No identifica especies, y cualquier objeto fuera de esas clases sera ignorado o mal clasificado.
- Resoluciones fijas: cada variante ONNX espera exactamente 320, 448 o 640 px de lado; no admite resoluciones arbitrarias sin redimensionar.
- Cuantizacion INT8: a pesar de mantener las cabezas de deteccion en float32, el backbone convolucional trabaja en INT8, lo que previsiblemente introduce una perdida de precision frente al modelo base (sin datos cuantitativos en esta ficha).
- Calibracion de escalas: las escalas estan embebidas para 640 px y recomputadas para 320 y 448, por lo que la calidad puede variar segun la resolucion; conviene validar el fichero elegido contra una muestra propia.
- Repositorio grande (6,6 GB) por incluir 18 variantes; en produccion conviene descargar solo el fichero necesario.
- Licencia Apache 2.0 permite uso comercial con atribucion; no obstante, no se documentan sesgos del modelo base ni limitaciones especificas de idioma/region en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-e-ONNX-int8
- Modelo base: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-e-ONNX
- Exportador: https://github.com/lansing/megadetector-v6-engine (revision `d65fe9f`)
- RT-DETR original: https://github.com/lyuwenyu/RT-DETR
- Fichero de metadatos (tamanos, SHA-256, validacion): `manifest.json` dentro del repo
