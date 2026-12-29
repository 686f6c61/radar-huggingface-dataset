# dronefreak/uavdt-yolov9c

## Resumen

uavdt-yolov9c es un detector de objetos YOLOv9c afinado por el usuario dronefreak sobre el dataset UAVDT (vehiculos aereos no tripulados), orientado a la deteccion de vehiculos en imagenes aereas de dron. El modelo parte del checkpoint base Ultralytics/YOLOv9 y se ha entrenado con la receta comun de DetectionBench, un banco de evaluacion que compara familias de detectores bajo el mismo protocolo.

El modelo tiene 25,58 millones de parametros, un coste de 266,2 GFLOPs a 1024 px y una latencia de 6,73 ms (149 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER. Detecta tres clases: coche, camion y autobus, con un mAP@50 de 29,16 % y un mAP@50-95 de 16,46 % en el split de test.

Su relevancia es fundamentalmente metodologica y comparativa: forma parte de un zoo de mas de 25 detectores evaluados con la misma receta sobre UAVDT, lo que permite leer los resultados como una comparacion relativa entre arquitecturas en un regimen de objetos muy pequenos y fuerte desbalanceo de clases, mas que como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9c (detector de objetos de una etapa, red convolucional; base Ultralytics/YOLOv9) |
| Parametros totales | 25.583.769 (~25,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | No disponible (se evalua con TensorRT bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors y PyTorch (`best.pt`); libreria Ultralytics |
| Tarea | object-detection |
| Clases | car, truck, bus |
| Coste computacional | 266,2 GFLOPs a 1024 px |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 298 / 0 |
| Fecha de creacion | 2026-10-03 |

## Arquitectura y entrenamiento

El modelo es un YOLOv9c estandar de Ultralytics, un detector de una etapa con backbone convolucional y cabeza de deteccion densa, afinado sobre el dataset UAVDT. No incorpora cambios arquitectonicos propios: la aportacion del autor es el ajuste fino y la evaluacion reproducible dentro de DetectionBench.

El entrenamiento se realizo durante 30 epocas con parada temprana en la epoca 15 (paciencia 8), batch 16, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El dataset UAVDT contiene aproximadamente 40,7 k imagenes etiquetadas procedentes de 50 secuencias de video, con 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test; el split de validacion se separa por secuencia para evitar fuga de informacion entre fotogramas casi identicos. No se indica uso de RLHF, DPO ni tecnicas de destilacion.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas desde dron (UAV): coches, camiones y autobuses.
- Localizacion de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia de alta velocidad: 149 FPS en red sola con TensorRT bf16 en RTX 4070 SUPER (sin NMS).
- Integracion directa con la libreria Ultralytics mediante `YOLO(...).predict()`, con umbral de confianza configurable.
- Exportacion a formatos soportados por Ultralytics (TensorRT, ONNX, etc., segun la herramienta), aunque no se documentan artefactos preexportados en el repo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje ni capacidades multilingues: es un detector puro de vision por computador.

## Casos de uso

- Analisis de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de video de UAV a 1024 px, adecuado para conteo aproximado de coches en carreteras o aparcamientos captados desde el aire.
- Prototipado de vigilancia de trafico: permite montar rapidamente un pipeline de deteccion sobre secuencias UAVDT usando Ultralytics y evaluar su comportamiento antes de invertir en un detector propio.
- Benchmarking de arquitecturas de deteccion: al compartir receta y evaluacion con el resto del zoo de DetectionBench, sirve como linea base reproducible para comparar YOLOv9c frente a YOLO26, YOLO11, YOLOv10, YOLOv8 o RF-DETR en el mismo regimen de objetos pequenos.
- Investigacion academica sobre deteccion de objetos pequenos: el modelo documenta el comportamiento de YOLOv9c en un escenario dificil con cajas de area mediana 0,14 %, util para estudios comparativos y para calibrar expectativas de mAP en datos aereos.
- Filtrado previo en pipelines de vision: puede actuar como primera etapa de deteccion rapida (149 FPS) para descartar fotogramas sin vehiculos antes de pasar a modelos mas costosos.
- Educacion y demostraciones: el ejemplo de inicio rapido con `hf_hub_download` y `YOLO` permite reproducir inferencia en pocas lineas, util para docencia sobre fine-tuning de detectores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1. No verificados.

| Metrica | Valor |
|---|---|
| mAP@50 | 29,16 % |
| mAP@50-95 | 16,46 % |
| Precision | 35,38 % |
| Recall | 34,35 % |
| Parametros | 25,6 M |
| FLOPs | 266,2 B a 1024 px |
| Latencia | 6,73 ms (149 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sola sin NMS |

Por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,47 | 39,27 |
| truck | 7,27 | 4,75 |
| bus | 7,74 | 5,36 |

Comparacion dentro del zoo UAVDT del autor (misma receta, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| **YOLOv9c** | **29,16** | **16,46** | **35,38** | **34,35** | **6,73** |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | – |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, red sola; YOLO a 1024 px y RF-DETR a 640 px; NMS excluido en YOLOv8, YOLOv9, YOLO11 y YOLO26. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa ~0,1 GB y tiene 25,6 M de parametros, por lo que la inferencia en FP32 ocupa del orden de 0,1-0,5 GB de pesos, mas las activaciones a 1024 px; no se publican cifras exactas de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4-6 GB de VRAM es suficiente; el autor midio latencia en una RTX 4070 SUPER.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4070 SUPER, RTX 3060 y similares; incluso en GPUs de gama baja por el reducido tamano del modelo.
- Despliegue: Ultralytics (PyTorch), exportacion a TensorRT (formato usado en la medicion de latencia) y, en general, cualquier runtime compatible con Ultralytics (ONNX, etc., segun la herramienta no documentados en el repo).
- Latencia y throughput: 6,73 ms por imagen (149 FPS) en TensorRT bf16 batch 1 en RTX 4070 SUPER, sin incluir NMS.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| YOLOv9c (este) | 29,16 | 16,46 | 6,73 | 25,6 M | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov9c) |
| YOLOv9s | 31,82 | 18,71 | 2,35 | No disponible en la informacion | AGPL-3.0 (familia Ultralytics) | Zoo DetectionBench del autor |
| YOLO26m | 33,43 | 19,56 | 4,03 | No disponible en la informacion | No disponible | Zoo DetectionBench del autor |
| RF-DETR Medium | 33,28 | 20,54 | 2,43 | No disponible en la informacion | No disponible | Zoo DetectionBench del autor |

YOLOv9c queda por detras de YOLOv9s y de los modelos YOLO26 y RF-DETR en el mismo protocolo, con mayor latencia que todos ellos excepto los modelos de mayor tamano. Los datos de parametros de los modelos comparados no se proporcionan en la informacion disponible.

## Limitaciones y advertencias

- Fuerte desbalanceo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en las clases minoritarias es muy bajo (mAP@50 de 7,27 % y 7,74 %).
- Regimen de objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen, por lo que los mAP absolutos son bajos en todas las arquitecturas; los numeros deben leerse como comparacion relativa, no como calidad de produccion.
- Datos derivados de video: las ~40,7 k imagenes provienen de 50 secuencias, con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes sugiere.
- Diferente densidad entre splits (15,7, 28,0 y 22,7 instancias por imagen), por lo que las metricas de validacion no predicen directamente las de test.
- Dato UAVDT solo para investigacion: el dataset se distribuye "for research purpose only" sin permiso de redistribucion; no se replica en el Hub.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso distribuido o en red, lo que puede ser incompatible con productos comerciales cerrados.
- Metricas no verificadas en el model-index; la precision se midio en PyTorch y la latencia sobre TensorRT bf16, sin incluir NMS.
- Riesgo de alucinacion en el sentido de falsos positivos y detecciones espurias, especialmente en clases minoritarias y objetos de pequeno tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9c
- Dataset: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv9 (arxiv:2402.13616): https://arxiv.org/abs/2402.13616
- Poster de demo: https://huggingface.co/dronefreak/uavdt-yolov9c/resolve/main/assets/demo_banner_poster.jpg
- Video de demo: https://huggingface.co/dronefreak/uavdt-yolov9c/resolve/main/assets/demo_banner.mp4
