# dronefreak/visdrone-rfdetr-medium

## Resumen

dronefreak/visdrone-rfdetr-medium es un modelo de deteccion de objetos en imagenes aereas, resultado de afinar (fine-tuning) el detector en tiempo real RF-DETR Medium de Roboflow sobre el conjunto de datos VisDrone-DET. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, que agrupa una zoo de modelos de deteccion evaluados con una receta y una metodologia comunes. El modelo resuelve el problema de detectar objetos pequenos y densos capturados desde dron (vehiculos, peatones, ciclistas, motos, autobuses y clases similares) en imagenes de resolucion 640 px.

Arquitectura de tipo detection transformer (DETR) con backbone derivado de DINOv2, 33,7 millones de parametros y un regimen de inferencia sin NMS. Sobre el split de test de VisDrone-DET alcanza 39,62 % de mAP@50, 21,99 % de mAP@50-95, 70,62 % de precision y 46,76 % de recall, con una latencia de 2,42 ms (413 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque demuestra que un detector transformer pequeno y sin post-procesado NMS puede competir en precision con detectores YOLO de la misma gama (precisión 70,62 % frente a 52-60 % de los YOLO medios) en escenarios de teledeteccion con objetos muy pequenos, aunque con un recall y un mAP global inferiores a los YOLO medios mas pesados y con una advertencia de licencia importante por el dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer (RF-DETR Medium, familia DETR con backbone DINOv2); sin NMS en inferencia |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de inferencia a 640 px) |
| Tipos de cuantizacion | no disponible (el autor reporta evaluacion con motor TensorRT en bf16; no se listan GGUF ni INT8) |
| Idiomas soportados | no disponible (modelo de deteccion de imagenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 (atencion: el dataset VisDrone-DET es CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors en el repo; el ejemplo de uso descarga `checkpoint_best_total.pth` (PyTorch) |
| FLOPs | no disponible |
| Tamano del repositorio | 0,4 GB |
| Libreria | rfdetr |
| Tarea / pipeline | object-detection |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET (VisDrone-DET) |
| Modelo base | Roboflow/rf-detr-medium |

## Arquitectura y entrenamiento

RF-DETR es un detection transformer en tiempo real desarrollado por Roboflow, presentado en ICLR 2026 (arXiv:2511.09554). La arquitectura sigue la familia DETR: un backbone visual con representaciones auto-supervisadas derivadas de DINOv2 (arXiv:2304.07193) alimenta un decoder transformer que predice las cajas y las clases directamente, de modo que la inferencia no requiere NMS. Esta variante medium tiene 33,7 millones de parametros y opera a 640 px de resolucion de entrada.

El ajuste fino sobre VisDrone-DET se realizo con DetectionBench, la receta del autor, durante 100 epocas con parada temprana en la epoca 48, paciencia de 20 epocas, batch 12, resolucion de 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto de datos VisDrone-DET esta dominado por objetos pequenos capturados desde altitud: una media de aproximadamente 53 cajas anotadas por imagen, con cerca del 69 % de las cajas ocupando menos del 0,1 % del area de la imagen. La distribucion de clases esta fuertemente desbalanceada: `car` (42,21 %) y `pedestrian` (23,12 %) suman dos tercios de las cajas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras y `others` no tiene ninguna instancia en el split de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron en 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor (mas la clase `others`, inutilizable en la practica).
- Deteccion de objetos muy pequenos (la mayoria de cajas por debajo del 0,1 % del area de la imagen) y de escenas de alta densidad (unas 53 cajas por imagen de media).
- Inferencia sin NMS, con predicciones directas del decoder transformer.
- Ejecucion en regimen de tiempo real: 2,42 ms por imagen (413 FPS) con TensorRT bf16, batch 1, solo red.
- Ejecucion en bf16 y en PyTorch (la precision se midio en PyTorch; la latencia, sobre motor TensorRT bf16).
- API de inferencia sencilla mediante `model.predict("image.jpg", threshold=0.25)` con la libreria `rfdetr`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de cajas delimitadoras.

## Casos de uso

- Deteccion de vehiculos y peatones en imagenes de dron para vigilancia de trafico: el modelo esta afinado especificamente sobre VisDrone-DET, con las clases car, bus, van, truck y pedestrian, y su ventana de 640 px y su deteccion de objetos pequenos encajan con capturas desde altitud.
- Procesamiento en tiempo real a bordo o en servidor: con 413 FPS en TensorRT bf16 sobre una RTX 4070 SUPER y sin NMS, puede encajarse en un pipeline de video donde cada fotograma se procesa en milisegundos.
- Aforo y conteo de personas en zonas de aglomeracion: las clases pedestrian y people permiten estimar densidad humana en planos aereos; conviene ajustar el umbral de confianza porque el recall del modelo se queda en 46,76 % y los objetos muy pequenos pueden escaparse.
- Gestion de flotas y logistica: la clase truck y van con mAP@50 de 50,0 % y 42,95 % respectivamente lo hace util para localizar camiones y furgonetas en aparcamientos, poligonos y puertos.
- Analisis de movilidad ciclista y de motos: las clases bicycle, tricycle, awning-tricycle y motor existen en el modelo, pero con rendimiento bajo (mAP@50 entre 18,6 % y 37,89 %), por lo que solo es recomendable para estimaciones gruesas o como etapa inicial de un pipeline con refinamiento posterior.
- Baseline de investigacion en teledeteccion: el autor publica la receta y las metricas de toda la zoo de DetectionBench sobre VisDrone-DET, de modo que este checkpoint sirve como referencia reproducible (semilla 42, mismas epocas y evaluacion) para comparar nuevos detectores.
- Catalogacion automatica de inventarios urbanos en ortofotografias: la clase car (75,62 % mAP@50, 46,26 % mAP@50-95) es la mas solida del modelo, por lo que se puede usar para conteo de aparcamientos o deteccion de bloques de vehiculos en imagenes aereas de alta resolucion.
- Integracion en pipelines de vision existentes: el modelo se carga con la libreria `rfdetr` y un `checkpoint_best_total.pth` descargado de Hugging Face, por lo que puede insertarse como paso de deteccion en sistemas de analisis de imagen ya montados en PyTorch.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de VisDrone-DET a 640 px, evaluados con la metrica mAP de Supervision. Precision y recall se miden con la confianza que maximiza F1 (IoU 0,5). Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS.

| Metrica | Valor |
|---|---|
| mAP@50 | 39,62 % |
| mAP@50-95 | 21,99 % |
| Precision | 70,62 % |
| Recall | 46,76 % |
| Parametros | 33,7 M |
| Latencia | 2,42 ms (413 FPS) |

Comparativa de la zoo del autor en VisDrone-DET (latencia: TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 1280 px y RF-DETR a 640 px; NMS de YOLOv8, YOLOv9 y YOLO11 no incluido; guion = no medido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | – |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | – |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| **RF-DETR Medium** | **39,62** | **21,99** | **70,62** | **46,76** | **2,42** |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase de este modelo (test split):

| Clase | mAP@50 | mAP@50-95 |
| --- | ---: | ---: |
| pedestrian | 31,03 | 12,36 |
| people | 25,29 | 9,08 |
| bicycle | 18,60 | 7,41 |
| car | 75,62 | 46,26 |
| van | 42,95 | 26,97 |
| truck | 50,00 | 32,35 |
| tricycle | 27,39 | 13,83 |
| awning-tricycle | 23,19 | 13,06 |
| bus | 64,29 | 43,83 |
| motor | 37,89 | 14,70 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- El autor no publica cifras de VRAM; con 33,7 M de parametros (aproximadamente 135 MB en fp32 y 67 MB en bf16) y un repositorio de 0,4 GB, la huella de inferencia es muy reducida y no se infiere tamano de pesos ni VRAM a partir del recuento de parametros no verificado, segun la nota del autor.
- GPU de referencia de las mediciones: RTX 4070 SUPER con TensorRT bf16, batch 1, 2,42 ms por imagen (413 FPS).
- Cabe en GPU de consumo; las metricas oficiales se tomaron en una RTX 4070 SUPER; el autor no publica latencias para A100, H100, RTX 4090 ni para GPUs integradas.
- Opciones de despliegue confirmadas: PyTorch con la libreria `rfdetr` (peso `checkpoint_best_total.pth`) y motor TensorRT en bf16 para la latencia reportada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de imagenes.
- Latencia y throughput: 2,42 ms y 413 FPS en TensorRT bf16, batch 1, solo red (sin NMS, que no es necesario). No se publican cifras de latencia en PyTorch ni el rendimiento con batching.
- Precision y recall se midieron en PyTorch; la latencia se midio sobre el motor bf16, no sobre PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50 (VisDrone-DET) | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| RF-DETR Medium (este) | 33,7 M | 640 px | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 | apache-2.0 |
| RF-DETR Small | no disponible | 640 px | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 | apache-2.0 (base Roboflow) |
| RF-DETR Nano | no disponible | 640 px | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 | apache-2.0 (base Roboflow) |
| YOLO11m | no disponible | 1280 px | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 | no disponible en la informacion |
| YOLO26m | no disponible | 1280 px | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 | no disponible en la informacion |
| YOLOv8n | no disponible | 1280 px | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 | no disponible en la informacion |

Cualitativamente, la familia RF-DETR obtiene la mayor precision de la tabla (70,62 % frente a 51-60 % de los YOLO) y latencias muy bajas sin NMS, pero su mAP global queda por debajo de los YOLO medios (YOLO26m: 49,11 mAP@50; YOLO11m: 48,03) y su recall (46,76 %) es inferior al de YOLO26m (49,76 %). Los YOLO se evaluaron a 1280 px y los RF-DETR a 640 px, y el NMS de YOLOv8, YOLOv9 y YOLO11 no se incluyo en la latencia, por lo que la comparacion de velocidad no es homogenea. Los parametros y licencias de los YOLO no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia del dataset: los autores originales de VisDrone licencian el conjunto como CC BY-NC-SA 3.0 (uso no comercial, solo investigacion), y el autor advierte de que esto aplica a cualquier modelo entrenado con el, no solo a las imagenes originales. Aunque el repositorio declare apache-2.0, el uso comercial del modelo esta comprometido por la licencia del dato de entrenamiento y debe revisarse legalmente antes de produccion.
- Desbalance de clases severo: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas; `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras y su rendimiento es bajo (mAP@50 de 23,19 % y 27,39 %).
- La clase `others` tiene cero instancias anotadas en el split de entrenamiento y siempre devuelve 0 AP; es inutilizable.
- Recall limitado (46,76 %): se pierde mas de la mitad de los objetos reales al umbral de mejor F1, un problema serio en aplicaciones de vigilancia o conteo.
- Objetos extremadamente pequenos: el 69 % de las cajas ocupa menos del 0,1 % del area de la imagen; el modelo rinde mejor en objetos grandes (car 75,62 mAP@50, bus 64,29) que en pequenos (pedestrian 31,03, people 25,29).
- Dominio restringido: solo detecta las 10 clases de VisDrone en imagenes aereas; no es un detector generalista y no se ha evaluado en imagenes terrestres o de otro dominio.
- Riesgo de alucinacion en el sentido de falsos positivos: no se publican curvas de precision-recall ni tasas de falsos positivos por clase, y la precision global de 70,62 % deja un 29,38 % de detecciones positivas que no coinciden con la anotacion.
- Desajuste de evaluacion: la precision se midio en PyTorch y la latencia sobre motor TensorRT bf16, no sobre el mismo backend; conviene revalidar metricas tras la conversion.
- Metrica del autor no verificada: los resultados del model-index tienen `verified: false` y son los declarados por el autor, no auditados de forma independiente.
- Reproducibilidad: las metricas de la zoo comparan YOLO a 1280 px con RF-DETR a 640 px y sin NMS en YOLO, por lo que no son directamente equiparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-medium
- Repositorio DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper VisDrone (Vision meets drones): https://arxiv.org/abs/1804.07437
- Demo banner (video y poster): https://huggingface.co/dronefreak/visdrone-rfdetr-medium/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/visdrone-rfdetr-medium/resolve/main/assets/demo_banner_poster.jpg
