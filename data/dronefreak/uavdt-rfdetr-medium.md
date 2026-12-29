# dronefreak/uavdt-rfdetr-medium

## Resumen

dronefreak/uavdt-rfdetr-medium es un detector de objetos basado en RF-DETR Medium, el modelo de detección en tiempo real de Roboflow, ajustado (fine-tuning) por el autor dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking). El modelo resuelve la detección de vehículos (coche, camión, autobús) en imágenes aéreas capturadas desde drones, un escenario de objetos muy pequeños y gran desequilibrio de clases.

Se trata de un finetune con 33,7 millones de parámetros, resolución de entrada de 640 píxeles y una latencia de 2,43 ms (412 FPS) en una RTX 4070 SUPER con TensorRT bf16, sin necesidad de NMS. Su relevancia radica en que ofrece una alternativa eficiente a la familia YOLO en un régimen de objetos pequeños, con una precisión (73,03 %) y un recall (70,03 %) muy superiores a los de los modelos YOLO comparados en el mismo benchmark.

El modelo está publicado bajo licencia Apache 2.0, con pesos en formato PyTorch (checkpoint_best_total.pth) y un tamaño de repositorio de 0,4 GB. La evaluación se realizó con el pipeline DetectionBench del autor sobre el split de test de UAVDT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (DETR con backbone preentrenado, sin NMS) |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (se menciona TensorRT bf16 para inferencia) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth, checkpoint_best_total.pth); safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de Roboflow/rf-detr-medium, un detector de la familia RF-DETR basada en la arquitectura DETR (Detection Transformer). A diferencia de los detectores YOLO, RF-DETR no requiere supresión de no máximos (NMS) en la inferencia, lo que simplifica el pipeline y reduce la latencia. El backbone y la cabeza de detección se inicializan desde el modelo base y se ajustan sobre UAVDT.

El entrenamiento se realizó con el pipeline DetectionBench: 20 épocas (detenido en la época 7 por early stopping con paciencia 5), batch de 12, resolución de 640 px, optimizador AdamW con learning rate 5e-05 y semilla 42. El conjunto UAVDT contiene aproximadamente 40,7k imágenes etiquetadas extraídas de 50 secuencias de vídeo, con tres clases (car, truck, bus) y un fuerte desequilibrio: el coche representa el 94,6 % de las cajas anotadas, el camión el 3,1 % y el autobús el 2,3 %. Los objetos son muy pequeños (la caja mediana cubre solo el 0,14 % del área de la imagen). El split de validación se separó por secuencia (no por fotograma) para evitar fugas de datos.

## Capacidades

- Detección de objetos en imágenes aéreas de drones (vehículos: coche, camión, autobús).
- Detección de objetos pequeños en régimen de alta densidad (hasta 22,7 instancias por imagen en test).
- Inferencia en tiempo real: 2,43 ms por imagen (412 FPS) con TensorRT bf16 en RTX 4070 SUPER.
- No requiere NMS, lo que simplifica el despliegue.
- Sin capacidades de generación de texto, razonamiento, código ni tool calling: es un modelo exclusivamente de visión por computador.
- Sin soporte multilingüe ni de agentes.

## Casos de uso

- Vigilancia de tráfico aéreo con drones: el modelo detecta vehículos en fotogramas de vídeo aéreo a 640 px con latencia de 2,43 ms, adecuado para procesamiento en tiempo real a bordo o en estación base.
- Monitorización de flotas y conteo de vehículos: al detectar coches, camiones y autobuses en secuencias de vídeo, permite estimar densidad y flujo de tráfico en carreteras desde perspectivas aéreas.
- Investigación en detección de objetos pequeños: sirve como punto de partida (finetune) para otros datasets aéreos con objetos de tamaño reducido, gracias a su receta reproducible en DetectionBench.
- Benchmarking de detectores: el zoo de modelos del autor (YOLO26, YOLOv8/9/10/11, RF-DETR Nano/Small/Medium) permite comparar arquitecturas bajo una misma receta y métrica (Supervision mAP).
- Sistemas de alerta en infraestructuras: detección de presencia de vehículos en zonas restringidas o vías desde drones de inspección.
- Prototipado rápido con PyTorch: la API `rfdetr.RFDETRMedium` permite cargar el checkpoint y ejecutar `model.predict()` en pocas líneas, útil para validar ideas antes de invertir en un detector de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de UAVDT, a 640 px, métrica Supervision mAP:

| Metrica | Valor |
|---|---|
| mAP@50 | 33,28 % |
| mAP@50-95 | 20,54 % |
| Precision | 73,03 % |
| Recall | 70,03 % |
| Parametros | 33,7 M |
| FLOPs | no disponible |
| Latencia | 2,43 ms (412 FPS, TensorRT bf16, RTX 4070 SUPER, batch 1) |

Precision y recall se miden con la confianza que maximiza F1 (IoU 0,5). La precisión se midió en PyTorch, no sobre el motor bf16.

Resultados por clase (UAVDT test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 74,75 | 43,64 |
| truck | 6,73 | 4,51 |
| bus | 18,37 | 13,46 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,7 M de parámetros y entrada de 640 px, el modelo es ligero y cabe holgadamente en GPUs consumer.
- GPU de referencia del autor: RTX 4070 SUPER (TensorRT bf16, batch 1), con 2,43 ms de latencia.
- Cabe en GPU consumer: sí; la latencia medida en RTX 4070 SUPER sugiere que también funciona en GPUs de gama media.
- Opciones de despliegue: librería `rfdetr` (pip install rfdetr), PyTorch; el autor reporta latencia con TensorRT bf16. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Throughput: 412 FPS en RTX 4070 SUPER con TensorRT bf16.

## Comparativa con modelos similares

Comparativa del zoo UAVDT del autor (misma receta DetectionBench, split de test, 640 px para RF-DETR y 1024 px para YOLO; latencia TensorRT bf16 en RTX 4070 SUPER, sin NMS incluido para YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| **RF-DETR Medium** | **33,28** | **20,54** | **73,03** | **70,03** | **2,43** |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |

| Aspecto | RF-DETR Medium (UAVDT) | YOLO26m | RF-DETR Small |
|---|---|---|---|
| Parametros | 33,7 M | no disponible | no disponible |
| Contexto/resolucion | 640 px | 1024 px | 640 px |
| mAP@50 | 33,28 | 33,43 | 32,62 |
| Licencia | Apache 2.0 | no disponible | Apache 2.0 (modelo base) |
| Disponibilidad | Hugging Face (dronefreak) | no disponible | Hugging Face (dronefreak) |

La ventaja de RF-DETR Medium frente a los YOLO es la precisión y el recall (73,03 % y 70,03 % frente a 38-44 % y 36-40 %), además de una latencia menor que YOLO26m (2,43 ms frente a 4,03 ms), aunque su mAP@50 es ligeramente inferior al de YOLO26m (33,28 frente a 33,43).

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: la clase truck obtiene 6,73 % de mAP@50 y bus 18,37 %, con muy pocos ejemplos de entrenamiento; el rendimiento en clases minoritarias es bajo.
- Régimen de objetos muy pequeños (caja mediana de 0,14 % del área de la imagen): los valores absolutos de mAP son bajos en todas las arquitecturas; el autor advierte de que deben leerse como comparación relativa, no como detector de calidad de producción.
- Fotogramas correlacionados: las ~40,7k imágenes provienen de 50 secuencias de vídeo, por lo que la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes.
- Diferente densidad por split (15,7 en train, 28,0 en valid, 22,7 en test): las métricas de validación no predicen directamente las de test.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" y sin permiso de redistribución; el dataset no está replicado en el repo, debe obtenerse de la fuente oficial.
- Licencia del modelo Apache 2.0, pero las restricciones del dataset pueden condicionar el uso comercial de los pesos derivados.
- Métricas no verificadas: los resultados del model-index figuran como `verified: false` (declarados por el autor).
- Sin información sobre sesgos, idiomas ni alucinaciones (no aplica a un detector).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-medium
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
