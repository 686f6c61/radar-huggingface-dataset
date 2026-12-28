# dronefreak/visdrone-yolo11s

## Resumen

`dronefreak/visdrone-yolo11s` es un detector de objetos YOLO11s afinado sobre el conjunto de datos VisDrone-DET (Voxel51/VisDrone2019-DET), orientado a deteccion de objetos pequenos en imagenes aereas captadas por dron. Lo publica el usuario `dronefreak` como parte de su zoo de modelos DetectionBench, con una receta de entrenamiento y evaluacion compartida entre todas las variantes.

El modelo parte de Ultralytics/YOLO11s (9,46 millones de parametros) y se entrena a 1280 px durante 100 epocas (parada temprana en la 87). Sobre el split de test alcanza 43,64 % de mAP@50 y 25,88 % de mAP@50-95, con una latencia de red de 2,49 ms (402 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER.

Su interes practico radica en que ofrece un punto de partida ya afinado para dominios aereos donde los objetos son muy pequenos y densos (unas 53 cajas anotadas por imagen, con cerca del 69 % de cajas que ocupan menos del 0,1 % del area). El repo ocupa 0,2 GB y se distribuye en formato PyTorch (`best.pt`) e integra con la libreria Ultralytics, aunque la licencia AGPL-3.0 y la del propio dataset (CC BY-NC-SA 3.0) condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (familia Ultralytics), variante pequena "s" |
| Parametros totales | 9.462.033 (9,5 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponibles en la informacion proporcionada; la latencia publicada usa TensorRT bf16 |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | agpl-3.0 (con la restriccion adicional del dataset: CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y PyTorch (`best.pt`), libreria `ultralytics` |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa basado en la arquitectura YOLO11 de Ultralytics en su variante pequena. No cuenta con paper oficial de Ultralytics; la model card cita la revision independiente de Khanam y Hussain (arXiv:2410.17725) como referencia arquitectonica. El modelo tiene 9,5 M de parametros y 86,8 GFLOPs a 1280 px.

El ajuste fino se realizo con la receta DetectionBench sobre VisDrone-DET: 100 epocas (parada temprana en la 87), paciencia 25, batch automatico, resolucion de 1280 px, optimizador SGD con lr 0.01 y semilla 0. No se indica en la model card el numero total de tokens ni si hubo tecnicas de RLHF/DPO (no aplican a un detector de objetos). La evaluacion se hizo con `val` de Ultralytics a 1280 px, conf 0.001 e IoU 0.7.

## Capacidades

- Deteccion de objetos en imagenes aereas (dron) con 11 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Inferencia rapida: 2,49 ms de red en TensorRT bf16 (402 FPS) sobre RTX 4070 SUPER, sin NMS.
- Entrada configurable a 1280 px, adecuada para objetos pequenos.
- Integracion directa con Ultralytics (`YOLO(...).predict(...)`) y descarga via `huggingface_hub`.
- Incluye matriz de confusion normalizada y barra de demo con detecciones en clips de test.
- No dispone de capacidades multilingues, de texto, de tool calling ni de razonamiento agentico; es exclusivamente vision por computador.

## Casos de uso

- Deteccion de vehiculos en imagenes de dron: el modelo identifica coches, furgonetas, camiones y autobuses; `car` es la clase con mejor rendimiento (mAP@50 de 81,9 %), lo que lo hace util para conteo de trafico aereo.
- Monitorizacion de aglomeraciones peatonales: detecta `pedestrian` (mAP@50 44,47 %) y `people` (26,71 %) en imagenes de alta densidad (unas 53 cajas por imagen), adecuado para analisis de densidad en eventos.
- Vigilancia de trafico urbano con camaras aereas: combinando las clases de vehiculos con la latencia de 2,49 ms se puede procesar video en tiempo casi real en una GPU consumer.
- Investigacion en deteccion de objetos pequenos: sirve como linea base afinada en VisDrone-DET para comparar nuevas tecnicas de deteccion aerea.
- Sistemas de analitica de flota o logistica en dron: deteccion de furgonetas y camiones para inventario de aparcamientos o muelles, apoyandose en la clase `van` (47,21 % mAP@50) y `truck` (50,98 % mAP@50).
- Pipelines academicos de benchmarking: al estar evaluado con la misma receta DetectionBench que el resto del zoo, permite comparar YOLO11s con YOLOv8s, YOLOv9s, YOLO26s o RF-DETR en igualdad de condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de VisDrone-DET, 1280 px, Ultralytics `val` (conf 0.001, IoU 0.7):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 43,64 |
| mAP@50-95 (%) | 25,88 |
| Precision (%) | 54,48 |
| Recall (%) | 45,01 |
| Parametros | 9,5 M |
| FLOPs | 86,8 G @ 1280 px |
| Latencia | 2,49 ms (402 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 81,90 | 53,36 |
| bus | 63,18 | 46,21 |
| truck | 50,98 | 34,13 |
| van | 47,21 | 32,93 |
| motor | 45,51 | 19,94 |
| pedestrian | 44,47 | 18,99 |
| tricycle | 29,82 | 17,27 |
| people | 26,71 | 9,97 |
| awning-tricycle | 25,11 | 16,03 |
| bicycle | 21,45 | 9,97 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; con 9,5 M de parametros, el modelo cabe holgadamente en GPUs consumer, incluso en cuantizaciones de bf16/FP16 (inferior a 1 GB de pesos).
- GPU recomendada para el rendimiento publicado: RTX 4070 SUPER (TensorRT bf16, batch 1, 402 FPS).
- Cabe en GPU consumer: si, con amplio margen; la carga de memoria es propia de un modelo YOLO "s" a 1280 px.
- Opciones de despliegue: llama.cpp/Ollama/TGI no son aplicables (es un detector); `ultralytics`, TensorRT (utilizado para la latencia publicada) y ONNX u otros formatos soportados por Ultralytics (no se listan explicitamente en la informacion proporcionada).
- Latencia y throughput: 2,49 ms de red a 402 FPS en TensorRT bf16 (RTX 4070 SUPER, batch 1, sin NMS).

## Comparativa con modelos similares

Comparativa dentro del zoo VisDrone-DET publicado por el autor (misma receta DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | – |
| **YOLO11s** | **43,64** | **25,88** | **54,48** | **45,01** | **2,49** |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | – |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

El modelo se situa por encima de YOLOv8s y por debajo de YOLO26s y YOLOv10s. En precision, los RF-DETR publicados muestran valores mas altos (64-70 %), aunque con mAP inferior en dos de sus tres variantes. La licencia de cada comparativa no se detalla en la model card; se asume la de sus respectivas fuentes (no disponible en esta informacion).

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) representan dos tercios de las cajas del entrenamiento, frente a `awning-tricycle` (0,95 %) y `tricycle` (1,40 %).
- La clase `others` tiene cero instancias anotadas en entrenamiento y rinde siempre 0 de AP, por lo que es inutilizable.
- Densidad extrema de objetos pequenos: unas 53 cajas por imagen y aproximadamente un 69 % de cajas con menos del 0,1 % del area, lo que limita el rendimiento en objetos muy pequenos.
- Licencia AGPL-3.0 del modelo, que obliga a abrir el codigo de los servicios en red que lo utilicen.
- El dataset VisDrone esta licenciado por sus autores bajo CC BY-NC-SA 3.0 (solo investigacion no comercial), y esta restriccion se aplica a cualquier modelo entrenado con el.
- La precision y el recall se miden a la confianza de mejor F1, por lo que no equivalen a los valores por defecto en produccion.
- La latencia publicada corresponde al motor TensorRT bf16 (red sin NMS); la exactitud se midio en PyTorch, no sobre el motor bf16.
- No verificados los resultados (`verified: false` en el model-index), por lo que conviene reproducirlos antes de usarlos como referencia.
- Limitado a dominio aereo de VisDrone; no se garantiza un buen rendimiento fuera de ese dominio.
- No es un modelo de texto ni de razonamiento; no debe usarse en escenarios de dialogo o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo11s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone (Zhu et al., 2018): https://arxiv.org/abs/1804.07437
- Analisis arquitectonico de YOLO11 (Khanam y Hussain, 2024): https://arxiv.org/abs/2410.17725
- Ultralytics YOLO11 (base): https://huggingface.co/Ultralytics/YOLO11
