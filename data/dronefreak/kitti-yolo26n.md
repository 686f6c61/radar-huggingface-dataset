# dronefreak/kitti-yolo26n

## Resumen

kitti-yolo26n es un modelo de deteccion de objetos derivado de Ultralytics YOLO26 (variante nano, 2.525.912 parametros) y ajustado sobre el conjunto de datos KITTI de escenas de conduccion urbana. Lo publica el usuario dronefreak bajo el ecosistema Ultralytics y la libreria DetectionBench, y resuelve la deteccion de ocho clases de trafico (coche, peatones en pie y sentados, ciclistas, furgonetas, camiones, tranvias y miscelaneo) a partir de imagenes de camara con relacion de aspecto inusual (aproximadamente 1242x375 px).

El modelo es relevante porque combina la minima huella de la familia YOLO26 con un ajuste fino verificado sobre el protocolo de conjuntos de KITTI (3.712 imagenes de entrenamiento y 3.769 de validacion), ofreciendo una linea base reproducible y extremadamente rapida (1,35 ms de latencia en TensorRT bf16 en una RTX 4070 SUPER) para prototipos de ADAS y conduccion autonoma. A diferencia de los modelos generativos de texto, aqui no hay ventana de contexto ni idiomas: la "entrada" es una imagen y la "salida" es una lista de cajas delimitadoras con clase y confianza.

Es un artefacto orientado a investigacion y prototipado: no tiene GPU de texto, no tiene cuantizaciones GGUF y su licencia heredada de KITTI (CC BY-NC-SA 3.0) restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector denso de una sola etapa, Ultralytics) |
| Parametros totales | 2.525.912 (aprox. 2,6 M) |
| Parametros activos | no es MoE |
| Longitud de contexto | no aplica (deteccion de imagenes; resolucion de entrada 1280 px) |
| Tipos de cuantizacion | no disponible (solo TensorRT bf16 en los datos de latencia publicados) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | agpl-3.0 (codigo y pesos), con restricciones derivadas de KITTI CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch / Ultralytics) |

Datos adicionales: 24,4 GFLOPs a 1280 px; latencia 1,35 ms (743 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sola sin NMS (YOLO26 no requiere NMS). Precision y recall se miden en el punto de mejor F1. El modelo base es Ultralytics/YOLO26 y el conjunto de datos asociado es dronefreak/KITTI.

## Arquitectura y entrenamiento

Es un detector de una etapa de la familia YOLO26 (linea de Ultralytics derivada de la tradicion YOLO), con backbone y cabeza ligeros de ~2,6 M de parametros y ~24,4 GFLOPs a 1280 px. A diferencia de los modelos transformer de lenguaje aqui no hay contexto, atencion de largo alcance ni razonamiento multietapa: el modelo recibe una imagen y emite cajas con clase y score. La innovacion operativa de la familia YOLO26 es que no necesita NMS en inferencia, lo que explica las latencias de 1,35 ms en la RTX 4070 SUPER.

El ajuste fino se realizo con el recetario de DetectionBench sobre KITTI: 100 epocas configuradas, detenido en la 40 con paciencia 20, batch automatico, resolucion de entrenamiento 1280 px, optimizador AdamW con lr 0.001 y semilla 0. Se usa el split train (3.712 imagenes) / valid (3.769 imagenes) heredado de Chen et al. 2015 (3DOP), ya que KITTI no ha publicado etiquetas oficiales del test. No hay datos publicados de RLHF, DPO, destilacion ni decodificacion especulativa, porque no es un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en una sola pasada sobre imagenes de camara de trafico urbano (KITTI).
- Ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Salida de cajas delimitadoras, clase y puntuacion de confianza.
- Sin paso de NMS en inferencia (caracteristica de YOLO26), lo que simplifica el pipeline.
- Muy bajo coste de inferencia: 24,4 GFLOPs y 1,35 ms en TensorRT bf16 en RTX 4070 SUPER.
- Integracion lista para usar via libreria `ultralytics` y `huggingface_hub`.
- No ofrece tool calling, function calling, agentes, modo thinking, vision de texto ni capacidades multilingues; no es un LLM.

## Casos de uso

- Prototipado de ADAS en vehiculo: deteccion rapida de coches, peatones y ciclistas en imagenes de camara frontal con licencia de investigacion; encaja en un lazo de percepcion en tiempo real por su coste de 24,4 GFLOPs y latencia sub-2 ms en GPU de gama media-alta.
- Investigacion comparativa sobre KITTI: linea base de referencia para reproducir el recetario de DetectionBench y comparar contra YOLO11s, YOLOv8s, YOLOv9t/YOLOv9s y otras variantes del zoo del autor con el mismo split y evaluacion.
- Monitorizacion de trafico urbano (no comercial): deteccion de vehiculos, tranvias y furgonetas en secuencias de camara fija; util en proyectos academicos y de analisis de movilidad.
- Deteccion de peatones y ciclistas en estudios de seguridad vial: la clase Pedestrian alcanza 64,65 mAP@50 y 29,31 mAP@50-95, suficiente para cuantificar exposicion peatonal en conjuntos de investigacion.
- Etiquetado asistido (auto-labeling) de imagenes de KITTI: usar las predicciones como pre-anotaciones en pipelines de anotacion, filtrando por confianza alta y validando manualmente.
- Evaluacion de robustness de un detector de tamano nano en relacion de aspecto extrema (aprox. 3,3:1): este modelo es un banco de pruebas para estudiar el efecto del letterbox cuadrado sobre imagenes panoramicas como las de KITTI (1242x375).
- Integracion en demos de conduccion autonoma con ROS/PyTorch: al exportarse a ONNX/TensorRT y ser un modelo de 2,6 M de parametros, cabe en jetson-class o en GPUs de consumo para demostraciones.

## Benchmarks y rendimiento

Datos del model-index del propio autor, evaluados en el split de validacion (3.769 imagenes) a 1280 px con Ultralytics `val` (conf 0,001, IoU 0,7); precision y recall en el punto de mejor F1. Proceden de la model card y no estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 | 42,54 % |
| mAP@50-95 | 25,43 % |
| Precision | 48,62 % |
| Recall | 42,84 % |
| Parametros | 2,6 M |
| FLOPs | 24,4 G @ 1280 px |
| Latencia | 1,35 ms (743 FPS) en TensorRT bf16, RTX 4070 SUPER, red sola sin NMS |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,64 | 67,39 |
| Cyclist | 49,32 | 27,60 |
| Misc | 10,31 | 5,39 |
| Pedestrian | 64,65 | 29,31 |
| Person_sitting | 14,98 | 6,12 |
| Tram | 32,70 | 18,21 |
| Truck | 36,90 | 24,05 |
| Van | 40,84 | 25,35 |

Nota metodologica: las metricas se midieron en PyTorch, no sobre el motor bf16, que solo sirvio para medir latencia.

## Requisitos de hardware

- VRAM muy reducida: con 2,6 M de parametros, el area de pixel a 1280 px domina el consumo; la propia model card demuestra ejecucion en RTX 4070 SUPER (12 GB), y por huella cabe en cualquier GPU de consumo de los ultimos 6-8 anos (GTX 1650, RTX 3060, RTX 4060, etc.) sin problema.
- GPU recomendadas: RTX 4070 SUPER (referencia de latencia, 1,35 ms), A100/H100 para evaluacion por lotes, y GPUs consumer con >=4 GB para inferencia en tiempo real.
- Cabe en consumer GPU: si, con margen amplio; el benchmark esta hecho en una RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a TensorRT bf16 (usada en el benchmark) o ONNX; no hay artefactos GGUF publicados ni soporte documentado de vLLM/Ollama/TGI, porque no son aplicables (no es un LLM).
- Latencia y throughput: 1,35 ms por imagen / 743 FPS en RTX 4070 SUPER, batch 1, TensorRT bf16, sin NMS (dato del autor).

## Comparativa con modelos similares

Comparativa con otras variantes del zoo KITTI del propio autor, mismo split y evaluacion, a 1280 px. Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, red sola (las latencias de YOLOv8, YOLOv9 y YOLO11 no incluyen NMS).

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 | AGPL-3.0 + KITTI CC BY-NC-SA |
| **YOLO26n (este)** | **42,54** | **25,43** | **48,62** | **42,84** | **1,35** | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 | AGPL-3.0 + KITTI CC BY-NC-SA |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 | AGPL-3.0 + KITTI CC BY-NC-SA |

Lectura: YOLO26n ofrece cerca del mejor mAP@50 del zoo (solo superado por YOLO26x, 43,73) con la latencia mas baja de la familia y 24,4 GFLOPs. YOLO26s logra mejor mAP@50-95 (26,54) a costa de 2,65 ms, y YOLO26x gana en precision (64,17 %) pero a 16,35 ms.

## Limitaciones y advertencias

- Licencia: agpl-3.0 en el codigo/pesos, y ademas KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike). Segun el autor, esta restriccion se extiende a cualquier modelo entrenado sobre KITTI, no solo a las imagenes crudas. No usar en produccion comercial sin revisar la compatibilidad legal.
- Desbalanceo severo de clases: Car representa el 70,8 % de todas las cajas; Person_sitting solo tiene 222 instancias (0,5 %) en las 7.481 imagenes. Las metricas de Person_sitting (14,98 mAP@50) y Misc (10,31) tienen muy pocos ejemplos y deben leerse con cautela.
- Tamano de conjunto de datos: solo 3.712 imagenes de entrenamiento en una tarea de deteccion de escenas reales; los scores absolutos son moderados (mAP@50 global de 42,54).
- Relacion de aspecto atipica: las imagenes son aprox. 1242x375 (~3,3:1). El letterbox cuadrado desperdicia lienzo en padding y reduce la resolucion efectiva; el modelo se entrena a 1280 px para compensar parcialmente.
- Sin split oficial de test: KITTI no tiene etiquetas publicas del test; el split train/valid sigue el protocolo Chen et al. 2015 (3DOP). "valid" actua a la vez como senal de early-stopping y como conjunto de evaluacion, lo que puede inflar ligeramente los resultados respecto a una evaluacion externa.
- Riesgo de alucinacion / cajas espurias: como todo detector, puede producir falsos positivos en clases con pocos datos (Misc, Person_sitting), especialmente por debajo de confidencias medias.
- Metricas de precision/recall medidas al mejor F1 en PyTorch; no se midieron sobre el motor TensorRT bf16.
- La demo publicada usa secuencias no etiquetadas del benchmark de tracking de KITTI (0000-0028); las cajas mostradas son predicciones sin verificar contra ground truth.
- El modelo es solo de deteccion 2D: no da profundidad, trayectorias, ni deteccion 3D, pese al origen KITTI.
- No hay documentacion de cuantizacion (INT8/FP16) ni de despliegue en dispositivos embebidos mas alla de la exportacion a TensorRT bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26n
- Conjunto de datos KITTI (dronefreak): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- KITTI dataset oficial (referenciado en la model card): https://www.cvlibs.net/datasets/kitti/
- Paper de referencia KITTI (Geiger et al., 2012): DOI 10.1109/CVPR.2012.6248074
- Id de arXiv mencionado en los tags del Hub: arxiv:2606.03748
- Demo (video) en el repositorio: https://huggingface.co/dronefreak/kitti-yolo26n/resolve/main/assets/demo_banner.mp4
