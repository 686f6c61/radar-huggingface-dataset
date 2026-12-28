# dronefreak/visdrone-yolov9m

## Resumen

visdrone-yolov9m es un detector de objetos YOLOv9m (Ultralytics) afinado sobre el conjunto de datos VisDrone-DET para deteccion de objetos en imagenes aereas capturadas desde dron. Lo publica el usuario dronefreak en Hugging Face, con receta y evaluacion generadas mediante su proyecto DetectionBench, y deriva del modelo base Ultralytics/YOLOv9.

El modelo resuelve el problema de detectar objetos pequenos y muy densos (vehiculos, peatones, bicicletas, etc.) en escenas vistas desde gran altitud, donde el conjunto de VisDrone presenta una media de unas 53 cajas anotadas por imagen y aproximadamente el 69% de las cajas ocupan menos del 0,1% del area de la imagen. Con 20,2 millones de parametros y pesos en formato safetensors y PyTorch (best.pt para Ultralytics), ofrece un equilibrio entre precision y latencia (7,75 ms, 129 FPS en TensorRT bf16 sobre una RTX 4070 SUPER, sin NMS).

Es relevante ahora porque proporciona una comparativa homogenea de la familia YOLO (v8, v9, v10, v11, YOLO26) y RF-DETR sobre VisDrone-DET bajo una misma receta de evaluacion, lo que facilita elegir un detector para aplicaciones de vigilancia, inventario o analisis de trafico con drones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 20.208.985 (20,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no tiene ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se menciona exportacion a TensorRT bf16 en las mediciones de latencia) |
| Idiomas soportados | no disponible (no aplica, modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch/Ultralytics); repo de 0,2 GB |

## Arquitectura y entrenamiento

Se trata de un YOLOv9m, un detector de objetos de una etapa de la familia YOLOv9 (Wang et al., 2024) comercializado bajo la libreria `ultralytics`. La model card no detalla innovaciones internas especificas como PGI (Programmable Gradient Information) ni GELAN, por lo que no se describen aqui mas alla de la arquitectura YOLOv9 declarada. El modelo parte del checkpoint Ultralytics/YOLOv9 y se afina sobre VisDrone-DET (Voxel51/VisDrone2019-DET).

El entrenamiento se realizo con la receta de DetectionBench: 100 epocas (detenido en la 79 por paciencia 25), batch 4, resolucion de 1280 px, optimizador SGD con learning rate 0,01 y semilla 0. No se indica en la informacion proporcionada el numero total de tokens ni si hubo etapas de RLHF/DPO (no aplica a un detector). La evaluacion se hizo en el split de test con `val` de Ultralytics (conf 0,001, IoU 0,7), a 1280 px. Las metricas de precision y recall se reportan a la confianza de mejor F1. La latencia declarada corresponde a TensorRT bf16, batch 1, sobre RTX 4070 SUPER, midiendo solo la red (sin NMS), y la exactitud se midio en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes aereas (drones) en 10 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor, ademas de la clase `others`.
- Manejo de escenas con alta densidad de objetos pequenos (en torno a 53 cajas por imagen, con ~69% de cajas menores del 0,1% del area).
- Inferencia de una sola etapa con latencia baja (7,75 ms de red en TensorRT bf16, 129 FPS en RTX 4070 SUPER sin NMS).
- Exportacion e integracion con el ecosistema Ultralytics (entrenamiento, validacion, prediccion, exportacion a TensorRT u otros formatos via la libreria).
- No dispone de capacidad de generacion de texto, vision-lenguaje, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo de deteccion de objetos.

## Casos de uso

- Vigilancia y analisis de trafico aereo con drones: el modelo detecta vehiculos, peatones, autobuses y motocicletas a 1280 px, adecuado para contar y localizar elementos en imagenes de camara de dron de gran altitud.
- Conteo de personas en eventos al aire libre: las clases pedestrian y people permiten estimar aforo en imagenes aereas; el modelo se ejecutaria por lotes sobre frames capturados.
- Inspeccion de aparcamientos y ocupacion: la clase car obtiene 84,0 mAP@50 y 55,45 mAP@50-95, por lo que es la clase mas fiable para inventariar vehiculos estacionados.
- Monitorizacion de flotas y logistica en recintos industriales: deteccion de van, truck y bus con resultados razonables (van 52,11 mAP@50, truck 56,65, bus 66,63) para seguimiento de vehiculos en imagenes de dron.
- Analisis de trafico ciclista y de motos: las clases bicycle (25,11 mAP@50) y motor (50,71 mAP@50) sirven para estudiar movilidad vulnerable, aunque bicycle tiene menor fiabilidad.
- Integracion en pipelines de vision con Ultralytics: al cargarse mediante `ultralytics.YOLO` y `best.pt`, puede incorporarse a flujos de inferencia con exportacion a TensorRT para despliegue en tiempo real en hardware NVIDIA.
- Generacion de datos de referencia o evaluacion comparativa: sirve como baseline YOLOv9m para comparar detectores sobre VisDrone-DET usando la misma receta de DetectionBench.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre VisDrone-DET (split test, 1280 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1; `verified: false`):

| Metrica | Valor |
|---|---:|
| mAP@50 | 47,62 |
| mAP@50-95 | 28,52 |
| Precision | 59,26 |
| Recall | 48,4 |
| Parametros | 20,2 M |
| FLOPs | 311,6 B @ 1280 px |
| Latencia | 7,75 ms (129 FPS), TensorRT bf16, RTX 4070 SUPER, batch 1, sin NMS |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 48,34 | 20,78 |
| people | 31,84 | 12,22 |
| bicycle | 25,11 | 11,77 |
| car | 84,0 | 55,45 |
| van | 52,11 | 36,49 |
| truck | 56,65 | 38,5 |
| tricycle | 34,31 | 20,47 |
| awning-tricycle | 26,51 | 16,88 |
| bus | 66,63 | 49,6 |
| motor | 50,71 | 23,05 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 20,2 M de parametros y pesos en bf16/PyTorch es un modelo pequeno que cabria en GPU de consumo, pero no se da una cifra de VRAM.
- GPU de referencia en las mediciones: RTX 4070 SUPER con TensorRT bf16 (7,75 ms de red, 129 FPS, sin NMS).
- Cabe en GPU de consumo: si, segun el propio autor la latencia se midio en una RTX 4070 SUPER; no se especifican otras GPU.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (mencionada en las mediciones), `huggingface_hub` para descarga y carga con `ultralytics.YOLO`. No se detallan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de objetos).
- Latencia y throughput: 7,75 ms y 129 FPS sobre RTX 4070 SUPER con TensorRT bf16 a 1280 px, solo red, sin NMS. La exactitud se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

Comparativa de la misma receta DetectionBench sobre VisDrone-DET (split test). Latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px; NMS no incluido en YOLOv8/v9/v11/YOLO26:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| **YOLOv9m (este)** | **47,62** | **28,52** | **59,26** | **48,4** | **7,75** |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |

Dentro de la familia YOLO, YOLOv9m queda en tercer lugar de mAP@50 entre los modelos de tamano "m", por detras de YOLO26m y YOLO11m, aunque con precision y mAP@50-95 muy proximos a YOLO11m; su latencia es mayor que la de YOLO11m (7,75 ms frente a 6,14 ms). Frente a RF-DETR Medium, YOLOv9m obtiene bastante mas mAP pero menor precision. Todas las filas comparten licencia y receta de evaluacion, segun el autor.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (42,21%) y `pedestrian` (23,12%) representan dos terceras partes de las cajas del entrenamiento; `awning-tricycle` (0,95%) y `tricycle` (1,40%) son minoritarias y su rendimiento es reducido.
- La clase `others` no tiene instancias anotadas en el entrenamiento y siempre obtiene 0 AP; es practicamente inutilizable.
- Fuerte sesgo hacia objetos pequenos y escenas aereas: el modelo esta especializado en imagenes de dron de gran altitud y no se garantiza su rendimiento en fotografias convencionales de nivel de suelo.
- Licencia y datos: el modelo se distribuye bajo AGPL-3.0, pero los datos originales de VisDrone tienen licencia CC BY-NC-SA 3.0 (uso no comercial). El autor advierte que esta restriccion aplica a cualquier modelo entrenado con VisDrone, incluido este, por lo que el uso comercial presenta un posible conflicto legal a revisar.
- Riesgo de alucinacion/ falsos positivos: no se documenta explicitamente; en deteccion equivaldria a falsos positivos, y la precision global (59,26) y el recall (48,4) indican una tasa no despreciable de errores.
- Datos no disponibles: no hay informacion sobre sesgos demograficos, robustez ante condiciones climaticas o de iluminacion, ni comportamiento fuera de dominio.
- Las metricas declaradas estan marcadas como no verificadas (`verified: false`) y la exactitud se midio en PyTorch, no sobre el motor TensorRT bf16 usado para la latencia.
- No se detalla la composicion completa del dataset de entrenamiento, ni particiones, ni el preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov9m
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repo DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Demo (video/poster en el repo del modelo): https://huggingface.co/dronefreak/visdrone-yolov9m/resolve/main/assets/demo_banner.mp4
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
