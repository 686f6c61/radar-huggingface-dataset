# dronefreak/seadronessee-yolov8s

## Resumen

dronefreak/seadronessee-yolov8s es un modelo de deteccion de objetos basado en YOLOv8s (Ultralytics) y afinado sobre el conjunto de datos SeaDronesSee, un benchmark maritimo de imagenes aereas tomadas desde drones. Lo publica el usuario dronefreak en Hugging Face y su proposito es la deteccion de personas y embarcaciones en mar abierto para tareas de busqueda y rescate (search-and-rescue).

El modelo parte del checkpoint Ultralytics/YOLOv8 y se ha entrenado con el framework DetectionBench del mismo autor, empleando un pipeline y una evaluacion comunes a toda una familia de modelos maritimos. Cuenta con 11.157.567 parametros y 28,6 GFLOPs a 640 px, lo que lo situa en la gama ligera de detectores: segun el autor alcanza 0,79 ms de latencia en una RTX 4070 SUPER con TensorRT en bf16 (unas 1260 FPS, sin NMS).

Su relevancia practica esta en el nicho: detecta clases concretas (swimmer, boat, jetski, life_saving_appliances, buoy) en escenas con objetos pequenos y de bajo contraste sobre agua, un escenario donde los modelos generalistas rinden peor. La licencia AGPL-3.0 y la ausencia de etiquetas publicas del split de test son factores clave a evaluar antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), detector de objetos de una etapa tipo CNN/transformer híbrido de la familia YOLOv8 |
| Parametros totales | 11.157.567 (~11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible en la model card (compatible con exportacion TensorRT bf16 segun el autor) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors declarado en tags; `best.pt` (PyTorch) para Ultralytics |

## Arquitectura y entrenamiento

El modelo es un YOLOv8s, detector de una etapa de Ultralytics con backbone y neck convolucionales y cabeza de deteccion sin anclas (anchor-free), con asignacion de etiquetas tipo TAL. Se ha afinado sobre el dataset SeaDronesSee a 640 px, con un total de 500 epocas configuradas aunque el entrenamiento se detuvo en la epoca 175 por early stopping (patience 100), batch 32, learning rate 0,001 y seed 0, usando automatico de optimizador y aumento de datos de Ultralytics.

No se indica en la model card el numero de imagenes, el numero de tokens ni si hubo tecnicas de RLHF/DPO (no aplican en un detector). El conjunto presenta un desequilibrio severo de clases: `swimmer` (64,22%) y `boat` (22,55%) suponen cerca del 87% de las cajas anotadas, mientras `life_saving_appliances` apenas llega al 1,60%. Ademas, aproximadamente el 79% de las cajas cubren menos del 0,1% del area de la imagen, lo que convierte la tarea en una deteccion de objetos pequenos de baja relacion senal-ruido sobre el agua.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas en cinco clases: swimmer, boat, jetski, life_saving_appliances y buoy.
- Deteccion de objetos pequenos y de bajo contraste (nadadores y boyas) sobre superficies de agua.
- Inferencia rapida en tiempo real (0,79 ms por imagen en red, bf16, RTX 4070 SUPER).
- Compatible con el flujo de Ultralytics (`YOLO(...).predict(...)`) y exportacion a TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un detector de vision.
- Capacidades multilingues: no aplica.
- Capacidades especiales: ninguna declarada aparte de la deteccion.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo detecta nadadores y embarcaciones en imagenes aereas de mar abierto, permitiendo alertar a equipos de rescate en tiempo real gracias a su latencia inferior a 1 ms en GPU.
- Patrullaje costero y vigilancia de playas: integrado en el pipeline de video de un dron, identifica embarcaciones (boat, jetski) y boyas para monitorizar zonas de baño y alertar de incursiones.
- Seguridad en actividades nauticas: detecta jetskis y embarcaciones cerca de nadadores para activar avisos de colision o de fin de zona permitida.
- Apoyo a la gestion de emergencias: procesa lotes de imagenes capturadas por drones tras un naufragio para localizar nadadores y embarcaciones de apoyo, reduciendo el tiempo de revision manual.
- Analisis posterior de mision: dado su rendimiento por imagen, puede procesar secuencias completas de video grabado y generar conteos y trayectorias de embarcaciones y personas en la zona.
- Prototipado de sistemas de vision embarcados: su tamano (11,2 M) y su compatibilidad con TensorRT facilitan desplegarlo en plataformas edge con GPU modestas para validar la deteccion de objetos pequenos en agua antes de escalar a un modelo mayor.
- Investigacion comparativa en deteccion aerea: el autor publica una familia de modelos bajo el mismo protocolo (DetectionBench), por lo que sirve como referencia para comparar arquitecturas YOLO y RF-DETR en este dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) sobre el split de validacion de SeaDronesSee a 640 px, con `val` de Ultralytics a conf 0,001 e IoU 0,7; precision y recall al mejor F1:

| Metrica | Valor |
|---|---|
| mAP@50 | 72,94 % |
| mAP@50-95 | 43,05 % |
| Precision | 84,52 % |
| Recall | 71,25 % |
| Parametros | 11,2 M |
| FLOPs | 28,6 B @ 640 px |
| Latencia | 0,79 ms (~1260 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 76,56 | 31,01 |
| boat | 95,93 | 71,28 |
| jetski | 92,18 | 59,47 |
| life_saving_appliances | 35,92 | 15,41 |
| buoy | 64,11 | 38,10 |

Comparativa del zoo SeaDronesSee publicado por el autor (misma receta DetectionBench, split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,50 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,30 | 61,01 | 1,93 |

Notas del autor: la latencia se mide con TensorRT bf16 en batch 1 sobre RTX 4070 SUPER y solo la red; los YOLO se evaluan a 640 px y los RF-DETR a 384/512/576 px; el NMS no esta incluido. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamano de pesos (~11,2 M de parametros) queda por debajo de 1 GB en FP16/BF16, lo que en la practica lo hace ejecutable en cualquier GPU consumer.
- GPU probada por el autor: RTX 4070 SUPER con TensorRT bf16 (0,79 ms de latencia de red, sin NMS).
- Cabe en GPU consumer: si; tambien es viable en CPU para lotes pequeños, aunque no se da el dato concreto.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`), exportacion a ONNX/TensorRT, y cualquier runtime compatible con ONNX/OpenVINO/llama.cpp no aplica; vLLM y TGI no aplican a este tipo de modelo.
- Latencia/throughput: 0,79 ms por imagen a 640 px en RTX 4070 SUPER (unos 1260 FPS sin NMS); el NMS añade coste no medido.

## Comparativa con modelos similares

Mismo zoo SeaDronesSee (datos del autor, split de validacion):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este) | 11,2 M | 72,94 | 43,05 | 0,79 | AGPL-3.0 | Hugging Face |
| YOLO26s | no disponible | 80,14 | 47,35 | 0,85 | no disponible | zoo del autor |
| RF-DETR Nano | no disponible | 72,38 | 39,83 | 1,20 | no disponible | zoo del autor |
| YOLO11n | no disponible | 69,93 | 40,41 | 0,46 | no disponible | zoo del autor |
| YOLOv8n | no disponible | 69,22 | 40,35 | 0,44 | AGPL-3.0 | zoo del autor |
| YOLOv8m | no disponible | 62,08 | 34,41 | 1,93 | AGPL-3.0 | zoo del autor |

YOLO26s mejora a YOLOv8s en mAP@50 (+7,2) y mAP@50-95 (+4,3) con latencia muy similar; RF-DETR Nano empata en mAP@50 pero es mas lento; YOLOv8n y YOLO11n son mas rapidos pero con mAP inferior. En este zoo YOLOv8m queda por debajo de YOLOv8s.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo derivado bajo la misma licencia en caso de distribucion; para uso comercial cerrado hay que revisar la licencia comercial de Ultralytics.
- Desequilibrio severo de clases: swimmer y boat dominan (~87% de cajas); life_saving_appliances (1,60%) obtiene solo 35,92 mAP@50, con evaluacion sobre pocos ejemplos.
- Objetos pequenos: ~79% de las cajas cubren menos de 0,1% del area, por lo que el rendimiento en objetos muy pequenos o de bajo contraste es fragil.
- Sin etiquetas publicas del split de test: el benchmark oficial de SeaDronesSee evalua contra test no publicado, asi que el 72,94 de mAP@50 no es directamente comparable con la leaderboard oficial (se mide en valid).
- Generalizacion no probada fuera de escenas aereas maritimas, condiciones de agua/luz o altitudes fuera del rango del dataset.
- Riesgo de falsos positivos y confusion entre clases visualmente parecidas (jetski/boat, buoy/life_saving_appliances) en condiciones de oleaje.
- Es un modelo solo de deteccion: no genera texto ni razona; no debe usarse para tareas de vision-lenguaje.
- Precision y recall se reportan al mejor F1; el NMS no esta incluido en la latencia reportada, por lo que el throughput real en produccion sera menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolov8s
- Dataset SeaDronesSee (Hugging Face): https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper SeaDronesSee (arXiv): https://arxiv.org/abs/2105.01922
- Ultralytics YOLOv8 (repo): https://github.com/ultralytics/ultralytics
