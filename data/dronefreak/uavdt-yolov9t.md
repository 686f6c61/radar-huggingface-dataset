# dronefreak/uavdt-yolov9t

## Resumen

UAVDT-YOLOv9t es un detector de objetos YOLOv9t afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un corpus de imagenes aereas capturadas desde drones para la deteccion de vehiculos (coche, camion y autobus). El modelo parte del checkpoint base Ultralytics/YOLOv9 y se entrena y evalua con el framework DetectionBench del propio autor, con una receta unica compartida con el resto del zoo de modelos publicados.

Con 2,02 millones de parametros y una latencia de red de 1,46 ms en TensorRT bf16 sobre una RTX 4070 SUPER (684 FPS, sin NMS), esta pensado para escenarios de vigilancia de trafico, seguimiento desde UAV y deteccion de objetos pequenos en regimen aereo. Su interes practico radica en que es la variante mas ligera del zoo: sirve como linea base de bajo coste computacional para comparar arquitecturas (YOLOv8, YOLO11, YOLO26, YOLOv10, RF-DETR) bajo un mismo protocolo de evaluacion.

El modelo declara mAP@50 de 29,42 % y mAP@50-95 de 17,03 % en el split de test de UAVDT a 1024 px. La licencia es AGPL-3.0 y el acceso se realiza via Hugging Face Hub con la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (familia YOLOv9, Ultralytics), red convolucional de una etapa para deteccion de objetos |
| Parametros totales | 2.021.769 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resoluci\ufff3n de entrada de 1024 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible de forma explicita; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | No aplica (modelo de vision, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (modelo base Ultralytics); el ejemplo de uso carga "best.pt" (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un YOLOv9t, la variante tiny de la familia YOLOv9, una arquitectura de deteccion de objetos en una sola etapa basada en redes convolucionales y en el mecanismo PGI (Programmable Gradient Information) introducido en YOLOv9. Sobre el checkpoint original de Ultralytics/YOLOv9 se realiza un ajuste fino supervisado sobre UAVDT con la receta DetectionBench: 30 epocas configuradas (parada anticipada en la epoca 19), paciencia 8, batch automatico, entrada de 1024 px, optimizador AdamW con lr 0,0005 y semilla 0.

No se documenta uso de RLHF, DPO ni tecnicas de refinamiento por preferencias (no aplica a deteccion). El conjunto UAVDT contiene aproximadamente 40,7k imagenes etiquetadas procedentes de 50 secuencias de video, con tres clases: coche (94,6 % de las cajas), camion (3,1 %) y autobus (2,3 %). El split de validacion se separa por secuencia para evitar fuga entre fotogramas. El regimen es de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %). Las 50 secuencias de solo seguimiento se excluyen por carecer de etiquetas de deteccion.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV), con clases coche, camion y autobus segun las etiquetas de UAVDT.
- Deteccion de objetos pequenos en regimen de baja relacion de area (cajas medianas del 0,14 % del area de imagen).
- Inferencia a alta velocidad: 1,46 ms de red con TensorRT bf16 a 1024 px (684 FPS, sin NMS) en RTX 4070 SUPER.
- Integracion directa con la API de Ultralytics (`YOLO.predict`) y carga via `hf_hub_download` para el archivo `best.pt`.
- Exportacion a formatos soportados por Ultralytics (no documentada de forma especifica en la ficha; el autor reporta medicion con motor TensorRT).
- No soporta generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Vigilancia de trafico desde drones: el modelo detecta vehiculos en imagenes de UAVDT a 1024 px y puede integrarse en pipelines de monitorizacion aerea de carreteras o zonas urbanas, aunque la precision en camiones y autobuses es muy baja (mAP@50 de 3,58 % y 15,11 % respectivamente).
- Linea base de comparacion entre arquitecturas: con el mismo protocolo de evaluacion que el zoo de DetectionBench, permite contrastar YOLOv9t frente a YOLOv8n/s, YOLO11n, YOLO26n y RF-DETR Nano, util para seleccionar arquitectura en un proyecto de deteccion aerea.
- Prototipado rapido en borde: con 2,1 M de parametros y 21,8 GFLOPs a 1024 px, es candidato para experimentos de despliegue en plataformas embebidas o GPUs de consumo, aunque no se reportan mediciones en Jetson u otros dispositivos de borde.
- Investigacion academica reproductible sobre UAVDT: el codigo de DetectionBench y los resultados por clase permiten reproducir exactamente el protocolo de entrenamiento y validacion.
- Deteccion de coches en secuencias de video: la clase coche alcanza mAP@50 de 69,56 % y mAP@50-95 de 38,11 %, lo que lo hace usable en tareas centradas exclusivamente en vehiculos ligeros.
- Filtro preliminar en pipelines de analitica de video: por su latencia sub-2 ms puede actuar como etapa de criba antes de modelos mas pesados en escenarios de bajo presupuesto computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 29,42 |
| mAP@50-95 (%) | 17,03 |
| Precision (%) | 35,75 |
| Recall (%) | 36,47 |
| Parametros | 2,1 M |
| FLOPs | 21,8 B a 1024 px |
| Latencia | 1,46 ms (684 FPS) |

Comparativa parcial con otros modelos del mismo zoo (mismo protocolo y split de test):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no disponible |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |

Resultados por clase (mAP@50 / mAP@50-95): coche 69,56 / 38,11; camion 3,58 / 2,34; autobus 15,11 / 10,63.

Nota del autor: la precision y el recall siguen la convencion de mejor F1 de cada framework; la latencia de YOLO se mide a 1024 px y la de RF-DETR a 640 px; NMS no se incluye en la latencia de YOLOv8, YOLOv9, YOLO11 y YOLO26; un guion indica no medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,02 M de parametros y entradas de 1024 px el modelo es muy ligero, pero el autor no publica cifras de memoria.
- GPU recomendadas: el autor mide latencia en RTX 4070 SUPER con TensorRT bf16 (1,46 ms, batch 1). No se reportan mediciones en A100, H100 ni otras GPUs.
- GPU de consumo: cabe con holgura en GPUs consumer como la RTX 4070 SUPER; no se documentan mediciones en tarjetas de gama mas baja.
- Opciones de despliegue: Ultralytics (`YOLO.predict`), TensorRT (usado para la medicion de latencia), y por la libreria Ultralytics son esperables exportaciones a ONNX, OpenVINO o CoreML, aunque no se documentan en la ficha.
- Latencia y throughput: 1,46 ms de red en TensorRT bf16, batch 1, a 1024 px (684 FPS) en RTX 4070 SUPER, sin NMS. La precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (%) | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UAVDT-YOLOv9t | 2,02 M | 1024 px | 29,42 | 17,03 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11n (zoo UAVDT) | no disponible | 1024 px | 28,56 | 16,3 | AGPL-3.0 (Ultralytics) | via DetectionBench |
| YOLOv8n (zoo UAVDT) | no disponible | 1024 px | 27,8 | 15,34 | AGPL-3.0 (Ultralytics) | via DetectionBench |
| YOLO26n (zoo UAVDT) | no disponible | 1024 px | 28,88 | 16,79 | no disponible | via DetectionBench |
| RF-DETR Nano (zoo UAVDT) | no disponible | 640 px | 32,78 | 20,31 | no disponible | via DetectionBench |
| YOLOv9s (zoo UAVDT) | no disponible | 1024 px | 31,82 | 18,71 | AGPL-3.0 (Ultralytics) | via DetectionBench |

Dentro de los detectores YOLO de la gama "nano/tiny", YOLOv9t lidera en mAP@50 frente a YOLO11n, YOLOv8n y YOLO26n en este split, aunque RF-DETR Nano lo supera claramente en mAP y precision a costa de mayor latencia y de una resolucion menor (640 px).

## Limitaciones y advertencias

- Desequilibrio severo de clases: coche representa el 94,6 % de las cajas; camion (3,1 %) y autobus (2,3 %) tienen muy pocos ejemplos, por lo que el rendimiento en esas clases es muy bajo (mAP@50 de 3,58 % y 15,11 %). No es adecuado como detector de camiones o autobuses en produccion.
- Objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de imagen (media 0,26 %), regimen muy exigente donde todos los modelos rinden bajo; los mAP absolutos deben leerse como comparativa relativa, no como calidad de produccion.
- Datos derivados de video y altamente correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes. El split de validacion se separa por secuencia para evitar fuga.
- Densidad distinta por split: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Uso de datos restringido: UAVDT se distribuye solo para investigacion y sin permiso de redistribucion; el dataset no se replica en el repositorio y debe obtenerse de la fuente oficial. Esto condiciona la reproducibilidad completa.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y servicios en red; verificar implicaciones antes de un despliegue cerrado.
- Alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en objetos pequenos (precision 35,75 %, recall 36,47 % en test).
- Medicion ambigua: la precision se mide en PyTorch y la latencia en TensorRT bf16; no hay cifras de rendimiento del motor bf16.
- Datos de idioma y contexto textual no aplican: modelo exclusivamente de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9t
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Codigo DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Demo en video del modelo: https://huggingface.co/dronefreak/uavdt-yolov9t/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolov9t/resolve/main/confusion_matrix_normalized.png
