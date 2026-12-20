# dronefreak/uavdt-yolov9e

## Resumen

`dronefreak/uavdt-yolov9e` es un detector de objetos YOLOv9e afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark), orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` dentro de su ecosistema DetectionBench, una receta comun de entrenamiento y evaluacion que aplica de forma homogenea a varias familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) para permitir comparaciones directas.

El modelo parte de los pesos oficiales de Ultralytics YOLOv9 y se reentrena con 30 epocas configuradas (detenido en la epoca 10 por paciencia 8), a resolucion de 1024 px, con AdamW y learning rate 0.0005. Cuenta con 58,2 millones de parametros y un coste computacional de 494,1 GFLOPs a 1024 px, lo que lo situa en el segmento de detectores densos de tamano medio-grande.

Su relevancia es doble: por un lado ofrece un punto de referencia reproducible para deteccion de objetos pequenos en imagenes aereas, un regimen notoriamente dificil donde la mediana de las cajas ocupa solo el 0,14 % del area de la imagen; por otro, forma parte de un zoo comparativo que permite situar YOLOv9e frente a arquitecturas mas recientes bajo exactamente la misma receta. Los resultados absolutos son modestos (mAP@50 de 28,1 %), por lo que debe interpretarse como una referencia experimental mas que como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9e (detector de objetos de una etapa basado en CNN, familia Ultralytics YOLOv9) |
| Parametros totales | 58.248.601 (58,2 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no disponible (modelo de vision; las clases son `car`, `truck`, `bus`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), etiquetado como `safetensors` en los tags del Hub; tamano del repo 0,2 GB |
| Modelo base | Ultralytics/YOLOv9 |
| Resolucion de entrenamiento y evaluacion | 1024 px |
| Coste computacional | 494,1 GFLOPs a 1024 px |
| Dataset de entrenamiento | dronefreak/UAVDT (~40,7k imagenes etiquetadas de 50 secuencias de video) |
| Clases | car, truck, bus |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv9e es un detector de objetos de una etapa de la familia YOLOv9, que introduce el concepto de Programmable Gradient Information (PGI) y la arquitectura GELAN para mitigar la perdida de informacion durante la propagacion en redes profundas. En esta ficha el modelo se emplea como cabecera de deteccion afinada sobre UAVDT, sin modificaciones arquitectonicas documentadas por el autor: se parte de `Ultralytics/YOLOv9` y se aplica la receta comun de DetectionBench.

El entrenamiento se realizo durante 30 epocas configuradas, con parada temprana en la epoca 10 (paciencia 8), batch de 8, resolucion de 1024 px, optimizador AdamW con learning rate 0.0005 y semilla 0. La evaluacion se hizo con el comando `val` de Ultralytics sobre el split de test a 1024 px, con confianza 0.001 e IoU 0.7; las cifras de precision y recall corresponden al umbral de confianza de mejor F1. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos especificas mas alla del pipeline estandar de Ultralytics.

Un detalle metodologico relevante es que el split de validacion se separa por secuencia de video (no por fotograma) para evitar fuga de informacion entre fotogramas casi duplicados, aunque la diversidad efectiva del conjunto es mucho menor de lo que sugiere el numero de imagenes.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron en las tres clases anotadas: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: el modelo esta entrenado en un regimen donde la mediana de caja ocupa el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia sobre imagenes individuales y sobre fotogramas de video mediante la API de Ultralytics (`model.predict`).
- Salida estandar de deteccion: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion y seguimiento).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un modelo de vision por computador.
- No se documentan capacidades de segmentacion, estimacion de pose ni clasificacion de imagen completa.

## Casos de uso

- Monitorizacion de trafico desde dron: el modelo puede procesar fotogramas de video aereo a 1024 px para contar y localizar vehiculos en carreteras y areas urbanas, aprovechando su entrenamiento especifico en el dominio UAVDT.
- Analisis de aforo y densidad vehicular: al detectar coches, camiones y autobuses de forma individual, permite estimar ocupacion de vias y detectar congestiones en secuencias de video, aunque la precision en clases minoritarias es baja.
- Investigacion academica en deteccion de objetos pequenos: sirve como linea base reproducible (misma receta DetectionBench, mismo split y mismas metricas) para comparar nuevas arquitecturas o tecnicas de aumento de datos en el regimen aereo.
- Benchmarking de detectores: el zoo UAVDT publicado por el autor permite situar YOLOv9e frente a YOLOv8, YOLOv9s/m/c, YOLOv10, YOLO11, YOLO26 y RF-DETR bajo condiciones identicas, lo que resulta util para seleccionar arquitectura antes de invertir en entrenamiento propio.
- Prototipado de vigilancia aerea: en entornos de laboratorio o pruebas de concepto, el modelo puede alimentar pipelines de seguimiento multiobjeto (por ejemplo, con ByteTrack o BoT-SORT de Ultralytics) para estudiar trayectorias de vehiculos.
- Generacion de etiquetas preliminares (pre-anotacion): con confianza baja (0.25 o inferior) puede proponer cajas sobre imagenes aereas nuevas para acelerar el etiquetado manual, siempre con revision humana dada la tasa de falsos positivos.
- Educacion y formacion: por su integracion con Ultralytics y su codigo de ejemplo minimo (`hf_hub_download` + `YOLO`), es adecuado para demostrar flujos completos de afinado y evaluacion de detectores en cursos de vision por computador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (split de test de UAVDT a 1024 px, `val` de Ultralytics con confianza 0.001 e IoU 0.7; precision y recall en el umbral de mejor F1). Ninguno de los valores esta verificado de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 28,1 % |
| mAP@50-95 | 16,6 % |
| Precision | 35,51 % |
| Recall | 32,54 % |
| Parametros | 58,2 M |
| FLOPs | 494,1 GFLOPs a 1024 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 69,03 % | 38,85 % |
| truck | 5,5 % | 3,63 % |
| bus | 9,77 % | 7,32 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa, un detector de 58,2 M de parametros en precision FP32 ocupa del orden de 230 MB solo en pesos, a lo que hay que sumar activaciones y memoria de inferencia a 1024 px; el autor no publica mediciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo se distribuye como `best.pt` para PyTorch/Ultralytics, por lo que puede ejecutarse en GPU NVIDIA con CUDA o en CPU, pero no se documentan modelos de GPU concretos ni tiempos medidos.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano de pesos (0,2 GB de repositorio) es plausible que quepa en GPUs de consumo con 8 GB o mas de VRAM, pero se trata de una estimacion no verificada.
- Opciones de despliegue: Ultralytics (Python, `model.predict`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO, CoreML) segun la documentacion de la libreria; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: no disponibles. El coste de 494,1 GFLOPs a 1024 px indica una carga computacional alta para inferencia en tiempo real en hardware modesto, pero no hay cifras medidas.

## Comparativa con modelos similares

Comparativa con otros modelos del mismo zoo UAVDT del autor, evaluados con la misma receta DetectionBench sobre el split de test (las cifras de precision y recall siguen la convencion de mejor F1 de cada framework):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| **YOLOv9e (este modelo)** | **28,1** | **16,6** | **35,51** | **32,54** |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |

En esta comparativa YOLOv9e queda por debajo de la mayoria de alternativas del zoo, incluidos modelos mas pequenos como YOLOv9s, YOLOv8m o YOLO26s, y solo supera a los modelos mas ligeros (YOLOv8n, YOLOv10n, YOLOv8s). Destaca especialmente la brecha con la familia RF-DETR, que obtiene mAP@50-95 superiores (20,21-20,54 %) con precision y recall muy superiores (73-74 % y 67-72 %). No se dispone de datos de comparativas con modelos externos al zoo del autor.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. El rendimiento en `truck` (mAP@50 de 5,5 %) y `bus` (9,77 %) es muy bajo y se mide sobre pocos ejemplos.
- Objetos extremadamente pequenos: la mediana de caja ocupa solo el 0,14 % del area de la imagen, lo que provoca valores absolutos de mAP bajos en todas las arquitecturas. El autor advierte explicitamente que las cifras deben leerse como comparacion relativa entre modelos y no como un detector de calidad de produccion.
- Fotogramas altamente correlacionados: las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video, por lo que hay fotogramas casi duplicados. Aunque la validacion se separa por secuencia, la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, porque cada split contiene secuencias diferentes; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos antes de cualquier uso mas alla de la investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial y a la distribucion de software derivado; conviene revisar el cumplimiento antes de integrar el modelo en productos propietarios.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos y cajas espurias, especialmente en clases minoritarias y con umbrales de confianza bajos; el autor no publica tasas de falsos positivos ni curvas precision-recall completas.
- Evaluacion no verificada: las metricas del model-index figuran como `verified: false` y provienen del propio autor, sin replicacion independiente.
- Sin informacion sobre sesgos de dominio: no se documenta el comportamiento del modelo fuera de las condiciones de captura de UAVDT (altitud, angulo, iluminacion, tipo de camara), por lo que la generalizacion a otros entornos aereos es incierta.
- No apto para tareas fuera de deteccion: no ofrece segmentacion, clasificacion de escena, estimacion de profundidad ni capacidades de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9e
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Modelo base Ultralytics YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Demo en video del modelo: https://huggingface.co/dronefreak/uavdt-yolov9e/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolov9e/resolve/main/confusion_matrix_normalized.png
- Cita del dataset UAVDT (ECCV 2018): Du, Dawei; Qi, Yuankai; Yu, Hongyang; Yang, Yifan; Duan, Kaiwen; Li, Guorong; Zhang, Weigang; Huang, Qingming; Tian, Qi. "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking". Proceedings of the European Conference on Computer Vision (ECCV), 2018.
