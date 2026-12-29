# dronefreak/kitti-yolo26s

## Resumen

`dronefreak/kitti-yolo26s` es un modelo de deteccion de objetos en imagenes de escenas de calle, obtenido al afinar el detector YOLO26s de Ultralytics sobre el conjunto de datos KITTI (subconjunto de deteccion 2D). Lo publica el usuario dronefreak en Hugging Face y esta pensado para tareas de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS), con clases como coche, ciclista, peatón, camion, furgoneta, tranvia y persona sentada.

El modelo tiene 9.992.040 parametros (cerca de 10,0 M) y se distribuye en formato PyTorch (`best.pt`) compatible con la libreria `ultralytics`. En el split de validacion del dataset, a 1280 px, declara un mAP@50 del 41,79 % y un mAP@50-95 del 26,54 %, con una latencia de red de 2,65 ms (378 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER.

Su relevancia practica radica en que ofrece un punto de partida ya entrenado para deteccion en escenas viarias reales, con receta y evaluacion reproducibles mediante el repositorio DetectionBench, y comparte receta con una familia completa de modelos KITTI (YOLO26, YOLO11, YOLOv8 y YOLOv9) que permite comparar arquitecturas bajo las mismas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics, detector de una etapa; variante "s"), afinada desde Ultralytics/YOLO26 |
| Parametros totales | 9.992.040 (aproximadamente 10,0 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1280 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la latencia declarada se midio con TensorRT en bf16 |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | agpl-3.0 (con la restriccion adicional de que KITTI es CC BY-NC-SA 3.0, no comercial y share-alike) |
| Formato de pesos | PyTorch (`best.pt`), libreria `ultralytics`; el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, en su variante de tamano pequeno ("s"). El punto de partida es el modelo base `Ultralytics/YOLO26`, afinado sobre el dataset `dronefreak/KITTI` con la receta del repositorio DetectionBench. El modelo consume imagenes y devuelve cajas delimitadoras con clase y puntuacion de confianza en 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van. No dispone de codificador de texto ni de mecanismo de atencion a contexto: es un modelo puramente visual.

El entrenamiento se realizo durante 100 epocas con parada temprana a la epoca 75 y paciencia de 20, con batch automatico, resolucion de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. Se usaron 3.712 imagenes de entrenamiento y 3.769 de validacion, siguiendo el split estandar de la literatura KITTI (Chen et al. 2015, 3DOP), ya que el conjunto de test oficial carece de etiquetas publicas. La evaluacion se hizo con la utilidad `val` de Ultralytics (confianza 0,001, IoU 0,7), y las metricas de precision y recall corresponden a la confianza de mejor F1. La latencia se midio con TensorRT en bf16, batch 1, en una RTX 4070 SUPER, considerando solo la red y sin incluir NMS; la precision se midio en PyTorch, no sobre el motor bf16. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia de alta resolucion (1280 px) compatible con el pipeline de Ultralytics.
- Ejecucion rapida: 2,65 ms por imagen en red con TensorRT bf16 sobre RTX 4070 SUPER (378 FPS, sin NMS).
- Integracion directa con la API de `ultralytics` (`YOLO(...).predict(...)`) y descarga desde Hugging Face con `hf_hub_download`.
- Exportacion a formatos de despliegue soportados por Ultralytics (TensorRT, y otros formatos de la libreria; no se detallan en la informacion disponible).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro.

## Casos de uso

- Deteccion de vehiculos y peatones en imagenes de camara frontal para prototipos de conduccion autonoma: el modelo esta afinado especificamente sobre KITTI, con clases de trafico real, y su latencia de 2,65 ms permite procesar flujos de video a alta frecuencia.
- Sistemas ADAS de aviso de colision o de presencia de peatones: la clase Car alcanza un mAP@50 de 90,2 y Pedestrian un 64,26, lo que permite umbrales de confianza ajustables por clase en una etapa de postprocesado.
- Analisis offline de grabaciones de trafico para conteo y clasificacion de objetos: el bajo coste computacional (10,0 M de parametros) permite procesar grandes volumenes de fotogramas en CPU o GPU modesta.
- Banco de pruebas comparativo de detectores: el modelo forma parte de un zoo KITTI con receta y evaluacion comunes (YOLO26, YOLO11, YOLOv8, YOLOv9), lo que facilita comparar arquitecturas bajo condiciones identicas.
- Investigacion academica en deteccion viaria: sirve como linea base reproducible y como punto de partida para afinar sobre otros conjuntos de escenas de calle.
- Integracion en pipelines de vision embebida en vehiculo: el tamano reducido del repo (0,1 GB) y el formato PyTorch/Ultralytics simplifican la exportacion a TensorRT y el despliegue en plataformas con GPU de consumo.
- Generacion de pseudoetiquetas para preentrenar otros modelos de deteccion en dominios viarios, aprovechando su velocidad de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI a 1280 px (confianza 0,001, IoU 0,7; precision y recall en la confianza de mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 41,79 % |
| mAP@50-95 | 26,54 % |
| Precision | 59,64 % |
| Recall | 42,42 % |
| Parametros | 10,0 M |
| FLOPs | 91,2 B a 1280 px |
| Latencia | 2,65 ms (378 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Comparativa dentro del zoo KITTI del autor (misma receta y evaluacion, latencia TensorRT bf16 en RTX 4070 SUPER a 1280 px, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| **YOLO26s** | **41,79** | **26,54** | **59,64** | **42,42** | **2,65** |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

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

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 9,99 M de parametros y el repo de 0,1 GB, el consumo en FP32/FP16 es muy bajo (del orden de decenas o pocos cientos de MB), pero no se publica una cifra concreta.
- GPU recomendadas: la latencia declarada se midio en una RTX 4070 SUPER con TensorRT bf16 (2,65 ms, 378 FPS, batch 1, sin NMS).
- Cabe en GPUs de consumo: si, el tamano de parametros (10,0 M) y la latencia declarada en RTX 4070 SUPER indican que es apto para tarjetas de consumo; no se detallan resultados en otras GPUs concretas.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a TensorRT (usada en la medicion de latencia) y otros formatos soportados por Ultralytics; no se indican cifras para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,65 ms por imagen y 378 FPS en la red con TensorRT bf16 sobre RTX 4070 SUPER (batch 1, sin incluir NMS); precision medida en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

La comparativa natural es con los demas modelos del zoo KITTI del mismo autor, que comparten receta y protocolo de evaluacion:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia y disponibilidad |
|---|---|---:|---:|---:|---|
| YOLO26s (este modelo) | 10,0 M | 41,79 | 26,54 | 2,65 | agpl-3.0, Hugging Face (142 descargas) |
| YOLO26n | no disponible | 42,54 | 25,43 | 1,35 | zoo KITTI, DetectionBench |
| YOLO11s | no disponible | 42,0 | 25,1 | 2,49 | zoo KITTI, DetectionBench |
| YOLOv8s | no disponible | 41,99 | 25,2 | 2,54 | zoo KITTI, DetectionBench |
| YOLO26x | no disponible | 43,73 | 25,96 | 16,35 | zoo KITTI, DetectionBench |

No se dispone de datos comparados frente a detectores externos a este zoo (por ejemplo, DETR o Faster R-CNN sobre KITTI) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el modelo se publica con AGPL-3.0 y ademas se ha entrenado sobre KITTI, que es CC BY-NC-SA 3.0 (no comercial, share-alike). Esta restriccion aplica a cualquier modelo entrenado con KITTI, no solo a las imagenes originales; el uso comercial requiere revisar ambas licencias.
- Desequilibrio de clases severo: la clase Car concentra el 70,8 % de todas las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5 %) en las 7.481 imagenes. Las metricas por clase con muy pocos ejemplos deben leerse con cautela.
- Rendimiento bajo en clases minoritarias: Misc (mAP@50 9,01), Person_sitting (19,16) y Tram (18,95) son las clases peores; en escenarios donde estos objetos importen, el detector puede ser insuficiente.
- Relacion de aspecto nativa inusual: los fotogramas KITTI son de aproximadamente 1242x375 (cerca de 3,3:1), por lo que el relleno cuadrado desperdicia resolucion efectiva; la resolucion de 1280 px compensa en parte esa perdida.
- Conjunto de entrenamiento pequeno: 3.712 imagenes para una tarea de dificultad real de deteccion en escenas de calle, lo que explica puntuaciones absolutas inferiores a las de modelos entrenados con mas datos o tareas mas faciles.
- Sin etiquetas de test oficiales: KITTI no tiene ground truth publico para su test real; todas las metricas se calcularon sobre el split de validacion, que tambien sirvio como senal de parada temprana.
- Riesgo de alucinacion y falsos positivos: como cualquier detector, puede generar cajas espurias, especialmente con umbrales de confianza bajos; la evaluacion usa confianza 0,001, muy permisiva, y las metricas de precision y recall se reportan en la confianza de mejor F1.
- Las metricas no estan verificadas y se computaron en PyTorch, no sobre el motor TensorRT bf16 usado para medir la latencia; el rendimiento real en produccion puede diferir.
- No dispone de capacidades de texto, idioma ni razonamiento: cualquier tarea de descripcion, grounding o dialogo requiere un modelo adicional.
- La demo publicada usa secuencias oficiales no etiquetadas de tracking de KITTI; las cajas mostradas son predicciones sin validacion frente a ground truth.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26s
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Paper asociado al tag arXiv: 2606.03748 (referencia incluida en los metadatos de Hugging Face)
- Modelo base Ultralytics/YOLO26: no disponible enlace directo en la informacion proporcionada
