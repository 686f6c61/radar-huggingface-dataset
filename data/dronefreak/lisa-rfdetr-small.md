# dronefreak/lisa-rfdetr-small

## Resumen

`dronefreak/lisa-rfdetr-small` es un modelo de deteccion de objetos especializado en semaforos de trafico, obtenido mediante ajuste fino de RF-DETR Small (de Roboflow) sobre el conjunto de datos LISA Traffic Lights. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que agrupa recetas de entrenamiento y evaluacion homogeneas para comparar familias de detectores sobre un mismo dataset.

El modelo resuelve la deteccion y clasificacion de senales luminosas de trafico en imagenes y fotogramas de video de conduccion urbana, un componente clave para sistemas avanzados de asistencia a la conduccion (ADAS) y vehiculos autonomos. Con 32,1 millones de parametros, alcanza un mAP@50 de 32,7 y un mAP@50-95 de 15,11 en el split de test a 512 px, con una latencia anunciada de 1,62 ms (615 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia actual radica en que RF-DETR es una arquitectura de deteccion basada en transformer con decodificacion end-to-end (sin NMS), que compite con las familias YOLO en precision y velocidad. Este chequeo publica una receta reproducible y una comparativa directa frente a YOLOv8, YOLO11 y YOLO26 en el mismo dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (Real-Time Detection Transformer), basada en backbone DINOv2 con decodificador transformer |
| Parametros totales | 32,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | bf16 (motor TensorRT reportado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de vision; las clases son identificadores en ingles: go, stop, warning, etc.) |
| Licencia | apache-2.0 (con advertencia: el dataset LISA es CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors en el repo; checkpoint `checkpoint_best_total.pth` para la carga con la libreria `rfdetr` |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-small`, un detector basado en transformer (DETR-like) con backbone DINOv2 y decodificacion end-to-end, por lo que no requiere supresion de no maximos (NMS) en la inferencia. El ajuste fino se realizo con la receta de DetectionBench sobre el dataset LISA Traffic Lights, con 500 epocas planificadas (detenido en la epoca 106 por paciencia de 100), batch de 6, resolucion de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42.

Las clases detectadas son siete: `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning` y `warningLeft`. La evaluacion se realiza a 512 px con la metrica mAP de la libreria Supervision; precision y recall se reportan en el umbral de confianza que maximiza F1 con IoU 0,5. No se documenta uso de RLHF ni tecnicas de alineacion, al tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes y fotogramas de video, en pipeline `object-detection`.
- Clasificacion de semaforos en siete categorias: `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning`, `warningLeft`.
- Inferencia end-to-end sin NMS, lo que simplifica el postprocesado.
- Inferencia en tiempo real: 1,62 ms por imagen (615 FPS) con TensorRT bf16 en una RTX 4070 SUPER, a nivel de red.
- Integracion con la libreria `rfdetr` y con `huggingface_hub` para descarga de pesos.
- No dispone de capacidades de lenguaje, tool calling, razonamiento multi-paso ni agentes: es un detector puro.
- No se documentan capacidades multilingues ni de otro tipo (audio, profundidad, segmentacion).

## Casos de uso

- Asistencia a la conduccion (ADAS): el modelo identifica el estado de los semaforos en el flujo de camara del vehiculo para avisar al conductor o al sistema de frenado con antelacion, gracias a su latencia de 1,62 ms y a la ausencia de NMS.
- Sistemas de frenado de emergencia en ciudad: deteccion de semaforos en rojo (`stop`, `stopLeft`) en secuencias de trafico urbano, integrable en la capa de percepcion junto a otros detectores.
- Analisis de video de trafico para infraestructura: procesamiento offline de grabaciones de camaras de trafico para cuantificar el estado de los semaforos y el cumplimiento de la senalizacion.
- Prototipado rapido en investigacion: como linea base reproducible (receta, semilla y evaluacion documentadas) para comparar nuevos detectores frente a RF-DETR y familias YOLO en el dataset LISA.
- Benchmarking y validacion de modelos: el repositorio DetectionBench permite comparar mAP@50, mAP@50-95, precision y recall de forma homogenea entre arquitecturas.
- Integracion en vehículos autonomos experimentales: como modulo de percepcion de senales luminosas en plataformas de conduccion autonoma en entorno controlado, siempre que se valide la generalizacion al hardware de semaforo y camaras del vehiculo.
- Sistemas de monitorizacion de flota: analisis de eventos de semaforo en grabaciones de dashcam para auditar la conduccion de conductores profesionales.

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor en el split de test de LISA Traffic Lights (512 px, metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 | 32,7 |
| mAP@50-95 | 15,11 |
| Precision | 69,7 |
| Recall | 53,9 |
| Latencia | 1,62 ms (615 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, nivel de red |

Comparativa del zoo LISA Traffic Lights publicado por el autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 33,01 | 14,12 | 69,37 | 58,28 | 2,21 |
| RF-DETR Small (este modelo) | 32,7 | 15,11 | 69,7 | 53,9 | 1,62 |
| YOLO26m | 29,08 | 13,68 | 43,79 | 29,71 | 1,73 |
| YOLO26x | 28,92 | 14,09 | 43,59 | 26,96 | 4,31 |
| RF-DETR Nano | 27,47 | 12,16 | 74,96 | 52,57 | 1,20 |
| YOLO26l | 27,28 | 13,54 | 41,42 | 27,99 | 2,23 |
| YOLO26s | 26,91 | 12,82 | 42,47 | 26,43 | 0,85 |
| YOLO11x | 26,4 | 13,09 | 53,98 | 24,38 | 4,32 |
| YOLOv8m | 25,07 | 11,91 | 38,16 | 25,15 | 1,93 |
| YOLO26n | 23,74 | 10,57 | 37,23 | 25,7 | 0,53 |

Nota: latencias medidas en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La latencia de YOLO no incluye NMS. La precision se midio en PyTorch, no sobre el motor bf16.

Resultados por clase (mAP@50 / mAP@50-95):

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

- Parametros: 32,1 M (tamano del repo: 0,3 GB). El alcance de parametros no esta verificado, pero el dato procede de la model card del autor.
- VRAM estimada para inferencia: no disponible de forma explicita; con 32,1 M de parametros y bf16, el modelo es muy ligero y cabe en cualquier GPU consumer moderna.
- GPU recomendadas: el autor reporta latencia de 1,62 ms en una RTX 4070 SUPER con TensorRT bf16. Por tamano, cabe en GPUs consumer como RTX 30xx/40xx y en GPUs de datacenter (A100, H100, L4) para despliegues de mayor escala.
- Cabe en GPU consumer: si, sin restricciones documentadas.
- Opciones de despliegue: libreria `rfdetr` (referencia del autor), exportacion a TensorRT (bf16) para produccion. No se documentan soporte de llama.cpp, Ollama, vLLM ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 1,62 ms (615 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red. No se documenta throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 32,7 | 15,11 | 1,62 | apache-2.0 | Hugging Face, libreria rfdetr |
| RF-DETR Medium | no disponible | 33,01 | 14,12 | 2,21 | apache-2.0 (base Roboflow) | Hugging Face, zoo LISA |
| RF-DETR Nano | no disponible | 27,47 | 12,16 | 1,20 | apache-2.0 (base Roboflow) | Hugging Face, zoo LISA |
| YOLO26m | no disponible | 29,08 | 13,68 | 1,73 (sin NMS) | no disponible | zoo LISA |
| YOLO11x | no disponible | 26,4 | 13,09 | 4,32 (sin NMS) | no disponible | zoo LISA |

RF-DETR Small es el mejor en mAP@50-95 del zoo y el segundo en mAP@50, por detras de RF-DETR Medium, con menor latencia que este. Frente a las variantes YOLO26, el modelo mantiene precision y recall muy superiores en el umbral de F1.

## Limitaciones y advertencias

- Licencia del dataset: LISA Traffic Lights es CC BY-NC-SA 4.0 (no comercial y share-alike). La model card advierte que esta restriccion aplica a cualquier modelo entrenado sobre el dataset, aunque el repo declare apache-2.0. Revisar la compatibilidad antes de cualquier uso comercial.
- Clases raras: las categorias de flecha (`goForward`, `goLeft`, `stopLeft`, `warningLeft`) tienen muchos menos ejemplos y rendimiento muy bajo. `goForward` obtiene 0,0 en mAP@50 y mAP@50-95 en este modelo.
- Riesgo de sobreajuste a fotogramas casi identicos: al provenir de video dashcam secuencial, fotogramas visualmente similares pueden repartirse entre splits; el rendimiento en escenarios nuevos puede diferir de las cifras de test.
- Dominio limitado: solo se entreno y evaluo en secuencias diurnas y nocturnas de San Diego (Pacific Beach, La Jolla); no se ha probado la generalizacion a otros semaforos, disenos de via o camaras.
- Objetos pequenos y lejanos: los semaforos pequenos o distantes son dificiles de detectar de forma fiable.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling ni razonamiento; su uso en agentes requiere integrarlo en un pipeline externo.
- Los resultados de precision se midieron en PyTorch, no sobre el motor bf16 de TensorRT, lo que puede introducir diferencias en produccion.
- Metricas no verificadas: los valores de model-index figuran con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/lisa-rfdetr-small
- Dataset LISA Traffic Lights: https://huggingface.co/datasets/dronefreak/LISA-Traffic-Lights
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR: https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Dataset LISA (paper de referencia): https://doi.org/10.1109/TITS.2015.2509509
