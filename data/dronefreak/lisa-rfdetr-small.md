# dronefreak/lisa-rfdetr-small

## Resumen

lisa-rfdetr-small es un modelo de deteccion de objetos especializado en semaforos, obtenido mediante fine-tuning del detector en tiempo real RF-DETR Small (Roboflow) sobre el conjunto de datos LISA Traffic Lights. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que permite comparar familias de detectores (RF-DETR, YOLOv8, YOLO11, YOLO26) sobre el mismo dataset.

El modelo resuelve el problema de detectar y clasificar semaforos en imagenes de conduccion (clases `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning`, `warningLeft`), un componente habitual en sistemas de asistencia a la conduccion (ADAS) y en vehiculos autonomos. Con 32,1 millones de parametros, alcanza 1,62 ms de latencia por imagen (615 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER y obtiene 32,7 % de mAP@50 en el split de test a 512 px.

Su relevancia actual reside en dos factores: RF-DETR es una arquitectura de deteccion transformer en tiempo real publicada en ICLR 2026 que compite directamente con la familia YOLO, y este fine-tuning demuestra que un detector transformer pequeno supera en precision a los YOLO26m/x de mayor tamano en la tarea concreta de semaforos. La licencia del modelo es Apache 2.0, pero el dataset de origen es CC BY-NC-SA 4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector transformer en tiempo real basado en DINOv2, sin NMS) |
| Parametros totales | 32,1 M |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 512 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (la model card solo menciona engine TensorRT bf16 para medir latencia) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | apache-2.0 (modelo); el dataset LISA Traffic Lights es CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors y checkpoint `.pth` (`checkpoint_best_total.pth`); tamano de repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Roboflow/rf-detr-small, un detector transformer en tiempo real de la familia RF-DETR (Real-Time Detection Transformer, presentado en ICLR 2026). RF-DETR combina un backbone de vision preentrenado con DINOv2 y un decoder transformer de deteccion al estilo DETR, con lo que se elimina la necesidad de NMS posterior al inferir y se obtiene una latencia muy baja por imagen. El modelo base se entrena de forma autosupervisada en imagen y luego se afina con el procedimiento de deteccion.

El fine-tuning sobre LISA Traffic Lights se realizo con la receta de DetectionBench: 500 epocas maximas con early stopping en la 105, patience de 100, batch de 6, imagenes a 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. No se documenta en la model card el numero de tokens/imagenes ni la composicion exacta del dataset, ni si hubo tecnicas de aumento de datos adicionales. La evaluacion se hizo en PyTorch (no sobre el engine bf16), con latencia medida en TensorRT bf16, batch 1, en una RTX 4070 SUPER y solo de la red (sin NMS).

## Capacidades

- Deteccion de objetos de la categoria semaforo en imagenes de trafico rodado, con siete clases: `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning`, `warningLeft`.
- Inferencia en tiempo real: 1,62 ms por imagen (615 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, sin postprocesado NMS.
- Salida de bounding boxes con puntuaciones de confianza; umbral configurable (`threshold=0.25` en el ejemplo de la model card).
- Integracion con la libreria Python `rfdetr` y descarga de pesos via `huggingface_hub`.
- No soporta tool calling, agentes, generacion de texto, vision general ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Sistemas de asistencia a la conduccion (ADAS) en vehiculos: el modelo identifica estado de semaforo (verde, rojo, amarillo, flechas) a 615 FPS, lo que permite integrarlo en el bucle de percepcion de un vehiculo con margen de sobra para tareas posteriores de fusion sensorial.
- Validacion de escenarios de simulacion: en pipelines de simulacion de conduccion autonoma se puede pasar cada frame renderizado por el modelo para comprobar que los semaforos sinteticos se detectan correctamente y detectar regresiones en el generador de escenarios.
- Etiquetado semi-automatico de nuevos datasets de semaforos: preanotar frames con el modelo y revisar manualmente las detecciones reduce el coste de anotacion; la clase `go`/`stop`/`warning` tiene mAP@50 de 64,36 %, 55,85 % y 53,43 % respectivamente, suficiente para preetiquetado de clases frecuentes.
- Analisis de video de trafico urbano: procesar secuencias de camaras fijas en intersecciones para medir tiempos de ciclo de semaforo y detectar incidencias, dado el bajo coste computacional por frame.
- Control de calidad de mapas y datos geoespaciales: cruzar detecciones de semaforos en imagenes de street view con inventarios de senalizacion vial para detectar semaforos ausentes o mal catalogados.
- Prototipado rapido en entornos de investigación: estudiantes e investigadores pueden reproducir la receta de DetectionBench con un modelo de 32,1 M de parametros que cabe en cualquier GPU consumer, y comparar resultados contra las referencias YOLO del zoo publicado por el autor.
- Integracion en sistemas de vision embebida con GPU moderada: al no necesitar NMS, el pipeline es mas sencillo que en detectores YOLO y la latencia de 1,62 ms deja margen para ejecutar otros modelos en paralelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de LISA Traffic Lights (512 px, Supervision mAP, medido en PyTorch; precision/recall al umbral de confianza que maximiza F1 con IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 | 32,7 % |
| mAP@50-95 | 15,11 % |
| Precision | 69,7 % |
| Recall | 53,9 % |
| Parametros | 32,1 M |
| FLOPs | no disponible |
| Latencia | 1,62 ms (615 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, red sola) |

Comparativa con el resto del zoo LISA Traffic Lights publicado por el autor (misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 33,01 | 14,12 | 69,37 | 58,28 | 2,21 |
| RF-DETR Small | 32,7 | 15,11 | 69,7 | 53,9 | 1,62 |
| YOLO26m | 29,08 | 13,68 | 43,79 | 29,71 | 1,73 |
| YOLO26x | 28,92 | 14,09 | 43,59 | 26,96 | 4,31 |
| RF-DETR Nano | 27,47 | 12,16 | 74,96 | 52,57 | 1,20 |
| YOLO26l | 27,28 | 13,54 | 41,42 | 27,99 | 2,23 |
| YOLO26s | 26,91 | 12,82 | 42,47 | 26,43 | 0,85 |
| YOLO11x | 26,4 | 13,09 | 53,98 | 24,38 | 4,32 |
| YOLOv8m | 25,07 | 11,91 | 38,16 | 25,15 | 1,93 |
| YOLO26n | 23,74 | 10,57 | 37,23 | 25,7 | 0,53 |

Nota: latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, red sola; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px. No se incluye NMS para YOLOv8 y YOLO11.

Resultados por clase de lisa-rfdetr-small:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| go | 64,36 | 33,02 |
| goForward | 0,0 | 0,0 |
| goLeft | 13,56 | 5,43 |
| stop | 55,85 | 22,82 |
| stopLeft | 12,11 | 5,52 |
| warning | 53,43 | 26,73 |
| warningLeft | 29,58 | 12,21 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 32,1 M de parametros y salida de deteccion a 512 px, cabe ampliamente en GPUs consumer (los pesos en el repo ocupan 0,3 GB).
- GPU recomendadas: RTX 4070 SUPER es la referencia del autor para medir latencia (1,62 ms por imagen en TensorRT bf16). Cualquier GPU NVIDIA con soporte de TensorRT o PyTorch moderno (RTX 30/40/50, A100, H100, L4, T4) es suficiente para este tamano de modelo.
- Cabe en cualquier GPU consumer, incluidas portatiles con al menos unos pocos GB de VRAM; tambien es viable en CPU para inferencia offline.
- Opciones de despliegue: biblioteca `rfdetr` (pipeline nativo en PyTorch), exportacion a TensorRT (el autor publica latencias con engine bf16), y en general cualquier runtime que soporte el modelo exportado; no se documentan pesos GGUF ni soporte para llama.cpp/Ollama.
- Latencia y throughput: 1,62 ms por frame (615 FPS) en RTX 4070 SUPER, batch 1, TensorRT bf16, red sola sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (LISA) | Latencia (ms) | Licencia del modelo | Disponibilidad |
|---|---|---|---|---|---|
| lisa-rfdetr-small (este modelo) | 32,1 M | 32,7 | 1,62 | Apache 2.0 (dataset CC BY-NC-SA 4.0) | Hugging Face, via rfdetr |
| lisa-rfdetr-medium (zoo DetectionBench) | no disponible | 33,01 | 2,21 | no disponible | Hugging Face (zoo del autor) |
| lisa-rfdetr-nano (zoo DetectionBench) | no disponible | 27,47 | 1,20 | no disponible | Hugging Face (zoo del autor) |
| YOLO26m (zoo DetectionBench) | no disponible | 29,08 | 1,73 | no disponible | zoo DetectionBench |
| YOLO26x (zoo DetectionBench) | no disponible | 28,92 | 4,31 | no disponible | zoo DetectionBench |
| RF-DETR Small base (Roboflow/rf-detr-small) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

En la comparativa del autor, lisa-rfdetr-small obtiene mejor mAP@50 que todos los YOLO del zoo (YOLO26m 29,08 %, YOLO26x 28,92 %) con una latencia inferior y sin NMS, y tiene el mejor mAP@50-95 de toda la tabla (15,11 %), por delante de RF-DETR Medium (14,12 %). RF-DETR Medium logra algo mas de mAP@50 (33,01 % frente a 32,7 %) y mas recall (58,28 % frente a 53,9 %) a costa de mayor latencia (2,21 ms frente a 1,62 ms). No se proporcionan datos de los parametros de los YOLO ni del modelo base Roboflow.

## Limitaciones y advertencias

- Licencia del dataset: LISA Traffic Lights es CC BY-NC-SA 4.0 (no comercial, share-alike). La model card advierte expresamente que esta licencia se aplica a cualquier modelo entrenado con el dataset, no solo a las imagenes originales, lo que condiciona el uso comercial del modelo pese a que la licencia del modelo sea Apache 2.0.
- Rendimiento “verificado” a la baja: las metricas del model-index aparecen como `verified: false`; no han sido auditadas por un tercero.
- Clases raras con rendimiento muy bajo: `goForward` tiene mAP@50 de 0,0 %, y `goLeft`, `stopLeft` y `warningLeft` estan entre 12,11 % y 29,58 %. La model card atribuye esto a que hay muchos menos ejemplos de entrenamiento de estas clases que de `go`, `stop` y `warning`.
- Posible fuga entre splits: el dataset esta compuesto por frames de video de dashcam, por lo que frames visualmente muy similares pueden caer en splits distintos; el rendimiento en escenas genuinamente nuevas puede diferir de las cifras reportadas.
- Dominio geografico y de condiciones restringido: entrenado y evaluado solo con secuencias de San Diego (Pacific Beach y La Jolla), de dia y de noche. No se ha probado la generalizacion a otro hardware de semaforos, otras configuraciones de carretera o diferentes camaras.
- Dificultad con semaforos pequenos y lejanos: la model card advierte sobre dificultades de deteccion de objetos pequenos a distancia.
- Precision/recall al umbral de F1: las cifras de precision y recall corresponden al punto de confianza que maximiza F1 con IoU 0,5; no son comparables directamente con otros modelos evaluados con convenciones distintas.
- No es un modelo multimodal: sin capacidades de texto, sin razonamiento, sin tool calling. No puede usarse para tareas fuera de deteccion de semaforos.
- Sin datos sobre sesgos, alucinacion (irrelevante en un detector), cuantizacion o comportamiento en produccion fuera de lo documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/lisa-rfdetr-small
- Dataset LISA Traffic Lights: https://huggingface.co/datasets/dronefreak/LISA-Traffic-Lights
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR: https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper LISA: Jensen et al., “Vision for looking at traffic lights: Issues, survey, and perspectives”, IEEE TITS, 2016, DOI 10.1109/TITS.2015.2509509
- Paper Philipsen et al., “Traffic light detection: A learning algorithm and evaluations on challenging dataset”, IEEE ITSC 2015
