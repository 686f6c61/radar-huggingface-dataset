# dronefreak/bdd100k-yolo11n

## Resumen

`dronefreak/bdd100k-yolo11n` es un modelo de deteccion de objetos en imagenes basado en la arquitectura YOLO11 en su variante nano (Ultralytics), afinado sobre el dataset BDD100K de conduccion autonoma. Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, una receta comun de entrenamiento y evaluacion para comparar familias de detectores sobre el mismo conjunto de datos.

El modelo resuelve la tarea de deteccion 2D de 10 clases propias de escenas de trafico: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Con 2.607.166 parametros (2,6 M) y un coste de 14,8 GFLOPs a 960 px, esta pensado para entornos con recursos muy limitados, como sistemas embebidos o vehiculos con computo restringido.

Su relevancia actual es doble: por un lado, ofrece una linea base reproducible y ligera para deteccion en escenas de conduccion; por otro, forma parte de un zoo comparativo (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) evaluado con el mismo protocolo, lo que permite situar su rendimiento frente a alternativas de distinto tamano. La licencia del codigo es AGPL-3.0 y los datos de BDD100K restringen la redistribucion a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de una etapa tipo CNN, variante nano (n) |
| Parametros totales | 2.607.166 (2,6 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato PyTorch `best.pt`; cuantizacion a INT8/FP16 no documentada por el autor) |
| Idiomas soportados | no disponibles (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 (codigo/modelo); datos BDD100K con licencia no comercial |
| Formato de pesos | PyTorch (`best.pt`), safetensors en el Hub |
| Libreria | Ultralytics |
| Tarea (pipeline) | object-detection |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | dronefreak/BDD100K |
| FLOPs | 14,8 GFLOPs a 960 px |
| Resolucion de entrenamiento/evaluacion | 960 px |

## Arquitectura y entrenamiento

YOLO11 es un detector de objetos de una sola etapa con backbone y cuello convolucionales y una cabeza de prediccion densa, en la linea de las generaciones anteriores de YOLO de Ultralytics. La variante `n` (nano) es la mas pequena de la familia, con 2,6 M de parametros y 14,8 GFLOPs a 960 px, lo que la situa en el rango de modelos desplegables en dispositivos de borde.

El ajuste fino se realizo con la receta de DetectionBench sobre BDD100K: 50 epocas, paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se hace con el comando `val` de Ultralytics a 960 px, con confianza 0,001 e IoU 0,7; precision y recall se reportan en la confianza de mejor F1. El autor advierte que el split llamado `test` corresponde en realidad al conjunto de validacion oficial de BDD100K (10.000 imagenes) mas un 15% reservado del train oficial, porque el test oficial no tiene etiquetas publicas. No se documenta en la informacion disponible el uso de tecnicas como RLHF, DPO o aumento de datos especifico.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion para 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (`model.predict`), con umbral de confianza configurable.
- Salida de cajas delimitadoras con clase y puntuacion de confianza; no incluye segmentacion, profundidad ni etiquetas de carril o area transitable.
- Modelo muy ligero (2,6 M de parametros) apto para ejecucion en CPU y GPU de gama baja.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video nativo (el video se procesa fotograma a fotograma).
- No se documenta soporte multilingue ni modos especiales como thinking.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas de asistencia a la conduccion (ADAS) embarcados: el modelo cabe en hardware de bajo consumo gracias a sus 2,6 M de parametros y 14,8 GFLOPs, y puede ejecutarse en tiempo real sobre fotogramas de camara.
- Analisis de trafico en camaras urbanas: permite contar coches, autobuses y camiones en grabaciones de carretera con coste computacional minimo, util para estudios de movilidad o auditorias de aforo.
- Prototipado rapido de pipelines de vision en investigacion: al estar integrado en Ultralytics y publicarse en el Hub, se carga con `hf_hub_download` y `YOLO(...)` en pocas lineas para experimentos comparativos dentro de DetectionBench.
- Deteccion de senales y semaforos en escenas de conduccion: las clases `traffic sign` (mAP@50 de 67,19) y `traffic light` (64,21) tienen resultados razonables, utiles para preetiquetado de datasets o sistemas de inventario de senalizacion.
- Generacion de etiquetas preliminares (auto-labeling) para entrenar modelos mayores: el modelo nano puede proponer cajas sobre imagenes nuevas y un revisor humano o un modelo mas grande las refina, reduciendo el coste de anotacion.
- Educacion y demostraciones de deteccion de objetos: su tamano reducido permite ejecutarlo en portatiles sin GPU y mostrar el flujo completo de inferencia con `results[0].show()`.
- Benchmarking de familias de detectores: el zoo de BDD100K del autor permite comparar YOLO11n con YOLOv8n, YOLOv10n, YOLO26n, YOLOv9t y RF-DETR Nano bajo el mismo protocolo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` (validacion oficial de BDD100K + 15% del train), a 960 px, `val` de Ultralytics con conf 0,001 e IoU 0,7. Precision y recall en la confianza de mejor F1. Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 51,63 |
| mAP@50-95 | 29,06 |
| Precision | 71,68 |
| Recall | 46,34 |
| Parametros | 2,6 M |
| FLOPs | 14,8 GFLOPs a 960 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 60,53 | 30,32 |
| rider | 40,86 | 20,37 |
| car | 79,28 | 49,08 |
| truck | 61,50 | 44,39 |
| bus | 59,73 | 46,07 |
| train | 0,00 | 0,00 |
| motor | 41,01 | 19,35 |
| bike | 42,01 | 20,75 |
| traffic light | 64,21 | 24,62 |
| traffic sign | 67,19 | 35,70 |

Comparativa dentro del zoo BDD100K del autor (mismo protocolo):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n (este modelo) | 51,63 | 29,06 | 71,68 | 46,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; por el tamano del modelo (2,6 M de parametros, 14,8 GFLOPs a 960 px) es del orden de pocos cientos de MB en FP32 y menos en FP16, aunque el consumo real depende del backend y del batch.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo esta pensado para GPU de gama baja o incluso CPU. No se documentan pruebas con A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer actual (por ejemplo, RTX 3050 o superiores) e incluso en CPU, dado su tamano nano.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics (no documentadas en la model card, pero estandar en la libreria); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n (este modelo) | 2,6 M | no aplica | 51,63 | AGPL-3.0; datos no comerciales | Hugging Face (dronefreak) |
| YOLOv8n | no disponible | no aplica | 51,67 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLOv10n | no disponible | no aplica | 51,95 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLO26n | no disponible | no aplica | 52,25 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| RF-DETR Nano | no disponible | no aplica | 56,90 | no disponible en la informacion | Hugging Face / Roboflow |

Dentro de la familia nano, YOLO11n se situa en el mismo rango que YOLOv8n, YOLOv10n y YOLO26n (diferencias de menos de 0,7 puntos de mAP@50), mientras que RF-DETR Nano obtiene un mAP@50 mas alto (56,90) a costa de un recall y precision tambien superiores, pero con un coste computacional no detallado en la informacion disponible. Frente a variantes `s` y `m` de la misma familia, la brecha es de unos 6 puntos de mAP@50 respecto a YOLO11s y unos 9,5 respecto a YOLO11m.

## Limitaciones y advertencias

- El split llamado `test` no es el test oficial de BDD100K (sin etiquetas publicas), sino la validacion oficial mas un 15% del train; los resultados no son comparables con el leaderboard oficial del dataset.
- Fuerte desequilibrio de clases: `car` (55,4% de las cajas), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan el dataset, mientras que `rider` (0,4%), `motor` (0,2%) y sobre todo `train` (unos 150 cajas en todo el dataset) son raros; el resultado de `train` es 0,0 de mAP y su medida es practicamente ruido.
- Objetos pequenos: la mediana de las cajas cubre solo el 0,09% del fotograma de 1280x720, y semaforos y senales son las clases mas dificiles (medianas de unos 16 px y 21 px a resolucion nativa), por lo que su rendimiento depende mucho de la resolucion de entrada.
- Solo etiquetas de deteccion: se descartan las anotaciones de marcas viales y area transitable de BDD100K; el modelo cubre solo deteccion 2D de objetos.
- Condiciones no desglosadas: los resultados se agregan sobre clima, hora del dia y escenas sin separar; la generalizacion fuera de escenas viales de EE. UU. no esta probada.
- Licencia de datos no comercial: la licencia de BDD100K permite redistribucion con fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley. El codigo/modelo esta bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red.
- Las etiquetas de BDD100K corresponden a la version de 2018, no a la publicacion de 2020, y provienen de un espejo de Kaggle en dos saltos; el autor no pudo localizar ni verificar una version posterior de etiquetas.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en clases raras y objetos pequenos; el recall global (46,34) es bajo, por lo que no es adecuado para aplicaciones de seguridad critica sin umbrales y validacion adicionales.
- Los resultados de benchmarks estan marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11n
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
- Articulo de BDD100K (Yu et al., CVPR 2020): https://arxiv.org/abs/1805.04687 (referencia citada en la model card)
- arXiv 2410.17725 (tag de la model card): https://arxiv.org/abs/2410.17725
- Demo banner del modelo: https://huggingface.co/dronefreak/bdd100k-yolo11n/resolve/main/assets/demo_banner.mp4
