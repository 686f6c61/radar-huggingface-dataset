# dronefreak/uavdt-yolov9t

## Resumen

`dronefreak/uavdt-yolov9t` es un detector de objetos YOLOv9t ajustado (fine-tuning) sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos en imagenes aereas captadas desde drones. Lo publica el usuario `dronefreak` en Hugging Face y se apoya en el framework Ultralytics y en el modelo base `Ultralytics/YOLOv9`. El modelo resuelve el problema de detectar objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) en escenas de trafico aereo, un regimen especialmente dificil para detectores genericos.

Con 2.021.769 parametros y un coste de 21,8 GFLOPs a 1024 px, es una variante extremadamente ligera pensada para inferencia rapida en entornos con recursos limitados, como carga util de un dron o vigilancia de trafico. Su relevancia actual radica en que forma parte de un zoo comparativo reproducible (DetectionBench) que evalua mas de 25 modelos YOLO y RF-DETR bajo la misma receta, lo que permite leer sus metricas como referencia relativa entre arquitecturas.

La licencia es AGPL-3.0 y el conjunto de datos UAVDT se distribuye solo para uso de investigacion, por lo que su aplicacion comercial requiere revision legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (familia YOLOv9, Ultralytics) |
| Parametros totales | 2.021.769 (2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch/Ultralytics) |
| Tarea | object-detection |
| Resolucion de evaluacion | 1024 px |
| FLOPs | 21,8 GFLOPs @ 1024 px |
| Dataset de entrenamiento | `dronefreak/UAVDT` (UAVDT) |
| Modelo base | Ultralytics/YOLOv9 |

## Arquitectura y entrenamiento

El modelo es un YOLOv9t, la variante "tiny" de la arquitectura YOLOv9, una red convolucional de deteccion de un solo estadio con cabeza anchor-free. El ajuste se realizo con Ultralytics sobre el conjunto UAVDT, que contiene aproximadamente 40,7k imagenes etiquetadas extraidas de 50 secuencias de video. El entrenamiento duro 30 epocas configuradas, con parada temprana en la epoca 19 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0.

El conjunto presenta un desequilibrio de clases severo: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. Ademas, las imagenes provienen de secuencias de video con fotogramas altamente correlacionados, por lo que la diversidad efectiva es menor de lo que sugiere el numero de imagenes. La particion de validacion se separa por secuencia (no por fotograma) para evitar fuga de datos, pero la densidad de instancias por imagen difiere entre splits: 15,7 en entrenamiento, 28,0 en validacion y 22,7 en test.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) de vehiculos: clases `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos en regimen de baja relacion senal-ruido visual.
- Inferencia sobre imagenes de alta resolucion (evaluado a 1024 px).
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`).
- Exportacion a formatos de despliegue de Ultralytics (no documentada en la model card; no disponible).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision por computador.

## Casos de uso

- Vigilancia de trafico desde dron: el modelo detecta vehiculos en fotogramas aereos a 1024 px, adecuado para conteo aproximado de coches en carreteras y autopistas en tiempo casi real gracias a sus 2,1 M de parametros.
- Monitorizacion de flotas y aparcamientos: al ser tan ligero, puede ejecutarse a bordo de un dron o en un nodo edge para localizar vehiculos estacionados y estimar ocupacion.
- Investigacion comparativa de detectores: el zoo de DetectionBench permite usar este YOLOv9t como linea base de referencia frente a YOLOv8, YOLO10, YOLO11, YOLO26 y RF-DETR bajo la misma receta.
- Prototipado rapido en proyectos de vision aerea: su reducido tamano permite iterar en GPU de consumo (por ejemplo, RTX 3060/4090) sin necesidad de infraestructura pesada.
- Analisis de secuencias de video UAV: combinado con un tracker (por ejemplo, ByteTrack o BoT-SORT), sirve para seguir vehiculos a lo largo de fotogramas, aunque la model card no incluye evaluacion de tracking.
- Filtrado previo en pipelines de analitica de trafico: como etapa de bajo coste para localizar regiones con vehiculos antes de aplicar modelos mas pesados de clasificacion o reidentificacion.
- Docencia y benchmarking de deteccion de objetos pequenos: util como ejemplo reproducible de fine-tuning con Ultralytics sobre un dataset aereo publico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 29,42 |
| mAP@50-95 | 17,03 |
| Precision | 35,75 |
| Recall | 36,47 |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,56 | 38,11 |
| truck | 3,58 | 2,34 |
| bus | 15,11 | 10,63 |

Comparativa dentro del zoo UAVDT del mismo autor (test split, misma receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| **YOLOv9t (este modelo)** | **29,42** | **17,03** | **35,75** | **36,47** |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,1 M de parametros y 21,8 GFLOPs a 1024 px, el modelo cabe holgadamente en GPUs de consumo (por debajo de 1 GB en FP16 para los pesos, mas el coste de activaciones a 1024 px).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas RTX 3060, RTX 4070 y RTX 4090; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; incluso en placas integradas o dispositivos edge con aceleracion.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT y OpenVINO segun el flujo estandar de Ultralytics (no documentado en la model card; no disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 UAVDT | mAP@50-95 UAVDT | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| YOLOv9t (este modelo) | 2,1 M | no aplica | 29,42 | 17,03 | AGPL-3.0 | Hugging Face |
| YOLOv9s | no disponible | no aplica | 31,82 | 18,71 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLOv8n | no disponible | no aplica | 27,8 | 15,34 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO11n | no disponible | no aplica | 28,56 | 16,3 | AGPL-3.0 (Ultralytics) | Hugging Face |
| RF-DETR Nano | no disponible | no aplica | 32,78 | 20,31 | no disponible | Hugging Face |

Dentro de la familia de variantes "nano/tiny", YOLOv9t supera a YOLOv8n y YOLO11n en mAP@50 sobre UAVDT, pero queda por debajo de RF-DETR Nano, que ademas presenta precision y recall muy superiores (73,6 / 66,98 frente a 35,75 / 36,47).

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` domina el 94,6 % de las anotaciones; el rendimiento en `truck` (mAP@50 3,58) y `bus` (15,11) es muy bajo y se evalua sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen, por lo que los valores absolutos de mAP son bajos en todas las arquitecturas; las cifras deben leerse como comparacion relativa, no como calidad de produccion.
- Frames correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el recuento bruto.
- Densidad desigual entre splits: 15,7 instancias/imagen en train, 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar a productos comerciales cerrados; revisar antes de uso en produccion.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`.
- Sin soporte de tareas de lenguaje ni de tracking; el modelo solo realiza deteccion de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9t
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Paper original de UAVDT (ECCV 2018): Du et al., "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking"
