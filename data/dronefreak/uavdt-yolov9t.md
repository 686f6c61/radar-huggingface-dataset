# dronefreak/uavdt-yolov9t

## Resumen

`dronefreak/uavdt-yolov9t` es un detector de objetos YOLOv9t (variante "tiny") ajustado por el usuario dronefreak sobre el conjunto de datos UAVDT, un benchmark de deteccion de vehiculos grabados desde drones. El modelo parte de los pesos base `Ultralytics/YOLOv9` y se entrena con el pipeline DetectionBench, un recetario unificado que permite comparar arquitecturas de deteccion bajo las mismas condiciones de evaluacion. Con 2.021.769 parametros, es uno de los detectores mas pequenos de la familia y esta orientado a deteccion de objetos pequenos en imagenes aereas de 1024 px.

La relevancia de este modelo es doble: por un lado, ofrece un punto de referencia (baseline) reproducible dentro del zoo UAVDT de DetectionBench, disponible junto a variantes de YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR; por otro, muestra el comportamiento real de la deteccion de objetos pequenos en regimen dificil, donde la mediana de las cajas anotadas ocupa solo el 0,14 % del area de la imagen y las metricas absolutas son bajas para todas las arquitecturas. El contexto de uso es de investigacion y evaluacion comparativa, no de produccion.

Distribuido con licencia AGPL-3.0, el repo ocupa un tamano minimo y se carga en memoria con muy pocos recursos. Su interes practico radica en la velocidad (1,46 ms por imagen, unos 684 FPS con TensorRT bf16 sobre RTX 4070 SUPER) y en su papel como referencia dentro de una comparativa mas amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (familia YOLOv9, Ultralytics); red neuronal convolucional de deteccion en una sola etapa |
| Parametros totales | 2.021.769 (2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 1024 px en evaluacion) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se distribuyen como `best.pt`. Se evalua latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics); el repo declara safetensors en los tags |

## Arquitectura y entrenamiento

YOLOv9t es la variante "tiny" de la familia YOLOv9. Como el resto de YOLO, es un detector en una sola etapa que predice cajas y clases directamente sobre la imagen, con un coste de inferencia muy reducido. El modelo base es `Ultralytics/YOLOv9` y los pesos base se reentrenan con el pipeline DetectionBench sobre UAVDT. A 1024 px el modelo requiere 21,8 GFLOPs.

El ajuste fino se realizo durante 30 epocas (se detuvo en la 19 con paciencia 8), con batch automatico, AdamW y learning rate 0,0005, semilla 0, sobre imagenes a 1024 px. El conjunto UAVDT tiene 40,7k imagenes etiquetadas provenientes de 50 secuencias de video; las 50 secuencias de tracking-only, sin etiquetas de deteccion, quedan excluidas. El split de validacion se separa por secuencia y no por fotograma para evitar fuga de informacion. La evaluacion usa `val` de Ultralytics con confianza 0,001 e IoU 0,7, y la precision y la exhaustividad se reportan en el umbral de mejor F1.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV) con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos pequenos: el modelo esta entrenado en un regimen donde las cajas ocupan una fraccion muy pequena de la imagen.
- Inferencia en un solo paso, muy rapida, adecuada para procesado de video o flujos de baja latencia.
- Integracion directa con la libreria Ultralytics mediante `YOLO(hf_hub_download(...))` y `model.predict(...)`.
- Exportacion a TensorRT bf16 (la latencia declarada se mide con esa configuracion).
- No dispone de capacidades de generacion de texto, razonamiento, tool calling, agentes ni multimodalidad textual: es exclusivamente un detector de vision.

## Casos de uso

- Filtrado preliminar de fotogramas en analisis de trafico aereo: el modelo puede procesar video a 684 FPS (medidos en red, sin NMS) para descartar fotogramas sin vehiculos antes de aplicar un detector mas pesado.
- Baseline comparativo en investigacion de deteccion aerea: sirve para comparar arquitecturas bajo una receta identica dentro del zoo UAVDT de DetectionBench, tanto en mAP como en latencia.
- Validacion de recetas de entrenamiento de objetos pequenos: al ser el modelo mas pequeno del zoo, permite iterar rapidamente sobre hiperparametros y aumentos de datos antes de escalar a modelos mayores.
- Prototipos academicos de seguimiento de vehiculos en UAVDT: las detecciones por fotograma pueden alimentar un tracker externo para reconstruir trayectorias en las secuencias del conjunto.
- Monitorizacion de ocupacion de vias en entornos controlados: aunque la precision absoluta es baja, el detector puede usarse en pruebas de concepto de conteo sobre secuencias con condiciones similares a las de UAVDT (clase `car`, que domina el conjunto con 94,6 % de las cajas).
- Evaluacion de latencia en hardware modesto: con 2,1 M de parametros se puede ejecutar en GPUs de consumo y medir el techo de rendimiento de la familia YOLOv9 antes de elegir una variante mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (test split de UAVDT a 1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el umbral de mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 29,42 |
| mAP@50-95 | 17,03 |
| Precision | 35,75 |
| Recall | 36,47 |
| Parametros | 2,1 M |
| FLOPs | 21,8 G @ 1024 px |
| Latencia | 1,46 ms (684 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,56 | 38,11 |
| truck | 3,58 | 2,34 |
| bus | 15,11 | 10,63 |

Comparativa declarada de la familia completa en el mismo protocolo (extracto de las filas mas relevantes):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| **YOLOv9t** | **29,42** | **17,03** | **35,75** | **36,47** | **1,46** |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Notas del autor sobre la medicion: la latencia se mide solo en red (sin NMS) con TensorRT bf16, batch 1 y RTX 4070 SUPER; YOLO a 1024 px y RF-DETR a 640 px; la exactitud se midio en PyTorch, no sobre el motor bf16. En la tabla de latencias, un guion indica que no se midio (YOLOv10).

## Requisitos de hardware

- Inferencia: 2,1 M de parametros y 21,8 GFLOPs a 1024 px; la huella de memoria del modelo es minima y cabe con holgura en cualquier GPU moderna.
- GPU de referencia del autor: RTX 4070 SUPER con TensorRT bf16 (1,46 ms por imagen, 684 FPS, solo red).
- Cabe en GPU de consumo: si, al ser un modelo tiny cabe en practicamente cualquier GPU dedicada actual; el autor no ha publicado mediciones con otras GPU.
- Opciones de despliegue: inferencia via libreria Ultralytics (PyTorch) y exportacion a TensorRT bf16; no se indica soporte en la model card para vLLM, llama.cpp, Ollama o TGI (son runtimes de LLM, no aplicables).
- Latencia y throughput declarados: 1,46 ms y 684 FPS con TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS. No hay datos de throughput con NMS ni en otras configuraciones.

## Comparativa con modelos similares

Mismos pesos comparados dentro del zoo UAVDT del autor (protocolo identico, mismas metricas):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| YOLOv9t (este modelo) | 2,1 M | 29,42 | 17,03 | 1,46 | AGPL-3.0 |
| YOLO11n | no disponible | 28,56 | 16,3 | 0,89 | AGPL-3.0 (Ultralytics) |
| YOLOv8n | no disponible | 27,8 | 15,34 | 0,83 | AGPL-3.0 (Ultralytics) |
| YOLO26n | no disponible | 28,88 | 16,79 | 0,98 | no disponible |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | 2,31 | no disponible |
| YOLOv9s | no disponible | 31,82 | 18,71 | 2,35 | AGPL-3.0 |
| YOLOv9m | no disponible | 29,43 | 16,97 | 4,98 | AGPL-3.0 |

Observaciones: frente a los modelos "n" de otras familias, YOLOv9t obtiene mAP@50 y mAP@50-95 superiores pero paga una latencia mayor (1,46 ms frente a 0,83-0,98 ms). Los RF-DETR Nano tienen una precision y un recall notablemente mas altos (73,6 y 66,98) a un coste de latencia algo mayor. El ratio mAP/latencia de YOLOv9t lo situa como una de las variantes mas eficientes de un solo paso del zoo, pero en estos datos la comparativa no ajusta parametros ni FLOPs de cada rival, de modo que no todas las cifras son directamente comparables. No hay una comparativa con modelos de deteccion aerea fuera del zoo UAVDT en la informacion disponible.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en clases minoritarias es muy bajo (mAP@50 de 3,58 en truck y 10,63 en bus).
- Objetos extremadamente pequenos: la mediana de las cajas ocupa el 0,14 % del area (media 0,26 %); todas las arquitecturas obtienen mAP absoluto bajo y el autor recomienda leer las cifras como comparacion relativa, no como calidad de deteccion en produccion.
- Frames correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con fotogramas consecutivos casi identicos; la diversidad efectiva es mucho menor de la que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias/imagen en entrenamiento frente a 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" y sin permiso de redistribucion; el dataset no se replica en el repo y debe obtenerse de la fuente oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o servicio en red; revisar el cumplimiento antes de uso comercial.
- Alto riesgo de alucinacion en deteccion: la precision global de 35,75 y el recall de 36,47 implican muchos falsos positivos y falsos negativos; no es un detector listo para produccion.
- Metrica de latencia parcial: 1,46 ms corresponde solo a la red, sin NMS, y sobre un motor TensorRT bf16; no se declara desviacion entre exactitud PyTorch y el motor.
- No hay evaluacion de robustez fuera de UAVDT ni en condiciones de iluminacion, altitud o resolucion distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9t
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLOv9 (Ultralytics): https://huggingface.co/Ultralytics/YOLOv9
- Paper de YOLOv9 (referencia arXiv en los tags del modelo): https://arxiv.org/abs/2402.13616
