# dronefreak/uavdt-yolov10n

## Resumen
`dronefreak/uavdt-yolov10n` es un detector de objetos YOLOv10n afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (imagenes aereas de drones para deteccion de vehiculos). Se trata de un modelo de vision por computador de la familia Ultralytics, con 2,73 millones de parametros y 22,3 GFLOPs a 1024 px, pensado para detectar coches, camiones y autobuses en escenas de trafico captadas desde plataformas UAV.

El modelo parte de `Ultralytics/YOLOv10` y se ha entrenado con el framework DetectionBench bajo una receta comun aplicada a todo el zoo de modelos UAVDT del autor, lo que permite comparar familias (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) en igualdad de condiciones. Su relevancia radica en que ofrece una linea base minima y reproducible para deteccion de objetos pequenos en imagenes aereas, un regimen especialmente dificil donde la mediana de las cajas ocupa solo el 0,14 % del area de la imagen.

Los resultados absolutos son bajos (mAP@50 de 27,17 % y mAP@50-95 de 15,16 % en el split de test), y el propio autor advierte de que deben leerse como comparativa relativa entre arquitecturas y no como un detector listo para produccion. El conjunto de datos UAVDT tiene ademas restricciones de uso solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (transformer/CNN de deteccion en una etapa, familia Ultralytics YOLOv10) |
| Parametros totales | 2.728.338 (2,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | No especificados por el autor; al ser un modelo Ultralytics PyTorch es compatible con exportacion a ONNX y TensorRT (medido en TensorRT bf16) |
| Idiomas soportados | No aplica (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch/Ultralytics) |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv10 |
| FLOPs | 22,3 G @ 1024 px |
| Clases | car, truck, bus |
| Libreria / runtime | Ultralytics (PyTorch) |

## Arquitectura y entrenamiento
El modelo es un YOLOv10n, la variante nano de la familia YOLOv10 de Ultralytics, una arquitectura de deteccion en una etapa con 2,8 M de parametros. Se ha afinado sobre UAVDT, que contiene aproximadamente 40,7 k imagenes etiquetadas derivadas de 50 secuencias de video aereas. El entrenamiento se realizo con la receta de DetectionBench: 30 epocas configuradas (se detuvo en la 12 por early stopping con paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0.

La evaluacion se hace con la utilidad `val` de Ultralytics a 1024 px, con confianza 0,001 e IoU 0,7; la precision y el recall se reportan en el umbral de mejor F1. El split de validacion se separa por secuencia (no por fotograma) para evitar fuga de datos, aunque el autor advierte de que la diversidad efectiva es mucho menor que el numero de imagenes por la alta correlacion entre fotogramas consecutivos.

## Capacidades
- Deteccion de objetos en imagenes aereas captadas desde drones (UAV), en concreto de las clases `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la mediana de las cajas etiquetadas ocupa solo el 0,14 % del area de la imagen.
- Inferencia sobre imagenes de alta resolucion (evaluado a 1024 px).
- Integracion directa con el ecosistema Ultralytics (API `YOLO.predict`, exportacion a ONNX/TensorRT).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo puramente de vision.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso
- Monitorizacion de trafico desde drones: el modelo puede detectar vehiculos (coches principalmente) en fotogramas aereos a 1024 px, adecuado para analisis exploratorio de densidad y flujo en secuencias de video.
- Analisis de conjuntos de datos UAVDT en investigacion: sirve como linea base reproducible (misma receta DetectionBench) para comparar nuevas arquitecturas o tecnicas de aumento de datos en regimen de objetos pequenos.
- Deteccion de objetos pequenos en imagenes de alta resolucion: su configuracion a 1024 px y su ligereza (2,8 M de parametros) permiten procesar imagenes grandes en hardware modesto.
- Pruebas de concepto de vigilancia aerea: util para validar pipelines de deteccion en entornos academicos o de investigacion antes de escalar a modelos mayores del zoo (YOLO26m, RF-DETR Medium, etc.).
- Integracion en pipelines Ultralytics: al cargarse como `YOLO(best.pt)` se puede exportar a TensorRT bf16 (latencia medida en el zoo del autor con RTX 4070 SUPER) para prototipos de inferencia en tiempo real.
- Benchmarking comparativo de detectores en UAVDT: el autor publica resultados de mas de 25 modelos bajo la misma receta, por lo que este modelo puede usarse como referencia minima (nano) frente a variantes s, m, l, x y familias alternativas.
- Evaluacion del impacto de desequilibrio de clases: util como caso de estudio para tecnicas de re-muestreo o perdidas ponderadas, dado que `car` domina (94,6 % de las cajas) frente a `truck` (3,1 %) y `bus` (2,3 %).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados, `verified: false`) en el split de test de UAVDT, evaluacion Ultralytics `val` a 1024 px (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 27,17 % |
| mAP@50-95 | 15,16 % |
| Precision (mejor F1) | 33,30 % |
| Recall (mejor F1) | 31,21 % |

Resultados por clase (split de test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,89 % | 37,69 % |
| truck | 3,86 % | 2,40 % |
| bus | 7,76 % | 5,38 % |

Comparativa dentro del zoo UAVDT del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| **YOLOv10n (este modelo)** | **27,17** | **15,16** | **33,30** | **31,21** | **no medido** |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Latencia medida por el autor con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px. La latencia de YOLOv10n no fue medida por el autor ("–").

## Requisitos de hardware
- Al tratarse de un modelo de 2,8 M de parametros, el peso en FP32 ronda los 11 MB; en FP16/bf16 baja a unos 5,5 MB y en INT8 a unos 2,8 MB, por lo que la VRAM de pesos es despreciable.
- La VRAM real viene dominada por la resolucion de entrada (1024 px) y el tamano de batch. En una GPU consumer con 6-8 GB (RTX 3060, RTX 4070, etc.) permite inferencia con batch pequeno sin problema.
- Cabe en cualquier GPU consumer moderna con >= 4 GB; funcionamiento en CPU es posible pero con latencia mucho mayor (no se reportan numeros).
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT (el autor midio el zoo con TensorRT bf16 en RTX 4070 SUPER). No se menciona despliegue con vLLM, llama.cpp, Ollama ni TGI, que no son el runtime natural de YOLO.
- Latencia y throughput: el autor NO reporta latencia para YOLOv10n (marcada con "–" en el zoo). Como referencia, variantes nano similares (YOLO11n, YOLOv8n) rondan los 0,83-0,89 ms en RTX 4070 SUPER con TensorRT bf16 batch 1, segun el mismo zoo.

## Comparativa con modelos similares
| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) | Licencia / disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|
| **YOLOv10n (este)** | 2,8 M | 27,17 | 15,16 | 33,30 | 31,21 | no medido | AGPL-3.0 (Hugging Face) |
| YOLOv8n | no disponible | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 | AGPL-3.0 (Ultralytics) |
| YOLO11n | no disponible | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 | AGPL-3.0 (Ultralytics) |
| YOLO26n | no disponible | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 | no disponible en la info |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 | no disponible en la info |

Nota: los resultados de YOLOv8n, YOLO11n, YOLO26n y RF-DETR Nano provienen del zoo UAVDT del mismo autor bajo la misma receta DetectionBench; no se dispone de numero de parametros para esas filas en la informacion proporcionada. El modelo comparado debe considerarse dentro de la misma tarea (deteccion en UAVDT).

## Limitaciones y advertencias
- Rendimiento absoluto bajo: mAP@50 de 27,17 % y mAP@50-95 de 15,16 %; el autor lo describe explicitamente como comparativa relativa entre modelos, no como un detector de calidad de produccion.
- Fuerte desequilibrio de clases: `car` concentra el 94,6 % de las cajas etiquetadas, mientras `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en `truck` (mAP@50 de 3,86 %) y `bus` (7,76 %) es muy bajo.
- Objetos muy pequenos: la mediana de caja ocupa solo el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil que hunde las metricas absolutas de todas las arquitecturas.
- Datos de video altamente correlacionados: las ~40,7 k imagenes provienen de 50 secuencias, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes. Las 50 secuencias solo de tracking de UAVDT no tienen etiquetas de deteccion y estan excluidas.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test; las metricas de validacion no son predictoras directas de las de test.
- Uso de datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el Hub; hay que obtenerse de la fuente oficial y revisar sus terminos antes de cualquier uso.
- Licencia AGPL-3.0 en el modelo: impone obligaciones de copyleft que afectan a uso comercial si se distribuye el modelo o se ofrece como servicio en red; revisar antes de uso comercial cerrado.
- Precision y recall bajos (33,3 % y 31,21 % en el mejor F1): alto riesgo de falsos positivos y falsos negativos en escenarios reales de vigilancia.
- No se evaluo latencia del modelo en el zoo del autor, por lo que no hay dato directo de rendimiento en tiempo real para YOLOv10n.
- No aplica a idiomas ni a tareas de lenguaje: es exclusivamente un detector de objetos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10n
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Repositorio base Ultralytics: https://github.com/ultralytics/ultralytics
- Demo (assets del repo): https://huggingface.co/dronefreak/uavdt-yolov10n/resolve/main/assets/demo_banner.mp4
