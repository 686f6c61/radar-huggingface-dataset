# dronefreak/kitti-yolo26m

## Resumen
`dronefreak/kitti-yolo26m` es un modelo de deteccion de objetos derivado de `Ultralytics/YOLO26` y afinado sobre el conjunto de datos KITTI (`dronefreak/KITTI`), orientado a escenas de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS). Lo desarrolla el usuario de Hugging Face `dronefreak`, con la receta y el entorno de evaluacion del proyecto DetectionBench (https://github.com/dronefreak/DetectionBench). Se publica con la libreria Ultralytics y un unico archivo de pesos `best.pt` en el repositorio, con 21.841.416 parametros y 301,6 GFLOPs por inferencia a 1280 px.

El modelo clasifica y localiza ocho clases del benchmark KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van. Sobre el split de validacion declara mAP@50 de 41,91 %, mAP@50-95 de 25,78 %, precision de 63,34 % y recall de 39,71 %, medidos con `val` de Ultralytics (conf 0,001, IoU 0,7) y con precision/recall tomados en el umbral de mejor F1.

Su relevancia es acotada pero concreta: sirve como referencia reproducida de deteccion sobre KITTI con un modelo YOLO de generacion reciente, util para comparar familias (YOLOv8, YOLOv9, YOLO11, YOLO26) bajo una misma receta de entrenamiento y evaluacion. Es un caso de vision por computador en imagen, no un modelo de lenguaje: no hay descripcion de idiomas, ventana de contexto ni generacion de texto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (ultralytics YOLO26, variante m) |
| Parametros totales | 21.841.416 (21,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica: modelo de vision por imagen; entrenamiento e inferencia a 1280 px |
| Tipos de cuantizacion | no disponible en la model card; se cita un motor TensorRT bf16 para medir latencia |
| Idiomas soportados | no disponible (no aplica: tarea object-detection) |
| Licencia | agpl-3.0 (segun metadatos del Hub); nota del autor: KITTI es CC BY-NC-SA 3.0, restriccion que el autor indica que afecta a cualquier modelo entrenado con el dataset |
| Formato de pesos | safetensors en el repo (tag `safetensors`); el ejemplo de uso carga `best.pt` de Ultralytics con PyTorch |

Datos adicionales declarados: FLOPs 301,6 G a 1280 px; latencia 6,33 ms (158 FPS) medida con TensorRT bf16, batch 1, sobre una RTX 4070 SUPER, solo red neuronal y sin NMS; tamano del repositorio 0,1 GB; descargas 278; fecha de creacion 24-09-2026 y ultima actualizacion 28-12-2026.

## Arquitectura y entrenamiento
El modelo es un detector de la familia YOLO26 de Ultralytics, en su variante media (`m`), con 21,9 M de parametros. La model card no detalla la arquitectura interna (bloques, cabezal, normalizacion ni mecanismo de asignacion de etiquetas), por lo que solo se dispone de la referencia al modelo base `Ultralytics/YOLO26` y de los parametros y FLOPs declarados.

El afinado se realizo con DetectionBench sobre el split de entrenamiento de KITTI (3.712 imagenes), usando 100 epocas con parada temprana en la 29, paciencia 20, batch de 4, resolucion de entrada de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. Todas las metricas se declaran sobre el split de validacion (3.769 imagenes), que actua tambien como senal de early stopping, siguiendo el split 3DOP de Chen et al. (2015) ante la ausencia de etiquetas publicas del test oficial de KITTI. No se informa de datos extra, aumentacion, ni fases de destilacion o refinamiento posteriores.

## Capacidades
- Deteccion de objetos en imagenes de escenas de calle, con cajas delimitadoras y ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia mediante la libreria `ultralytics` con `model.predict(...)`, incluido el filtrado por umbral de confianza.
- Evaluacion integrada con `val` de Ultralytics (conf 0,001, IoU 0,7) y metrica PR en el umbral de mejor F1.
- Funcionamiento en tiempo real: 158 FPS en TensorRT bf16 y batch 1 sobre RTX 4070 SUPER, sin NMS.
- Compatibilidad declarada con motor TensorRT bf16; el ejemplo oficial usa descarga desde el Hub con `huggingface_hub` y carga en PyTorch.
- No se describen capacidades de segmentacion, pose, seguimiento, vision-lenguaje, generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso
- Prototipado ADAS en vehiculo: deteccion de coches, peatones, ciclistas y camiones a partir de camaras monocularas, con un presupuesto de 6,33 ms de red por fotograma y 301,6 GFLOPs, adecuado para estimar si una tuberia completa entra en tiempo real.
- Comparacion de familias de modelos en investigacion: la model card proporciona una tabla homogenea de YOLOv8, YOLOv9, YOLO11 y YOLO26 bajo la misma receta de DetectionBench, lo que permite usar este modelo como linea base controlada frente a alternativas.
- Analisis de trafico en imagenes historicas de KITTI: clasificacion y localizacion de vehiculos y peatones en el benchmark estandar de conduccion autonomia, con la ventaja de utilizar el mismo split 3DOP que la literatura citada.
- Validacion de pipelines de deteccion en produccion de bajo coste: la variante de 21,9 M de parametros y 0,1 GB de repositorio puede desplegarse en GPU de gama media para comprobar recall y precision antes de escalar a modelos mayores.
- Generacion de anotaciones preliminares asistidas: el modelo puede servir de propuesta automatica de cajas sobre nuevas imagenes de escenas de calle, que luego se revisan manualmente; conviene revisar especialmente clases con bajo rendimiento como Person_sitting y Misc.
- Estudio de desequilibrio de clases y su impacto en deteccion: el dataset tiene un 70,8 % de cajas de Car frente A solo 222 instancias de Person_sitting (0,5 % en 7.481 imagenes), de modo que el modelo sirve para analizar efectos de reentrenamiento, remuestreo y umbrales por clase.
- Demostraciones y publicacion de resultados reproducibles: el repositorio incluye la matriz de confusion normalizada y un video de demostracion sobre secuencias de tracking de KITTI (0000-0028.mp4), util para comunicar resultados preliminares en articulos o informes tecnicos.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de validacion de KITTI (conf 0,001, IoU 0,7, 1280 px). Precision y recall corresponden al umbral de mejor F1. La latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS. Ninguna metrica esta marcada como verificada (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 41,91 |
| mAP@50-95 | 25,78 |
| Precision | 63,34 |
| Recall | 39,71 |
| Parametros | 21,9 M |
| FLOPs a 1280 px | 301,6 G |
| Latencia | 6,33 ms (158 FPS) |

Comparativa de la zoo KITTI publicada por el autor, misma receta y evaluacion:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m (este modelo) | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,71 | 68,18 |
| Cyclist | 58,33 | 31,46 |
| Misc | 12,87 | 6,31 |
| Pedestrian | 65,66 | 31,38 |
| Person_sitting | 5,35 | 1,55 |
| Tram | 24,44 | 13,9 |
| Truck | 34,98 | 24,36 |
| Van | 42,93 | 29,12 |

Nota: la precision se midio en PyTorch, no sobre el motor bf16 usado para la latencia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 21,8 M de parametros (en precision de 32 bits, aproximadamente 87 MB solo en pesos), el requisito practico vendra dominado por la resolucion de entrada y el motor de ejecucion, no por el tamano del modelo.
- GPU de referencia declarada: RTX 4070 SUPER para la medicion de latencia (TensorRT bf16, batch 1, 1280 px, 6,33 ms sin NMS). No se han publicado mediciones en A100, H100 ni otras GPU.
- GPU de consumo: el modelo esta en el rango de tarjetas de gama media y alta actuales, dado el reducido numero de parametros; no hay datos publicados de consumo en GPU integrada ni en CPU.
- Opciones de despliegue: ejemplo oficial con PyTorch y la libreria `ultralytics` (cargando `best.pt`); el autor reporta mediciones con TensorRT en bf16. No se documenta compatibilidad con ONNX, OpenVINO ni cuantizaciones GGUF.
- Latencia y throughput: 6,33 ms y 158 FPS a batch 1 y 1280 px en TensorRT bf16 sobre RTX 4070 SUPER, sin incluir NMS; no se informan valores de throughput con lotes mayores ni de latencia extremo a extremo con postprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision / Recall | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---:|---|
| kitti-yolo26m (este modelo) | 21,9 M | 41,91 | 25,78 | 63,34 / 39,71 | 6,33 | agpl-3.0 (y CC BY-NC-SA 3.0 heredada de KITTI) |
| YOLO26n (KITTI, mismo autor) | no disponible | 42,54 | 25,43 | 48,62 / 42,84 | 1,35 | no disponible en la informacion |
| YOLO26s (KITTI, mismo autor) | no disponible | 41,79 | 26,54 | 59,64 / 42,42 | 2,65 | no disponible en la informacion |
| YOLOv8m (KITTI, mismo autor) | no disponible | 40,48 | 25,37 | 50,81 / 39,86 | 6,51 | no disponible en la informacion |
| YOLOv9s (KITTI, mismo autor) | no disponible | 40,84 | 25,92 | 54,27 / 41,51 | 3,32 | no disponible en la informacion |

Lectura: frente a su predecesor directo YOLOv8m con latencia casi identica (6,51 ms), este modelo mejora en mAP@50 (+1,43 puntos) y en precision (+12,53 puntos), pero queda por detras en recall (-0,15) y mAP@50-95 (-0,41 puntos). Frente a YOLO26s y YOLO26n del mismo autor, sacrifica velocidad (6,33 ms frente a 2,65 y 1,35 ms) sin ganar en mAP@50, y solo supera a YOLO26s en mAP@50-95 si se compara con la variante X (25,78 frente a 25,96 en YOLO26x con 16,35 ms; la X es ligeramente mejor y mas lenta). No se dispone de comparaciones con detectores no YOLO ni con resultados de la literatura KITTI fuera de la zoo del autor.

## Limitaciones y advertencias
- Restriccion de licencia: el repo declara agpl-3.0, y el autor advierte ademas de que KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), una restriccion que se extiende a los modelos entrenados con esos datos, no solo a las imagenes. Para uso comercial debe revisarse con detalle.
- Sin etiquetas de test oficial: las metricas son sobre el split de validacion, que tambien se uso para early stopping, por lo que existe un sesgo de seleccion y las cifras no son comparables con resultados sobre el test de KITTI.
- Desequilibrio severo de clases: Car concentra el 70,8 % de las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5 %) y alcanza 5,35 mAP@50 con mAP@50-95 de 1,55. La metrica de esa clase es fragil estadisticamente.
- Bajo rendimiento en clases de trafico poco frecuente: Misc (12,87 mAP@50) y Tram (24,44) quedan muy por debajo de Car (90,71) y Pedestrian (65,66).
- Relacion de aspecto atipica: las imagenes de KITTI son aproximadamente 1242x375 (cerca de 3,3:1), por lo que el relleno a resolucion cuadrada desperdicia resolucion efectiva y penaliza objetos pequenos.
- Dataset pequeno para la dificultad de la tarea: solo 3.712 imagenes de entrenamiento en escenas reales, lo que explica unos valores absolutos moderados.
- Recall contenido (39,71 %) en el umbral de mejor F1: puede implicar objetos no detectados en aplicaciones sensibles a falsos negativos, como deteccion de peatones.
- Riesgo de alucinacion: aplicable en vision por computador como falsos positivos y detecciones mal calibradas; la precision de 63,34 % indica que casi 4 de cada 10 detecciones por encima del umbral elegido son incorrectas.
- La latencia publicada excluye NMS y se midio con TensorRT bf16, mientras que la precision se evaluo en PyTorch; no hay garantia de que las metricas se mantengan en el motor optimizado.
- El video demostrativo usa secuencias de tracking oficiales sin etiquetas y muestra predicciones sin comprobar contra ground truth, por lo que no debe tomarse como evidencia cuantitativa.
- No se documentan sesgos por condiciones metereologicas, iluminacion, geografia o camara, aunque KITTI procede de campanas de captura especificas, lo que limita la generalizacion fuera de ese dominio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26m
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Previsualizacion del video de demostracion: https://huggingface.co/dronefreak/kitti-yolo26m/resolve/main/assets/demo_banner_poster.jpg
- Video de demostracion: https://huggingface.co/dronefreak/kitti-yolo26m/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolo26m/resolve/main/confusion_matrix_normalized.png
- Referencia arXiv declarada en tags (2606.03748): https://arxiv.org/abs/2606.03748
- Cita del dataset KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
