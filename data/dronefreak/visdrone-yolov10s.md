# dronefreak/visdrone-yolov10s

## Resumen

visdrone-yolov10s es un modelo de deteccion de objetos YOLOv10s afinado sobre el conjunto de datos VisDrone-DET (imagenes aereas captadas desde drones) y publicado por el usuario de Hugging Face dronefreak dentro del proyecto DetectionBench. Se trata, por tanto, de un modelo de vision por computador para deteccion de objetos en imagenes de dron, no de un modelo de lenguaje: cuenta con 8.117.170 parametros y genera cajas delimitadoras con sus clases sobre fotogramas aereos.

El modelo parte de los pesos Ultralytics/YOLOv10 y ha sido reentrenado con una receta comun y evaluado de forma homogenea junto al resto del zoo de modelos de DetectionBench (YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR). En el split de test de VisDrone-DET a 1280 px alcanza un mAP@50 del 44,51 % y un mAP@50-95 del 26,28 %, con 55,97 % de precision y 45,61 % de recall.

Su relevancia practica radica en que ofrece una linea base lista para usar en deteccion aerea de pequenos objetos (vehiculos, peatones, bicicletas) con un modelo de solo 8,1 M de parametros, desplegable en GPU de consumo. La contrapartida principal es que el conjunto VisDrone se distribuye bajo licencia CC BY-NC-SA 3.0, lo que restringe el uso comercial de cualquier modelo entrenado con el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector de objetos en una sola etapa, end-to-end) |
| Parametros totales | 8.117.170 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de evaluacion 1280 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; el ejemplo de uso carga `best.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un YOLOv10s, la variante "small" de la familia YOLOv10 presentada en el articulo arXiv:2405.14458 ("YOLOv10: Real-Time End-to-End Object Detection"). YOLOv10 propone una deteccion extremo a extremo sin NMS (non-maximum suppression) mediante entrenamiento con asignacion consistente dual, lo que reduce la latencia de inferencia frente a las variantes YOLO clasicas que requieren postprocesado NMS. El modelo tiene 8,1 M de parametros y un coste declarado de 100,4 B FLOPs a 1280 px.

El afinado se realizo con DetectionBench sobre VisDrone-DET durante un maximo de 100 epocas (detenido en la epoca 84, paciencia 25), con batch automatico, resolucion de 1280 px, optimizador SGD con learning rate 0,01 y semilla 0. El conjunto VisDrone-DET presenta un desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) suman dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras y la clase `others` no tiene instancias anotadas en entrenamiento. Ademas, la densidad media es de unas 53 cajas por imagen, con cerca del 69 % de las cajas ocupando menos del 0,1 % del area de la imagen, lo que refleja el reto de deteccion de objetos pequenos a gran altitud. No se documenta el uso de RLHF ni de tecnicas de alineacion adicionales, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas desde dron en 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor, mas la clase `others` (inutilizable en la practica).
- Inferencia end-to-end sin NMS propia de YOLOv10, con menor coste de postprocesado.
- Deteccion de objetos de muy pequeno tamano (la mayoria de cajas ocupan menos del 0,1 % del area de la imagen) gracias al entrenamiento a 1280 px.
- Prediccion con umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card).
- Integracion directa con la libreria Ultralytics (`YOLO.predict`) y carga de pesos desde el Hub mediante `hf_hub_download`.
- No dispone de tool calling, razonamiento multi-paso, capacidades linguisticas ni modo de pensamiento: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia de trafico aereo desde dron: el modelo detecta vehiculos (car, van, truck, bus) y motos en fotogramas aereos; la clase `car` alcanza 82,15 % de mAP@50, lo que lo hace adecuado para conteo y seguimiento de trafico rodado en video de dron.
- Conteo de peatones en eventos o espacios publicos: las clases pedestrian y people permiten estimar aglomeraciones desde imagenes aereas, aunque con menor precision que los vehiculos (45,08 % y 28,09 % de mAP@50 respectivamente).
- Inspeccion de infraestructuras y aparcamientos: deteccion de vehiculos estacionados en imagenes aereas de alta resolucion; la resolucion de 1280 px y la capacidad de pequenos objetos facilitan el inventario en planos cenitales.
- Linea base de investigacion en deteccion aerea: sirve como referencia reproducible dentro del zoo de DetectionBench para comparar familias YOLO y RF-DETR bajo una receta y evaluacion comunes.
- Sistemas de monitorizacion en tiempo casi real en GPU de consumo: con 8,1 M de parametros y la variante small, es desplegable en tarjetas como la RTX 4070 SUPER, donde la model card reporta latencias de 2,5 a 3,3 ms para modelos small comparables (YOLO11s, YOLOv8s, YOLOv9s) en TensorRT bf16.
- Preprocesado para pipelines de analitica de video: usar el detector como primera etapa que genera cajas y clases, y encadenar despues modelos de seguimiento o clasificacion de escenas sobre los recortes detectados.
- Prototipado de aplicaciones de agricultura o cartografia aerea: deteccion de elementos sobre ortofotos de dron en entornos de investigacion no comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de VisDrone-DET a 1280 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 44,51 |
| mAP@50-95 (%) | 26,28 |
| Precision (%) | 55,97 |
| Recall (%) | 45,61 |

Resultados por clase del modelo:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| pedestrian | 45,08 | 19,12 |
| people | 28,09 | 10,43 |
| bicycle | 21,19 | 10,01 |
| car | 82,15 | 53,55 |
| van | 47,92 | 33,41 |
| truck | 53,03 | 35,53 |
| tricycle | 30,22 | 17,05 |
| awning-tricycle | 26,75 | 16,39 |
| bus | 64,83 | 47,10 |
| motor | 45,88 | 20,26 |
| others | 0,00 | 0,00 |

Comparativa dentro del zoo de DetectionBench (receta y evaluacion comunes; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no disponible |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| **YOLOv10s (este modelo)** | **44,51** | **26,28** | **55,97** | **45,61** | no disponible |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no disponible |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,1 M de parametros y pesos en precision completa el modelo ocupa decenas de MB (el repo completo pesa 0,1 GB); la VRAM real la determina la resolucion de entrada (1280 px) y el batch, pero cabe con holgura en cualquier GPU con 4 GB o mas. No se publican mediciones de VRAM.
- GPU recomendadas: RTX 4070 SUPER se uso para las mediciones de latencia del zoo; por tamano es apto para RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para produccion a gran escala, A100 o H100 permiten mayor batch.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 4 GB de VRAM; el modelo es de la variante small (8,1 M de parametros).
- Opciones de despliegue: Ultralytics (PyTorch) por defecto; TensorRT (usado en las mediciones de latencia); exportacion estandar de Ultralytics a otros formatos (ONNX, etc.) no documentada explicitamente en la model card.
- Latencia y throughput estimados: no se ha medido la latencia de este modelo concreto (marcado con guion en el zoo). Como referencia del mismo segmento, YOLO11s y YOLOv8s reportan 2,49 ms y 2,53 ms (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, 1280 px), y YOLO26s 2,65 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (VisDrone-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visdrone-yolov10s (este) | 8,1 M | 1280 px evaluacion | 44,51 | AGPL-3.0 (mas CC BY-NC-SA 3.0 del dataset) | Hugging Face, 249 descargas |
| YOLO11s (DetectionBench) | no disponible | 1280 px | 43,64 | AGPL-3.0 (Ultralytics) | no especificada |
| YOLO26s (DetectionBench) | no disponible | 1280 px | 44,87 | no disponible | no especificada |
| YOLOv8s (DetectionBench) | no disponible | 1280 px | 43,47 | AGPL-3.0 (Ultralytics) | no especificada |
| RF-DETR Small | no disponible | 640 px | 39,13 | no disponible | no especificada |

Frente a YOLO11s y YOLOv8s de la misma escala, visdrone-yolov10s obtiene mejor mAP@50 (44,51 frente a 43,64 y 43,47), aunque YOLOv9s queda ligeramente por encima (45,38). Frente a YOLO26s (44,87) queda a 0,36 puntos. RF-DETR Small y Medium presentan precision mas alta (64-70 %) pero menor mAP@50 en este conjunto.

## Limitaciones y advertencias

- Restriccion de licencia para uso comercial: el conjunto VisDrone se distribuye bajo CC BY-NC-SA 3.0 (solo investigacion no comercial) y, segun la propia model card, esta restriccion se extiende a cualquier modelo entrenado con el, no solo a las imagenes en bruto. Ademas, los pesos se publican bajo AGPL-3.0, lo que impone obligaciones de copyleft a los derivados distribuidos.
- Desequilibrio severo de clases: `car` y `pedestrian` dominan el entrenamiento; `tricycle`, `awning-tricycle` y `bicycle` tienen rendimiento bajo (21-30 % mAP@50) y la clase `others` nunca se detecta (0,00 % de mAP) porque no tiene instancias anotadas en entrenamiento.
- Objetos extremadamente pequenos: cerca del 69 % de las cajas ocupan menos de 0,1 % del area; resolverlas exige mantener alta resolucion de entrada (1280 px o mas), con coste computacional asociado.
- Dominio restringido: entrenado exclusivamente con imagenes aereas de dron; no se debe esperar buen rendimiento en imagenes terrestres, de interior o de otras camaras sin reajuste.
- Riesgo de falsos negativos y positivos en clases raras y escenas muy densas (media de 53 cajas por imagen); recall global del 45,61 %.
- Resultados no verificados: las metricas son declaradas por el autor (campo `verified: false` del model-index) y no se han medido tiempos de inferencia para este modelo concreto.
- Licencia del codigo y de la arquitectura YOLOv10: sujeto a la licencia de Ultralytics (AGPL-3.0), lo que puede afectar a despliegues comerciales o propietarios.
- No soporta texto, audio ni interaccion conversacional: no es apto para tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10s
- Dataset VisDrone-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo YOLOv10: https://arxiv.org/abs/2405.14458
- Articulo original de VisDrone ("Vision meets drones"): https://arxiv.org/abs/1804.07437
- Modelo base: https://huggingface.co/Ultralytics/YOLOv10
