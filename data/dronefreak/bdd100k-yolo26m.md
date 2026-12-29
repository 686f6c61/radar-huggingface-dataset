# dronefreak/bdd100k-yolo26m

## Resumen

El modelo `dronefreak/bdd100k-yolo26m` es un detector de objetos YOLO26m de Ultralytics afinado sobre el conjunto de datos BDD100K, orientado a escenarios de conduccion autonoma. Lo publica el usuario de Hugging Face `dronefreak` y se distribuye como un checkpoint de 21,8 millones de parametros en formato PyTorch (`best.pt`) compatible con la libreria Ultralytics.

El problema que resuelve es la deteccion en 2D de diez clases relevantes para conduccion: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Su relevancia actual radica en que forma parte de un zoo de modelos (YOLO26, YOLO11, YOLOv10, YOLOv8 y RF-DETR) evaluados con una receta y un protocolo de evaluacion comunes a traves de DetectionBench, lo que permite comparar familias de detectores en igualdad de condiciones sobre la misma particion de datos.

Con 21,9 M de parametros y 169,7 GFLOPs a 960 px, el modelo declara un mAP@50 del 61,55 % y un mAP@50-95 del 35,88 % en la particion de test definida por el autor. Se distribuye bajo licencia AGPL-3.0, aunque los datos de entrenamiento (BDD100K) imponen sus propias restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos de la familia YOLO26 (Ultralytics) |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 960 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible oficialmente; el autor reporta latencia con TensorRT en bf16 (excluyendo NMS) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors declarado en los tags del repositorio |

Datos adicionales del repositorio: tamano aproximado de 0,1 GB, biblioteca `ultralytics`, pipeline `object-detection`, 871 descargas y base model `Ultralytics/YOLO26`.

## Arquitectura y entrenamiento

El modelo es un YOLO26m afinado completamente (fine-tune) sobre el conjunto de datos BDD100K mediante el framework DetectionBench. YOLO26 es la generacion de detectores de Ultralytics sucesora de YOLO11; se trata de un detector de etapa unica con las convenciones arquitectonicas tipicas de la familia YOLO (backbone convolucional, cuello de agregacion de caracteristicas y cabeza de deteccion descentralizada), ampliado en esta variante al tamano "m" (21,9 M de parametros). El autor reporta 169,7 GFLOPs a resolucion de 960 px.

El entrenamiento se realizo durante 50 epocas con parada temprana en la epoca 47, paciencia de 10 epocas, tamano de lote 16, resolucion de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. Se evalua con la funcion `val` de Ultralytics con umbral de confianza 0,001 e IoU 0,7. El autor advierte que la particion de "test" utilizada es en realidad la validacion oficial de BDD100K (10.000 imagenes) mas una porcion del 15 % del conjunto de entrenamiento oficial reservada para validacion; por tanto, las metricas no son directamente comparables con el leaderboard oficial de BDD100K. No se menciona en la informacion disponible el uso de tecnicas de RLHF, DPO ni aumentos de datos especificos.

## Capacidades

- Deteccion de objetos en 2D en imagenes de escenas de conduccion urbana y en carretera.
- Diez clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia en imagen individual mediante `YOLO(...).predict(...)` con umbral de confianza configurable.
- Compatibilidad con el ecosistema Ultralytics: entrenamiento, validacion, exportacion a TensorRT y otras formulas de despliegue.
- No soporta vision multiclase fuera de las diez clases del dataset.
- No implementa lane-marking ni drivable-area (anotaciones descartadas por el autor).
- No dispone de tool calling, agentes ni procesamiento de lenguaje natural: es exclusivamente un modelo de vision.
- Capacidades multilingues y modo de razonamiento: no aplicables.

## Casos de uso

- **Deteccion de vehiculos en tiempo real para vehiculos autonomos o ADAS**: el modelo traza cajas de coche, camion, autobus y moto con un mAP@50 de 84,51 en `car` y una latencia de red de 3,71 ms en TensorRT bf16 sobre RTX 4070 SUPER, adecuada para bucles de percepcion a 270 FPS (sin contar NMS).
- **Monitorizacion de trafico urbano en camaras fijas**: sirve para contar y clasificar vehiculos y peatones en imagenes 1280x720; su buena precision en `person` (73,33 mAP@50) permite inventarios de flujo peatonal, con la cautela de que la deteccion de objetos pequenos como semaforos y senales depende mucho de la resolucion de entrada.
- **Deteccion de senales y semaforos como preprocesado**: integrable en pipelines que requieran ubicar semaforos (`traffic light`, 73,19 mAP@50) y senales (`traffic sign`, 77,77 mAP@50) antes de un clasificador especifico de estado o tipo.
- **Sistemas de grabacion de conduccion (dashcam) con analitica offline**: util para anotar automaticamente clips de trayectos, filtrar eventos de proximidad a peatones o contribuir a datasets propios.
- **Evaluacion de modelos de deteccion en investigacion**: el zoo publicado por el autor (YOLO26m, YOLOv10m, YOLO11m, YOLOv8m, RF-DETR Nano y variantes pequeñas) permite construir comparativas reproducibles dentro de entornos academicos con la misma receta y protocolo.
- **Prototipos de conduccion simulada o datasets academicos**: por su licencia AGPL-3.0 y las restricciones de BDD100K, es adecuado para experimentos de investigacion no comerciales y para educacion en vision por computador.
- **Base para fine-tuning adicional**: al ser un checkpoint intermedio sobre BDD100K, puede servir como punto de partida para dominios cercanos (escenas de trafico en otros paises o condiciones climaticas) redistribuidos solo con fines no comerciales.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) sobre la particion de test definida en DetectionBench (que como se ha indicado corresponde a la validacion oficial de BDD100K mas una reserva del 15 % del train oficial).

| Metrica | Valor |
|---|---|
| mAP@50 (test) | 61,55 % |
| mAP@50-95 (test) | 35,88 % |
| Precision (test, mejor F1) | 77,04 % |
| Recall (test, mejor F1) | 56,05 % |
| Parametros | 21,9 M |
| FLOPs | 169,7 B @ 960 px |
| Latencia | 3,71 ms (270 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo publicada por el autor sobre la misma receta y evaluacion:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLO26m** | **61,55** | **35,88** | **77,04** | **56,05** | **3,71** |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase de YOLO26m sobre el test definido por el autor:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 73,33 | 39,11 |
| rider | 54,43 | 29,24 |
| car | 84,51 | 53,05 |
| truck | 70,88 | 52,35 |
| bus | 70,14 | 54,70 |
| train | 1,57 | 0,98 |
| motor | 53,35 | 27,45 |
| bike | 56,29 | 29,72 |
| traffic light | 73,19 | 29,53 |
| traffic sign | 77,77 | 42,69 |

Nota de comparabilidad: las latencias se midieron con TensorRT bf16, batch 1, sobre RTX 4070 SUPER y solo cubren la red (YOLO a 960 px, RF-DETR a 576 px; NMS no incluido para YOLOv8, YOLOv9, YOLO11 y YOLO26). Las precisiones altas de RF-DETR no implican mejor mAP.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no publicada por el autor. Como referencia razonable para un detector de 21,9 M de parametros en FP32 (unos 87 MB de pesos) o bf16 (unos 44 MB), la huella en memoria es muy reducida y dominada por las activaciones a 960 px, por debajo de 1 GB en GPU consumer.
- **GPU recomendadas**: el propio autor valida sobre RTX 4070 SUPER; por tamano de modelo, es viable en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPU de datacenter (A100, H100, L4, T4) sin limitaciones de memoria.
- **Compatibilidad con GPU consumer**: si, incluida gama media (RTX 3060, RTX 4070, RTX 4090).
- **Opciones de despliegue**: Ultralytics (PyTorch), TensorRT (formato en el que se midio la latencia), exportacion a ONNX/OpenVINO/TFLite segun la documentacion de Ultralytics; el README no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector.
- **Latencia y throughput estimados**: 3,71 ms y 270 FPS por imagen a 960 px, batch 1, TensorRT bf16, RTX 4070 SUPER, sin incluir NMS.

## Comparativa con modelos similares

| Modelo | Parametros | tarea / dataset | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **YOLO26m (este)** | 21,9 M | Deteccion BDD100K | 61,55 | 35,88 | 3,71 | AGPL-3.0 | Hugging Face `dronefreak/bdd100k-yolo26m` |
| YOLOv10m (mismo zoo) | no disponible | Deteccion BDD100K | 61,13 | 35,63 | no disponible | no disponible | en el zoo del autor |
| YOLO11m (mismo zoo) | no disponible | Deteccion BDD100K | 61,10 | 35,57 | 3,61 | no disponible | en el zoo del autor |
| YOLOv8m (mismo zoo) | no disponible | Deteccion BDD100K | 60,89 | 35,47 | 3,87 | no disponible | en el zoo del autor |
| RF-DETR Nano (mismo zoo) | no disponible | Deteccion BDD100K (576 px) | 56,90 | 31,58 | 2,10 | no disponible | en el zoo del autor |

En el propio zoo, YOLO26m obtiene el mejor mAP@50 y mAP@50-95 de la familia, con una ganancia marginal sobre YOLOv10m, YOLO11m y YOLOv8m (entre 0,42 y 0,66 puntos de mAP@50) y una precision significativamente superior (77,04 frente a 66,5–66,8 en YOLO11m y YOLOv8m). Las variantes "s" y "n" son mas rapidas pero pierden entre 2,8 y 9,3 puntos de mAP@50. RF-DETR Nano presenta la mejor precision y recall del zoo pero el peor mAP.

## Limitaciones y advertencias

- **Metricas no verificadas**: todas las cifras del model-index estan marcadas como `verified: false`; proceden del propio autor.
- **No comparable con el leaderboard oficial**: el "test" usado es la validacion oficial de BDD100K (10.000 imagenes) mas un 15 % del train oficial, y el autor lo advierte explicitamente.
- **Desequilibrio severo de clases**: `car` supone el 55,4 % de las cajas, seguido de `traffic sign` (18,6 %) y `traffic light` (14,5 %); `rider` (0,4 %), `motor` (0,2 %) y `train` (unas 150 cajas en todo el dataset) son raros. El resultado en `train` (1,57 mAP@50) es practicamente ruido dado el numero de ejemplos.
- **Objetos pequenos**: la mediana de las cajas ocupa solo el 0,09 % del fotograma 1280x720; semaforos y senales tienen medianas de unos 16 y 21 px a resolucion nativa, por lo que su deteccion depende mucho de la resolucion de entrada.
- **Restricciones de licencia**: el modelo se publica bajo AGPL-3.0, pero BDD100K impone su propia licencia de datos que solo permite redistribucion con fines educativos, de investigacion y sin animo de lucro con atribucion; el uso comercial requiere permiso separado de UC Berkeley. La combinacion de ambas restricciones condiciona su uso en produccion comercial.
- **Cobertura limitada de tareas**: solo se cubre deteccion 2D; las anotaciones de marcas viales y area transitable de BDD100K se descartan.
- **Sin desglose por condiciones**: el autor no publica resultados por clima, hora del dia o escena, y la generalizacion fuera de escenas de carretera de EE. UU. (unicas en BDD100K) no esta probada.
- **Antiguedad de etiquetas**: el autor advierte que las etiquetas de deteccion usadas son la version de 2018 (no la publicacion del paper de 2020), obtenida a traves de un mirror intermedio en Kaggle.
- **Sesgos potenciales**: al estar entrenado sobre escenas de conduccion de EE. UU. con predominancia de coches, es previsible que rinda peor en composiciones de trafico distintas (motocicletas mayoritarias, ambientes rurales no vistos, otros paises) y en condiciones de baja iluminacion no desglosadas.
- **Riesgo de alucinacion**: no aplica en el sentido habitual de texto, pero si el de detecciones espurias a confianza baja; el README indica que la evaluacion usa confianza 0,001, lo que significa que la operacion real debera ajustar umbrales y aplicar NMS adecuadamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dronefreak/bdd100k-yolo26m
- Dataset BDD100K usado: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper referenciado en los tags (`arxiv:2606.03748`): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Recursos del repositorio del modelo (poster y video de demo): https://huggingface.co/dronefreak/bdd100k-yolo26m/tree/main/assets
