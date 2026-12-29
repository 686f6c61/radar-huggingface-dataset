# dronefreak/uavdt-yolov8n

## Resumen

dronefreak/uavdt-yolov8n es un modelo de deteccion de objetos basado en YOLOv8n (Ultralytics) y ajustado finamente sobre el conjunto de datos UAVDT, que contiene imagenes aereas capturadas desde vehiculos no tripulados (UAV/drones). Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un banco de pruebas que aplica una receta de entrenamiento y evaluacion comun a multiples arquitecturas de deteccion para permitir comparaciones homogeneas. El modelo detecta tres clases de vehiculos: coche (car), camion (truck) y autobus (bus).

Con 3,2 millones de parametros y un coste computacional de 22,3 GFLOPs a 1024 px, es un detector extremadamente ligero orientado a escenarios de objetos pequenos en imagenes aereas, donde la mediana de las cajas anotadas cubre solo el 0,14 % del area de la imagen. Su relevancia actual reside en que sirve como linea base reproducible y de baja latencia (0,83 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, equivalente a 1207 FPS sin NMS) dentro de la comparativa del zoo UAVDT, que incluye YOLO26, YOLOv9, YOLOv10, YOLO11 y RF-DETR.

Los resultados absolutos son bajos (mAP@50 del 27,8 % en el split de test) debido a la dificultad intrinseca del regimen de objetos pequenos y al fuerte desequilibrio de clases, por lo que el autor recomienda leer las cifras como comparativa relativa entre arquitecturas y no como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (red de deteccion de una etapa, familia Ultralytics/YOLOv8) |
| Parametros totales | 3.021.833 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision, entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no disponible (el autor evalua con TensorRT bf16; no se listan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); libreria ultralytics |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLOv8n, un detector de objetos de una etapa de la familia YOLOv8 de Ultralytics, con backbone y cabeza de deteccion ancladas en la libreria `ultralytics`. El modelo parte de los pesos base de Ultralytics/YOLOv8 y se ajusta finamente sobre el dataset UAVDT mediante la receta de DetectionBench, compartida por todas las entradas del zoo UAVDT.

El entrenamiento se realizo durante 30 epocas con parada temprana en la epoca 15 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La evaluacion oficial usa el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7 sobre el split de test a 1024 px; precision y recall se reportan en la confianza de mejor F1. La latencia se midio con TensorRT en bf16, batch 1, sobre RTX 4070 SUPER, contabilizando solo la red (sin NMS), y la precision se midio en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV), con tres clases: coche, camion y autobus.
- Deteccion de objetos muy pequenos (mediana de caja de 0,14 % del area de la imagen).
- Inferencia de muy baja latencia: 0,83 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER (1207 FPS, red sin NMS).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(...)`.
- Despliegue ligero en entornos con recursos limitados gracias a sus 3,2 M de parametros.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de vision.
- En los resultados por clase, el modelo rinde bien en coche (mAP@50 67,21 %) pero muy mal en camion (6,96 %) y autobus (9,23 %).

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede procesar fotogramas de video aereo para contar y localizar vehiculos en carretera; su latencia sub-milisegundo permite procesamiento en tiempo real a bordo.
- Analisis de congestion en autopistas: aplicado a secuencias aereas de UAVDT o similares, permite estimar densidad de vehiculos por fotograma; es adecuado por su ligereza, aunque solo la clase coche es fiable.
- Linea base para investigacion en deteccion de objetos pequenos: sirve como referencia reproducible (receta y evaluacion compartidas en DetectionBench) para comparar nuevas arquitecturas en el regimen de objetos pequenos.
- Prototipado rapido en edge computing: con 3,2 M de parametros y formato PyTorch compatible con Ultralytics, puede desplegarse en GPUs de consumo o dispositivos embebidos para pruebas de concepto de vision aerea.
- Sistemas de alerta temprana en infraestructuras viarias: combinado con reglas de conteo por zona, puede detectar acumulaciones de vehiculos en imagenes de dron; requiere filtrar falsos positivos por la baja precision global (35,42 %).
- Evaluacion comparativa de arquitecturas de deteccion: incluido en el zoo UAVDT, permite contrastar YOLOv8n frente a YOLO26n, YOLO11n, YOLOv10n y RF-DETR Nano bajo la misma receta y metrica.
- Monitorizacion de flotas o aparcamientos desde dron: util como componente de un pipeline de vision para localizar coches; no recomendado para camiones o autobuses sin reentrenamiento por su bajo rendimiento en esas clases.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos en el split de test de UAVDT a 1024 px:

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 27,8 |
| mAP@50-95 (%) | 15,34 |
| Precision (%) | 35,42 |
| Recall (%) | 33,61 |
| Parametros | 3,2 M |
| FLOPs | 22,3 B @ 1024 px |
| Latencia | 0,83 ms (1207 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Resultados por clase (mAP@50 / mAP@50-95, %):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 67,21 | 35,68 |
| truck | 6,96 | 4,16 |
| bus | 9,23 | 6,17 |

Comparativa dentro del zoo UAVDT del autor (mismos datos y receta; latencia en ms, TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; YOLO a 1024 px, RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8n (este) | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion aportada; con 3,2 M de parametros y entradas de 1024 px, la huella es muy reducida y cabe en cualquier GPU de consumo actual.
- GPU recomendadas: RTX 4070 SUPER (entorno de medida del autor, 0,83 ms por imagen en TensorRT bf16); por su tamano, tambien es apta para GTX/RTX de gama media y baja, e incluso dispositivos embebidos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con soporte de TensorRT o PyTorch.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT en bf16 (medida por el autor); otras opciones como ONNX o llama.cpp no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: 0,83 ms por imagen en red sin NMS (1207 FPS) con TensorRT bf16, batch 1, sobre RTX 4070 SUPER; la latencia con NMS incluido no esta disponible.
- Precaucion: la precision se midio en PyTorch y la latencia en el motor TensorRT bf16, por lo que no proceden del mismo entorno de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (UAVDT) | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv8n (este) | 3,2 M | imagen 1024 px | 27,8 | AGPL-3.0 | 0,83 ms en TensorRT bf16 |
| YOLO26n | no disponible | imagen 1024 px | 28,88 | no disponible | 0,98 ms; mejor mAP que YOLOv8n |
| YOLO11n | no disponible | imagen 1024 px | 28,56 | no disponible | 0,89 ms; mejor mAP que YOLOv8n |
| YOLOv10n | no disponible | imagen 1024 px | 27,17 | no disponible | latencia no medida |
| RF-DETR Nano | no disponible | imagen 640 px | 32,78 | no disponible | 2,31 ms; mejor precision/recall (73,6 / 66,98) |

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: coche supone el 94,6 % de las cajas anotadas, frente al 3,1 % de camion y el 2,3 % de autobus; el rendimiento en las clases minoritarias es muy bajo (mAP@50 de 6,96 % y 9,23 %).
- Regimen de objetos muy pequenos: la mediana de caja cubre solo el 0,14 % del area de la imagen (media 0,26 %), lo que hunde el mAP absoluto de todas las arquitecturas; las cifras deben leerse como comparativa relativa, no como calidad de produccion.
- Datos derivados de video con alta correlacion: las ~40,7 mil imagenes etiquetadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados y la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion, algo a evaluar antes de integrar el modelo en productos propietarios.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin concesion de redistribucion, por lo que no se espeja el dataset y debe obtenerse de la fuente oficial.
- Riesgo de alucinacion en deteccion: con precision del 35,42 % y recall del 33,61 %, se esperan falsos positivos y falsos negativos significativos; no es adecuado para decision autonoma sin validacion adicional.
- Inexistencia de soporte linguistico o de tareas de texto; cualquier uso en pipelines de razonamiento requiere combinarlo con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8n
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8 (referenciado en los metadatos)
- Video demo incluido en la model card: https://huggingface.co/dronefreak/uavdt-yolov8n/resolve/main/assets/demo_banner.mp4
