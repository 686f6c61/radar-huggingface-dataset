# dronefreak/visdrone-yolov10m

## Resumen

`dronefreak/visdrone-yolov10m` es un detector de objetos YOLOv10m afinado sobre el conjunto VisDrone-DET para detección aérea desde dron. Lo publica el usuario de Hugging Face dronefreak dentro de su zoo de modelos DetectionBench, una receta común de ajuste fino y evaluación sobre el split de test de VisDrone. Resuelve el problema de detectar objetos pequenos y densos en imágenes capturadas desde altura: unas 53 cajas anotadas por imagen de media, con cerca del 69 % de las cajas ocupando menos del 0,1 % del área de la imagen.

El modelo parte de `Ultralytics/YOLOv10` (arquitectura YOLOv10m, 16,6 M de parámetros) y se entrena con 100 épocas (parada temprana en la 77), batch 12, resolución 1280 px, SGD con lr 0,01 y semilla 0. Reporta 46,73 mAP@50 y 27,72 mAP@50-95 en el split de test, con 258 GFLOPs nominales a 1280 px.

Su relevancia actual es doble: YOLOv10 introduce detección extremo a extremo sin NMS y el zoo de DetectionBench permite comparar familias (YOLOv8, YOLOv9, YOLO11, YOLO26, YOLOv10 y RF-DETR) bajo una misma receta. Conviene advertir, sin embargo, que el conjunto VisDrone original se distribuye bajo CC BY-NC-SA 3.0, lo que condiciona el uso comercial de cualquier modelo derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10m (detector de objetos de una etapa, extremo a extremo sin NMS) |
| Parametros totales | 16.564.354 (16,6 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; modelo de visión por computador) |
| Tipos de cuantizacion | No disponibles en la información proporcionada |
| Idiomas soportados | No disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (metadatos del Hub) |
| Formato de pesos | `.pt` (PyTorch/Ultralytics); el repo usa la librería `safetensors` según los tags |

## Arquitectura y entrenamiento

YOLOv10m es un detector de una etapa basado en CNN, con una cabeza de detección de extremo a extremo que elimina la necesidad de supresión no máxima (NMS) en inferencia. El modelo base es `Ultralytics/YOLOv10`, con 16,6 M de parámetros y 258 GFLOPs estimados a resolución de entrada de 1280 px.

El ajuste fino se realiza sobre el split de entrenamiento de `Voxel51/VisDrone2019-DET` con la receta DetectionBench: 100 épocas planificadas (detenidas en la 77 con paciencia 25), batch de 12, resolución de 1280 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. No se documenta en la información proporcionada si hubo aumento de datos, RLHF ni técnicas adicionales más allá de la receta estándar de Ultralytics. La evaluación se realize sobre el split de test a 1280 px con `val` de Ultralytics (confianza 0,001, IoU 0,7), reportando precisión y exhaustividad a la confianza de mejor F1.

## Capacidades

- Detección de objetos en imágenes aéreas en 10 clases VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia extremo a extremo sin NMS, gracias a la arquitectura YOLOv10.
- Detección de objetos extremadamente pequeños y densos (unas 53 cajas por imagen, 69 % con área inferior al 0,1 % de la imagen).
- Ejecución en PyTorch vía Ultralytics y exportación a TensorRT bf16 (usada para medir latencia en la comparativa del autor).
- No dispone de capacidades de generación de texto, razonamiento, código, visión general, tool calling, agentes ni multilingüe: es exclusivamente un detector.
- La clase `others` no tiene instancias anotadas en entrenamiento y su AP es siempre 0, por lo que no es utilizable en la práctica.

## Casos de uso

- Vigilancia de tráfico rodado: el modelo detecta `car`, `van`, `truck` y `bus` con 83,33, 49,95, 56,55 y 64,78 mAP@50 respectivamente. Puede usarse en análisis de flujo de tráfico aéreo con un umbral `conf` de 0,25 como en el script de ejemplo.
- Conteo de personas en escenas de dron: `pedestrian` alcanza 48,38 mAP@50 y `people` 30,18; es adecuado para estimaciones de aforo en eventos al aire libre con drones de bajo coste.
- Monitorización de ciclistas y motocicletas: `bicycle` (24,70 mAP@50) y `motor` (49,21 mAP@50) permiten cuantificar vías no motorizadas, con la cautela de la baja precisión en bicicletas.
- Control de vehículos agrícolas y vehículos de tres ruedas: `tricycle` (32,98) y `awning-tricycle` (27,20) son clases raras pero el modelo las distingue con rendimiento modesto, útil para inventarios regionales con supervisión humana.
- Inspección de grandes superficies con resolución 1280 px: el modelo está afinado a 1280 px, por lo que encaja en flujos de mosaico o tileado de imágenes UAS para detección repetitiva.
- Despliegue en borde con TensorRT: el autor mide latencias de la familia YOLO26m/YOLO11m en torno a 6 ms por imagen en RTX 4070 SUPER bf16 (sin incluir NMS en YOLOv8/9/11/26), lo que hace viable la inferencia a decenas de fps en estaciones de trabajo con GPU consumer.
- Base comparativa de investigación: al compartir receta con el resto del zoo DetectionBench, sirve para validar ablaciones y nuevos métodos de detección aérea frente a una línea base reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de VisDrone-DET a 1280 px, `val` de Ultralytics con confianza 0,001 e IoU 0,7:

| Metrica | Valor |
|---|---:|
| mAP@50 | 46,73 |
| mAP@50-95 | 27,72 |
| Precision | 59,23 |
| Recall | 47,35 |
| Parametros | 16,6 M |
| FLOPs | 258,0 G @ 1280 px |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 48,38 | 20,91 |
| people | 30,18 | 11,48 |
| bicycle | 24,70 | 11,47 |
| car | 83,33 | 55,16 |
| van | 49,95 | 35,04 |
| truck | 56,55 | 37,50 |
| tricycle | 32,98 | 18,50 |
| awning-tricycle | 27,20 | 17,21 |
| bus | 64,78 | 47,79 |
| motor | 49,21 | 22,18 |
| others | 0,00 | 0,00 |

Comparativa dentro del zoo DetectionBench (misma receta, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| **YOLOv10m** | **46,73** | **27,72** | **59,23** | **47,35** | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | – |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | – |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |

La latencia se midió con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red (los modelos YOLOv8, YOLOv9, YOLO11 y YOLO26 sin NMS); YOLO a 1280 px y RF-DETR a 640 px. El guion indica que la latencia de YOLOv10m no se midió.

## Requisitos de hardware

- VRAM estimada: no se proporcionan cifras de VRAM en la información disponible. Con 16,6 M de parámetros, el peso en FP32 ronda los 66 MB, por lo que la inferencia debe caber en cualquier GPU consumer moderna con amplio margen.
- GPU recomendadas: el autor evalúa latencia en RTX 4070 SUPER con TensorRT bf16 a batch 1. No se documentan resultados en A100, H100 ni otras GPUs.
- GPU consumer: sí, cabe sin problema en GPU consumer actuales (RTX 3060 en adelante, e incluso integradas con suficiente memoria) por el pequeño tamaño del modelo; los datos concretos de VRAM y fps no están disponibles.
- Despliegue: PyTorch con `ultralytics` y `huggingface_hub` según el script de inicio rápido (descargando `best.pt`); el autor ha medido latencias con exportación a TensorRT bf16. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector CNN).
- Latencia y throughput: no hay cifra propia de YOLOv10m; los modelos comparables de la misma familia reportan entre 1,18 y 7,75 ms por imagen en RTX 4070 SUPER con TensorRT bf16 y batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (VisDrone) | mAP@50-95 | Latencia (ms, TensorRT bf16, RTX 4070 SUPER) | Licencia |
|---|---:|---:|---:|---:|---|
| YOLOv10m (este) | 16,6 M | 46,73 | 27,72 | No medida | AGPL-3.0 (metadatos) |
| YOLO11m | No disponible | 48,03 | 28,56 | 6,14 | No disponible |
| YOLOv9m | No disponible | 47,62 | 28,52 | 7,75 | No disponible |
| YOLOv8m | No disponible | 45,47 | 26,94 | 6,49 | No disponible |
| RF-DETR Medium | No disponible | 39,62 | 21,99 | 2,42 | No disponible |

En el zoo de DetectionBench, YOLOv10m queda por debajo de YOLO11m y YOLOv9m en exactitud y por encima de YOLOv8m; su ventaja arquitectónica principal (eliminación de NMS en inferencia) no está cuantificada en la latencia del autor.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (42,21 % de las cajas de entrenamiento) y `pedestrian` (23,12 %) suponen dos tercios de las anotaciones, mientras `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son muy raras y `others` no tiene ni una instancia anotada (siempre 0 AP).
- La licencia del modelo se declara AGPL-3.0, pero el conjunto de datos VisDrone se distribuye bajo CC BY-NC-SA 3.0 (solo uso no comercial en investigación). Esta restricción se aplica a cualquier modelo entrenado con él, por lo que el uso comercial del modelo afinado está condicionado y debe revisarse antes de cualquier despliegue en producción.
- Los resultados de benchmark son declarados por el autor y figuran como no verificados (`verified: false`).
- El modelo es solo un detector de 10 clases aéreas; no es apto para escenas terrestres o genéricas sin un nuevo ajuste fino.
- El entrenamiento se detuvo en la época 77 por parada temprana; puede no haber alcanzado el óptimo de la receta, aunque esto no se sostiene con una comparación publicada.
- Riesgo de falsos positivos y negativos en objetos de muy pequeño tamaño (el 69 % de las cajas por debajo del 0,1 % del área de la imagen), lo que afecta sobre todo a las clases raras y a `bicycle` (24,70 mAP@50).
- Uso de alta resolución (1280 px) en entrenamiento y evaluación: bajar la resolución de inferencia puede degradar notablemente la exactitud en objetos pequeños; no se documentan resultados a otras resoluciones.
- No se documentan sesgos geográficos ni demográficos del dataset, ni el origen de las imágenes; no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10m
- Dataset VisDrone-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone (Zhu et al., 2018): https://arxiv.org/abs/1804.07437
- Paper YOLOv10 (Wang et al., 2024): https://arxiv.org/abs/2405.14458
- Modelo base Ultralytics YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Página oficial del conjunto VisDrone: https://github.com/VisDrone/VisDrone-Dataset
