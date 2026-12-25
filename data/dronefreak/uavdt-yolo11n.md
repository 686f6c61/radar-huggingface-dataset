# dronefreak/uavdt-yolo11n

## Resumen

uavdt-yolo11n es un detector de objetos de la familia YOLO11, en su variante más pequena (n), afinado por dronefreak sobre el conjunto de datos UAVDT (imágenes aéreas tomadas desde drones) mediante el framework interno DetectionBench. Su tarea es la detección de vehículos (car, truck y bus) en imágenes aéreas de tráfico captadas por UAV, un escenario caracterizado por objetos muy pequenos (la caja mediana ocupa apenas el 0,14 % del area de la imagen) y una fuerte desproporcion de clases.

El modelo parte de Ultralytics/YOLO11 como base y se entrena con 30 epocas (detenido en la 21 con paciencia 8) a 1024 px, optimizador AdamW con lr 0,0005 y semilla 0. Publicado bajo licencia AGPL-3.0, pesa unos 2,6 millones de parametros y declara 16,9 GFLOPs a 1024 px.

Es relevante como referencia reproducible (misma receta y misma evaluacion para toda una familia de detectores) y como opcion de muy baja latencia: 0,89 ms por imagen (1120 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, sin contabilizar NMS. Sus numeros absolutos son bajos y deben leerse como comparativa relativa entre arquitecturas, no como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red convolucional de deteccion de una etapa |
| Parametros totales | 2.605.801 (2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 1024 px en evaluacion) |
| Tipos de cuantizacion | No disponible explicitamente; se reportan pesos safetensors y ejecucion en TensorRT bf16 |
| Idiomas soportados | No disponibles (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; el ejemplo de uso descarga best.pt (PyTorch) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | dronefreak/UAVDT |
| FLOPs | 16,9 GFLOPs a 1024 px |
| Latencia declarada | 0,89 ms (1120 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

## Arquitectura y entrenamiento

Se trata de un fine-tuning de YOLO11 en su variante nano: una red de deteccion de una etapa con backbone y cuello convolucionales y cabeza de prediccion densa, de 2,6 M de parametros. El entrenamiento se realizo con la receta de DetectionBench sobre UAVDT: 30 epocas configuradas, parada temprana en la epoca 21 con paciencia 8, batch automatico, resolucion de 1024 px, AdamW con learning rate 0,0005 y semilla 0.

El conjunto UAVDT etiquetado comprende unas 40,7 k imagenes derivadas de 50 secuencias de video, con tres clases (car, truck, bus) y una fuerte correlacion entre fotogramas consecutivos. Las 50 secuencias de solo seguimiento (tracking) se excluyen por carecer de etiquetas de deteccion. La particion de validacion se separa por secuencia, no por fotograma, para evitar fuga de datos, aunque la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes. No se menciona RLHF ni tecnicas de refuerzo: es un modelo puramente supervisado de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas: tres clases anotadas (car, truck y bus).
- Deteccion de objetos muy pequenos: regimen de cajas con area mediana del 0,14 % de la imagen (media 0,26 %).
- Inferencia ultrarrápida: 1120 FPS a nivel de red en TensorRT bf16 sobre RTX 4070 SUPER.
- Integracion con el ecosistema Ultralytics: prediccion, validacion y exportacion a formatos como TensorRT.
- Flujo de trabajo reproducible con DetectionBench, con misma receta y misma evaluacion que el resto del zoo de modelos.
- No dispone de capacidades de lenguaje, tool calling, agentes, vision-lenguaje, audio ni modo de razonamiento; es exclusivamente un detector visual.

## Casos de uso

- Vigilancia de trafico con drones: el modelo detecta vehiculos en fotogramas aereos a 1024 px y su latencia sub-milisegundo permite procesar video en tiempo real en una GPU de gama media, sirviendo como base para conteo o seguimiento posterior.
- Linea base de investigacion en deteccion de objetos pequenos: al compartir receta y evaluacion con el resto del zoo de DetectionBench, permite comparar arquitecturas (YOLO, RF-DETR) en igualdad de condiciones antes de escalar a modelos mayores.
- Analisis de congestion en entornos urbanos con captura aerea: las detecciones de la clase car (mAP@50 de 72,03) son utilizables para estimar densidad de trafico en imagenes diurnas de carretera.
- Prototipado rapido en borde (edge): con 2,6 M de parametros y 16,9 GFLOPs a 1024 px, cabe en placas embarcadas con GPU integrada o en Jetson para pilotos de deteccion embarcada.
- Filtro de primera etapa en pipelines de vision: por su coste computacional minimo, puede actuar como etapote previo que descarte fotogramas vacios antes de invocar un detector mas pesado.
- Evaluacion de la generalizacion a clases minoritarias: util para medir el impacto de la desproporcion de clases (car 94,6 %, truck 3,1 %, bus 2,3 %) en modelos ligeros antes de disenar estrategias de reequilibrado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1 (no verificados de forma independiente).

| Metrica | Valor |
|---|---|
| mAP@50 | 28,56 % |
| mAP@50-95 | 16,30 % |
| Precision | 38,04 % |
| Recall | 32,26 % |
| Parametros | 2,6 M |
| FLOPs | 16,9 GFLOPs a 1024 px |
| Latencia | 0,89 ms (1120 FPS), TensorRT bf16, RTX 4070 SUPER, solo red |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 72,03 | 39,23 |
| truck | 5,89 | 3,86 |
| bus | 7,78 | 5,81 |

Comparativa dentro del zoo UAVDT del autor (misma receta, misma evaluacion, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| **YOLO11n (este modelo)** | **28,56** | **16,30** | **38,04** | **32,26** | **0,89** |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no medido |

Las latencias del zoo son TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px; el NMS de YOLOv8, YOLOv9 y YOLO11 no esta incluido. La precision del modelo se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM: no disponible de forma explicita. Con 2,6 M de parametros y 16,9 GFLOPs a 1024 px, la huella es minima (del orden de centenares de MB en PyTorch con batch moderado), aunque el autor no publica cifras de memoria.
- GPU recomendadas: el autor reporta latencias en una RTX 4070 SUPER (consumo). Por tamano, cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPU de centro de datos (A100, H100) sin necesidad de ellas.
- GPU consumer: si, es el escenario natural de este modelo; 1120 FPS de red en RTX 4070 SUPER.
- Despliegue: Ultralytics (`YOLO(...).predict`), exportacion a TensorRT (formato usado en la medicion de latencia) y, como opcion practica para un YOLO estandar, conversion a ONNX o a otros formatos soportados por Ultralytics. No se menciona soporte especifico de vLLM, llama.cpp u Ollama (no aplican a un detector).
- Latencia y throughput: 0,89 ms por imagen, 1120 FPS, batch 1, TensorRT bf16, RTX 4070 SUPER, sin NMS.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| uavdt-yolo11n (este) | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 | AGPL-3.0 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 | no disponible en la informacion |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 | no disponible en la informacion |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no medido | no disponible en la informacion |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 | no disponible en la informacion |

Dentro de la gama nano, este modelo queda ligeramente por debajo de YOLO26n en mAP y por encima de YOLOv8n y YOLOv10n, con la mayor precision de los cuatro (38,04 %) y el menor recall (32,26 %), a cambio de la latencia de red mas baja (0,89 ms). RF-DETR Nano obtiene bastante mas mAP y muelles precision/recall muy superiores, pero a 640 px y con 2,31 ms. Nota: las latencias no son estrictamente comparables entre familias porque cambian la resolucion de entrada y la inclusion de NMS.

## Limitaciones y advertencias

- Fuerte desproporcion de clases: car supone el 94,6 % de las cajas, mientras que truck (3,1 %) y bus (2,3 %) son raros; el rendimiento en clases minoritarias es muy bajo (truck 5,89 mAP@50, bus 7,78) y se mide sobre muy pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana cubre el 0,14 % del area (media 0,26 %), por lo que los valores absolutos de mAP son bajos en todas las arquitecturas; los numeros sirven como comparativa relativa, no como garantia de calidad en produccion.
- Fotogramas fuertemente correlacionados: las unas 40,7 k imagenes provienen de 50 secuencias de video, con fotogramas casi duplicados; la diversidad efectiva es muy inferior al numero de imagenes. La validacion se separa por secuencia, pero sigue existiendo riesgo de sobreajuste a las condiciones de esas 50 capturas.
- Densidad desigual entre splits: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, al contener secuencias distintas; las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: obliga a liberar el codigo derivado si se distribuye el modelo o un servicio que lo use; conviene revisar las implicaciones antes de un uso comercial cerrado.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin concesion de redistribucion, por lo que el dataset no se replica; debe obtenerse de la fuente oficial y consultar sus condiciones.
- Metricas autoinformadas: los resultados del model-index estan marcados como no verificados (`verified: false`) y la precision se midio en PyTorch, no sobre el motor bf16 usado para medir latencia.
- Riesgo de falsos positivos/negativos en clases minoritarias y en condiciones de vuelo distintas a las de UAVDT (iluminacion, altitud, fondo urbano); no hay datos sobre sesgo geografico o demografico, aunque procede asumir el sesgo del dataset fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11n
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
- Referencia arXiv asociada a las etiquetas: https://arxiv.org/abs/2410.17725
- Demo banner (poster): https://huggingface.co/dronefreak/uavdt-yolo11n/resolve/main/assets/demo_banner_poster.jpg
- Demo banner (video): https://huggingface.co/dronefreak/uavdt-yolo11n/resolve/main/assets/demo_banner.mp4
- Matriz de confusion normalizada: https://huggingface.co/dronefreak/uavdt-yolo11n/resolve/main/confusion_matrix_normalized.png
