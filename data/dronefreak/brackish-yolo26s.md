# dronefreak/brackish-yolo26s

## Resumen

Brackish YOLO26s es un modelo de deteccion de objetos basado en la arquitectura YOLO26, desarrollado por el usuario dronefreak, especializado en la deteccion de fauna marina en aguas salobres. Se trata de un ajuste fino (fine-tuning) del modelo base Ultralytics/YOLO26, entrenado sobre el conjunto de datos Brackish Underwater, procedente de una camara fija de vigilancia subacuatica en el puente de Limfjords (Dinamarca).

El modelo resuelve la deteccion automatizada de seis clases de organismos marinos (cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar) en un escenario de visibilidad variable y aguas salobres. Es relevante para la investigacion en biologia marina y el despliegue de sistemas de vision por computador en entornos subacuaticos, un dominio con condiciones de imagen especialmente dificiles (turbidez, iluminacion cambiante, particulas en suspension).

Con aproximadamente 10 millones de parametros y 22.8 GFLOPs a 640 px, el modelo esta disenado para inferencia en tiempo real (1157 FPS en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS). Su licencia AGPL-3.0 implica implicaciones importantes para uso en productos comerciales cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familias de deteccion unificada end-to-end; cabeza NMS-free) |
| Parametros totales | 9.990.492 (aproximadamente 10.0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen de 640 px) |
| Tipos de cuantizacion | No disponible. Inferencia declarada con TensorRT en bf16 |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch); exportable a TensorRT segun el autor |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26, una familia de detectores de objetos unificados end-to-end de Ultralytics, con cabeza NMS-free (sin supresion de no-maximos). El ajuste fino parte del checkpoint Ultralytics/YOLO26s y se entrena sobre el conjunto Brackish Underwater en formato YOLO, redimensionado a 1920x1080 mediante una exportacion de terceros a Roboflow. Segun el autor, el entrenamiento se realizo durante 500 epocas con paciencia 100, tamano de lote 32, resolucion 640 px, tasa de aprendizaje auto 0.001 y semilla 0.

No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset mas alla de las clases y sus proporciones, ni si se aplicaron tecnicas como RLHF o DPO (no aplicables a un detector de objetos). La innovacion tecnica destacable es el uso de una cabeza sin NMS, lo que simplifica el pipeline de postprocesado y puede mejorar la latencia en produccion. El conjunto de datos presenta un desequilibrio severo de clases: crab (34.6%) y small_fish (30.4%) representan aproximadamente dos tercios de las cajas anotadas, mientras que shrimp (1.46%) y jellyfish (1.82%) son clases minoritarias.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas en seis clases especificas: crab, fish, jellyfish, shrimp, small_fish y starfish.
- Inferencia en tiempo real con latencia de red de 0.86 ms a 640 px en TensorRT bf16 sobre RTX 4070 SUPER (sin NMS incluida).
- Capacidad de procesar imagenes con visibilidad variable y condiciones de aguas salobres.
- Deteccion end-to-end sin postprocesado NMS, lo que reduce la latencia efectiva.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, agentes ni razonamiento multi-paso (no aplica a este tipo de modelo).
- No dispone de capacidades multilingues (modelo puramente visual).
- Exportable a TensorRT bf16 segun el autor; compatible con la libreria Ultralytics para inferencia en PyTorch.

## Casos de uso

- Monitorizacion en tiempo real de fauna marina en camaras subacuaticas fijas: el modelo puede procesar video en directo a 1157 FPS, permitiendo contar y clasificar organismos en instalaciones como el puente de Limfjords u otras ubicaciones con condiciones similares.
- Investigacion biologica y ecologia: seguimiento de poblaciones de cangrejos, peces, medusas, gambas y estrellas de mar en aguas salobres, utilizando las detecciones para estimar densidad y distribucion a lo largo del tiempo.
- Automatizacion de censos marinos: integracion en pipelines de analisis de imagenes grabadas para contar individuos por clase, aprovechando las metricas de precision y recall elevadas (99.45% y 97.83% en el split de test).
- Sistemas de alerta temprana en acuicultura: deteccion de la presencia de especies objetivo o invasoras en instalaciones de cultivo en agua salobre, con inferencia en tiempo real sobre GPU de gama media.
- Control de calidad en pipelines de video subacuatico: clasificacion y etiquetado automatico de fotogramas para curation de datasets, reduciendo el trabajo manual de anotacion.
- Despliegue en plataformas con recursos limitados: con aproximadamente 10 M de parametros, el modelo puede ejecutarse en GPU consumer (por ejemplo, RTX 4070 SUPER) y exportarse a TensorRT para minimizar latencia en sistemas embebidos o en el borde (edge).
- Investigacion en vision por computador subacuatica: base para comparar recetas de fine-tuning (DetectionBench) y evaluar el rendimiento de YOLO26 frente a YOLOv8 y YOLO11 en el mismo dominio.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index (no verificados). Evaluacion en el split de test a 640 px, usando Ultralytics `val` con cabeza NMS-free (`nms=False`). Precision y recall se miden en el mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 99.1 |
| mAP@50-95 (%) | 85.77 |
| Precision (%) | 99.45 |
| Recall (%) | 97.83 |
| Parametros | 10.0 M |
| FLOPs | 22.8 B @ 640 px |
| Latencia | 0.86 ms (1157 FPS) |

Comparativa de la zoo de modelos Brackish Underwater (misma receta DetectionBench, split de test, 640 px; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, red solamente):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99.3 | 85.65 | 99.36 | 98.53 | 0.79 |
| YOLOv8m | 99.19 | 86.04 | 98.69 | 98.71 | 1.93 |
| **YOLO26s** | **99.1** | **85.77** | **99.45** | **97.83** | **0.86** |
| YOLO26n | 98.95 | 83.66 | 98.17 | 97.23 | 0.53 |
| YOLO11x | 98.89 | 86.3 | 98.84 | 98.25 | 4.32 |
| YOLO11n | 98.87 | 83.27 | 98.76 | 96.69 | 0.47 |
| YOLO26m | 98.74 | 85.93 | 98.74 | 97.32 | 1.73 |
| YOLOv8n | 98.41 | 83.01 | 99.51 | 96.95 | 0.44 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99.5 | 94.53 |
| fish | 99.44 | 90.17 |
| jellyfish | 97.76 | 75.73 |
| shrimp | 99.5 | 78.22 |
| small_fish | 98.88 | 76.55 |
| starfish | 99.5 | 99.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con aproximadamente 10 M de parametros y 22.8 GFLOPs a 640 px, la huella de memoria en GPU es reducida (tipicamente inferior a 2 GB en precision FP16/bf16, aunque este dato no esta confirmado por el autor).
- GPU recomendadas: el autor reporta latencia sobre RTX 4070 SUPER con TensorRT bf16 (0.86 ms por imagen, red solamente). No se han publicado mediciones para A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 4070 SUPER. No se aportan datos para GPU de gama baja (por ejemplo, GTX 1650 o RTX 3050).
- Opciones de despliegue: Ultralytics (PyTorch) y exportacion a TensorRT bf16, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: 0.86 ms por imagen (1157 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red solamente; NMS no incluida en la medicion. La precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

Comparativa frente a otros modelos de la misma zoo, entrenados con la misma receta DetectionBench sobre Brackish Underwater (datos del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YOLO26s (este modelo) | 10.0 M | 99.1 | 85.77 | AGPL-3.0 | Hugging Face (dronefreak/brackish-yolo26s) |
| YOLOv8s | no disponible | 99.3 | 85.65 | AGPL-3.0 (Ultralytics) | Repositorio DetectionBench |
| YOLOv8m | no disponible | 99.19 | 86.04 | AGPL-3.0 (Ultralytics) | Repositorio DetectionBench |
| YOLO11x | no disponible | 98.89 | 86.3 | AGPL-3.0 (Ultralytics) | Repositorio DetectionBench |
| YOLO26n | no disponible | 98.95 | 83.66 | AGPL-3.0 | Repositorio DetectionBench |
| YOLO26m | no disponible | 98.74 | 85.93 | AGPL-3.0 | Repositorio DetectionBench |

YOLO26s ofrece un equilibrio entre precision (99.45%), mAP@50 (99.1) y latencia (0.86 ms), siendo mas rapido que YOLOv8m (1.93 ms) y YOLO11x (4.32 ms) con un mAP@50-95 ligeramente inferior a ambos. No se dispone de comparativas con detectores de otras familias (por ejemplo, DETR o Faster R-CNN) en el mismo dataset.

## Limitaciones y advertencias

- Sesgos conocidos: desequilibrio severo de clases en el entrenamiento (crab 34.6% y small_fish 30.4% frente a shrimp 1.46% y jellyfish 1.82%), lo que puede degradar el rendimiento en clases minoritarias. La precision por clase en clases raras se mide sobre muy pocos ejemplos, como medusa (mAP@50-95 de 75.73) y gamba (78.22).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en clases minoritarias y condiciones de baja visibilidad.
- Limitaciones de contexto o idioma: no aplica a idioma. La generalizacion esta limitada a un unico lugar y camara (camara fija a 9 metros de profundidad en el puente de Limfjords, Dinamarca); no se ha probado en otras camaras, ubicaciones ni tipos de agua (salobre frente a marina o dulce).
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso en red y puede limitar su integracion en productos comerciales cerrados. El dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike).
- Caveats importantes para produccion: aproximadamente el 15% de las imagenes del dataset no contienen objetos anotados (fotogramas de fondo por diseno). El dataset se convirtio a formato YOLO mediante una exportacion de terceros a Roboflow, no directamente desde la publicacion original de video anotado, e incluye imagenes pre-redimensionadas a 1920x1080. La latencia reportada no incluye NMS y se midio en TensorRT bf16, mientras que la precision se midio en PyTorch. La licencia AGPL-3.0 debe revisarse con detalle antes de cualquier despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26s
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como URL en la informacion proporcionada (referencia bibliografica en la model card)
- Paper de YOLO26 (Jocher et al., arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
