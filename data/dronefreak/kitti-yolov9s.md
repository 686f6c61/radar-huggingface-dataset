# dronefreak/kitti-yolov9s

## Resumen

`dronefreak/kitti-yolov9s` es un modelo de deteccion de objetos YOLOv9s afinado sobre el conjunto de datos KITTI para escenas de conduccion autonoma. Lo publica el usuario de Hugging Face dronefreak, partiendo del checkpoint base Ultralytics/YOLOv9, y esta orientado a tareas de deteccion en entornos viales: coches, peatones, ciclistas, furgonetas, camiones, tranvias, personas sentadas y una clase miscelanea.

El modelo emplea la arquitectura YOLOv9 en su variante "small" (7,3 millones de parametros), una red convolucional de deteccion en una sola etapa con el diseno PGI/GELAN caracteristico de YOLOv9. Se entrenó con el framework Ultralytics y el recetario DetectionBench del propio autor, sobre el split estandar train/valid de KITTI (3.712 imagenes de entrenamiento y 3.769 de validacion). El modelo ocupa un lugar relevante ahora porque ofrece un punto de partida listo para usar en ADAS y percepcion automotriz con pesos en safetensors y .pt, aunque con la advertencia importante de que la licencia KITTI (CC BY-NC-SA 3.0) restringe el uso comercial.

En terminos de rendimiento, achieve un mAP@50 de 40,84 % y un mAP@50-95 de 25,92 % sobre el split de validacion, con una latencia declarada de 3,32 ms (unas 301 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER a 1280 px. Son cifras modestas comparadas con modelos entrenados sobre datasets mucho mas grandes, pero coherentes con el tamano reducido del conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (detector convolucional de una etapa, familia YOLOv9 con PGI/GELAN) |
| Parametros totales | 7.321.288 (7,3 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1280 px segun la model card) |
| Tipos de cuantizacion | no disponible de forma explicita; el autor reporta latencia con TensorRT bf16. Los pesos se distribuyen en .pt (Ultralytics) y safetensors; la conversion a otros formatos (GGUF, ONNX, TensorRT) no se detalla |
| Idiomas soportados | no disponible (modelo de deteccion visual; no procesa texto) |
| Licencia | agpl-3.0 (con restriccion adicional por uso del dataset KITTI: CC BY-NC-SA 3.0) |
| Formato de pesos | .pt (Ultralytics) y safetensors |

## Arquitectura y entrenamiento

YOLOv9s es un detector de objetos en una sola etapa perteneciente a la familia YOLOv9. La model card no detalla la arquitectura interna, pero la referencia al modelo base Ultralytics/YOLOv9 indica las innovaciones conocidas de esta familia: la informacion programable con aprendizaje (PGI) y el bloque GELAN (Generalized Efficient Layer Aggregation Network), disenados para mitigar la perdida de informacion en las capas profundas y mejorar la eficiencia parametro-rendimiento. El modelo tiene 7,3 millones de parametros y la model card reporta un coste de 110,4 GFLOPs a 1280 px.

El afinado se realizo sobre el dataset KITTI siguiendo la receta DetectionBench: 100 epocas (detenido en la 80 por paciencia de 20), batch de 4, resolucion 1280 px, optimizador AdamW con lr 0,001 y semilla 0. El split usado es el train/valid estandar de la literatura KITTI (3.712 / 3.769 imagenes), sin conjunto test etiquetado, ya que KITTI no publica ground truth para su test oficial. La evaluacion se hizo con la utilidad `val` de Ultralytics (conf 0,001, IoU 0,7) en PyTorch; la latencia, en cambio, se midio en TensorRT bf16, de modo que la accuracy no se midio sobre el motor bf16. No se menciona uso de RLHF ni de tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: 8 clases (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van).
- Inferencia en imagen unica y en video; soporte para prediccion con procesamiento de NMS estandar de Ultralytics.
- Integracion con la libreria Ultralytics (`YOLO(...).predict(...)`) y descarga directa desde el Hub via `huggingface_hub`.
- Extraccion de bounding boxes, clases y confianzas por objeto.
- Exportacion a formatos de despliegue compatibles con Ultralytics (TensorRT, ONNX, etc., aunque la model card solo documenta la ruta TensorRT bf16 para latencia).
- No es un modelo de lenguaje: no soporta tool calling, generacion de texto, agentes, capacidades multilingues ni razonamiento multi-paso.

## Casos de uso

- Percepcion en prototipos ADAS/vehiculos autonomos: el modelo detecta coches, peatones y ciclistas en imagenes de carretera a 1280 px; por su baja latencia (3,32 ms en TensorRT bf16) es apto para prototipos en tiempo real en GPUs de gama media.
- Baseline academico en investigacion sobre KITTI: gracias a la receta reproducible DetectionBench y a la comparativa con 12 modelos de la misma familia, sirve como referencia para nuevos experimentos de deteccion en escenas viales.
- Deteccion en secuencias de video de trafico: al procesar fotogramas consecutivos con Ultralytics se pueden extraer bounding boxes por frame para tareas de conteo o seguimiento (aunque el modelo no realiza tracking por si mismo).
- Evaluacion comparativa de familias YOLO (v8, v9, v11, v26): la tabla de la model card facilita el analisis de compromisos entre precision, recall y latencia.
- Sistemas de analisis de escenas urbanas en investigacion no comercial: deteccion de vehiculos, tranvias y peatones en imagenes KITTI para estudios de seguridad vial.
- Pipeline de vision embebida: con 7,3 M de parametros y bajo coste computacional (110,4 GFLOPs a 1280 px) se puede integrar en dispositivos con GPU moderada, siempre que el uso previsto sea no comercial por la licencia KITTI.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por Hugging Face), sobre el split de validacion de KITTI a 1280 px, con `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 40,84 % |
| mAP@50-95 | 25,92 % |
| Precision | 54,27 % |
| Recall | 41,51 % |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 3,32 ms (301 FPS) |
| FLOPs | 110,4 B a 1280 px |

Comparativa declarada por el autor dentro del zoo KITTI de la model card (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| **YOLOv9s** | **40,84** | **25,92** | **54,27** | **41,51** | **3,32** |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase del propio modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,05 | 69,57 |
| Cyclist | 51,82 | 31,47 |
| Misc | 12,76 | 7,79 |
| Pedestrian | 63,84 | 31,10 |
| Person_sitting | 13,42 | 4,08 |
| Tram | 26,29 | 16,81 |
| Truck | 30,30 | 20,64 |
| Van | 38,22 | 25,86 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,3 M de parametros, en FP32 los pesos ocupan unos 29 MB y en bf16/FP16 unos 15 MB, a lo que hay que sumar activaciones y buffers de imagen a 1280 px (la resolucion de inferencia usada por el autor). Cabe en cualquier GPU moderna, incluidas integradas modestas.
- GPU recomendadas: el autor reporta latencia en RTX 4070 SUPER (3,32 ms TensorRT bf16). Por su baja huella, es adecuado para GPUs consumer como RTX 4060/4070/4080, e incluso inferencia en CPU es viable para prototipos (rendimiento no documentado).
- Cabe en consumer GPU: si, con holgura; incluso GPUs de gama baja y Jetson son candidatas razonables para despliegue.
- Opciones de despliegue: Ultralytics (PyTorch), conversion a TensorRT (documentado por el autor), ONNX y otros formatos soportados por Ultralytics. No se documenta vLLM (no aplica a deteccion de objetos). llama.cpp/Ollama no aplican a este tipo de modelo.
- Latencia y throughput estimados: 3,32 ms por imagen (301 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS y a 1280 px. Con NMS y preprocesado completo el throughput real sera menor (no documentado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 KITTI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **kitti-yolov9s** | 7,3 M | 1280 px | 40,84 | agpl-3.0 (pesos YOLOv9) + KITTI CC BY-NC-SA 3.0 | Hugging Face |
| kitti-yolo11s (mismo zoo) | no disponible | 1280 px | 42,0 | agpl-3.0 + KITTI CC BY-NC-SA 3.0 | Hugging Face (mismo autor) |
| kitti-yolov8s (mismo zoo) | no disponible | 1280 px | 41,99 | agpl-3.0 + KITTI CC BY-NC-SA 3.0 | Hugging Face (mismo autor) |
| kitti-yolo26s (mismo zoo) | no disponible | 1280 px | 41,79 | agpl-3.0 + KITTI CC BY-NC-SA 3.0 | Hugging Face (mismo autor) |

Dentro del mismo zoo KITTI, YOLOv9s queda por debajo de YOLO11s, YOLOv8s y YOLO26s en mAP@50, pero por encima de YOLOv8m y YOLO11x, con una latencia intermedia (3,32 ms). La eleccion depende del compromiso entre precision y velocidad: YOLO11s (2,49 ms, 42,0 mAP@50) domina a YOLOv9s en ambas dimensiones dentro de los datos declarados por el autor.

## Limitaciones y advertencias

- Licencia KITTI CC BY-NC-SA 3.0: al haber sido entrenado sobre KITTI, el modelo hereda restricciones no comerciales y de share-alike; no es apto para uso comercial sin autorizacion adicional. La licencia de los pesos YOLOv9 es AGPL-3.0.
- No existe conjunto test etiquetado en KITTI: todas las metricas se computan sobre el split de validacion, que tambien se uso para early stopping, por lo que puede haber ligero optimismo en las cifras.
- Desequilibrio severo de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5 %) en 7.481 imagenes; las metricas de clases minoritarias (Person_sitting 13,42 mAP@50, Misc 12,76) deben leerse con cautela.
- Relacion de aspecto inusual (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia resolucion; aunque el entrenamiento a 1280 px lo compensa parcialmente, la deteccion de objetos pequenos puede resentirse.
- Dataset de entrenamiento pequeno (3.712 imagenes) para la dificultad de la tarea: los resultados absolutos son bajos y el modelo puede sobreajustar a las condiciones de KITTI (camaras, iluminacion, geografia).
- Riesgo de falsos positivos y negativos en condiciones fuera de dominio (noche, lluvia, camaras distintas), no evaluado en la model card.
- La latencia declarada excluye NMS y preprocesado; el rendimiento en produccion sera inferior a los 301 FPS reportados.
- El video de demostracion usa secuencias de tracking de KITTI sin etiquetas y muestra predicciones sin verificar; no debe interpretarse como evaluacion.
- La model card solo documenta la precision en PyTorch, no en el motor TensorRT bf16 usado para medir latencia, por lo que la precision real en despliegue puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9s
- Dataset KITTI en Hugging Face (usado para afinado): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLOv9 (Ultralytics): https://huggingface.co/Ultralytics/YOLOv9
- Paper YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Documentacion Ultralytics: https://docs.ultralytics.com
- Demostracion en video (assets del repo): https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/assets/demo_banner.mp4
