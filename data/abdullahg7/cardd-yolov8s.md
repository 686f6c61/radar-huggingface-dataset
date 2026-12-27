# abdullahg7/cardd-yolov8s

## Resumen

AUTOPS es una familia de modelos YOLO especializados en deteccion y segmentacion de danos en carroceria de vehiculos, desarrollada por abdullahg7 y entrenada sobre el dataset CarDD (Car Damage Detection). El repositorio recoge cuatro versiones de checkpoints (.pt) que cubren deteccion pura (YOLOv8s) y segmentacion de instancias (YOLOv8s-seg, YOLO11s-seg y YOLO26s-seg), orientadas a aplicaciones de seguros, tasacion de siniestros y mantenimiento de flotas.

La version recomendada, V3.0.8.4.226 (YOLO26s-seg), anota 10,4 M de parametros y 34,3 GFLOPs, y alcanza 62,7 AP de caja y 57,9 AP de mascara en COCO AP sobre el split oficial de test de CarDD (374 imagenes, 785 instancias). Segun la model card, supera al mejor modelo del articulo original (DCN+ ResNet-101: 60,6 AP de caja, 57,0 AP de mascara) y es entrenable en una GPU de portatil de 4 GB.

El modelo es relevante porque ofrece segmentacion de dano en tiempo real (14,2 ms por imagen a 736 px en una RTX 3050 Laptop) con un peso de apenas 23,3 MB, lo que permite despliegue en dispositivos modestos para inspeccion visual automatizada de vehiculos sin infraestructura de servidor pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics): deteccion YOLOv8s y segmentacion de instancias YOLOv8s-seg, YOLO11s-seg y YOLO26s-seg |
| Parametros totales | 11,8 M (V2.8.0.196) / 10,1 M (V2.8.4.226) / 10,4 M (V3.0.8.4.226) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto); entrada de imagen a 1024 px (v8s/v8s-seg) o 736 px (11s-seg/26s-seg) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision); la model card declara `language: en` |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (checkpoints de PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

Los modelos son variantes S (small) de la familia YOLO de Ultralytics orientadas a deteccion de objetos y segmentacion de instancias. Las cuatro versiones disponibles en el repo son: V1.8.0.196 (YOLOv8s, solo deteccion), V2.8.0.196 (YOLOv8s-seg), V2.8.4.226 (YOLO11s-seg) y V3.0.8.4.226 (YOLO26s-seg). La nomenclatura sigue el patron `V<version del modelo>.<version de Ultralytics>`.

El entrenamiento se realizo por fine-tuning sobre el dataset CarDD, que cubre seis clases de dano: dent, scratch, crack, glass_shatter, lamp_broken y tire_flat. V1 y V2 se entrenaron con Ultralytics 8.0.196 a tamaño de entrada 1024 px; V2.8.4.226 y V3.0.8.4.226 se entrenaron con Ultralytics 8.4.226 a 736 px. La model card documenta tambien un experimento de entrenamiento multi-escala (multi_scale=0.5, reescalado aleatorio en torno a 736 px, 50 epocas en un NVIDIA L4 de Google Colab) que no supero a V3.0.8.4.226 en ninguna metricas global (60,7 AP de caja y 56,8 AP de mascara) y cuyos pesos no se publicaron. No se dispone de informacion sobre el numero exacto de imagenes de entrenamiento ni del detalle de aumentos de datos empleados.

## Capacidades

- Deteccion de objetos (bounding boxes) de seis tipos de dano en carroceria de vehiculos.
- Segmentacion de instancias (mascaras) para los cuatro checkpoints con sufijo `-seg`.
- Localizacion y clasificacion por clase: dent, scratch, crack, glass_shatter, lamp_broken y tire_flat.
- Evaluacion sobre tamanos de objeto pequeno, mediano y grande (buckets del articulo CarDD).
- Inferencia en tiempo real en hardware de consumo (14,2 ms a 736 px en RTX 3050 Laptop).
- Soporte de tool calling y agentes: no disponible (modelo de vision puro).
- Capacidades multilingues: no aplica; la model card indica `en`.
- Capacidades especiales: no dispone de modo de razonamiento, vision multimodal, audio ni otras modalidades descritas.

## Casos de uso

- Tasacion de siniestros en seguros: el modelo genera mascaras por tipo de dano sobre fotografias del vehiculo accidentado, lo que permite cuantificar y clasificar danos antes de la revision humana por un perito. La precision por clase (por ejemplo, 93,6 de AP de mascara en glass_shatter y 88,0 en tire_flat) lo hace util para triaje automatico de partes.
- Inspeccion rapida de vehiculos de flota: integrado en un pipeline de captura desde movil o camara fija, el checkpoint V3.0.8.4.226 detecta danos en 14,2 ms por imagen a 736 px, lo que permite procesar lotes completos de fotos sin servidor GPU.
- Peritaje previo a alquiler o segunda mano: comparar fotos antes y despues de una cesion para automatizar la deteccion de nuevos danos y generar informes con las mascaras obtenidas.
- Pre-revision en talleres: el modelo puede marcar zonas con dent, crack o lamp_broken en la recepcion del vehiculo y priorizar trabajos de chapisteria frente a pintura o cristaleria.
- Despliegue en dispositivo embebido o portatil: con 10,4 M de parametros, 34,3 GFLOPs y 23,3 MB de fichero, cabe en GPUs consumer modestas (RTX 3050 Laptop) y se puede ejecutar offline en estaciones de inspeccion.
- Sistemas de documentacion en siniestros digitales: la API de Ultralytics permite obtener cajas y mascaras en formato estándar, encajando en pipelines de procesamiento que generan expedientes estructurados.
- Filtrado de imagenes con dano en datasets: usar los modelos como anotador automatico para pre-etiquetar nuevos conjuntos de fotos de vehiculos antes de revision humana.

## Benchmarks y rendimiento

Resultados publishedos en la model card sobre el split oficial de test de CarDD (374 imagenes, 785 instancias), COCO AP (IoU 0,50-0,95) calculado con pycocotools.

| Version | Modelo | Box AP | Box AP50 | Box AP75 | Mask AP | Mask AP50 | Mask AP75 |
|---|---|---|---|---|---|---|---|
| V2.8.0.196 | YOLOv8s-seg | 58,3 | 75,2 | 62,4 | 55,5 | 74,9 | 55,7 |
| V2.8.4.226 | YOLO11s-seg | 59,8 | 75,5 | 63,6 | 54,6 | 73,7 | 54,8 |
| V3.0.8.4.226 | YOLO26s-seg | 62,7 | 79,5 | 65,6 | 57,9 | 76,7 | 58,2 |

Desglose por tamaño (Mask AP) y por clase (Mask AP) de la version recomendada: AP_S 36,0, AP_M 51,1, AP_L 65,8. Por clase: glass_shatter 93,6, tire_flat 88,0, lamp_broken 77,2, dent 38,5, scratch 31,1, crack 19,3.

Comparacion con los baselines del articulo CarDD (Wang et al.):

| Metodo | Box AP50 | Box AP | Mask AP50 | Mask AP |
|---|---|---|---|---|
| Mask R-CNN | 67,7 | 51,1 | 66,0 | 49,4 |
| Cascade Mask R-CNN | 65,4 | 52,0 | 63,9 | 49,2 |
| DCN+ (mejor del articulo) | 78,8 | 60,6 | 77,7 | 57,0 |
| V3.0.8.4.226 (YOLO26s-seg) | 79,5 | 62,7 | 76,7 | 57,9 |

Tamaño y velocidad:

| Version | Params | GFLOPs | Tamano de fichero | Inferencia (RTX 3050 Laptop) |
|---|---|---|---|---|
| V2.8.0.196 | 11,8 M | 39,9 | 23,9 MB | 21,9 ms a 1024 px |
| V2.8.4.226 | 10,1 M | 32,9 | 20,5 MB | 13,6 ms a 736 px |
| V3.0.8.4.226 | 10,4 M | 34,3 | 23,3 MB | 14,2 ms a 736 px |

## Requisitos de hardware

- VRAM estimada: coherente con un modelo de ~10-12 M de parametros y 20-24 MB de pesos; la model card informa de entrenamiento en un portatil con 4 GB de VRAM, pero no detalla la VRAM concreta de inferencia.
- GPU recomendadas: RTX 3050 Laptop (medicion de referencia de la model card), NVIDIA L4 (usada en el experimento multi-escala en Google Colab), y por tamano cabe en cualquier GPU consumer con al menos 4 GB.
- Cabe en GPU consumer: si; la propia model card cita entrenamiento en un portatil con 4 GB.
- Opciones de despliegue: checkpoints .pt de Ultralytics (requiere Ultralytics 8.4.226 o superior para V3.0.8.4.226; 8.0.196 para V1 y V2). La model card no menciona exportaciones a ONNX, TensorRT ni formatos de despliegue adicionales.
- Latencia: 14,2 ms a 736 px en RTX 3050 Laptop para V3.0.8.4.226; 13,6 ms para V2.8.4.226; 21,9 ms a 1024 px para V2.8.0.196. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (CarDD) | Mask AP (CarDD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DCN+ ResNet-101 (articulo CarDD) | no disponible | no disponible | 60,6 | 57,0 | no disponible | articulo (Wang et al.) |
| Mask R-CNN (ResNet-101, articulo CarDD) | no disponible | no disponible | 51,1 | 49,4 | no disponible | articulo (Wang et al.) |
| V2.8.0.196 (YOLOv8s-seg) | 11,8 M | 1024 px | 58,3 | 55,5 | AGPL-3.0 | Hugging Face |
| V2.8.4.226 (YOLO11s-seg) | 10,1 M | 736 px | 59,8 | 54,6 | AGPL-3.0 | Hugging Face |
| V3.0.8.4.226 (YOLO26s-seg) | 10,4 M | 736 px | 62,7 | 57,9 | AGPL-3.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint `V2.8.0.196/best.pt` aparece marcado como "unsafe" por Hugging Face porque el proceso de pickle en Ultralytics 8.0.x usa `getattr`. Segun la model card, la causa es tecnica y el fichero es un checkpoint normal; como con cualquier `.pt`, conviene cargar solo pesos de fuentes fiables.
- El modelo esta entrenado exclusivamente sobre CarDD y para seis clases de dano; no generaliza por defecto a otros tipos de defecto o a otros dominios visuales.
- Las metricas de dano pequeno o fino (crack 19,3 de mask AP, scratch 31,1, dent 38,5) son notablemente inferiores a las de dano grande (glass_shatter 93,6, tire_flat 88,0), por lo que conviene revision humana en esos casos.
- El rendimiento es inferior al baseline DCN+ en dent (-2,0), scratch (-3,2), tire_flat (-2,0) y objetos grandes (-5,8 en AP_L); no debe asumirse superioridad global en todas las condiciones.
- La licencia AGPL-3.0 impone obligaciones copyleft en despliegue de red; conviene revisar la compatibilidad con el producto antes de uso comercial cerrado.
- La etiqueta de idioma `en` en la model card no describe capacidad lingüistica del modelo (es vision puro).
- No hay datos de cuantizacion, exportacion a ONNX/TensorRT, robustez ante condiciones de iluminacion adversas ni evaluacion de sesgos.
- El repo ocupa 0,1 GB y no se documenta la distribucion exacta del dataset de entrenamiento ni los hiperparametros de V1 y V2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullahg7/cardd-yolov8s
- Dataset CarDD: https://cardd-ustc.github.io
- Aplicacion AUTOPS: https://github.com/AbdullahG7/AUTOPS
- Framework base (Ultralytics): https://github.com/ultralytics/ultralytics
