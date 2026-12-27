# dronefreak/lisa-rfdetr-medium

## Resumen

`lisa-rfdetr-medium` es un modelo de deteccion de objetos especializado en semaforos de trafico, publicado por el usuario `dronefreak`. Se trata de un ajuste fino (fine-tuning) del modelo base `Roboflow/rf-detr-medium`, una arquitectura de deteccion en tiempo real basada en transformer (DETR) desarrollada por Roboflow. El modelo resuelve la tarea de detectar y clasificar semaforos y sus estados (verde, rojo, amarillo y variantes con flechas) en imagenes de conduccion.

El ajuste se ha realizado sobre el conjunto de datos LISA Traffic Lights, publicado por el mismo autor bajo el identificador `dronefreak/LISA-Traffic-Lights`. El modelo tiene aproximadamente 33.7 millones de parametros y se evalua a una resolucion de 576 px. Su relevancia radica en que ofrece un rendimiento competitivo frente a detectores YOLO de ultima generacion en la tarea concreta de deteccion de semaforos, con una latencia de 2.21 ms (453 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

La ficha se apoya en los datos publicados en la model card y en el model-index del autor; no se han verificado de forma independiente los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), familia DETR |
| Parametros totales | 33.7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 576 px) |
| Tipos de cuantizacion | bf16 (TensorRT); el autor no documenta otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | Apache 2.0 (modelo); el dataset LISA Traffic Lights es CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (`checkpoint_best_total.pth`) |
| Tarea | object-detection |
| Libreria | rfdetr |
| Modelo base | Roboflow/rf-detr-medium |
| Tamaño del repositorio | 0.3 GB |
| FLOPs | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR (Real-Time Detection Transformer), una familia de detectores DETR orientada a tiempo real que combina un backbone preentrenado de tipo DINOv2 con un decoder de transformer para la prediccion de cajas y clases. El modelo base emplea una estrategia de entrenamiento con resolucion adaptable; este ajuste fino se ha realizado a 576 px. Al ser un detector tipo DETR, no requiere supresion de no maximos (NMS) en la inferencia, lo que reduce la latencia del pipeline.

El ajuste fino se ejecuto durante 500 epocas con parada temprana en la epoca 102, paciencia de 100, batch de 4, resolucion de 576 px, optimizador AdamW con learning rate 0.0001 y semilla 42. El conjunto de datos de entrenamiento es el LISA Traffic Lights, que contiene imagenes de conduccion urbanas en San Diego (Pacific Beach y La Jolla) capturadas de dia y de noche. No se documenta el numero exacto de tokens ni de imagenes de entrenamiento en la informacion disponible. Las clases detectadas son `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning` y `warningLeft`.

## Capacidades

- Deteccion de objetos en imagenes: localizacion y clasificacion de semaforos de trafico en tiempo real.
- Clasificacion de estados de semaforo: verde (`go`), rojo (`stop`), amarillo (`warning`) y variantes con flechas (`goForward`, `goLeft`, `stopLeft`, `warningLeft`).
- Inferencia sin NMS: la arquitectura DETR produce directamente las detecciones, simplificando el pipeline de despliegue.
- Alto throughput: 453 FPS en TensorRT bf16 sobre RTX 4070 SUPER, adecuado para sistemas embarcados en vehiculos.
- Integracion con la libreria `rfdetr` y `huggingface_hub` mediante una API de prediccion sencilla (`model.predict`).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de vision por computador.

## Casos de uso

- **Sistemas de asistencia a la conduccion (ADAS)**: el modelo puede integrarse en el pipeline de vision de un vehiculo para detectar el estado de los semaforos y alertar al conductor o al sistema de frenado. Su latencia de 2.21 ms permite procesar video a alta frecuencia de cuadro.
- **Conduccion autonoma de nivel 3-4**: como modulo de percepcion para la toma de decisiones en cruces semaforizados; la clasificacion de flechas (`goLeft`, `stopLeft`) permite distinguir maniobras permitidas.
- **Analisis de trafico urbano**: procesamiento offline de grabaciones de camaras para estudiar patrones de senalizacion semaforica y sincronizacion de cruces.
- **Validacion y auditoria de infraestructura vial**: deteccion automatica de semaforos en imagenes de inventario para inventariar y mantener la senalizacion.
- **Prototipado rapido con `rfdetr`**: la API `model.predict("image.jpg", threshold=0.25)` permite integrar el modelo en scripts de investigacion en pocas lineas de codigo.
- **Benchmarking de detectores**: el modelo forma parte del zoo comparativo del autor (DetectionBench), util para evaluar RF-DETR frente a YOLO26 y YOLO11 en tareas de deteccion de semaforos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Evaluacion sobre el split de test de LISA Traffic Lights a 576 px, metrica Supervision mAP; precision/recall al umbral de confianza que maximiza F1 con IoU 0.5.

| Metrica | Valor |
|---|---:|
| mAP@50 | 33.01 % |
| mAP@50-95 | 14.12 % |
| Precision | 69.37 % |
| Recall | 58.28 % |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER) | 2.21 ms (453 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| go | 65.38 | 32.49 |
| goForward | 0.0 | 0.0 |
| goLeft | 16.93 | 5.68 |
| stop | 63.34 | 23.78 |
| stopLeft | 15.85 | 6.68 |
| warning | 53.70 | 25.46 |
| warningLeft | 15.88 | 4.73 |

Los datos de latencia se midieron en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red (sin NMS). La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; con 33.7 M de parametros y checkpoints de 0.3 GB, el modelo cabe holgadamente en GPU consumer.
- **GPU recomendadas**: RTX 4070 SUPER (medicion oficial del autor, 453 FPS en TensorRT bf16); por tamano, cualquier GPU consumer moderna (RTX 3050 o superior) es suficiente.
- **Despliegue**: libreria `rfdetr` (PyTorch) y exportacion a TensorRT bf16; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplican a este modelo de deteccion).
- **Latencia y throughput**: 2.21 ms por imagen (453 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red.
- **Resolucion de entrada**: 576 px.

## Comparativa con modelos similares

Comparativa del zoo de LISA Traffic Lights publicado por el autor (mismo receta de DetectionBench, split de test, latencia TensorRT bf16 en RTX 4070 SUPER; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px; NMS de YOLOv8 y YOLO11 no incluido).

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **RF-DETR Medium (este modelo)** | **33.01** | **14.12** | **69.37** | **58.28** | **2.21** |
| RF-DETR Small | 32.7 | 15.11 | 69.7 | 53.9 | 1.62 |
| YOLO26m | 29.08 | 13.68 | 43.79 | 29.71 | 1.73 |
| YOLO26x | 28.92 | 14.09 | 43.59 | 26.96 | 4.31 |
| RF-DETR Nano | 27.47 | 12.16 | 74.96 | 52.57 | 1.20 |
| YOLO26l | 27.28 | 13.54 | 41.42 | 27.99 | 2.23 |
| YOLO26s | 26.91 | 12.82 | 42.47 | 26.43 | 0.85 |
| YOLO11x | 26.4 | 13.09 | 53.98 | 24.38 | 4.32 |
| YOLOv8m | 25.07 | 11.91 | 38.16 | 25.15 | 1.93 |
| YOLO26n | 23.74 | 10.57 | 37.23 | 25.7 | 0.53 |

El RF-DETR Medium lidera en mAP@50 (33.01) y en recall (58.28) frente a todos los YOLO de la comparativa. RF-DETR Small obtiene un mAP@50-95 ligeramente superior (15.11 frente a 14.12) con menor latencia.

## Limitaciones y advertencias

- **Licencia del dataset**: el dataset LISA Traffic Lights es CC BY-NC-SA 4.0 (no comercial, share-alike), y segun el autor esto aplica a cualquier modelo entrenado con el, no solo a las imagenes. Aunque la licencia declarada del modelo es Apache 2.0, el uso comercial del modelo entrenado con LISA puede estar restringido. Conviene revisar la compatibilidad de licencias antes de un uso en produccion.
- **Clases raras**: las clases con flechas (`goForward`, `goLeft`, `stopLeft`, `warningLeft`) tienen muchos menos ejemplos de entrenamiento; `goForward` obtiene mAP@50 de 0.0 y las demas se quedan entre 15.85 y 16.93.
- **Contaminacion temporal**: al tratarse de fotogramas secuenciales de dashcam, fotogramas visualmente similares pueden aparecer en el mismo split; el rendimiento en escenas genuinamente nuevas puede diferir de las cifras reportadas.
- **Generalizacion geografica**: entrenado y evaluado solo con secuencias de San Diego (Pacific Beach y La Jolla), dia y noche; no se ha probado con otros tipos de semaforo, trazados de carretera o configuraciones de camara.
- **Objetos pequenos**: los semaforos pequenos y lejanos son dificiles de detectar de forma fiable, en linea con los retos generales de deteccion de objetos pequenos.
- **Verificacion de metricas**: las metricas del model-index estan marcadas como no verificadas; se midieron en PyTorch y no sobre el motor bf16 de TensorRT.
- **Alcance limitado**: el modelo solo detecta semaforos; no es un detector general de objetos ni un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/lisa-rfdetr-medium
- Dataset LISA Traffic Lights: https://huggingface.co/datasets/dronefreak/LISA-Traffic-Lights
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Modelo base Roboflow/rf-detr-medium: https://huggingface.co/Roboflow/rf-detr-medium
