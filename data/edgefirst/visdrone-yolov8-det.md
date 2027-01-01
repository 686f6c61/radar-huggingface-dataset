# EdgeFirst/visdrone-yolov8-det

## Resumen

`EdgeFirst/visdrone-yolov8-det` es un paquete de modelos de deteccion de objetos basados en la arquitectura YOLOv8, desarrollado por EdgeFirst y ajustado sobre el conjunto de datos VisDrone2019-DET para deteccion de objetos pequenos en imagenes aereas captadas por drones. El repositorio distribuye variantes en escala Nano, Small y Medium, exportadas a ONNX y TFLite con cuantizacion INT8 para su despliegue en hardware de borde con aceleradores NPU (NXP, Hailo, Jetson, Qualcomm).

El modelo resuelve el problema de la deteccion de objetos de muy baja resolucion en escenas aereas de gran angular, donde los objetos ocupan pocos pixeles. Para ello, el autor publica resultados con distintas resoluciones de entrada (640, 1280 y 1344x768) y modos de inferencia, incluyendo inferencia por mosaico (tiled), que permiten equilibrar precision y coste computacional segun las capacidades del dispositivo.

Es relevante ahora porque los despliegues de vision por computador en drones y sistemas embebidos requieren modelos ligeros y cuantizados que funcionen en NPU con presupuestos de latencia ajustados. La combinacion de variantes Nano/Small/Medium con formatos ONNX y TFLite cubre ese rango sin necesidad de reentrenar el modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector one-stage basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (etiqueta del repositorio); FP32 en los artefactos ONNX evaluados |
| Idiomas soportados | no aplica (deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite |

Variantes anunciadas en la model card: Nano, Small y Medium. El repositorio ocupa 4.5 GB e incluye artefactos con resoluciones de entrada 640, 1280 y 1344x768, ademas de una variante de inferencia por mosaico (tiled).

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8, un detector de una fase con backbone CNN, cuello de agregacion de caracteristicas y cabezas de prediccion ancla-libres (anchor-free). El ajuste se realiza sobre VisDrone2019-DET, un conjunto de imagenes aereas tomadas por drones con diez clases de objetos y abundantes instancias de tamano pequeno.

El autor publica metricas en el model-index para distintos compromisos entre resolucion de entrada y precision: entradas de 640, 1280 y 1344x768, con resultados medidos en FP32 sobre ONNX. El aumento de resolucion de 640 a 1280 o 1344x768 mejora de forma sustancial la deteccion de objetos pequenos (por ejemplo, APs pasa de 10.14 a 20.02 en Nano con 1280). El repositorio incluye etiquetas que indican soporte para NPU, TFLite y cuantizacion INT8 en plataformas NXP, Hailo, Jetson y Qualcomm. No se detalla en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de aumento especificas.

## Capacidades

- Deteccion de objetos en imagenes aereas y de gran angular, con enfasis en objetos pequenos.
- Clasificacion en las clases de VisDrone2019-DET (categorias de trafico y peatones propias del conjunto).
- Inferencia en resoluciones multiples: 640, 1280 y 1344x768.
- Inferencia por mosaico (tiled) para procesar imagenes de alta resolucion y recuperar objetos pequenos.
- Exportacion a ONNX y TFLite, con soporte declarado para cuantizacion INT8.
- Despliegue en hardware de borde con NPU (NXP, Hailo, Jetson, Qualcomm).
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Vigilancia con drones: deteccion de peatones y vehiculos en imagenes aereas de gran angular usando la variante de 1280 o 1344x768 para maximizar la recuperacion de objetos pequenos.
- Monitorizacion de trafico urbano: conteo y localizacion de vehiculos en secuencias aereas, con la variante Medium a 640 para un equilibrio entre precision y coste.
- Inspeccion de infraestructuras con UAV: deteccion de elementos en imagenes de alta resolucion mediante inferencia tiled, dividiendo el fotograma en teselas para no perder objetos pequenos.
- Sistemas de seguridad perimetral en borde: despliegue INT8 en NPU de Qualcomm o Hailo para deteccion en tiempo real con bajo consumo energético.
- Analisis de imagenes satelitales de baja altitud: procesamiento por lotes con ONNX en GPU o CPU para generar detecciones sobre datasets aereos existentes.
- Investigacion academica en deteccion de objetos pequenos: uso de los artefactos publicados como linea base reproducible sobre VisDrone2019-DET val.
- Integracion en pipelines embebidos con TFLite: ejecucion en dispositivos con aceleracion NPU (NXP, Jetson) para deteccion continua a bordo de un dron.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (VisDrone2019-DET val, ONNX FP32, `verified: false`):

| Variante / entrada | AP | AP50 | AP75 | APs | APm | APl | AR@100 | ARs |
|---|---|---|---|---|---|---|---|---|
| Nano 640 | 18.6 | 32.57 | 18.11 | 10.14 | 27.89 | 45.53 | 31.12 | 21.21 |
| Small 640 | 22.28 | 38.47 | no disponible | 13.78 | no disponible | no disponible | no disponible | no disponible |
| Medium 640 | 25.14 | 42.14 | no disponible | 15.89 | no disponible | no disponible | no disponible | no disponible |
| Nano 1280 | 29.41 | 48.26 | 29.97 | 20.02 | 40.91 | 49.15 | 44.38 | 35.81 |
| Small 1280 | 32.77 | 53.01 | no disponible | 24.05 | no disponible | no disponible | no disponible | no disponible |
| Medium 1280 | 35.88 | 56.96 | no disponible | 26.69 | no disponible | no disponible | no disponible | no disponible |
| Nano 1344x768 | 30.29 | 49.23 | 30.87 | 21.6 | 41.61 | 53.41 | 46.09 | 37.2 |
| Small 1344x768 | 34.5 | 55.59 | no disponible | 25.91 | no disponible | no disponible | no disponible | no disponible |
| Medium 1344x768 | 36.89 | 58.87 | no disponible | 28.46 | no disponible | no disponible | no disponible | no disponible |
| Nano tiled | no disponible | no disponible | no disponible | 19.98 | no disponible | no disponible | no disponible | no disponible |

Observaciones: la resolucion de entrada tiene un impacto mayor que la escala del modelo en la deteccion de objetos pequenos; Nano a 1280 (AP 29.41) supera a Medium a 640 (AP 25.14). No se han publicado resultados de latencia, throughput ni metricas en INT8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; dependera de la variante y de la resolucion de entrada (Nano/Small/Medium) y de si se usa FP32 o INT8.
- GPU recomendadas: no disponible; el autor apunta a aceleradores de borde (NPU) en lugar de GPU de centro de datos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque el formato ONNX en FP32 permite ejecucion en GPU de consumo con la precision y latencia sin documentar.
- Plataformas de despliegue declaradas: NXP, Hailo, Jetson, Qualcomm, con soporte de TFLite y ONNX e INT8.
- Runtimes recomendados: ONNX Runtime y TFLite (segun los formatos publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Licencia | Formatos | Notas |
|---|---|---|---|---|
| EdgeFirst/visdrone-yolov8-det | YOLOv8 (Nano/Small/Medium) | AGPL-3.0 | ONNX, TFLite (INT8) | Ajustado a VisDrone2019-DET, multiplataforma NPU |
| YOLOv8 base (Ultralytics, COCO) | YOLOv8 | AGPL-3.0 | PyTorch, ONNX, TFLite | No ajustado a imagenes aereas; clases COCO |
| Modelos especializados en VisDrone (varios autores) | YOLO/CNN | variables | habitualmente PyTorch | No disponible en la informacion proporcionada |

No se dispone de resultados comparativos directos frente a otros modelos en la informacion proporcionada; cualquier comparacion deberia hacerse ejecutando los mismos artefactos sobre VisDrone2019-DET val.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar a productos comerciales y a servicios en red; revisar el cumplimiento antes de un uso propietario.
- Sesgos del dataset: el desempeno esta ligado a VisDrone2019-DET (condiciones de iluminacion, altitud, tipos de objetos y geografia del conjunto); puede degradarse en otros dominios.
- Riesgo de falsos positivos y falsos negativos en objetos muy pequenos; la metrica APs es baja en resoluciones de 640.
- Todas las metricas publicadas figuran como `verified: false` y se miden en FP32 sobre ONNX; no hay resultados publicados para INT8 ni para TFLite.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento ni tool calling.
- El repositorio ocupa 4.5 GB; la gestion de disco y la descarga de variantes individuales deben planificarse.
- No se especifican los parametros ni el coste computacional de cada variante, lo que dificulta la planificacion de presupuesto de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/EdgeFirst/visdrone-yolov8-det
- Model card (README): https://huggingface.co/EdgeFirst/visdrone-yolov8-det/blob/main/README.md
- VisDrone2019-DET (dataset): no disponible como enlace en la informacion proporcionada
- Paper original de YOLOv8: no disponible en la informacion proporcionada
- Repositorio de EdgeFirst: no disponible en la informacion proporcionada
