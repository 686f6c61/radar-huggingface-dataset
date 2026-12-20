# dronefreak/kitti-yolo11x

## Resumen

`dronefreak/kitti-yolo11x` es un modelo de deteccion de objetos basado en YOLO11x de Ultralytics, afinado sobre el dataset KITTI (escenas de calle para conduccion autonoma). Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, que agrupa una familia de detectores YOLO entrenados con la misma receta sobre KITTI para permitir comparaciones homogeneas.

El modelo resuelve deteccion de objetos en imagenes de trafico con 8 clases (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van). Cuenta con 56.976.520 parametros (57,0 M) y un coste computacional de 784,0 B FLOPs a 1280 px. Su relevancia es practica: sirve como referencia reproducible de un detector grande (variante "x") dentro de un zoo de modelos donde tambien hay variantes mas pequenas (n, s, m) y de otras generaciones (YOLOv8, YOLOv9, YOLO26).

El resultado principal declarado por el autor es mAP@50 de 39,18 % y mAP@50-95 de 23,6 % en el split de validacion, valores que en el propio zoo quedan por debajo de variantes mas pequenas como YOLO11s (42,0 % / 25,1 %) o YOLOv8s (41,99 % / 25,2 %), lo que sugiere sobreajuste o infrautilizacion de la capacidad del modelo con solo 3.712 imagenes de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 56.976.520 (57,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (con restricciones adicionales por el dataset KITTI, CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors / PyTorch (`best.pt`, libreria `ultralytics`) |
| Coste computacional | 784,0 B FLOPs a 1280 px |
| Entrada | imagenes de ~1242x375 (relacion de aspecto nativa ~3,3:1) |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/KITTI (3.712 imagenes de train, 3.769 de validacion) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 en su variante "x" (la mayor de la familia), afinado sobre KITTI. No hay paper oficial de Ultralytics para YOLO11; la referencia arquitectonica citada por el autor es Khanam y Hussain (arXiv:2410.17725). La model card no detalla la composicion de capas, la funcion de perdida ni si se aplicaron tecnicas como decodificacion especulativa o attention lineal, por lo que esos detalles quedan como no disponibles.

El entrenamiento se realizo con Ultralytics sobre el split estandar de Chen et al. (2015) 3DOP: 3.712 imagenes de train y 3.769 de validacion, sin split de test oficial (KITTI no publica etiquetas de test). La receta fue de 100 epocas con parada temprana en la epoca 34, paciencia 20, batch 4, resolucion 1280 px, optimizador AdamW con lr 0.001 y semilla 0. La evaluacion se hizo con `val` de Ultralytics a 1280 px, confianza 0.001 e IoU 0.7; precision y recall se reportan en el punto de mejor F1.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en imagenes individuales y en video (la demo del autor usa secuencias de tracking de KITTI sin etiquetar).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(...)`.
- Compatible con el ecosistema de exportacion de Ultralytics (aunque la model card no documenta formatos exportados concretos).
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso, vision-lenguaje ni audio: es un detector puro.
- Capacidades multilingues: no aplica.

## Casos de uso

- Deteccion de vehiculos en imagenes de trafico: el modelo identifica coches con mAP@50 de 91,27 % y mAP@50-95 de 69,04 %, lo que lo hace util para conteo y localizacion de coches en escenas KITTI, aunque el resto de clases rinde mucho peor.
- Analisis de flujo peatonal y ciclista: detecta peatones (63,97 % mAP@50) y ciclistas (55,4 % mAP@50) en imagenes de calle, util para estudios de movilidad o prototipos de ADAS.
- Prototipado de sistemas ADAS en investigacion: sirve como linea base reproducible dentro del zoo de DetectionBench para comparar variantes YOLO bajo la misma receta y split.
- Procesado de video de camaras de trafico: al ser un detector de una etapa, puede ejecutarse sobre secuencias de video; el autor lo demuestra sobre secuencias de tracking de KITTI (0000-0028.mp4).
- Generacion de pseudoetiquetas para preentrenamiento: como detector afinado en KITTI, puede etiquetar imagenes de dominio similar antes de un afinado posterior con datos propios.
- Benchmarking de pipelines de deteccion: su model-index y los resultados por clase permiten validar implementaciones de evaluacion (mAP, precision, recall) frente a una referencia publica.
- Filtrado de imagenes con vehiculos grandes: la clase Truck obtiene 32,02 % mAP@50 y Van 39,06 % mAP@50, suficiente para tareas de cribado grueso en escenas de carretera.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI (1280 px, Ultralytics `val`, conf 0.001, IoU 0.7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 39,18 % |
| mAP@50-95 | 23,6 % |
| Precision (mejor F1) | 46,28 % |
| Recall (mejor F1) | 41,69 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 91,27 | 69,04 |
| Cyclist | 55,4 | 31,46 |
| Misc | 6,71 | 2,79 |
| Pedestrian | 63,97 | 28,97 |
| Person_sitting | 10,11 | 3,49 |
| Tram | 14,92 | 7,48 |
| Truck | 32,02 | 20,85 |
| Van | 39,06 | 24,75 |

Comparativa dentro del zoo KITTI del mismo autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| **YOLO11x (este modelo)** | **39,18** | **23,6** | **46,28** | **41,69** |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Con 57,0 M de parametros en FP32 los pesos ocupan unos 228 MB; en FP16 unos 114 MB. El coste de activaciones a 1280 px es el factor dominante.
- GPU recomendadas: no disponibles en la documentacion. Por tamano de modelo, una GPU consumer moderna (RTX 3060 12 GB o superior) deberia ser suficiente; no se aportan mediciones.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos, aunque no hay datos verificados.
- Opciones de despliegue: libreria `ultralytics` (documentada en la model card), con descarga via `huggingface_hub`. Otros formatos de exportacion (ONNX, TensorRT, OpenVINO) no estan documentados en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO11x (este modelo) | 57,0 M | 39,18 | 23,6 | AGPL-3.0 (+ KITTI CC BY-NC-SA 3.0) | Hugging Face, 148 descargas |
| YOLO11s (mismo zoo) | no disponible | 42,0 | 25,1 | AGPL-3.0 | mismo zoo DetectionBench |
| YOLOv8s (mismo zoo) | no disponible | 41,99 | 25,2 | AGPL-3.0 | mismo zoo DetectionBench |
| YOLO26x (mismo zoo) | no disponible | 43,73 | 25,96 | AGPL-3.0 | mismo zoo DetectionBench |

La comparativa relevante es dentro del propio zoo: todas las variantes comparten receta, split y evaluacion, y el YOLO11x queda por debajo de todas las variantes pequenas y medianas listadas, salvo YOLO11n. No se dispone de comparativas con detectores de otras familias (Faster R-CNN, DETR, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: AGPL-3.0 para el modelo, pero el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), lo que se extiende a cualquier modelo entrenado sobre el. El uso comercial no esta permitido sin atender a esa restriccion.
- Sin split de test oficial: KITTI no publica etiquetas de test, por lo que todas las metricas son sobre validacion (3.769 imagenes), que tambien se uso como senal de parada temprana; riesgo de sobreajuste a la validacion.
- Desequilibrio severo de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5 %) en 7.481 imagenes. Las metricas de clases raras (Misc 6,71 %, Person_sitting 10,11 %, Tram 14,92 %) son poco fiables.
- Relacion de aspecto inusual (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia lienzo en relleno, reduciendo la resolucion efectiva; el autor lo compensa parcialmente con 1280 px de entrada.
- Dataset pequeno para la dificultad: solo 3.712 imagenes de entrenamiento, lo que explica unos resultados absolutos bajos y el hecho de que la variante grande no supere a las pequenas.
- Riesgo de alucinacion: como detector, puede producir falsos positivos en clases poco representadas; la matriz de confusion normalizada esta incluida en el repo.
- La demo en video usa secuencias de tracking de KITTI sin etiquetas y las cajas mostradas son predicciones sin verificar contra ground truth.
- No hay informacion sobre sesgos, comportamiento fuera del dominio KITTI, ni sobre latencia en produccion.
- El modelo no tiene capacidades de lenguaje ni multilingues; no es aplicable a tareas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11x
- Dataset KITTI (dronefreak): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia arquitectonica YOLOv11: https://arxiv.org/abs/2410.17725
- Paper original KITTI: https://doi.org/10.1109/CVPR.2012.6248074
- Demo en video (assets del repo): https://huggingface.co/dronefreak/kitti-yolo11x/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolo11x/blob/main/confusion_matrix_normalized.png
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
