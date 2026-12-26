# dronefreak/kitti-yolo26s

## Resumen

kitti-yolo26s es un modelo de deteccion de objetos en imagenes de escenas de calle, obtenido al afinar (fine-tuning) YOLO26s de Ultralytics sobre el conjunto de datos KITTI. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que estandariza receta de entrenamiento y evaluacion para comparar familias de detectores sobre el mismo split. El modelo resuelve la tarea de localizar y clasificar objetos propios de conduccion autonoma (coche, peaton, ciclista, furgoneta, camion, tranvia, persona sentada y miscelanea) en fotogramas de camara frontal.

Arquitectura YOLO26 de Ultralytics en variante «s» (small), con 9.992.040 parametros, 91,2 GFLOPs a 1280 px y una latencia de red de 2,65 ms (378 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. El modelo se distribuye en formato PyTorch (`best.pt`, safetensors segun los metadatos del Hub) y se integra mediante la libreria `ultralytics`.

Su relevancia actual es doble: por un lado, ofrece una linea base reproducible y ligera para deteccion en KITTI con metricas publicas (mAP@50 de 41,79 % y mAP@50-95 de 26,54 % en el split de validacion); por otro, la model card documenta de forma explicita las limitaciones del conjunto (desequilibrio de clases extremo, relacion de aspecto inusual y licencia no comercial), lo que facilita evaluar su idoneidad antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector denso de una etapa; variante small («s») |
| Parametros totales | 9.992.040 (~10,0 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada de referencia 1280 px |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la model card reporta inferencia en PyTorch y motor TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 (y, segun la model card, el conjunto KITTI es CC BY-NC-SA 3.0, lo que afecta al modelo entrenado sobre el) |
| Formato de pesos | PyTorch (`best.pt`, safetensors en metadatos del Hub) |

## Arquitectura y entrenamiento

kitti-yolo26s parte de los pesos preentrenados de Ultralytics/YOLO26 en su variante small y se afina sobre el conjunto KITTI (split train de 3.712 imagenes y valid de 3.769, siguiendo la particion estandar 3DOP de Chen et al. 2015). El entrenamiento se realizo con la receta de DetectionBench: 100 epocas con parada anticipada en la epoca 75 (paciencia 20), batch automatico, resolucion de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. Se trata de un detector de una etapa con 8 clases y 91,2 GFLOPs a 1280 px; la model card no detalla innovaciones internas de la arquitectura YOLO26 (por ejemplo, si emplea decodificacion con asignacion sin NMS o attention lineal), aunque si indica que la inferencia en TensorRT no requiere NMS.

El ajuste se limita a 3.712 imagenes, lo que la propia model card senala como una cantidad baja para la dificultad de la tarea, y sugiere que las puntuaciones absolutas obtenidas deben interpretarse en ese contexto. La evaluacion se realizo con la utilidad `val` de Ultralytics (confianza 0,001, IoU 0,7), con precision y recall medidos en la confianza de mejor F1; la latencia se midio con TensorRT bf16 en lote 1 sobre una RTX 4070 SUPER y solo sobre la red (sin NMS). La precision fue medida en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes RGB de escenas de calle, en 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en tiempo real: 2,65 ms por imagen (378 FPS) en TensorRT bf16 sobre RTX 4070 SUPER a 1280 px, sin paso NMS.
- Integracion directa con la libreria `ultralytics` (carga via `hf_hub_download` y llamada a `model.predict`), con salidas visualizables y evaluables con las utilidades estandar de Ultralytics.
- Exportacion a motores optimizados: la model card reporta ejecucion en TensorRT bf16; no se documentan otras conversiones en la informacion disponible.
- Evaluacion reproducible en el split de validacion con el mismo protocolo que el resto del zoo de DetectionBench.
- Capacidades linguisticas, tool calling, agentes, razonamiento o modalidades adicionales (audio, video nativo): no disponibles, al ser un detector de imagenes.

## Casos de uso

- Prototipado de sistemas ADAS: el modelo localiza coches, peatones y ciclistas en fotogramas de camara frontal con un coste de 2,65 ms por imagen, lo que permite validar pipelines de percepcion en tiempo real sobre una GPU de gama de consumo.
- Linea base academica para investigacion en deteccion sobre KITTI: al compartir receta y split con el resto del zoo de DetectionBench, sirve como referencia cuantitativa contra la que medir mejoras en arquitectura o entrenamiento.
- Seleccion de arquitectura por presupuesto de computo: sus 10 M de parametros y 91,2 GFLOPs a 1280 px lo hacen adecuado para comparar el compromiso precision/latencia frente a variantes YOLO26n, YOLO26m, YOLO26x, YOLO11 o YOLOv8 antes de fijar un modelo definitivo.
- Etiquetado asistido y preanotacion de nuevas secuencias de calle: las predicciones del modelo (con umbral de confianza como `conf=0.25`) pueden servir de borradores para revisar manualmente y acelerar la creacion de anotaciones en un entorno de investigacion no comercial.
- Validacion de infraestructura de despliegue: su formato PyTorch y su compatibilidad con TensorRT permiten probar cadenas de exportacion, cuantizacion o benchmarking en GPU antes de llevar a produccion un detector mayor.
- Inteligencia de escena en datos ya grabados: al procesar secuencias de camara a 378 FPS de red, es viable analizar grandes volumenes de imagenes de trazado urbano (por ejemplo, conteo de vehiculos o presencia de peatones) en tareas de analisis retrospectivo dentro de los limites de la licencia.
- Deteccion de clases poco frecuentes en escenas complejas (camiones, furgonetas, tranvias): aunque con rendimiento modesto, permite explorar umbrales y estrategias de posprocesado sobre esas categorias en conjuntos con desequilibrio de clases como KITTI.

## Benchmarks y rendimiento

Resultados declarados por el autor (mAP en porcentaje, split de validacion a 1280 px, `val` de Ultralytics con confianza 0,001 e IoU 0,7; precision y recall en la confianza de mejor F1). No estan verificados de forma independiente:

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 41,79 |
| mAP@50-95 | 26,54 |
| Precision | 59,64 |
| Recall | 42,42 |

Comparativa con el resto del zoo de modelos KITTI de DetectionBench (misma receta y split; latencia TensorRT bf16 en lote 1 sobre RTX 4070 SUPER, 1280 px, solo red; para YOLOv8, YOLOv9 y YOLO11 no se incluye NMS):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| **YOLO26s (este modelo)** | **41,79** | **26,54** | **59,64** | **42,42** | **2,65** |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase del modelo:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| Car | 90,20 | 69,77 |
| Cyclist | 55,62 | 33,82 |
| Misc | 9,01 | 4,73 |
| Pedestrian | 64,26 | 30,33 |
| Person_sitting | 19,16 | 7,62 |
| Tram | 18,95 | 11,46 |
| Truck | 39,14 | 27,71 |
| Van | 37,99 | 26,86 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con ~10 M de parametros, el modelo es muy pequeno y cabe holgadamente en cualquier GPU de consumo, aunque no se publican cifras de consumo de memoria.
- Latencia de referencia del autor: 2,65 ms por imagen (378 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, 1280 px, red solamente sin NMS. La precision se midio en PyTorch, no sobre el motor bf16.
- Latencia comparada en el mismo entorno: YOLO26n 1,35 ms, YOLOv8n 1,18 ms, YOLO11n 1,29 ms, YOLO26m 6,33 ms, YOLO26x 16,35 ms.
- GPU recomendadas: no se enumeran en la informacion; el entorno de medida es una RTX 4070 SUPER. Es de esperar compatibilidad con GPUs NVIDIA con soporte TensorRT; no hay datos para A100, H100 u otras.
- Opciones de despliegue: carga directa con la libreria `ultralytics` (PyTorch) y ejecucion como motor TensorRT bf16 segun la model card. No se mencionan vLLM, llama.cpp, Ollama hex o TGI, que no corresponden a un modelo de deteccion.
- Throughput estimado: 378 FPS por GPU (lote 1) en el entorno de referencia.

## Comparativa con modelos similares

Comparacion dentro del zoo de DetectionBench sobre KITTI (mismos datos, receta y evaluacion):

| Modelo | Parametros | Contexto / resolucion | mAP@50 (%) | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26s (este modelo) | 10,0 M | 1280 px | 41,79 | 26,54 | AGPL-3.0 (KITTI: CC BY-NC-SA 3.0) | Hugging Face |
| YOLO26n | no disponible | 1280 px | 42,54 | 25,43 | AGPL-3.0 (KITTI: CC BY-NC-SA 3.0) | zoo de DetectionBench |
| YOLO26m | no disponible | 1280 px | 41,91 | 25,78 | AGPL-3.0 (KITTI: CC BY-NC-SA 3.0) | zoo de DetectionBench |
| YOLO11s | no disponible | 1280 px | 42,00 | 25,10 | AGPL-3.0 (KITTI: CC BY-NC-SA 3.0) | zoo de DetectionBench |
| YOLOv8s | no disponible | 1280 px | 41,99 | 25,20 | AGPL-3.0 (KITTI: CC BY-NC-SA 3.0) | zoo de DetectionBench |

YOLO26s se distingue por obtener el mejor mAP@50-95 del zoo (26,54 %) con una latencia de 2,65 ms, aunque su mAP@50 queda por debajo de YOLO26n, YOLO26x y YOLO11s. YOLO26n es mas rapido (1,35 ms) pero pierde 1,11 puntos de mAP@50-95; YOLO26x lidera en mAP@50 (43,73 %) a costa de 16,35 ms por imagen. Datos de parametros de los modelos comparados: no disponibles.

## Limitaciones y advertencias

- Licencia no comercial por herencia del conjunto: KITTI es CC BY-NC-SA 3.0 (no comercial y share-alike) y, segun la propia model card, eso afecta a cualquier modelo entrenado con el, no solo a las imagenes. El uso comercial de este modelo, por tanto, esta restringido, ademas de la licencia AGPL-3.0 del codigo y pesos de Ultralytics.
- Sin etiquetas oficiales de test: KITTI no ha publicado ground truth del conjunto de test; todas las metricas corresponden al split de validacion (3.769 imagenes), que tambien se uso como senal de parada anticipada.
- Desequilibrio de clases severo: `Car` representa el 70,8 % de las cajas, mientras que `Person_sitting` solo tiene 222 instancias (0,5 %) en 7.481 imagenes; su mAP@50-95 de 7,62 % se mide sobre muy pocos ejemplos y debe interpretarse con cautela. `Misc` (4,73 %), `Tram` (11,46 %) y `Person_sitting` muestran rendimientos muy bajos.
- Relacion de aspecto inusual: los fotogramas son de aproximadamente 1242x375 (~3,3:1), por lo que el redimensionado cuadrado desperdicia la mayor parte del lienzo en relleno; la resolucion de 1280 px compensa solo parcialmente la perdida de resolucion efectiva.
- Conjunto de entrenamiento pequeno: 3.712 imagenes para una tarea exigente, lo que explica puntuaciones absolutas moderadas y un riesgo de sobreajuste a las condiciones de KITTI (camara, iluminacion, localizacion geografica).
- Discrepancia de evaluacion: la precision declarada se midio en PyTorch y no sobre el motor TensorRT bf16 en el que se midio la latencia, por lo que el rendimiento exacto puede variar al desplegar.
- Riesgo de deteccion erronea y omision: el recall de 42,42 % implica que mas de la mitad de los objetos anotados no se recuperan con la configuracion reportada; requiere ajustar umbral de confianza y validar en datos propios antes de cualquier uso critico.
- Sesgos de dominio: el modelo hereda los sesgos del conjunto KITTI (escenas urbanas de una unica región, camaras de un fabricante concreto) y no se ha evaluado en otras condiciones meteorologicas, nocturnas o de trafico.
- La demo en video emplea secuencias de tracking de KITTI sin etiquetas y muestra predicciones brutas del modelo, no comprobadas contra ground truth.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26s
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de referencia del conjunto KITTI: Geiger, Lenz y Urtasun, «Are we ready for autonomous driving? The KITTI vision benchmark suite», CVPR 2012, doi 10.1109/CVPR.2012.6248074
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
