# ArgoSA/D-FINE-seg-pose

## Resumen

D-FINE-seg-pose es el conjunto de pesos de estimación de pose y puntos clave humanos (17 keypoints sobre COCO) de D-FINE-seg, un framework de detección y segmentación de instancias desarrollado por ArgoSA (Argo y Dmitry Solntsev) como alternativa bajo licencia Apache-2.0 a los modelos pose de Ultralytics YOLO. Se publica en cinco escalas (N, S, M, L y X) que abarcan desde 4,60 M hasta 66,14 M de parámetros, todas ellas entrenadas sobre las anotaciones de persona de COCO y evaluadas sobre COCO val2017 a 640x640.

El modelo parte de una arquitectura de detection transformer (D-FINE), heredando la reformulación de la tarea de regresión como *fine-grained distribution refinement* del paper original de D-FINE. Cada instancia detectada devuelve la caja de la persona acompañada de 17 keypoints, cada uno con coordenadas x e y más dos puntuaciones adicionales de presencia y visibilidad (matriz de forma [N, 17, 4]). La cabeza de puntos clave no está atada a la pose humana: puede reentrenarse con cualquier etiquetado de keypoints definido por el usuario.

Su relevancia radica en dos factores: el rendimiento (las variantes S, M y L superan a YOLO26-pose del mismo tamaño en AP de keypoints con entre un 7 % y un 24 % menos de latencia end-to-end, y la X empata con YOLO26x-pose) y la licencia Apache-2.0 tanto de código como de pesos, que evita las restricciones de la licencia AGPL de Ultralytics. Incluye soporte de exportación a TensorRT, ONNX, OpenVINO y CoreML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer (D-FINE) con cabeza de keypoints; regresion por fine-grained distribution refinement |
| Parametros totales | 4,60 M (N) / 13,46 M (S) / 22,85 M (M) / 34,77 M (L) / 66,14 M (X) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640 en la evaluacion) |
| Tipos de cuantizacion | no disponible de forma explicita; la evaluacion publicada usa pipelines TensorRT FP16 |
| Idiomas soportados | en (etiqueta declarada en la model card; la tarea es no linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch); exportacion a TensorRT, ONNX, OpenVINO y CoreML |

## Arquitectura y entrenamiento

D-FINE-seg extiende el framework D-FINE (paper arXiv:2410.13842), un detector basado en transformer que redefine la tarea de regresion de cajas como un refinamiento de distribuciones de grano fino. Sobre esa base, D-FINE-seg añade cabeza de segmentacion de instancias —este repositorio contiene el peso especifico de la tarea de keypoints— con una salida por persona compuesta de caja más 17 keypoints, cada uno con coordenadas, puntuacion de presencia y puntuacion de visibilidad.

El entrenamiento emplea las anotaciones de persona de COCO (5.000 imagenes de val2017 usadas para la evaluacion publicada a 640x640). No se detallan en la informacion disponible el numero de tokens, la composicion completa del dataset, ni el uso de RLHF o DPO, ya que no es un modelo linguistico. La model card indica que la cabeza de keypoints es reentrenable sobre etiquetados propios, por lo que la arquitectura no queda limitada a la pose humana de 17 puntos.

## Capacidades

- Estimacion de pose humana y deteccion de keypoints: 17 puntos clave por persona con puntuaciones de presencia y visibilidad.
- Deteccion de cajas de persona como salida complementaria (formato `boxes`, `scores`, `kpts` con forma [N, 17, 4]).
- Ejecucion en tiempo real: latencias end-to-end de 1,40 ms (N) a 4,03 ms (X) en RTX 5070 Ti con TensorRT FP16, batch 1.
- Escalado por tamanos: de modelos muy pequenos (N, 4,60 M) a modelos precisos (X, 66,14 M).
- Flexibilidad de la cabeza de keypoints: reentrenable con esquemas de keypoints distintos de la pose humana estandar.
- Despliegue multi-backend: exportacion a TensorRT, ONNX, OpenVINO y CoreML.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling: es un modelo puramente visual.
- Capacidades multilingues: no aplica (no procesa texto).

## Casos de uso

- Control de acceso y presencia en tiempo real: el modelo N (1,40 ms end-to-end con TensorRT) procesa flujos de camara a resolucion 640x640 y detecta personas junto con sus puntos clave para distinguir posturas de pie, sentado o en movimiento.
- Analisis deportivo y biomecanico: los 17 keypoints con puntuaciones de visibilidad permiten extraer angulos articulares en video; la salida de visibilidad ayuda a filtrar articulaciones ocultas, y la variante X (70,99 AP) ofrece la precision necesaria para mediciones mas finas.
- Sistemas de seguridad y ergonomia industrial: detectar posturas inadecuadas o caidas con las variantes S/M (66,68 y 68,77 AP) en GPUs de consumo, gracias a las bajas latencias (1,97 y 2,48 ms) y a la licencia Apache-2.0 que no condiciona el despliegue comercial.
- Seguimiento de personas en aplicaciones de retail o aforo: las cajas de persona por instancia (person box AP de 61,17 para S, 63,14 para M) sumadas a los keypoints permiten asociar individuos entre fotogramas y estimar orientacion corporal.
- Investigacion con keypoints personalizados: la cabeza de keypoints puede reentrenarse sobre anotaciones propias (por ejemplo, manos, animales o puntos faciales) usando el mismo codigo de entrenamiento del repositorio GitHub.
- Despliegue en dispositivos moviles y edge: la exportacion a CoreML y OpenVINO permite ejecutar los modelos pequenos (N y S) en dispositivos con NPU o hardware de bajo consumo, sin dependencia de PyTorch runtime.

## Benchmarks y rendimiento

Resultados declarados por el autor (dataset COCO val2017, evaluacion oficial de COCO, 5.000 imagenes a 640x640, RF-DETR a su 576x576; pipeline TensorRT FP16, batch 1, latencia end-to-end en RTX 5070 Ti):

| Modelo | Params (M) | kpt AP | AP50 | AP75 | APm | APl | person box AP | e2e ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-FINE-seg-N | 4,60 | 55,87 | 81,91 | 60,22 | 48,67 | 67,19 | 51,08 | 1,40 |
| YOLO26n-pose | 2,93 | 56,16 | 81,27 | 61,01 | 48,84 | 68,34 | 43,34 | 1,84 |
| D-FINE-seg-S | 13,46 | 66,68 | 88,27 | 72,58 | 60,92 | 76,54 | 61,17 | 1,97 |
| YOLO26s-pose | 10,36 | 62,23 | 85,05 | 68,29 | 55,40 | 73,26 | 47,55 | 2,13 |
| D-FINE-seg-M | 22,85 | 68,77 | 88,86 | 75,45 | 63,58 | 78,05 | 63,14 | 2,48 |
| YOLO26m-pose | 21,54 | 68,16 | 88,75 | 75,15 | 62,87 | 77,30 | 49,42 | 2,68 |
| D-FINE-seg-L | 34,77 | 70,25 | 90,34 | 76,97 | 64,84 | 79,73 | 65,06 | 2,95 |
| YOLO26l-pose | 25,93 | 69,45 | 89,50 | 76,25 | 64,63 | 78,09 | 49,74 | 3,21 |
| D-FINE-seg-X | 66,14 | 70,99 | 90,39 | 77,46 | 65,86 | 80,47 | 66,06 | 4,03 |
| YOLO26x-pose | 57,56 | 71,03 | 90,38 | 77,90 | 66,49 | 79,41 | 50,56 | 4,51 |
| RF-DETR Keypoint (Preview) | 40,72 | 71,87 | 90,78 | 79,04 | 65,07 | 81,54 | 51,64 | 4,79 |

Lectura de los datos: S, M y L superan a YOLO26-pose del mismo tamano en kpt AP (diferencias de +4,45, +0,61 y +0,80 puntos respectivamente) con latencias entre un 7 % y un 24 % menores; X empata con YOLO26x-pose (-0,04 de AP) y N queda 0,29 por detras. RF-DETR Keypoint (Preview) es el mas preciso (+0,88 sobre X) pero con un 19 % mas de latencia. La diferencia en person box AP se atribuye mayoritariamente a personas pequenas, que D-FINE-seg conserva como objetivos de caja. Los resultados del model-index tienen la marca `verified: false`.

## Requisitos de hardware

- El tamano del repositorio completo es de 0,6 GB, lo que indica que los cinco checkpoints suman cientos de MB en precision completa.
- VRAM estimada: no disponible en la informacion proporcionada. Por el numero de parametros, los modelos N a X (4,60 M a 66,14 M) deberian caber en cualquier GPU de consumo, pero no hay cifras oficiales de memoria.
- GPU de referencia en los benchmarks: RTX 5070 Ti con TensorRT FP16, batch 1.
- Cabe en GPU de consumo: si, todas las variantes son aptas por tamano; las latencias publicadas (1,40 a 4,03 ms) se midieron en una RTX 5070 Ti.
- Opciones de despliegue: PyTorch (`pip install dfine-seg`, `load_model`), TensorRT, ONNX, OpenVINO y CoreML. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencias end-to-end publicadas de 1,40 ms (N), 1,97 ms (S), 2,48 ms (M), 2,95 ms (L) y 4,03 ms (X) en RTX 5070 Ti, TensorRT FP16, batch 1. El throughput no se reporta de forma explicita.

## Comparativa con modelos similares

| Modelo | Params (M) | kpt AP (COCO val2017) | Latencia e2e (RTX 5070 Ti, TensorRT FP16) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| D-FINE-seg (N-X) | 4,60 - 66,14 | 55,87 - 70,99 | 1,40 - 4,03 ms | Apache-2.0 | Hugging Face (ArgoSA/D-FINE-seg-pose) y GitHub |
| Ultralytics YOLO26-pose (n-x) | 2,93 - 57,56 | 56,16 - 71,03 | 1,84 - 4,51 ms | no disponible en la informacion proporcionada | Ultralytics |
| RF-DETR Keypoint (Preview) | 40,72 | 71,87 | 4,79 ms | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

Frente a YOLO26-pose, D-FINE-seg ofrece AP comparable o superior en S, M y L con menor latencia, y una ventaja clara en person box AP (por ejemplo, 61,17 frente a 47,55 en talla S). Frente a RF-DETR Keypoint (Preview), D-FINE-seg-X queda 0,88 AP por debajo pero con 19 % menos de latencia. No hay datos de licencia ni de disponibilidad de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente sobre pose humana de 17 keypoints de COCO; el rendimiento en otros esquemas de keypoints requiere reentrenamiento de la cabeza y no esta cuantificado.
- Los modelos comparados con licencia distinta (Ultralytics YOLO) no se detallan en la informacion; el autor presenta D-FINE-seg como alternativa Apache-2.0.
- Los resultados del model-index aparecen con `verified: false`, es decir, son datos declarados por el autor y no verificados de forma independiente.
- Las latencias publicadas dependen de TensorRT FP16, batch 1 y una GPU concreta (RTX 5070 Ti); sin TensorRT u otro backend optimizado los tiempos pueden variar.
- El modelo N queda 0,29 AP por detras de YOLO26n-pose; para aplicaciones de maxima precision en el extremo pequeno conviene elegir S o superior.
- El punto debil relativo de la deteccion de cajas es el de personas pequenas (APl de 80,47 frente a APm de 65,86 en X), lo que puede afectar escenas con personas lejanas o de reducido tamano en pixels.
- Al ser un modelo de vision, no dispone de ninguna capa de generacion de texto ni de verificacion semantica: los resultados son estimaciones geometricas, no interpretaciones.
- La licencia declarada es Apache-2.0, pero los pesos se entrenaron con anotaciones de COCO (CC BY 4.0); conviene revisar los terminos del dataset si el uso comercial es estricto.
- No se dispone de informacion sobre sesgos de genero, tono de piel u otros sesgos demograficos que puedan afectar la estimacion de keypoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArgoSA/D-FINE-seg-pose
- Repositorio principal de pesos (todas las tareas): https://huggingface.co/ArgoSA/D-FINE-seg
- Codigo y documentacion en GitHub: https://github.com/ArgoHA/D-FINE-seg
- Benchmarks detallados: https://github.com/ArgoHA/D-FINE-seg/blob/main/docs/benchmarks.md#person-keypoints---coco-val2017
- Demos: https://dfine-seg.argoai.space
- Paper D-FINE-seg: https://arxiv.org/abs/2602.23043
- Paper D-FINE original: https://arxiv.org/abs/2410.13842
- Dataset COCO: https://cocodataset.org/
