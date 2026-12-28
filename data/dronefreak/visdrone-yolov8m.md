# dronefreak/visdrone-yolov8m

## Resumen

`dronefreak/visdrone-yolov8m` es un detector de objetos YOLOv8m (Ultralytics) ajustado mediante fine-tuning sobre el conjunto VisDrone2019-DET para deteccion de objetos en imagenes aereas captadas desde dron. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, que agrupa una familia de detectores entrenados con una receta y evaluacion comunes sobre el mismo dataset. El modelo tiene 25,9 millones de parametros y una ventana de inferencia de 1280 px, con resultados declarados de 45,47 % mAP@50 y 26,94 % mAP@50-95 en el split de test.

Su relevancia radica en que resuelve el problema especifico de la deteccion de objetos pequenos y muy densos en imagenes aereas (unas 53 cajas anotadas por imagen, con cerca del 69 % de las cajas ocupando menos del 0,1 % del area de la imagen), un escenario donde los detectores genericos entrenados en COCO rinden mal. Ademas, el autor publica la comparativa completa del zoo de modelos VisDrone-DET (YOLO26, YOLO11, YOLOv9, YOLOv10, YOLOv8 y RF-DETR), lo que permite situar este checkpoint frente a alternativas de la misma categoria con una evaluacion homogenea.

Es un modelo de vision por computador, no de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni tool calling. Su licencia es AGPL-3.0, con la advertencia adicional de que el dataset VisDrone original se distribuye bajo CC BY-NC-SA 3.0, lo que restringe su uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa tipo CNN, familia Ultralytics YOLOv8) |
| Parametros totales | 25.895.809 (25,9 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de inferencia 1280 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el autor evalua latencia con TensorRT en bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (con restriccion adicional derivada del dataset VisDrone, CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors en el Hub; el ejemplo de uso descarga `best.pt` (checkpoint PyTorch de Ultralytics) |
| Libreria | ultralytics |
| Tarea (pipeline) | object-detection |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Ultralytics/YOLOv8 |
| FLOPs | 315,6 B a 1280 px |
| Descargas / likes | 528 descargas, 5 likes |
| Creado / actualizado | 2026-06-18 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un YOLOv8m de Ultralytics, un detector de una etapa con backbone y neck convolucionales y cabecera de deteccion descentralizada sin anchors, del que no se ha publicado paper oficial por parte de Ultralytics. El checkpoint parte del modelo base `Ultralytics/YOLOv8` y se ajusta (fine-tuning) sobre el dataset Voxel51/VisDrone2019-DET mediante la receta del proyecto DetectionBench del propio autor. La resolucion de entrenamiento y evaluacion es de 1280 px, superior a la habitual de 640 px, para preservar objetos muy pequenos en imagenes aereas.

La ficha indica 100 epocas configuradas con parada temprana en la epoca 63, paciencia de 25, batch 12, optimizador SGD con learning rate 0,01 y semilla 0. No se proporcionan datos sobre el numero de tokens (no aplica), composicion exacta del dataset ni si hubo tecnicas de alineacion o ajuste adicional como RLHF/DPO (no aplica a un detector). Si se indica la composicion por clases del conjunto de entrenamiento: `car` (42,21 %) y `pedestrian` (23,12 %) suman dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras, y `others` no tiene instancias anotadas en entrenamiento. El promedio es de unas 53 cajas por imagen, con cerca del 69 % de las cajas ocupando menos del 0,1 % del area.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas desde dron, en 10 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Localizacion con cajas delimitadoras y etiquetas de clase mediante la API de Ultralytics (`model.predict`, con umbral `conf` configurable).
- Deteccion de objetos pequenos y escenas densas (decenas de instancias por imagen) gracias a la resolucion de 1280 px.
- Inferencia acelerada con TensorRT en bf16 (el autor reporta latencia de red de 6,49 ms por imagen en una RTX 4070 SUPER, sin incluir NMS).
- Exportacion a formatos compatibles con Ultralytics (ONNX, TensorRT, entre otros) segun el ecosistema de la libreria; no detallado en la model card.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modalidades de audio.

## Casos de uso

- Vigilancia de trafico aereo con dron: el modelo detecta vehiculos (car, bus, truck, van) y peatones en imagenes cenitales a 1280 px, con mAP@50 del 82,74 % en `car`, y puede integrarse en un pipeline de conteo y seguimiento de flujo vehicular con la API de Ultralytics.
- Monitorizacion de aglomeraciones y espacio publico: la capacidad de detectar pedestrian y people con 53 cajas de media por imagen permite estimar densidad de personas en plazas, calles o eventos aereos.
- Inspeccion de infraestructuras viarias: el modelo localiza vehiculos parados o en circulacion y permite construir alertas sobre incidentes o congestion mediante umbrales de deteccion por clase.
- Investigacion en deteccion aerea de objetos pequenos: sirve como baseline reproducible dentro del zoo de DetectionBench, con receta, split y metricas documentadas, para comparar arquitecturas YOLO y RF-DETR.
- Analisis de imagenes de dron en agricultura o medio ambiente: aunque el dataset no cubre clases agricolas, el modelo puede servir de punto de partida para fine-tuning adicional sobre nuevas clases aereas con 1280 px y objetos pequenos.
- Despliegue en borde con latencia baja: con 6,49 ms de red en TensorRT bf16 (batch 1), es adecuado para procesamiento casi en tiempo real en una GPU de gama media-alta, previa validacion de la licencia no comercial.
- Evaluacion de modelos de vision en entornos academicos: la comparativa homogenea con YOLO11, YOLOv9, YOLOv10 y RF-DETR permite seleccionar un detector aereo para experimentos de investigacion no comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET a 1280 px, con la utilidad `val` de Ultralytics (conf 0.001, IoU 0.7); precision y recall al mejor F1. Todos los valores figuran como no verificados en el model-index.

| Metrica | Valor |
|---|---:|
| mAP@50 | 45,47 |
| mAP@50-95 | 26,94 |
| Precision | 57,86 |
| Recall | 46,39 |
| Latencia (Red TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 6,49 ms (154 FPS) |

Comparativa del zoo VisDrone-DET del autor (misma receta y split; latencia de red en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 1280 px, RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m (este modelo) | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase de YOLOv8m (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 46,65 | 20,11 |
| people | 29,12 | 11,15 |
| bicycle | 23,02 | 10,83 |
| car | 82,74 | 54,08 |
| van | 48,47 | 33,88 |
| truck | 53,82 | 35,86 |
| tricycle | 31,02 | 17,78 |
| awning-tricycle | 26,35 | 16,56 |
| bus | 65,27 | 47,78 |
| motor | 48,2 | 21,33 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 25,9 M de parametros el checkpoint pesa aproximadamente 0,2 GB en el repositorio y cabe en cualquier GPU consumer moderna a 1280 px con batch 1.
- GPU de referencia medida por el autor: RTX 4070 SUPER con TensorRT bf16, batch 1, 6,49 ms por imagen (154 FPS) sin NMS.
- Cabe en GPU consumer: si; la latencia reportada corresponde a una GPU consumer de gama media-alta y el modelo es de 25,9 M de parametros. No se proporcionan medidas en otras GPU consumer concretas.
- GPU de datacenter recomendadas: no disponibles en la informacion; por tamano, el modelo no requiere A100 ni H100, aunque pueden usarse para lotes grandes.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion a TensorRT (medida por el autor), y en general los formatos de exportacion soportados por Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 6,49 ms y 154 FPS en red TensorRT bf16, batch 1, RTX 4070 SUPER, sin incluir NMS. La latencia de YOLO26m y YOLO11m es ligeramente inferior (6,31 y 6,14 ms).

## Comparativa con modelos similares

Alternativas de la misma categoria publicadas por el propio autor en el zoo VisDrone-DET con la misma receta y split:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 45,47 | 26,94 | 6,49 | AGPL-3.0 (dataset CC BY-NC-SA 3.0) | Hugging Face, 528 descargas |
| YOLO11m | no disponible | 48,03 | 28,56 | 6,14 | AGPL-3.0 (dataset CC BY-NC-SA 3.0) | Zoo DetectionBench del autor |
| YOLO26m | no disponible | 49,11 | 29,24 | 6,31 | AGPL-3.0 (dataset CC BY-NC-SA 3.0) | Zoo DetectionBench del autor |
| YOLOv9m | no disponible | 47,62 | 28,52 | 7,75 | AGPL-3.0 (dataset CC BY-NC-SA 3.0) | Zoo DetectionBench del autor |
| RF-DETR Medium | no disponible | 39,62 | 21,99 | 2,42 | no disponible en la informacion | Zoo DetectionBench del autor |

Todas las alternativas comparten la misma limitacion de licencia derivada del dataset VisDrone. YOLOv8m queda por debajo de YOLO26m, YOLO11m, YOLOv9m y YOLOv10m en precision, con una latencia en la misma banda (6,49 ms frente a 6,14-7,75 ms). Las variantes `s` y `n` de la misma familia sacrifican precision a cambio de latencias de 1,18 a 3,31 ms.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` y `pedestrian` concentran dos tercios de las cajas de entrenamiento, mientras que `tricycle` y `awning-tricycle` son raras; el rendimiento en clases minoritarias es bajo (mAP@50 de 23,02 % en `bicycle` y 26,35 % en `awning-tricycle`).
- La clase `others` no tiene instancias anotadas en entrenamiento y su AP es siempre 0; es inutilizable.
- Objetos extremadamente pequenos y densos: unas 53 cajas por imagen y cerca del 69 % de las cajas por debajo del 0,1 % del area; el recall es bajo (46,39 %) y puede fallar en objetos muy pequenos o solapados.
- Licencia AGPL-3.0: obligaciones de copyleft si se distribuye o se ofrece como servicio; ademas, el dataset VisDrone original es CC BY-NC-SA 3.0 (uso no comercial), restriccion que el autor advierte que se aplica a cualquier modelo entrenado sobre el.
- Los resultados del model-index figuran como no verificados; la latencia se midio en TensorRT bf16 pero la precision se medida en PyTorch, no sobre el motor bf16.
- Caveat de evaluacion: la comparativa entre familias mezcla resoluciones (YOLO a 1280 px, RF-DETR a 640 px) y convenciones de mejor F1 para precision y recall.
- Sesgos de dominio: el modelo esta especializado en imagenes aereas de dron; su rendimiento en imagenes terrestres o cenitales satelitales de mayor altitud no esta documentado.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, codigo, tool calling ni agentes.
- Alucinaciones: no aplica en el sentido linguistico, pero puede producir detecciones falsas de baja confianza en clases raras o en la clase `others`, y errores de localizacion en objetos pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone (arXiv 1804.07437): https://arxiv.org/abs/1804.07437
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Demo del modelo (video): https://huggingface.co/dronefreak/visdrone-yolov8m/resolve/main/assets/demo_banner.mp4
- Poster del demo: https://huggingface.co/dronefreak/visdrone-yolov8m/resolve/main/assets/demo_banner_poster.jpg
