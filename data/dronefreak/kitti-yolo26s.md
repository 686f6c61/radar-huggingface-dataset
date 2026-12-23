# dronefreak/kitti-yolo26s

## Resumen

kitti-yolo26s es un modelo de deteccion de objetos en imagenes, resultado del ajuste fino (fine-tuning) de Ultralytics YOLO26 en su variante "s" sobre el conjunto de datos KITTI, orientado a escenas de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS). Lo publica el usuario dronefreak en Hugging Face, con 112 descargas y 0 likes en el momento de la consulta, bajo licencia AGPL-3.0.

El modelo resuelve la deteccion de 8 clases de objetos tipicas de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van) en imagenes de camara de vehiculo con una relacion de aspecto nativa poco habitual de aproximadamente 1242x375 pixeles. Con 9.992.040 parametros (10,0 M) y 91,2 GFLOPs a 1280 px, esta disenado para inferencia en tiempo real en pipelines de vision por computador.

Su relevancia actual radica en que forma parte de un "zoo" de modelos KITTI entrenados con una receta comun (DetectionBench) y evaluados de forma homogenea, lo que permite comparar familias YOLO (YOLOv8, YOLOv9, YOLO11, YOLO26) sobre el mismo protocolo. El modelo se publica en formato safetensors y como pesos Ultralytics (`best.pt`), listo para cargarse con la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics, detector end-to-end en tiempo real); no se detalla si es transformer, CNN o hibrida en la informacion disponible |
| Parametros totales | 9.992.040 (10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (Ultralytics) |
| Tamano del repositorio | 0,1 GB |
| Entrada | imagenes RGB; resolucion de entrenamiento 1280 px |
| FLOPs | 91,2 GFLOPs @ 1280 px |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Ultralytics YOLO26 (variante "s") sobre el dataset KITTI. La informacion disponible no detalla la arquitectura interna de YOLO26 (se cita el articulo arXiv:2606.03748, "Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models", pero no se describen sus componentes en la model card). Los datos disponibles indican que el modelo tiene 10,0 M de parametros y 91,2 GFLOPs a 1280 px.

El entrenamiento se realizo con la receta de DetectionBench: 100 epocas configuradas, detenido en la epoca 75, paciencia 20, batch automatico, resolucion de 1280 px, optimizador AdamW con learning rate 0,001 y semilla 0. El dataset KITTI utilizado sigue el split estandar de la literatura (Chen et al. 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion, sin conjunto de test publico etiquetado. No se mencionan tecnicas de RLHF/DPO (no aplican a un detector) ni innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en tiempo real orientada a conduccion autonoma y ADAS.
- Funciona con la API de Ultralytics (`YOLO(...).predict(...)`), con umbral de confianza configurable.
- Entrada de imagenes con relacion de aspecto nativa de aproximadamente 1242x375 (formato panoramico de camara de vehiculo).
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de vision adicionales (segmentacion, pose, profundidad) en la informacion disponible.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS: el modelo identifica Car, Pedestrian, Cyclist, Truck y Van en imagenes de camara frontal de vehiculo, con mAP@50 de 90,2 en Car, lo que lo hace adecuado para alertas de colision y asistencia a la conduccion.
- Analisis de trafico urbano: procesar secuencias de video de camaras fijas o embarcadas para contar y clasificar vehiculos, ciclistas y peatones por fotograma, aprovechando la inferencia en tiempo real.
- Prototipado de pipelines de conduccion autonoma: integrar el modelo como modulo de percepcion en un stack de investigacion, cargando `best.pt` con Ultralytics y evaluando sobre imagenes de KITTI.
- Benchmarking de detectores: usar este modelo como referencia dentro del zoo KITTI de DetectionBench para comparar familias YOLO (YOLOv8, YOLOv9, YOLO11, YOLO26) bajo la misma receta y protocolo de evaluacion.
- Investigacion academica en vision por computador: servir de base para experimentos de deteccion en escenas de calle con el split estandar 3DOP de KITTI.
- Sistemas de vigilancia y monitorizacion de vias: deteccion de peatones y vehiculos en imagenes panoramicas de camara de trafico, con umbral de confianza ajustable segun el compromiso precision/recall deseado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), evaluados en el split de validacion de KITTI a 1280 px con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 41,79 |
| mAP@50-95 (%) | 26,54 |
| Precision (%) | 59,64 |
| Recall (%) | 42,42 |
| Parametros | 10,0 M |
| FLOPs | 91,2 GFLOPs @ 1280 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,2 | 69,77 |
| Cyclist | 55,62 | 33,82 |
| Misc | 9,01 | 4,73 |
| Pedestrian | 64,26 | 30,33 |
| Person_sitting | 19,16 | 7,62 |
| Tram | 18,95 | 11,46 |
| Truck | 39,14 | 27,71 |
| Van | 37,99 | 26,86 |

Comparativa dentro del zoo KITTI del autor (misma receta y split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| **YOLO26s** | **41,79** | **26,54** | **59,64** | **42,42** |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 10,0 M de parametros y pesos en `best.pt` (repositorio de 0,1 GB), el consumo deberia ser bajo, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible; por el tamano del modelo (10 M de parametros, 91,2 GFLOPs a 1280 px) es razonable esperar ejecucion en GPU consumer, aunque el autor no lo confirma.
- Cabida en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `YOLO(hf_hub_download(...))`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con otros detectores del mismo zoo KITTI (mismos datos, receta y split):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26s (este modelo) | 10,0 M | 41,79 | 26,54 | AGPL-3.0 | Hugging Face (dronefreak/kitti-yolo26s) |
| YOLO26x | no disponible | 43,73 | 25,96 | AGPL-3.0 (base) | Hugging Face (zoo KITTI) |
| YOLO26n | no disponible | 42,54 | 25,43 | AGPL-3.0 (base) | Hugging Face (zoo KITTI) |
| YOLO11s | no disponible | 42,0 | 25,1 | AGPL-3.0 (base) | Hugging Face (zoo KITTI) |
| YOLOv8s | no disponible | 41,99 | 25,2 | AGPL-3.0 (base) | Hugging Face (zoo KITTI) |

YOLO26s destaca por el mejor mAP@50-95 del zoo (26,54) y una precision alta (59,64), aunque su mAP@50 queda por debajo de YOLO26x, YOLO26n y YOLO11s. Los parametros de los modelos comparables no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Licencia: el modelo se publica bajo AGPL-3.0, pero el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), lo que segun el propio autor se aplica a cualquier modelo entrenado con el, no solo a las imagenes originales. Restriccion importante para uso comercial.
- Sin conjunto de test oficial: KITTI no tiene etiquetas publicas de test; todas las metricas se calculan sobre el split de validacion (3.769 imagenes), que tambien se usa como senal de early stopping.
- Desequilibrio severo de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imagenes; su puntuacion por clase (mAP@50 de 19,16) se mide sobre muy pocos ejemplos y debe interpretarse con cautela.
- Relacion de aspecto nativa inusual (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia lienzo en relleno arriba y abajo, lo que reduce la resolucion efectiva; la resolucion de 1280 px compensa parcialmente esta perdida.
- Dataset pequeno para la dificultad de la tarea: solo 3.712 imagenes de entrenamiento, por lo que las puntuaciones absolutas son inferiores a las de datasets mas grandes o tareas mas sencillas.
- Clases con bajo rendimiento: Misc (mAP@50 de 9,01), Person_sitting (19,16) y Tram (18,95) son problematicas; no son fiables para produccion sin revision.
- Riesgo de alucinacion/falsos positivos: como detector, puede generar detecciones espurias; precision y recall (59,64 % y 42,42 %) implican un compromiso que debe ajustarse con el umbral de confianza.
- El video de demostracion usa secuencias de tracking de KITTI sin etiquetas y las cajas mostradas son predicciones sin verificar contra ground truth.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26s
- Dataset KITTI (dronefreak): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLO26 (arXiv): https://arxiv.org/abs/2606.03748
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Demo banner (video): https://huggingface.co/dronefreak/kitti-yolo26s/resolve/main/assets/demo_banner.mp4
