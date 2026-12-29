# dronefreak/kitti-yolo11n

## Resumen

`dronefreak/kitti-yolo11n` es un modelo de detección de objetos YOLO11n afinado sobre el conjunto de datos KITTI para detección en escenas de calle, orientado a conducción autónoma y sistemas avanzados de asistencia al conductor (ADAS). Lo publica el usuario de Hugging Face dronefreak como parte de una comparativa de modelos YOLO bajo la receta común DetectionBench, con el fin de ofrecer resultados reproducibles y homogéneos entre familias (YOLOv8, YOLOv9, YOLO11 y YOLO26).

Es un modelo pequeño: 2.606.776 parámetros y 26,4 GFLOPs a 1280 px, con una latencia de red de 1,29 ms (773 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Detecta ocho clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) y obtiene 38,77 de mAP@50 y 23,97 de mAP@50-95 en el split de validación.

Su relevancia práctica es doble: por un lado, sirve como referencia de bajo coste computacional para prototipos de percepción en vehículo o dron; por otro, su licencia efectiva está condicionada por KITTI (CC BY-NC-SA 3.0), lo que restringe el uso comercial independientemente de la licencia AGPL-3.0 del código de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), red convolucional de detección en una etapa; backbone, neck y cabeza detect de YOLO11 |
| Parametros totales | 2.606.776 (2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada usada en entrenamiento y evaluación: 1280 px) |
| Tipos de cuantizacion | No disponible en la información proporcionada; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | agpl-3.0 (código/arquitectura); los datos KITTI son CC BY-NC-SA 3.0, restricción que se traslada al modelo afinado |
| Formato de pesos | safetensors en el repo del Hub; el ejemplo de uso carga `best.pt` (PyTorch) mediante Ultralytics |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de afinado | dronefreak/KITTI (derivado de KITTI) |
| FLOPs | 26,4 B a 1280 px |
| Latencia reportada | 1,29 ms (773 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

## Arquitectura y entrenamiento

El modelo es un YOLO11n (variante nano) de Ultralytics, una arquitectura convolucional de detección en una etapa con backbone, neck de agregación multi-escala y cabeza de detección, ajustada mediante fine-tuning sobre KITTI. El ajuste se realizó con la receta DetectionBench, idéntica para todos los modelos del zoo publicado por el autor, lo que permite comparar familias con el mismo protocolo.

El entrenamiento se configuró con 100 épocas máximas (detención temprana en la época 43), paciencia 20, batch automático, resolución de entrada de 1280 px, optimizador AdamW con lr 0,001 y semilla 0. Se usó el split estándar de la literatura de detección en KITTI (convención Chen et al. 2015, 3DOP) con 3.712 imágenes de entrenamiento y 3.769 de validación; no se emplea el test oficial porque KITTI nunca ha publicado etiquetas de ground truth para él. No se reporta el número de tokens ni composición detallada del dataset más allá de las imágenes KITTI, ni el uso de RLHF/DPO (no aplica a un detector).

## Capacidades

- Detección de objetos en imágenes de escenas de calle en ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en una sola etapa con muy bajo coste computacional (26,4 GFLOPs a 1280 px, 1,29 ms en TensorRT bf16 sobre RTX 4070 SUPER).
- Integración directa con la librería Ultralytics (`YOLO(...).predict()`), con salida de cajas, clases y confianzas.
- Entrenado y evaluado a resolución 1280 px para compensar la relación de aspecto inusual de KITTI (~1242×375).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, multilingüismo, visión-lenguaje, audio ni modo de razonamiento: es exclusivamente un detector visual.

## Casos de uso

- Prototipado de percepción para ADAS: el modelo ofrece detección de coches, peatones, ciclistas y camiones en 1,29 ms por fotograma en GPU consumer, suficiente para validar pipelines de percepción en tiempo real antes de invertir en modelos mayores.
- Detección en vehículos autónomos experimentales: integrado en un bucle de conducción con cámaras de calle, su bajo coste (2,6 M de parámetros) permite ejecutar detección junto a otros módulos de planificación en la misma GPU.
- Análisis de vídeo de tráfico urbano: con 773 FPS de red en TensorRT, se pueden procesar múltiples flujos simultáneos o hacer análisis offline de grabaciones KITTI (secuencias de tracking) para conteo y localización de vehículos y peatones.
- Investigación comparativa de detectores: al compartir receta y evaluación con el resto del zoo KITTI de DetectionBench, sirve como línea base nano para comparar mAP y latencia frente a YOLOv8n, YOLOv9t o YOLO26n.
- Sistemas de drones y robótica móvil: la combinación de 2,6 M de parámetros y latencia sub-2 ms lo hace apto para plataformas con presupuesto energético y de cómputo limitado que operen en escenas de calle.
- Generación de pseudo-etiquetas y preanotación: en pipelines de etiquetado de nuevos datasets de tráfico, puede predecir cajas para revisión humana, acelerando la curación de datos con un modelo barato de ejecutar.
- Evaluación de despliegue en borde: útil para medir el impacto de cuantizaciones y backends (TensorRT, ONNX) en un detector pequeño antes de portar modelos mayores a hardware embebido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validación de KITTI a 1280 px (Ultralytics `val`, conf 0,001, IoU 0,7; precisión y recall al mejor F1; precisión no verificada por un tercero):

| Métrica | Valor |
|---|---|
| mAP@50 | 38,77 |
| mAP@50-95 | 23,97 |
| Precision | 52,84 |
| Recall | 40,19 |
| Parámetros | 2,6 M |
| FLOPs | 26,4 B a 1280 px |
| Latencia | 1,29 ms (773 FPS) |

Comparativa del zoo KITTI del mismo autor (misma receta DetectionBench, val split, 1280 px; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| **YOLO11n** | **38,77** | **23,97** | **52,84** | **40,19** | **1,29** |

Resultados por clase de YOLO11n en KITTI (val):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,53 | 67,30 |
| Cyclist | 43,88 | 25,04 |
| Misc | 9,56 | 4,77 |
| Pedestrian | 58,64 | 27,81 |
| Person_sitting | 4,19 | 1,28 |
| Tram | 21,32 | 11,50 |
| Truck | 44,22 | 28,73 |
| Van | 37,83 | 25,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona medida; con 2,6 M de parámetros, el peso en FP32 son ~10 MB y en bf16 ~5 MB, de modo que la VRAM dominante proviene de las activaciones a 1280 px y del presupuesto de imágenes por lote, no de los pesos.
- GPU recomendadas: la medición del autor se hizo en RTX 4070 SUPER con TensorRT bf16; cualquier GPU NVIDIA moderna (RTX 30/40/50, A10, L4, A100, H100) puede ejecutarlo sobradamente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU NVIDIA con soporte TensorRT; incluso CPU puede ejecutarlo con latencias mayores (no reportadas).
- Opciones de despliegue: Ultralytics (`pip install ultralytics huggingface_hub`), PyTorch, exportación a TensorRT (backend usado para la latencia reportada), ONNX y otros formatos estándar de Ultralytics; no se reporta compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de detector.
- Latencia y throughput: 1,29 ms de red a batch 1 en TensorRT bf16 sobre RTX 4070 SUPER (≈773 FPS), sin NMS y sin pre/postproceso; la precisión se midió en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

Todos los modelos comparados usan la misma receta DetectionBench, split val de KITTI y 1280 px. La licencia AGPL-3.0 de Ultralytics aplica a toda la familia, y la restricción CC BY-NC-SA 3.0 de KITTI se traslada a cualquier modelo entrenado sobre ese dataset.

| Modelo | Parámetros / familia | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| kitti-yolo11n (este) | YOLO11 nano (2,6 M) | 38,77 | 23,97 | 1,29 | agpl-3.0 + CC BY-NC-SA 3.0 | Hugging Face (dronefreak) |
| YOLO11s | YOLO11 small | 42,00 | 25,10 | 2,49 | agpl-3.0 + CC BY-NC-SA 3.0 | Zoo DetectionBench |
| YOLOv8n | YOLOv8 nano | 40,11 | 24,75 | 1,18 | agpl-3.0 + CC BY-NC-SA 3.0 | Zoo DetectionBench |
| YOLO26n | YOLO26 nano | 42,54 | 25,43 | 1,35 | agpl-3.0 + CC BY-NC-SA 3.0 | Zoo DetectionBench |

YOLO11n es el eslabón con menor mAP de su familia en esta receta, superado por YOLOv8n (+1,34 puntos de mAP@50) y por YOLO26n (+3,77 puntos) a latencias muy próximas; su ventaja relativa está en precisión (52,84), superior a la de YOLOv8n y YOLO26n, con un recall algo menor.

## Limitaciones y advertencias

- Licencia restrictiva para producción: la licencia AGPL-3.0 de Ultralytics exige liberar el código derivado bajo la misma licencia en despliegues en red, y los datos KITTI son CC BY-NC-SA 3.0 (no comercial, compartir igual), lo que se aplica al modelo afinado. Cualquier uso comercial queda bloqueado por la licencia de los datos.
- No existe split de test oficial con etiquetas públicas en KITTI; todas las métricas se calculan sobre el split de validación, que también se usó como señal de detención temprana, por lo que es posible un sesgo optimista.
- Fuerte desequilibrio de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imágenes. Las métricas de clases raras (Person_sitting, Misc, Tram) se calculan sobre muy pocos ejemplos y no son fiables.
- Relación de aspecto inusual de KITTI (~1242×375, ~3,3:1): el letterboxing cuadrado desperdicia lienzo y resolución efectiva; aunque se compensa en parte con 1280 px, la detección de objetos pequeños a lo lejos sigue siendo débil.
- Dataset pequeño (3.712 imágenes de entrenamiento) para una tarea de escenas reales: los valores absolutos de mAP son bajos y el modelo no debe emplearse como solución de producción sin reentrenamiento o fine-tuning con datos propios.
- Riesgo de falsos positivos y negativos alto en clases pobres: con un mAP@50 de 9,56 en Misc o 4,19 en Person_sitting, la salida en esas clases debe filtrarse o revisarse.
- La demo del banner usa secuencias de tracking de KITTI no etiquetadas, con predicciones sin verificar frente a ground truth; no constituye evidencia de rendimiento.
- No se ha verificado de forma independiente ninguno de los resultados (`verified: false` en el model-index).
- El modelo solo detecta las ocho clases de KITTI; no es transferible sin reentrenar a otros conjuntos de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11n
- Dataset: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Paper de KITTI (Geiger, Lenz, Urtasun, CVPR 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Referencia arXiv de la model card: https://arxiv.org/abs/2410.17725
- Banner de demostración: https://huggingface.co/dronefreak/kitti-yolo11n/resolve/main/assets/demo_banner.mp4
