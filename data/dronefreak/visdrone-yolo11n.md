# dronefreak/visdrone-yolo11n

## Resumen

visdrone-yolo11n es un modelo de deteccion de objetos afinado por el usuario dronefreak a partir de Ultralytics/YOLO11, en su variante nano, sobre el conjunto de datos VisDrone-DET (Voxel51/VisDrone2019-DET). Resuelve la tarea de detectar objetos pequenos en imagenes aereas capturadas desde drones, un escenario con alta densidad de cajas (unas 53 anotaciones por imagen) y objetos de muy pocos pixeles. El modelo pesa 2,6 millones de parametros y consume 26,4 GFLOPs a 1280 px, lo que lo situa entre las opciones mas ligeras del zoo de DetectionBench.

Es relevante porque ofrece un punto de partida ya afinado con una receta reproducible (100 epocas, 1280 px, SGD lr 0.01) y resultados declarados en el split de test, ademas de una tabla comparativa con 17 modelos de deteccion (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo el mismo protocolo de evaluacion. Su bajo coste computacional permite desplegarlo en tiempo real en hardware modesto, aunque la licencia AGPL-3.0 y la licencia CC BY-NC-SA 3.0 del conjunto de datos imponen restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de objetos, variante nano de YOLO11 (Ultralytics) |
| Parametros totales | 2.607.361 (aproximadamente 2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrenamiento 1280 px) |
| Tipos de cuantizacion | no especificados en la model card; pesos PyTorch en precision completa y exportacion a TensorRT bf16 mencionada para la medicion de latencia |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | AGPL-3.0 (pesos); el conjunto de datos VisDrone subyacente es CC BY-NC-SA 3.0 |
| Formato de pesos | PyTorch (best.pt), safetensors declarado en los tags del repositorio; compatible con exportacion a TensorRT |

Otros datos del repositorio: tamano del repo 0,1 GB, libreria `ultralytics`, pipeline `object-detection`, 617 descargas y 5 likes en el momento de la consulta. Fecha de creacion 2026-06-18 y ultima actualizacion 2026-12-28.

## Arquitectura y entrenamiento

El modelo es un fine-tuning del detector Ultralytics/YOLO11 en su variante nano. La arquitectura YOLO11, descrita en el analisis independiente de Khanam y Hussain (arXiv:2410.17725), es una red convolucional con backbone y cuello revisados respecto a generaciones anteriores; Ultralytics no ha publicado un paper oficial de la arquitectura. El modelo produce detecciones sobre 11 clases de VisDrone-DET (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others) y requiere NMS para la inferencia.

El entrenamiento se realizo con la receta de DetectionBench: 100 epocas con paciencia de 25, batch automatico, resolucion de 1280 px, optimizador SGD con learning rate 0.01 y semilla 0. El conjunto de entrenamiento presenta un desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) representan dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son minoritarias; la clase `others` no tiene instancias anotadas en entrenamiento. Ademas, el 69 % de las cajas ocupan menos del 0,1 % del area de la imagen, lo que refleja el reto de deteccion de objetos pequenos a gran altitud.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron sobre 11 clases de VisDrone-DET.
- Localizacion con cajas delimitadoras y puntuaciones de confianza; salida compatible con la API `predict` de Ultralytics.
- Manejo de escenas de alta densidad: el conjunto de datos promedio contiene unas 53 cajas anotadas por imagen.
- Deteccion de objetos muy pequenos (69 % de cajas por debajo del 0,1 % del area de la imagen) a resolucion de entrada de 1280 px.
- Inferencia a alta velocidad: 1,30 ms por imagen (772 FPS) con TensorRT bf16 en RTX 4070 SUPER, excluyendo NMS.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues (es un modelo de vision puro).

## Casos de uso

- Vigilancia aerea en tiempo real: el modelo procesa imagenes a 1280 px en 1,30 ms (red sin NMS), lo que permite integrarlo en pipelines de video en directo desde un dron para contar y localizar personas y vehiculos.
- Monitorizacion de trafico en vias urbanas: la clase `car` alcanza 79,34 mAP@50 y `bus` 61,26 mAP@50, por lo que es adecuado para estimar densidad y flujos vehiculares en carreteras grabadas desde el aire.
- Gestion de multitudes: la deteccion de `pedestrian` y `people` permite estimar concentraciones de personas en espacios publicos, festivales o evacuaciones desde una plataforma UAV.
- Investigacion en deteccion de objetos pequenos: al ser la variante nano de YOLO11 con resultados publicados en el split de test, sirve como baseline ligero para comparar nuevas tecnicas de deteccion aerea.
- Analisis de imagenes de satelite o UAV en borde: con 2,6 M de parametros y 0,1 GB de repositorio, puede ejecutarse en GPUs embebidas o en Jetson junto al sistema de captura del dron.
- Estimacion de cola y ocupacion en aparcamientos o recintos: la combinacion de clases vehiculares y la baja latencia permiten procesar fotogramas consecutivos y derivar ocupacion por area.
- Automatizacion de anotacion asistida: usar el modelo para pre-etiquetar imagenes aereas nuevas antes de una revision humana, reduciendo el coste de construir conjuntos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET, evaluados con Ultralytics `val` (conf 0.001, IoU 0.7) a 1280 px. La precision y el recall se miden en la confianza de mejor F1. La exactitud se midio en PyTorch, no en el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 | 39,52 % |
| mAP@50-95 | 23,0 % |
| Precision | 51,49 % |
| Recall | 41,02 % |
| Parametros | 2,6 M |
| FLOPs | 26,4 GFLOPs a 1280 px |
| Latencia | 1,30 ms (772 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 38,87 | 16,25 |
| people | 23,56 | 8,40 |
| bicycle | 15,86 | 6,69 |
| car | 79,34 | 51,07 |
| van | 44,47 | 30,47 |
| truck | 45,78 | 30,03 |
| tricycle | 24,14 | 12,93 |
| awning-tricycle | 22,47 | 13,61 |
| bus | 61,26 | 43,75 |
| motor | 39,40 | 16,75 |
| others | 0,00 | 0,00 |

Nota del autor: los resultados del model-index estan marcados como `verified: false`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Por tamano (2,6 M de parametros) y 26,4 GFLOPs a 1280 px, cabe ampliamente en cualquier GPU con 4 GB o mas de VRAM en fp32/bf16.
- GPU recomendadas: RTX 4070 SUPER es la GPU usada por el autor para medir latencia (1,30 ms por imagen con TensorRT bf16); opciones de servidor como A100 o H100 no se han medido, pero el modelo es mucho menor que los habituales en esas GPUs.
- GPU de consumo: si, cabe en cualquier GPU de consumo moderna (RTX 20/30/40/50, GTX serie 10xx o superior), asi como en sistemas embebidos tipo NVIDIA Jetson.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`), exportacion a TensorRT (medicion del autor en bf16); llama.cpp, Ollama y TGI no son aplicables por tratarse de un modelo de vision; vLLM no aplica.
- Latencia y throughput: 1,30 ms por imagen (772 FPS) en RTX 4070 SUPER con TensorRT bf16, batch 1, red sin NMS.
- Coste de almacenamiento: repositorio de 0,1 GB.

## Comparativa con modelos similares

Todos los modelos del zoo de DetectionBench se evaluaron con la misma receta y el mismo split de test; la latencia corresponde a TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; YOLO a 1280 px y RF-DETR a 640 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| **YOLO11n (este modelo)** | **39,52** | **23,00** | **51,49** | **41,02** | **1,30** |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

En la tabla publicada por el autor tambien figuran YOLO11m (48,03 mAP@50), YOLOv9m (47,62), YOLOv10m (46,73), YOLOv8m (45,47), YOLOv9s (45,38), YOLO26s (44,87), YOLOv10s (44,51), YOLOv8s (43,47), YOLOv9t (40,67) y YOLOv10n (39,80). Dentro de la categoria nano, YOLO26n y YOLOv10n superan ligeramente a YOLO11n en mAP@50; RF-DETR Nano obtiene precision mucho mas alta (69,02 frente a 51,49) pero menor mAP. No se dispone de datos de licencia ni de disponibilidad de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La clase `others` no tiene instancias anotadas en entrenamiento y obtiene 0 de AP de forma efectiva; no es utilizable.
- Desequilibrio severo de clases: `car` y `pedestrian` dominan el conjunto, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son minoritarias y presentan mAP bajos (22,47 y 24,14 mAP@50).
- Clases con bajo rendimiento como `bicycle` (15,86 mAP@50) y `people` (23,56 mAP@50) limitan su uso en escenarios centrados en ciclistas o grupos de personas.
- Riesgo de falsos positivos y omisiones en escenas con objetos extremadamente pequenos (69 % de cajas bajo el 0,1 % del area de la imagen) o con oclusiones; el recall global es del 41,02 %.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 y el conjunto de datos VisDrone subyacente es CC BY-NC-SA 3.0 (uso no comercial, solo investigacion), lo que se extiende a cualquier modelo entrenado con el. El uso comercial no esta permitido sin licencia adicional del conjunto de datos.
- Los resultados del model-index estan marcados como no verificados (`verified: false`); la exactitud se midio en PyTorch y no sobre el motor TensorRT bf16, por lo que las cifras de precision y latencia no provienen de la misma ejecucion.
- La latencia publicada no incluye NMS, por lo que el rendimiento real en produccion sera algo menor.
- Es un modelo de vision sin capacidades de lenguaje, razonamiento, tool calling ni agentes; cualquier uso conversacional o de analisis textual queda fuera de su alcance.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo11n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Conjunto de datos VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Analisis arquitectonico de YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Demostracion en video (referenciada en la model card): https://huggingface.co/dronefreak/visdrone-yolo11n/resolve/main/assets/demo_banner.mp4
