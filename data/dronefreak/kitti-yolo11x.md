# dronefreak/kitti-yolo11x

## Resumen

kitti-yolo11x es un modelo de deteccion de objetos YOLO11x (Ultralytics) afinado por dronefreak sobre el conjunto de datos KITTI, orientado a escenas de calle y conduccion autonoma. Se apoya en la receta de entrenamiento y evaluacion del proyecto DetectionBench, que unifica el protocolo para toda una familia de detectores YOLO afinados sobre KITTI y permite comparar variantes con la misma metodologia.

El modelo resuelve la deteccion de 8 clases de objetos viarios (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) en imagenes de camara frontal de vehiculo, con un pipeline `object-detection` estandar de Ultralytics y pesos en formato PyTorch/safetensors. La arquitectura es la red convolucional YOLO11x con 57,0 millones de parametros (56.976.520 en metadatos del Hub) y 784,0 GFLOPs a 1280 px; no es un transformer generativo, sino un detector one-stage.

Es relevante ahora porque publica una comparativa homogenea frente a otros detectores de la misma familia (YOLOv8, YOLOv9, YOLO26 y variantes n/s/m/x) en el mismo particionado de KITTI, con metricas de mAP, precision, recall y latencia TensorRT en una RTX 4070 SUPER. No obstante, el modelo es un punto de partida reproducible para ADAS y visión por computador mas que un estado del arte: su mAP@50 (39,18 %) queda por debajo de variantes mas ligeras como YOLO26n (42,54 %) o YOLO11s (42,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector de objetos one-stage, red convolucional Ultralytics) |
| Parametros totales | 57,0 M (56.976.520 en metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (deteccion de imagenes; resolucion de entrada 1280 px en evaluacion) |
| Tipos de cuantizacion | no disponible (solo se documenta TensorRT en bf16 para medir latencia) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 (pesos del modelo); KITTI CC BY-NC-SA 3.0 sobre los datos de entrenamiento |
| Formato de pesos | PyTorch (`best.pt`); repo en safetensors segun tags del Hub; libreria `ultralytics` |

## Arquitectura y entrenamiento

YOLO11x es un detector one-stage de la familia YOLO11 de Ultralytics, con backbone y cabeza convolucionales y 57,0 M de parametros. El modelo base es `Ultralytics/YOLO11` y se ha afinado sobre KITTI con la receta de DetectionBench. La entrada de entrenamiento y evaluacion es de 1280 px, lo que compensa parcialmente la relacion de aspecto nativa inusual de KITTI (~1242x375, ~3,3:1).

El entrenamiento se realizo durante 100 epocas planificadas, con parada temprana en la epoca 34, paciencia de 20, batch de 4, optimizador AdamW con lr 0,001 y semilla 0. El particionado sigue la convencion de Chen et al. (2015) 3DOP: 3.712 imagenes de train y 3.769 de validacion; KITTI no dispone de etiquetas publicas del test oficial, por lo que la validacion se usa tambien como senal de parada temprana y para todas las metricas reportadas. No se documentan tecnicas de RLHF/DPO (no aplica a un detector) ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia integrada con la libreria `ultralytics` (`YOLO(...).predict(...)`), con parametros habituales como `conf`, `iou` y visualizacion con `results[0].show()`.
- Soporte de entrada a resoluciones variables; la evaluacion se hace a 1280 px.
- No dispone de tool calling, function calling, razonamiento multi-paso ni agentes (es un detector, no un LLM).
- No dispone de capacidades multilingues ni de procesamiento de audio o texto.
- Modo de salida estandar de Ultralytics: cajas delimitadoras, clases y confianzas por objeto detectable.

## Casos de uso

- Deteccion de vehiculos y peatones en ADAS: el modelo devuelve cajas con clase y confianza sobre fotogramas de camara frontal; util para prototipos de asistencia a la conduccion que necesitan identificar Car, Pedestrian y Cyclist con una API de Ultralytics ya conocida.
- Investigacion comparativa de detectores: al compartir receta con todo el zoo de DetectionBench, permite reproducir la comparativa frente a YOLOv8/YOLOv9/YOLO26 en el mismo split de KITTI.
- Generacion de etiquetas preliminares (autoetiquetado) sobre secuencias KITTI sin anotar: el modelo puede producir cajas candidatas para revision humana, con las precauciones de precision moderada (46,28 %).
- Pipelines de vision para conduccion autonoma simulada: integracion en entornos de simulacion o datasets sinteticos con apariencia de calle, aprovechando la salida estandar de Ultralytics.
- Analisis de trafico y ocupacion viaria: conteo de vehiculos y peatones por fotograma en videos de camara fija o movil, con la salvedad de que la clase Misc y Tram tienen muy bajo rendimiento por clase.
- Benchmarking de hardware de inferencia: al publicarse latencia TensorRT bf16 (16,23 ms, 62 FPS en RTX 4070 SUPER, red sin NMS), sirve como referencia para medir despliegues en GPU de consumo.
- Prototipado docente de deteccion de objetos: ejemplo de fine-tuning de YOLO11x sobre un dataset con relacion de aspecto no estandar, documentado con receta reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; exactitud medida en PyTorch, no en el motor bf16):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 39,18 |
| mAP@50-95 (%) | 23,60 |
| Precision (%) | 46,28 |
| Recall (%) | 41,69 |
| Parametros | 57,0 M |
| FLOPs | 784,0 B @ 1280 px |
| Latencia | 16,23 ms (62 FPS) |

Comparativa del zoo KITTI de DetectionBench (misma receta y mismo split; latencias a 1280 px, TensorRT bf16, RTX 4070 SUPER, red sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x (este) | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 91,27 | 69,04 |
| Cyclist | 55,40 | 31,46 |
| Misc | 6,71 | 2,79 |
| Pedestrian | 63,97 | 28,97 |
| Person_sitting | 10,11 | 3,49 |
| Tram | 14,92 | 7,48 |
| Truck | 32,02 | 20,85 |
| Van | 39,06 | 24,75 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; con 57,0 M de parametros (unos 114 MB en fp16/bf16 solo en pesos) y 784,0 GFLOPs a 1280 px, el coste de activaciones es el dominante y no viene desglosado en la informacion.
- GPU recomendadas: la model card reporta 16,23 ms (62 FPS) con TensorRT bf16 en RTX 4070 SUPER, lo que situa esta GPU de consumo como referencia; para GPUs de datacenter (A100, H100) no hay datos publicados.
- Cabe en GPU de consumo: si, la propia medicion del autor es sobre una RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (`YOLO(...)`), exportacion a TensorRT (bf16 documentado); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de este tipo).
- Latencia y throughput: 16,23 ms y 62 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, 1280 px, red sin NMS (la latencia total con NMS sera mayor).

## Comparativa con modelos similares

Alternativas del mismo zoo KITTI con la misma receta y split (ver tabla de benchmarks): YOLO26x (43,73 mAP@50, 16,35 ms), YOLO11s (42,00 mAP@50, 2,49 ms) y YOLOv8n (40,11 mAP@50, 1,18 ms).

| Criterio | kitti-yolo11x | YOLO26x (zoo) | YOLO11s (zoo) | YOLOv8n (zoo) |
|---|---:|---:|---:|---:|
| mAP@50 | 39,18 | 43,73 | 42,00 | 40,11 |
| mAP@50-95 | 23,60 | 25,96 | 25,10 | 24,75 |
| Latencia (ms) | 16,23 | 16,35 | 2,49 | 1,18 |
| Licencia | AGPL-3.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Hub (dronefreak/kitti-yolo11x) | zoo DetectionBench | zoo DetectionBench | zoo DetectionBench |

Conclusion: en mAP@50 y mAP@50-95, kitti-yolo11x queda por debajo de todas las variantes listadas del zoo con menos parametros; su unica ventaja documentada es la latencia ligeramente inferior frente a YOLO26x (16,23 vs 16,35 ms), con un mAP mucho menor.

## Limitaciones y advertencias

- Desbalanceo severo de clases: Car supone el 70,8 % de las cajas y Person_sitting solo 222 instancias (0,5 %) en 7.481 imagenes; las metricas por clase de Misc (6,71 mAP@50), Person_sitting (10,11) y Tram (14,92) se calculan sobre muy pocos ejemplos y deben leerse con cautela.
- Datos limitados: solo 3.712 imagenes de entrenamiento en una tarea real de deteccion en escenas de calle, por lo que los resultados absolutos son inferiores a los de datasets con mas datos o tareas mas faciles.
- Sin etiquetas publicas de test oficial de KITTI: todas las metricas son sobre el split de validacion, que ademas actua como senal de parada temprana; no hay evaluacion independiente.
- Relacion de aspecto nativa inusual (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia lienzo en pad y reduce la resolucion efectiva; a 1280 px se compensa parcialmente.
- Riesgo de alucinacion y falsos positivos: precision del 46,28 % en validacion; no se recomienda uso en produccion critica sin validacion propia por clase y umbral.
- Restricciones de licencia: los pesos estan bajo AGPL-3.0; ademas, KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), lo que se extiende a cualquier modelo entrenado con esos datos, no solo a las imagenes. Uso comercial requiere revisar ambas licencias.
- Banner de demo: usa secuencias de tracking no etiquetadas (0000-0028.mp4) solo a efectos ilustrativos; las cajas mostradas son predicciones sin comprobacion contra ground truth.
- Pesos y metricas de latencia: la exactitud se midio en PyTorch, no en el motor TensorRT bf16 usado para latencia; las cifras no son directamente comparables entre si.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11x
- Dataset KITTI en el Hub: https://huggingface.co/datasets/dronefreak/KITTI
- DetectionBench (GitHub): https://github.com/dronefreak/DetectionBench
- Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
- Paper citado en los tags: https://arxiv.org/abs/2410.17725
- Demo (poster y video): https://huggingface.co/dronefreak/kitti-yolo11x/resolve/main/assets/demo_banner.mp4
- KITTI Vision Benchmark Suite: https://www.cvlibs.net/datasets/kitti/
