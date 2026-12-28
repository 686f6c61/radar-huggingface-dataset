# dronefreak/visdrone-yolov9s

## Resumen

`dronefreak/visdrone-yolov9s` es un detector de objetos YOLOv9s ajustado (fine-tuning) sobre el conjunto de datos VisDrone-DET para deteccion de objetos en imagenes aereas capturadas por drones. Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, que agrupa una coleccion de modelos YOLO y RF-DETR entrenados con una misma receta de ajuste y evaluados bajo un protocolo comun.

El modelo parte de los pesos base de Ultralytics/YOLOv9 (variante small), con 7,3 millones de parametros, y se ajusta durante 100 epocas a 1280 pixeles para detectar las 10 clases de VisDrone-DET (peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, triciclos con toldo, autobuses, motocicletas). Resuelve el problema de la deteccion de objetos pequenos y densos en vistas aereas, con una densidad media de unas 53 cajas anotadas por imagen.

Su relevancia ahora radica en que ofrece una alternativa compacta y de baja latencia (3,31 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER) con un mAP@50 de 45,38 % en el split de test, dentro de una comparativa publica y reproducible frente a YOLOv8, YOLOv9, YOLO10, YOLO11, YOLO26 y RF-DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (red convolucional one-stage de deteccion de objetos, base Ultralytics/YOLOv9) |
| Parametros totales | 7.322.449 (aproximadamente 7,3 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (vision por computador; entrada a 1280 px) |
| Tipos de cuantizacion | no disponible (se evalua en PyTorch y TensorRT bf16; el resto no se documenta) |
| Idiomas soportados | no aplica (deteccion de imagenes; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 (con la advertencia de que el dataset VisDrone es CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y `best.pt` (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

YOLOv9s es una red convolucional one-stage de deteccion de objetos, heredera del linaje YOLO y publicada por Wang, Yeh y Liao en 2024 con la propuesta de Programmable Gradient Information (PGI) y el modulo GELAN. La variante small de YOLOv9 se caracteriza por su bajo coste computacional y su capacidad de detectar objetos a alta resolucion. El modelo ajustado mantiene esta arquitectura y solo cambia los pesos de la cabeza de deteccion para las 10 clases de VisDrone.

El entrenamiento se realizo con la receta de DetectionBench: 100 epocas, paciencia 25, batch automatico, resolucion de 1280 pixeles, optimizador SGD con learning rate 0.01 y semilla 0. Los datos provienen de Voxel51/VisDrone2019-DET, con una fuerte distribucion de cola larga: coche (42,21 %) y peaton (23,12 %) representan dos tercios de las anotaciones, mientras que triciclo con toldo (0,95 %) y triciclo (1,40 %) son raros; la clase "others" no tiene instancias anotadas en el conjunto de entrenamiento. El dataset tiene una densidad media de 53 cajas por imagen y el 69 % de las cajas ocupa menos del 0,1 % del area de la imagen. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este paradigma.

## Capacidades

- Deteccion de 10 clases de objetos en imagenes aereas: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others (esta ultima sin instancias de entrenamiento).
- Deteccion de objetos pequenos y densos, orientada a vistas de dron a alta altitud.
- Inferencia a 1280 px, adecuada para imagenes de alta resolucion sin reescalado agresivo.
- Salida estandar de Ultralytics: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Integracion directa con la libreria `ultralytics` (carga con `YOLO(...)` y uso de `predict`).
- Exportacion a TensorRT bf16 validada por el autor (3,31 ms de red, sin NMS, en batch 1 sobre RTX 4070 SUPER).
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision generativa, audio, ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia aerea y conteo de personas: el modelo puede procesar fotogramas de dron a 1280 px y contabilizar peatones y vehiculos en escenas con alta densidad de objetos pequenos, aprovechando su baja latencia (3,31 ms de red) para flujos casi en tiempo real.
- Monitorizacion de trafico urbano: deteccion de coches, autobuses, camiones, furgonetas y motocicletas en imagenes aereas, con un rendimiento alto en car (82,25 % mAP@50) que lo hace adecuado para analisis de congestion y ocupacion viaria.
- Busqueda y rescate con drones: localizacion de personas (clase "people" o "pedestrian") en grabaciones aereas; su capacidad de detectar objetos de menos del 0,1 % del area de la imagen es relevante para altitudes elevadas.
- Inspeccion de infraestructuras y obras: deteccion de vehiculos y elementos en imagenes capturadas por UAV para inventariado y monitorizacion, integrable en pipelines de `ultralytics` ya existentes.
- Generacion de conjuntos de datos y pseudoetiquetado: usar el modelo como preetiquetador sobre imagenes aereas no anotadas, con confianza ajustable en `predict` para filtrar detecciones.
- Sistemas embebidos en el dron o en borde: al ser un modelo de 7,3 M de parametros con exportacion a TensorRT bf16, puede ejecutarse en GPUs de consumo o modulo de borde para procesamiento a bordo.
- Investigacion en deteccion aerea: linea base reproducible dentro de DetectionBench para comparar arquitecturas (YOLOv8, YOLOv9, YOLO11, YOLO26, RF-DETR) bajo el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET (1280 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall en el mejor F1; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS; exactitud medida en PyTorch, no sobre el motor bf16). Las metricas no estan verificadas (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 45,38 |
| mAP@50-95 | 26,95 |
| Precision | 56,95 |
| Recall | 46,19 |
| Parametros | 7,3 M |
| FLOPs | 110,4 B a 1280 px |
| Latencia | 3,31 ms (302 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 44,60 | 19,00 |
| people | 28,35 | 10,82 |
| bicycle | 22,89 | 10,51 |
| car | 82,25 | 54,01 |
| van | 49,19 | 34,40 |
| truck | 54,08 | 36,73 |
| tricycle | 30,82 | 17,34 |
| awning-tricycle | 27,70 | 17,21 |
| bus | 65,62 | 48,04 |
| motor | 48,31 | 21,39 |
| others | 0,00 | 0,00 |

Comparativa dentro del zoo de DetectionBench (mismas condiciones de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| **YOLOv9s (este)** | **45,38** | **26,95** | **56,95** | **46,19** | **3,31** |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 7,3 M de parametros y ocupa unos 0,1 GB en el repositorio, por lo que requiere muy poca memoria (por debajo de 1 GB en FP16, aunque las activaciones a 1280 px elevan el pico; no se documenta una cifra exacta).
- GPU recomendadas: el autor reporta mediciones sobre una RTX 4070 SUPER; por el tamano del modelo es viable en cualquier GPU de consumo moderna (RTX 3060 o superior), asi como en NVIDIA A100, H100 o GPUs de centro de datos para alto throughput.
- Cabe en GPU de consumo: si, dado su tamano de 7,3 M de parametros y su latencia medida de 3,31 ms por imagen en RTX 4070 SUPER.
- Opciones de despliegue: libreria `ultralytics`, exportacion a TensorRT bf16 (validada por el autor) y carga de pesos PyTorch (`.pt`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector convolucional.
- Latencia y throughput estimados: 3,31 ms por imagen (302 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv9s (este modelo) | 7,3 M | 45,38 | 26,95 | 3,31 | AGPL-3.0 | Hugging Face (`dronefreak/visdrone-yolov9s`) |
| YOLOv8s (DetectionBench) | no disponible | 43,47 | 25,77 | 2,53 | no disponible en la informacion | dentro del zoo de DetectionBench |
| YOLO11s (DetectionBench) | no disponible | 43,64 | 25,88 | 2,49 | no disponible en la informacion | dentro del zoo de DetectionBench |
| YOLOv9m (DetectionBench) | no disponible | 47,62 | 28,52 | 7,75 | AGPL-3.0 (base Ultralytics/YOLOv9) | dentro del zoo de DetectionBench |
| RF-DETR Small (DetectionBench) | no disponible | 39,13 | 21,68 | 2,36 | no disponible en la informacion | dentro del zoo de DetectionBench |

El modelo destaca dentro de la familia small por ofrecer mayor mAP que YOLOv8s, YOLO11s y YOLO26s, a cambio de una latencia ligeramente mayor (3,31 ms frente a 2,49-2,65 ms).

## Limitaciones y advertencias

- Clase "others" con 0,0 de mAP: no existen instancias anotadas en el conjunto de entrenamiento, por lo que no es utilizable.
- Fuerte desequilibrio de clases: car (42,21 %) y pedestrian (23,12 %) dominan las anotaciones, mientras que awning-tricycle (0,95 %) y tricycle (1,40 %) son minoritarias y obtienen mAP bajo.
- Dependencia de objetos muy pequenos: mas de la mitad de las cajas (69 %) ocupa menos del 0,1 % del area de la imagen; el rendimiento puede caer en escenas con objetos mayores o con otra escala.
- Riesgo de alucinacion en el sentido de falsos positivos en escenas densas o con oclusiones; el recall global es de 46,19 %, bajo en relacion con la precision.
- Rendimiento medido en un unico split de test y con metricas declaradas por el autor sin verificacion externa (`verified: false`); la exactitud se midio en PyTorch y la latencia en TensorRT bf16, dos entornos distintos.
- Restricciones de licencia: el modelo se publica bajo AGPL-3.0, pero el dataset VisDrone original es CC BY-NC-SA 3.0, lo que restringe el uso a investigacion no comercial y afecta a cualquier modelo entrenado con el, segun advierte el propio autor.
- Sin informacion sobre sesgos, cobertura geografica del dataset ni robustez frente a condiciones meteorologicas o cambios de camara.
- No es un modelo de lenguaje: no admite instrucciones textuales, razonamiento, tool calling ni generacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov9s
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Proyecto DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone: https://arxiv.org/abs/1804.07437
- Paper YOLOv9: https://arxiv.org/abs/2402.13616
