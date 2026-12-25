# dronefreak/kitti-yolo11s

## Resumen

kitti-yolo11s es un modelo de deteccion de objetos YOLO11s afinado por el usuario dronefreak sobre el conjunto de datos KITTI, orientado a escenas de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS). Parte de los pesos base de Ultralytics/YOLO11 y se entrena con la receta de DetectionBench, un framework propio del autor, para detectar ocho clases de objetos en imagenes de trafico rodado.

El modelo tiene 9,46 millones de parametros y una carga computacional de 86,8 GFLOPs a 1280 px. Su relevancia practica radica en que ofrece una alternativa muy ligera (2,49 ms por imagen, unos 401 FPS en TensorRT bf16 sobre RTX 4070 SUPER) para pipelines de percepcion en vehiculos, con umbrales de precision razonables en clases dominantes como coche (mAP@50 de 91,53). Sin embargo, la licencia AGPL-3.0 y la naturaleza no comercial del conjunto KITTI (CC BY-NC-SA 3.0) condicionan seriamente su uso en produccion.

Al estar entrenado sobre un dataset relativamente pequeno (3.712 imagenes de entrenamiento) y con fuerte desequilibrio entre clases, sus metricas absolutas son modestas (mAP@50 de 42,0; mAP@50-95 de 25,1) y deben interpretarse con cautela, especialmente en clases poco representadas como Person_sitting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa basado en CNN; arquitectura Ultralytics YOLO11) |
| Parametros totales | 9.460.872 (~9,46 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible explicitamente; el autor evalua latencia en TensorRT bf16 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 (con restricciones adicionales derivadas del dataset CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors, PyTorch (`best.pt`), TensorRT bf16 |

## Arquitectura y entrenamiento

kitti-yolo11s es un YOLO11s de Ultralytics, un detector de objetos de una etapa de tipo CNN. El modelo se afino durante 100 epocas (con parada temprana en la epoca 39, paciencia 20) usando el optimizador AdamW con tasa de aprendizaje 0,001, batch automatico y resolucion de entrada de 1280 px, con semilla 0. Se parte de los pesos preentrenados Ultralytics/YOLO11 y se entrena sobre las 3.712 imagenes del split de entrenamiento de KITTI (division 3DOP de Chen et al. 2015), reservando 3.769 imagenes para validacion.

El conjunto KITTI tiene ocho clases con desequilibrio severo: Car representa el 70,8 % de las cajas anotadas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imagenes. Ademas, las imagenes tienen una relacion de aspecto inusual (~1242x375, ~3,3:1), por lo que el reescalado cuadrado introduce relleno que reduce la resolucion efectiva del contenido; el autor compensa parcialmente este efecto elevando la resolucion de entrada a 1280 px. La evaluacion se realiza con la utilidad `val` de Ultralytics (confianza 0,001, IoU 0,7 en NMS) y precision/recall al mejor F1.

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico rodado para las ocho clases de KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en tiempo real: 2,49 ms por imagen (~401 FPS) en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red (sin NMS).
- Integracion directa con la libreria `ultralytics` mediante `YOLO.predict()` y con `huggingface_hub` para descargar los pesos.
- Soporte de exportacion a TensorRT bf16 (latencia reportada) y, por herencia de Ultralytics, a otros formatos de despliegue del ecosistema (no verificado en la informacion disponible).
- Capacidades de reconocimiento de peatones, ciclistas y vehiculos, adecuadas para tareas de percepcion en ADAS.
- No es un modelo multimodal ni de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades conversacionales.

## Casos de uso

- Deteccion de vehiculos y peatones en tiempo real en sistemas ADAS embarcados: el modelo cabe en hardware modesto (9,46 M de parametros) y ofrece ~401 FPS en TensorRT bf16, lo que permite procesar multiples flujos de camara dentro del ciclo de control del vehiculo.
- Prototipado academico de percepcion en conduccion autonoma: la receta de DetectionBench y la division 3DOP reproducen la convencion estandar de la literatura KITTI, facilitando la comparacion con papers y otros modelos del zoo.
- Monitorizacion de trafico en camaras fijas de carretera: aunque el modelo se entrena para perspectiva vehicular, su deteccion de coches, camiones, autobuses y furgonetas es aprovechable en analitica de trafico con reentrenamiento ligero.
- Sistemas de alerta para peatones y ciclistas: las clases Pedestrian (mAP@50 62,53) y Cyclist (56,87) permiten construir avisos de proximidad, siempre con cautela por el desequilibrio del dataset.
- Benchmarking de frameworks de deteccion: el zoo de modelos de DetectionBench (YOLO11, YOLOv8, YOLOv9, YOLO26) facilita comparar familias u optimizar recetas sobre un mismo split y una misma evaluacion.
- Educacion e investigacion en computer vision: el repositorio y la model card documentan el pipeline completo (dataset, receta, evaluacion, matriz de confusion), lo que lo convierte en un recurso didactico para ensenar deteccion de objetos en escenas reales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 | 42,0 |
| mAP@50-95 | 25,1 |
| Precision (mejor F1) | 47,27 |
| Recall (mejor F1) | 43,71 |
| Parametros | 9,5 M |
| FLOPs | 86,8 B @ 1280 px |
| Latencia | 2,49 ms (401 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 91,53 | 68,26 |
| Cyclist | 56,87 | 31,82 |
| Misc | 6,56 | 2,94 |
| Pedestrian | 62,53 | 28,78 |
| Person_sitting | 17,85 | 6,69 |
| Tram | 33,88 | 18,22 |
| Truck | 28,75 | 18,63 |
| Van | 38,02 | 25,51 |

Comparativa dentro del mismo zoo KITTI (receta DetectionBench, mismo split, latencia en TensorRT bf16 sobre RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s (este modelo) | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano (9,46 M de parametros, pesos de decenas de MB) y la carga de 86,8 GFLOPs a 1280 px, cabe holgadamente en GPU consumer, pero el consumo exacto de memoria no se documenta.
- GPU recomendadas: el autor reporta latencias en TensorRT bf16 sobre RTX 4070 SUPER; no se publican mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: si, memorias de la gama media (el autor usa RTX 4070 SUPER) son suficientes para el rendimiento reportado.
- Opciones de despliegue: TensorRT bf16 (verificado por el autor), libreria `ultralytics` en PyTorch (verificado en inferencia con `YOLO.predict`). No hay datos especificos de vLLM, llama.cpp, Ollama, TGI ni otros.
- Latencia y throughput: 2,49 ms por imagen (~401 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (NMS no incluido). La precision (mAP) se midio en PyTorch, no sobre el motor TensorRT bf16.

## Comparativa con modelos similares

Dentro del mismo zoo KITTI (receta DetectionBench, mismo split, misma evaluacion):

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| YOLO11s (este modelo) | 9,46 M | no aplica | 42,0 | 25,1 | 2,49 | AGPL-3.0 | Hugging Face (dronefreak/kitti-yolo11s) |
| YOLO26n | no disponible | no aplica | 42,54 | 25,43 | 1,35 | no disponible | Zoo DetectionBench |
| YOLOv8s | no disponible | no aplica | 41,99 | 25,2 | 2,54 | no disponible | Zoo DetectionBench |
| YOLO26x | no disponible | no aplica | 43,73 | 25,96 | 16,35 | no disponible | Zoo DetectionBench |
| YOLOv9t | no disponible | no aplica | 41,6 | 25,73 | 1,96 | no disponible | Zoo DetectionBench |

En resumen, YOLO11s queda en una posicion intermedia: por debajo de YOLO26n (mas rapido y con mejor mAP@50) y de YOLO26x (mas lento, pero con mejor precision), y ligeramente por encima de YOLOv8s y YOLOv9t en mAP@50. Frente a YOLO11n (38,77 mAP@50) y YOLO11x (39,18 mAP@50), el tamaño `s` obtiene el mejor equilibrio dentro de la familia YOLO11. No se dispone de comparativas con modelos externos al zoo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo derivado bajo la misma licencia si se distribuye o se ofrece como servicio en red. Ademas, el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), y el autor advierte explicitamente que esta restriccion se aplica a cualquier modelo entrenado sobre KITTI, no solo a las imagenes crudas. El uso comercial directo no esta permitido sin evaluacion legal adicional.
- Desequilibrio severo de clases: Car supone el 70,8 % de las cajas; Person_sitting solo 222 instancias (0,5 %) en 7.481 imagenes. Las metricas de clases minoritarias (Person_sitting mAP@50 17,85, Misc 6,56) son poco fiables.
- Dataset pequeno: solo 3.712 imagenes de entrenamiento para una tarea compleja de escenas reales; las puntuaciones absolutas son bajas en comparacion con modelos entrenados en datasets mas grandes o tareas mas faciles.
- Relacion de aspecto inusual (~3,3:1): el reescalado cuadrado a 1280 px introduce relleno y reduce la resolucion efectiva; el autor recomienda resolver este efecto con mayor resolucion de entrada.
- Sin conjunto de test oficial: KITTI no ha publicado etiquetas para su split de test reservado; todas las metricas se calculan sobre el split "valid" (3.769 imagenes), que tambien se usa como senal de parada temprana, lo que puede inducir cierta sobreestimacion.
- Riesgo de alucinacion y falsos positivos: el umbral de confianza bajo (0,001) en la evaluacion puede generar cajas espurias; en produccion conviene calibrar la confianza (el ejemplo de la model card usa `conf=0.25`).
- La demo con video usa secuencias no etiquetadas del benchmark de tracking de KITTI; las cajas mostradas son predicciones sin verificar contra ground truth.
- La latencia reportada es sobre TensorRT bf16 y no incluye NMS; la precision (mAP) se midio en PyTorch. El rendimiento real en produccion puede diferir.
- Precisión y recall son al mejor F1 y siguen convenciones diferentes segun el framework; no son directamente comparables con otras publicaciones.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dronefreak/kitti-yolo11s)
- [Datasets KITTI en Hugging Face](https://huggingface.co/datasets/dronefreak/KITTI)
- [Repositorio DetectionBench](https://github.com/dronefreak/DetectionBench)
- [Página de KITTI](https://www.cvlibs.net/datasets/kitti/)
- [Paper KITTI (Geiger et al. 2012)](https://doi.org/10.1109/CVPR.2012.6248074)
- [ArXiv 2410.17725](https://arxiv.org/abs/2410.17725)
