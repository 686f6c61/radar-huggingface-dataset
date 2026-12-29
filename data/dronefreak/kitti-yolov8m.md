# dronefreak/kitti-yolov8m

## Resumen
`dronefreak/kitti-yolov8m` es un detector de objetos YOLOv8m (Ultralytics) ajustado con fine-tuning sobre el conjunto de datos KITTI para deteccion en escenas de calle. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, que agrupa una familia de modelos de deteccion entrenados con la misma receta sobre KITTI para comparar arquitecturas de forma homogenea.

Resuelve la deteccion de 8 clases relevantes para conduccion autonoma y ADAS (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) en imagenes con proporcion nativa muy panoramica (aproximadamente 1242x375). Su interes practico es servir como linea base reproducible: incluye metricas de validacion, latencias medidas sobre TensorRT en una RTX 4070 SUPER y comparativa directa con otros modelos de la misma familia (YOLO11, YOLOv9, YOLO26).

El modelo tiene 25.894.072 parametros, requiere 315.6 GFLOPs a 1280 px y se distribuye como pesos `.pt` de PyTorch dentro del repositorio (0,1 GB). La licencia es AGPL-3.0, y el conjunto de datos subyacente (KITTI) impone ademas CC BY-NC-SA 3.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN de una etapa, Ultralytics YOLOv8) |
| Parametros totales | 25.894.072 (~25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada entrenada a 1280 px |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se reportan latencias con TensorRT bf16) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); KITTI CC BY-NC-SA 3.0 sobre los datos |
| Formato de pesos | PyTorch `.pt` (Ultralytics); el repo incluye `safetensors` como tag |
| Coste computacional | 315.6 GFLOPs @ 1280 px |
| Libreria | Ultralytics |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
YOLOv8m es un detector de objetos de una sola etapa basado en CNN, del mismo linaje que las versiones anteriores de YOLO, con cabecera de deteccion anchor-free. Este modelo parte de los pesos de `Ultralytics/YOLOv8` y se ha ajustado con DetectionBench (https://github.com/dronefreak/DetectionBench) sobre el split de KITTI `dronefreak/KITTI`.

El entrenamiento se realizo durante 100 epocas configuradas, con parada temprana en la epoca 41, paciencia 20, batch 4, resolucion de entrada de 1280 px, optimizador AdamW con learning rate 0.001 y semilla 0. La evaluacion previa publicada en la model card usa el split de validacion de KITTI (3.769 imagenes), siguiendo la convencion de la literatura de deteccion en KITTI y el split 3DOP de Chen et al. 2015 (train 3.712 / valid 3.769). No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa, por tratarse de un modelo de vision.

## Capacidades
- Deteccion de objetos en imagenes de escenas de calle en 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia sobre imagenes con proporcion panoramica nativa de KITTI (aproximadamente 3.3:1).
- Integracion sencilla con la API de Ultralytics (`YOLO(...).predict(...)`), incluida la visualizacion de resultados.
- Carga directa de los pesos desde el Hub mediante `hf_hub_download` y `best.pt`.
- Ejecucion mediante TensorRT en bf16 para despliegue de baja latencia.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades linguisticas; no admite tool calling ni uso como agente.
- No se documentan capacidades multimodales mas alla de la vision de entrada para deteccion.

## Casos de uso
- Percepcion para ADAS en vehiculo: usar las detecciones de coches, ciclistas y peatones como entrada a un modulo de alerta o frenado asistido, aprovechando que el modelo ha sido entrenado sobre la distribucion de imagen de KITTI (camaras de coche a 1280 px).
- Clasificacion y conteo de trafico en carreteras: contar vehiculos (Car, Van, Truck) y ciclistas por fotograma en secuencias de video, combinando la latencia baja (6,51 ms en TensorRT bf16) con procesado por lotes.
- Investigacion comparativa de detectores: servir como linea base de referencia dentro del zoo de KITTI de DetectionBench, con metricas reproducibles (mAP@50 40,48; mAP@50-95 25,37) para comparar con YOLO11, YOLOv9 y YOLO26.
- Etiquetado asistido y preanotacion: emplear el detector para generar cajas candidatas sobre nuevas imagenes de escenas de calle y acelerar la revision manual en herramientas de anotacion.
- Prototipado de sistemas de conduccion autonoma en simulacion: ejecutar el modelo como modulo de percepcion rapido en pipelines de investigacion antes de sustituirlo por un detector mas grande.
- Monitorizacion de entornos de campus o parkings: clasificar presencia de personas, ciclistas y vehiculos en camaras fijas o moviles con resolucion panoramica.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card sobre el split de validacion de KITTI, a 1280 px, con `val` de Ultralytics (conf 0.001, IoU 0.7); precision y recall al mejor F1. La latencia se mide con TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; la exactitud se midio en PyTorch, no en el motor bf16. Los resultados estan marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 (val split) | 40,48 % |
| mAP@50-95 (val split) | 25,37 % |
| Precision (val split) | 50,81 % |
| Recall (val split) | 39,86 % |
| Parametros | 25,9 M |
| FLOPs | 315.6 GFLOPs @ 1280 px |
| Latencia | 6,51 ms (154 FPS) |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,65 | 68,25 |
| Cyclist | 54,92 | 32,30 |
| Misc | 9,34 | 5,13 |
| Pedestrian | 64,68 | 30,68 |
| Person_sitting | 5,38 | 1,62 |
| Tram | 25,97 | 14,78 |
| Truck | 32,15 | 22,48 |
| Van | 40,72 | 27,71 |

## Requisitos de hardware
- VRAM: no se indica de forma explicita; con 25,9 M de parametros y entrada de 1280 px, el modelo cabe en GPUs de consumo con margen amplio (en torno a 1-2 GB en inferencia en bf16, estimacion no confirmada por el autor).
- GPU recomendada para las latencias publicadas: RTX 4070 SUPER con TensorRT bf16, batch 1, sin NMS.
- Cabe en GPU de consumo: si; la latencia de 6,51 ms (154 FPS) se ha medido precisamente en una GPU de gama de consumo.
- Opciones de despliegue: runtime de Ultralytics (PyTorch), exportacion a TensorRT en bf16 (configuracion con la que se midio la latencia) y, en general, cualquier backend compatible con pesos YOLOv8 `.pt`.
- Latencia y throughput: 6,51 ms por imagen a 1280 px, batch 1, en RTX 4070 SUPER con TensorRT bf16 (154 FPS), sin contar NMS.

## Comparativa con modelos similares
El propio autor publica un zoo de modelos KITTI entrenados con la misma receta y evaluados en el mismo split:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m (este) | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

En esta comparativa, YOLOv8m queda en la zona media en mAP@50 (40,48) con una latencia de 6,51 ms, por detras de modelos mas pequenos (YOLOv8s, YOLO11s, YOLO26s) en precision y velocidad, y por delante solo en algunos casos de modelos grandes como YOLO11x. Las latencias del resto de modelos comparten la misma medicion (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS, 1280 px).

## Limitaciones y advertencias
- Licencia: los pesos estan bajo AGPL-3.0 y los datos KITTI bajo CC BY-NC-SA 3.0 (no comercial, share-alike). Esa restriccion se aplica a cualquier modelo entrenado con KITTI, por lo que no es apto para uso comercial sin atender a dichas condiciones.
- Desequilibrio severo de clases: `Car` representa el 70,8 % de las cajas, mientras que `Person_sitting` solo tiene 222 instancias (0,5 %) en las 7.481 imagenes. Las metricas por clase sobre `Person_sitting` (mAP@50 5,38) y `Misc` (9,34) se miden sobre muy pocos ejemplos y deben interpretarse con cautela.
- Sin etiquetas oficiales de test: KITTI no ha publicado ground truth para su test real, por lo que todas las metricas se calculan sobre la particion de validacion interna (3.769 imagenes), no sobre un test independiente.
- Aspecto nativo poco habitual (aproximadamente 1242x375, ~3.3:1): el letterbox cuadrado desperdicia lienzo en relleno, lo que reduce la resolucion efectiva; el entrenamiento a 1280 px mitiga parcialmente este efecto.
- Datos de entrenamiento escasos para la dificultad de la tarea: solo 3.712 imagenes de entrenamiento en un escenario real, lo que explica puntuaciones absolutas bajas.
- Riesgo de alucinacion/falsos positivos: no se han publicado curvas de precision-recall ni umbrales recomendados; el umbral de inferencia (`conf=0.25` en el ejemplo) debe validarse por caso de uso.
- La demo incluida no corresponde a datos etiquetados de KITTI: usa secuencias de tracking sin etiquetas (0000-0028.mp4) y las cajas mostradas son predicciones sin verificar.
- La exactitud se midio en PyTorch, no sobre el motor TensorRT bf16 usado para medir latencia; puede haber pequenas diferencias al desplegar.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8m
- Dataset: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio de origen del modelo base (Ultralytics YOLOv8): https://github.com/ultralytics/ultralytics
- Referencia del benchmark KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
