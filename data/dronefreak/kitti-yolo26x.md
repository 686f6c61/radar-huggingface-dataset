# dronefreak/kitti-yolo26x

## Resumen
`dronefreak/kitti-yolo26x` es un modelo de deteccion de objetos derivado de Ultralytics YOLO26 (variante extra-large) y ajustado sobre el conjunto de datos KITTI de escenas de conduccion autonoma. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion para una familia de detectores aplicados a KITTI (YOLO26, YOLO11, YOLOv8 y YOLOv9).

El modelo resuelve la deteccion de 8 clases relevantes para ADAS y conduccion autonoma (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van) sobre imagenes con una relacion de aspecto nativa poco habitual, de unos 1242x375 pixeles. Con 58,9 millones de parametros y 838,0 GFLOPs a 1280 px, no necesita NMS en su despliegue con TensorRT, lo que reduce latencia en pipelines de inferencia en tiempo real.

Es relevante porque ofrece un punto de partida listo para tareas de deteccion en KITTI con metricas publicas y comparables frente a otras familias YOLO del mismo zoo. La licencia AGPL-3.0 del modelo y la licencia CC BY-NC-SA 3.0 de KITTI condicionan su uso en produccion o con fines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa (familia Ultralytics YOLO26), sin NMS |
| Parametros totales | 58.932.840 (aprox. 59,0 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No se enumeran en la model card; el benchmark de latencia usa TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (modelo); KITTI CC BY-NC-SA 3.0 para los datos de entrenamiento |
| Formato de pesos | safetensors y `best.pt` (PyTorch, libreria `ultralytics`) |

## Arquitectura y entrenamiento
Se trata de un detector de objetos de la familia YOLO26 de Ultralytics en su variante extra-large (`x`), con 59,0 M de parametros y 838,0 GFLOPs a 1280 px. La model card indica que el modelo se despliega sin NMS en TensorRT, lo que reduce la latencia a 16,35 ms (61 FPS) en una RTX 4070 SUPER en bf16, con batch 1 y solo red.

El ajuste fino se realizo sobre el dataset KITTI con la receta DetectionBench: 100 epocas configuradas con paciencia 20 (el entrenamiento se detuvo en la epoca 26), batch 4, resolucion de entrada de 1280 px, optimizador AdamW, learning rate 0,001 y semilla 0. Se usan las particiones train (3.712 imagenes) y validacion (3.769 imagenes) segun el split 3DOP habitual en la literatura, sin conjunto de test etiquetado publicamente. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos adicionales fuera de KITTI.

## Capacidades
- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en tiempo real sin NMS (la variante TensorRT bf16 no requiere post-procesado NMS).
- Integracion directa con la libreria `ultralytics` y con `huggingface_hub` para descarga y prediccion.
- Entrada de imagenes a 1280 px; la model card advierte que la relacion de aspecto nativa de KITTI (~3,3:1) hace conveniente aumentar la resolucion de entrada.
- Capacidades multimodales, tool calling, agentes o soporte multilingue: no disponibles (modelo puramente visual).

## Casos de uso
- Deteccion de vehiculos en pipelines ADAS: el modelo clasifica Car, Van y Truck con mAP@50 por clase de 90,97, 43,48 y 37,73 respectivamente, lo que permite integrarse como modulo de percepcion en sistemas de asistencia al conductor.
- Analisis de flujo peatonal y ciclista en escenas de calle: la deteccion de Pedestrian (65,83 mAP@50) y Cyclist (61,15 mAP@50) es util para estudios de seguridad vial o monitorizacion urbana.
- Prototipado rapido en investigacion con KITTI: la receta DetectionBench y las metricas publicas permiten reproducir y comparar rapidamente contra YOLO26n, YOLO11s, YOLOv8s u otras variantes del zoo.
- Integracion en pipelines de inferencia con TensorRT: con 16,35 ms/61 FPS en TensorRT bf16 y sin NMS, encaja en sistemas embebidos o PCs con GPU moderada que requieran mas de 30 FPS.
- Evaluacion comparativa de detectores de una etapa: al compartir receta y split con el resto del zoo, sirve para seleccionar el compromiso precision/latencia optimo (por ejemplo, YOLO26n con 1,35 ms frente a YOLO26x con 16,35 ms).
- Generacion de datasets pseudoetiquetados: las predicciones del modelo sobre secuencias no etiquetadas de KITTI (como las de tracking 0000-0028) pueden usarse como propuestas para preetiquetado, tal como se ilustra en el banner de demo.
- Monitorizacion de tramos con transporte publico: la clase Tram, aunque con mAP@50 bajo (20,35), permite experimentar con deteccion de vehiculos ferroviarios en imagenes de camara frontal.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px, usando `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. La precision se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 43,73 % |
| mAP@50-95 | 25,96 % |
| Precision | 64,17 % |
| Recall | 41,28 % |
| Parametros | 59,0 M |
| FLOPs | 838,0 B a 1280 px |
| Latencia | 16,35 ms (61 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 90,97 | 66,22 |
| Cyclist | 61,15 | 33,96 |
| Misc | 13,24 | 8,05 |
| Pedestrian | 65,83 | 29,83 |
| Person_sitting | 17,08 | 5,87 |
| Tram | 20,35 | 10,03 |
| Truck | 37,73 | 26,21 |
| Van | 43,48 | 27,53 |

## Requisitos de hardware
- VRAM estimada para inferencia: no se indica en la informacion disponible. Como referencia, un modelo de 59 M de parametros en bf16 ocupa aproximadamente 118 MB en pesos; el pico de memoria dependera de la resolucion de entrada (1280 px) y del batch.
- GPU de referencia declarada: RTX 4070 SUPER, donde el modelo corre a 16,35 ms por imagen (61 FPS) en TensorRT bf16, batch 1, solo red.
- Compatibilidad con GPU de consumo: si, cabe en GPU de consumo (la propia RTX 4070 SUPER es una de ellas); no se publican medidas en otras GPU.
- Opciones de despliegue: `ultralytics` (PyTorch), TensorRT (bf16), y en general los formatos soportados por Ultralytics; la model card no detalla otros backends.
- Latencia y throughput: 16,35 ms por imagen, 61 FPS en la configuracion indicada.

## Comparativa con modelos similares
Todos los modelos pertenecen al zoo de KITTI publicado por el autor con la misma receta DetectionBench y se evaluan en el split de validacion a 1280 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x (este modelo) | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, a 1280 px; el NMS de YOLOv8, YOLOv9 y YOLO11 no esta incluido en la medicion. El modelo YOLO26x lidera en mAP@50 y mAP@50-95 con diferencia minima sobre YOLO26n y YOLO26s, a costa de una latencia muy superior.

## Limitaciones y advertencias
- Licencia AGPL-3.0 para el modelo. Ademas, KITTI se distribuye bajo CC BY-NC-SA 3.0 (no comercial, share-alike), y segun la model card esa restriccion aplica a cualquier modelo entrenado con esos datos.
- No hay etiquetas oficiales de test publico en KITTI; las metricas corresponden al split de validacion, que tambien se usa como senal de early stopping.
- Fuerte desequilibrio de clases: Car representa el 70,8 % de todas las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5 %) en las 7.481 imagenes; las metricas por clase de clases minoritarias deben interpretarse con cautela.
- Relacion de aspecto nativa inusual (~1242x375, ~3,3:1): el letterbox cuadrado desperdicia lienzo en relleno y reduce la resolucion efectiva, aunque se compensa parcialmente con 1280 px de entrada.
- Dataset pequeno (3.712 imagenes de entrenamiento) para la dificultad de la tarea: los valores absolutos de mAP son bajos.
- El video de demostracion usa secuencias no etiquetadas del benchmark de tracking de KITTI; las cajas mostradas son predicciones sin validar contra ground truth.
- No se ha publicado validacion sobre otras distribuciones de escenas ni sobre datos distintos de KITTI, por lo que el rendimiento fuera de dominio no esta caracterizado.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26x
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: Ultralytics/YOLO26 (referenciado en la model card)
- Paper KITTI: Geiger et al., 2012, https://doi.org/10.1109/CVPR.2012.6248074
- arXiv asociado: arXiv:2606.03748
- Demo (video): https://huggingface.co/dronefreak/kitti-yolo26x/resolve/main/assets/demo_banner.mp4
