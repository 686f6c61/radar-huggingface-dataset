# MirilAI/WALDO41-YOLOv26

## Resumen

WALDO 4.1 · YOLOv26 es una familia de cuatro detectores de objetos (N, S, M y L) desarrollada por MirilAI, especializada en detección de objetos pequeños en imágenes aéreas capturadas desde drones, aeronaves y satélites. El modelo está construido sobre la arquitectura YOLOv26 y detecta doce clases: vehículos ligeros, personas, bicicletas, autobuses, camiones, embarcaciones, edificios, postes de servicios, contenedores marítimos, tanques de almacenamiento, excavadoras y paneles solares.

La relevancia de este lanzamiento radica en su enfoque en la métrica AP small (objetos de hasta 1.024 píxeles cuadrados sobre entrada de 640 × 640), que es el indicador crítico para teledetección y vigilancia aérea. Los modelos se entrenaron desde inicialización aleatoria con un harness propio, sin paso NMS (la red selecciona sus propias cajas finales), y se distribuyen bajo licencia MIT en tres formatos: checkpoint propio, checkpoint Ultralytics y ONNX.

La versión M 4.1.2 (epoch 210, weight decay matricial 0,001) mejora AP small de 0,4553 a 0,4689 y mAP50-95 de 0,5185 a 0,5330 respecto a la M original, aunque empeora Truck AP (0,6316 → 0,6091) y el recall medio en objetos diminutos (0,4663 → 0,4307).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv26 (familia N/S/M/L), sin paso NMS |
| Parametros totales | N: 2,4 M · S: 9,4 M · M: 26,0 M · L: 54,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos FP16/FP32 y ONNX; no se documentan cuantizaciones INT8/INT4) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: checkpoint propio y Ultralytics) y ONNX (.onnx) |

## Arquitectura y entrenamiento

La familia WALDO 4.1 emplea la arquitectura YOLOv26, con un diseño que elimina la etapa de Non-Maximum Suppression porque la propia red selecciona las cajas finales. Los modelos se entrenaron desde inicialización aleatoria (no desde pesos preentrenados) con un harness de entrenamiento propio de MirilAI y la librería de aumento de datos Obnubilated, también propia. La versión M 4.1.2 proviene del epoch 210 de un entrenamiento con weight decay matricial de 0,001 (frente a 0,0005 en la M original), usando anotaciones humanas y una única semilla de entrenamiento por modelo.

El coste computacional es notablemente inferior al de la generación YOLOv8 del mismo tamaño de MirilAI: los modelos YOLOv26 consumen entre el 54 % y el 73 % del cómputo de sus equivalentes YOLOv8, con GFLOPs a 640 px de 6,6 (N), 24,4 (S), 69,2 (M) y 148,8 (L). No obstante, los YOLOv8 de WALDO 4.0 obtienen mejor AP small a igual tamaño porque partieron de pesos preentrenados. La evaluación se realizó sobre un conjunto de validación congelado de 710 imágenes de WALDO 4.0, con un único scorer para todos los modelos.

## Capacidades

- Detección de objetos en imágenes aéreas de dron, aeronave y satélite.
- Detección de objetos pequeños de apenas unos píxeles (métrica AP small sobre objetos de hasta 1.024 px²).
- Doce clases: vehículos ligeros, personas, bicicletas, autobuses, camiones, embarcaciones, edificios, postes de servicios, contenedores marítimos, tanques de almacenamiento, excavadoras y paneles solares.
- Inferencia sin NMS: la red selecciona directamente las cajas finales, lo que simplifica el pipeline de postprocesado.
- Exportación a ONNX para despliegue en entornos no PyTorch.
- Compatibilidad con el ecosistema Ultralytics (checkpoints .pt con el formato de Ultralytics).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Vigilancia aérea con drones: el modelo detecta vehículos, personas y embarcaciones en imágenes de dron con objetos de pocos píxeles, gracias a su AP small de 0,469 en la variante M y su inferencia sin NMS que reduce la latencia del pipeline.
- Análisis de imágenes satelitales para planificación urbana: detección de edificios, paneles solares y tanques de almacenamiento en ortofotos, con la variante L (54,7 M parámetros) para máxima precisión o M para equilibrio coste/rendimiento.
- Monitorización de infraestructuras críticas: identificación de postes de servicios, contenedores marítimos y excavadoras en puertos y obras, usando el checkpoint ONNX para integrarlo en servicios de inferencia agnósticos al framework.
- Gestión de aparcamientos y tráfico: la variante N (2,4 M parámetros, 6,6 GFLOPs) permite contar vehículos ligeros en tiempo real sobre hardware modesto, con 0,70 ms por imagen en A100 FP16 a batch 32.
- Inspección de instalaciones fotovoltaicas: detección de paneles solares y tanques de almacenamiento en vuelos de dron, con la variante S (9,4 M parámetros) como opción intermedia entre coste y precisión.
- Búsqueda y rescate: detección de personas en terreno aéreo con imágenes de dron; conviene validar la versión M 4.1.2 frente a la M original, ya que en un conjunto separado de imágenes aéreas la 4.1.2 detectó menos personas y produjo más falsos positivos.
- Procesamiento por lotes en servidor: con batch 32 en A100 FP16, la variante M procesa imágenes en 2,23 ms (original M) y la L en 3,45 ms, lo que permite analizar miles de imágenes por hora en pipelines de teledetección.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación congelado de 710 imágenes de WALDO 4.0, con un único scorer para todos los modelos. Tiempos por imagen en una A100 en FP16 a batch 32, con modelo cargado y calentado, incluyendo selección de cajas; mediana de 200 ejecuciones tras 30 no cronometradas.

| Metrica | N | S | M | L |
|---|---:|---:|---:|---:|
| AP small (metrica principal) | 0,371 | 0,414 | 0,469 | 0,468 |
| mAP50-95, todos los objetos | 0,437 | 0,482 | 0,533 | 0,518 |
| GFLOPs a 640 px | 6,6 | 24,4 | 69,2 | 148,8 |
| Parametros | 2,4 M | 9,4 M | 26,0 M | 54,7 M |
| A100 ms/imagen, caliente | 0,70 | 1,18 | 2,23 (M original) | 3,45 |
| YOLOv8 propio del mismo tamano, ms | 1,32 | 1,71 | 2,53 | 3,54 |

Comparativa interna M original (epoch 167) frente a M 4.1.2 (epoch 210), reevaluadas en FP32 sobre las mismas imágenes:

| Metrica de validacion | M original (epoch 167) | M 4.1.2 (epoch 210) |
|---|---:|---:|
| AP small | 0,4553 | 0,4689 |
| mAP50-95 | 0,5185 | 0,5330 |
| Truck AP | 0,6316 | 0,6091 |
| Recall medio, objetos diminutos | 0,4663 | 0,4307 |

A confianza 0,25 e IoU 0,50, el número de objetos diminutos emparejados en todas las clases subió de 2.243 a 2.279 sobre 3.569 con área estrictamente inferior a 256 px². La caída del recall medio en objetos diminutos se atribuye principalmente al único contenedor marítimo diminuto de la clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Por tamaño de parámetros, N (2,4 M) y S (9,4 M) caben holgadamente en cualquier GPU consumer; M (26,0 M) y L (54,7 M) también caben en GPUs consumer con margen amplio en FP16.
- GPU recomendadas: A100 para los tiempos publicados (0,70–3,45 ms/imagen en FP16 a batch 32). No se publican mediciones en H100, RTX 4090 ni otras GPUs.
- Cabe en GPU consumer: sí, todas las variantes por su reducido número de parámetros (máximo 54,7 M en L). No se especifican modelos concretos de GPU consumer.
- Opciones de despliegue: PyTorch (checkpoint propio o Ultralytics) y ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: A100 FP16 batch 32, mediana de 200 ejecuciones: N 0,70 ms, S 1,18 ms, M 2,23 ms (M original), L 3,45 ms por imagen. No se publican cifras de throughput agregado ni latencias en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | AP small | mAP50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| WALDO 4.1 YOLOv26 N | 2,4 M | 0,371 | 0,437 | MIT | HF (pt, ONNX) |
| WALDO 4.1 YOLOv26 S | 9,4 M | 0,414 | 0,482 | MIT | HF (pt, ONNX) |
| WALDO 4.1 YOLOv26 M | 26,0 M | 0,469 | 0,533 | MIT | HF (pt, ONNX) |
| WALDO 4.1 YOLOv26 L | 54,7 M | 0,468 | 0,518 | MIT | HF (pt, ONNX) |
| WALDO 4.0 YOLOv8 (mismo tamano) | no disponible | superior a YOLOv26 a igual tamano (0,378 en S frente a 0,414) | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros detectores de objetos pequeños en imágenes aéreas (por ejemplo, variantes de YOLO de terceros o detectores específicos de teledetección) en la información proporcionada.

## Limitaciones y advertencias

- Entrenados desde inicialización aleatoria, no desde pesos preentrenados: a igual tamaño, los YOLOv8 de WALDO 4.0 obtienen mejor AP small. WALDO 4.2 planea entrenar las mismas redes desde pesos preentrenados propios.
- La versión M 4.1.2 empeora Truck AP (0,6316 → 0,6091) y el recall medio en objetos diminutos (0,4663 → 0,4307) respecto a la M original. En un conjunto separado de imágenes aéreas a confianza 0,25 produjo más falsos positivos y detectó menos personas. Si el caso de uso depende de detección de personas o camiones, conviene comparar ambas versiones sobre imágenes propias antes de cambiar.
- Los resultados provienen de una única semilla de entrenamiento por modelo, lo que limita la robustez estadística de las comparativas.
- El conjunto de validación es de 710 imágenes; no se documenta evaluación en conjuntos externos ni de dominio cruzado.
- La métrica principal (AP small) se define sobre objetos de hasta 1.024 px² en entrada de 640 × 640; el rendimiento en objetos grandes no se desglosa.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no se documentan cláusulas adicionales ni obligaciones de atribución más allá de las estándar de MIT.
- No se documentan sesgos por clase, condiciones de iluminación, altitud de captura ni resolución de imagen más allá de la entrada de 640 × 640.
- Modelo exclusivamente de visión: no soporta texto, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/MirilAI/WALDO41-YOLOv26
- Script de inferencia: https://huggingface.co/MirilAI/WALDO41-YOLOv26/resolve/main/inference.py
- Checkpoints Ultralytics (N/S/M/L): https://huggingface.co/MirilAI/WALDO41-YOLOv26/resolve/main/ultralytics/waldo41-yolov26n-p2-obnubilated.pt · .../waldo41-yolov26s-p2-obnubilated.pt · .../waldo41-yolov26m-p2-obnubilated.pt · .../waldo41-yolov26l-p2-obnubilated.pt
- Exportaciones ONNX (N/S/M/L): https://huggingface.co/MirilAI/WALDO41-YOLOv26/resolve/main/onnx/waldo41-yolov26n-p2-obnubilated.onnx · .../waldo41-yolov26s-p2-obnubilated.onnx · .../waldo41-yolov26m-p2-obnubilated.onnx · .../waldo41-yolov26l-p2-obnubilated.onnx
- Checkpoints propios (N/S/M/L): https://huggingface.co/MirilAI/WALDO41-YOLOv26/resolve/main/weights/waldo41-yolov26n-p2-obnubilated.pt · .../waldo41-yolov26s-p2-obnubilated.pt · .../waldo41-yolov26m-p2-obnubilated.pt · .../waldo41-yolov26l-p2-obnubilated.pt
- Checkpoint M original y exportaciones: https://huggingface.co/MirilAI/WALDO41-YOLOv26/tree/75add1ffe4cdb55e7519eccb5c58cf6e1ae44bb3
