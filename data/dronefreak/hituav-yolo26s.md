# dronefreak/hituav-yolo26s

## Resumen

`dronefreak/hituav-yolo26s` es un modelo de detección de objetos ajustado a partir de Ultralytics YOLO26s sobre el conjunto de datos HIT-UAV, un corpus de imágenes térmicas infrarrojas capturadas desde vehículos aéreos no tripulados (UAV) a altitudes de entre 60 y 130 metros. Lo publica el usuario dronefreak en Hugging Face y está pensado para detectar personas, coches, bicicletas y otros vehículos en escenas aéreas térmicas.

El modelo pesa 10,0 millones de parámetros (9.988.944 según los metadatos del Hub), consume 22,8 GFLOPs a 640 píxeles y se distribuye en formato safetensors con la librería Ultralytics, lo que permite cargarlo con una sola llamada a `hf_hub_download` y ejecutarlo con `YOLO(...).predict(...)`. Su relevancia radica en que ofrece un punto de equilibrio entre precisión y latencia dentro de la familia YOLO26: alcanza 87,76 mAP@50 y 58,63 mAP@50-95 en el split de test de HIT-UAV con solo 0,87 ms de latencia de red en TensorRT bf16 sobre una RTX 4070 SUPER, situándose por delante de YOLOv8s, YOLO11x y RF-DETR Small con un coste computacional menor que la mayoría.

La ficha se publica en el contexto de la familia YOLO26 (arXiv:2606.03748) y del marco de evaluación DetectionBench, que unifica la receta de entrenamiento y la métrica para comparar modelos de detección en el mismo conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics YOLO26), red de detección de objetos en una etapa |
| Parametros totales | 9.988.944 (10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible en la model card; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo de 0,1 GB; incluye `best.pt` para Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Ultralytics YOLO26 (variante s) sobre HIT-UAV. La arquitectura es una red de detección en una etapa propia de la familia YOLO26, con 10,0 M de parámetros y 22,8 GFLOPs a 640 píxeles. El autor indica que la evaluación se hizo con Ultralytics 8.4.153, que ejecuta YOLO26 con NMS por defecto; con la cabeza sin NMS (`nms=False`) el resultado baja a 57,24 mAP@50-95.

El entrenamiento se realizó durante 150 épocas con parada temprana en la época 92, paciencia de 30, tamaño de lote 16, resolución de 640 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. El conjunto de datos es HIT-UAV, con imágenes térmicas infrarrojas tomadas por UAV a 60-130 m de altitud; el objeto mediano mide unos 20 px de ancho. Las clases son Person, Car, Bicycle y OtherVehicle. La clase OtherVehicle es muy rara (102 de 17.518 cajas de entrenamiento y 34 de 4.780 de test) pero representa una cuarta parte del mAP, por lo que pequeñas diferencias entre modelos pueden deberse solo a esa clase.

## Capacidades

- Detección de objetos en imágenes térmicas infrarrojas aéreas (UAV) en cuatro clases: Person, Car, Bicycle y OtherVehicle.
- Inferencia en tiempo real: 0,87 ms de red por imagen en TensorRT bf16 con lote 1 sobre RTX 4070 SUPER (1156 FPS, sin NMS).
- Ejecución mediante la librería Ultralytics con la API estándar `YOLO(...).predict(...)`.
- Evaluación y entrenamiento reproducibles con DetectionBench.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente.
- No hay soporte multilingüe ni modalidades de audio; la entrada es exclusivamente imagen.

## Casos de uso

- Vigilancia perimetral con drones térmicos: el modelo detecta personas y vehículos en imágenes infrarrojas capturadas a 60-130 m de altitud, adecuado para patrullas nocturnas o en condiciones de baja visibilidad donde RGB no funciona.
- Búsqueda y rescate: la detección de personas (93,43 mAP@50) permite localizar individuos en terreno abierto desde un UAV con cámara térmica, con 0,87 ms de latencia de red para procesar vídeo en tiempo real.
- Inspección de infraestructuras: la detección de coches (96,29 mAP@50) y bicicletas (92,46 mAP@50) facilita el recuento de vehículos en aparcamientos, carreteras o zonas industriales filmadas desde el aire.
- Monitorización de tráfico aéreo no tripulado: el modelo puede embarcarse en un dron o en una estación en tierra para contar vehículos en vías y detectar presencia humana en zonas restringidas.
- Análisis forense de grabaciones térmicas: al ejecutarse con Ultralytics y en formato safetensors, se puede procesar vídeo archivado en lotes para extraer detecciones y métricas por fotograma.
- Integración en pipelines de visión con TensorRT: el autor reporta 0,87 ms de red en bf16 sobre RTX 4070 SUPER, lo que permite desplegar el modelo en sistemas de borde con GPU de gama media para alertas en tiempo real.
- Benchmarking de modelos de detección térmica: al compartir receta con el resto del zoo HIT-UAV de DetectionBench, sirve como referencia reproducible para comparar arquitecturas YOLO y RF-DETR.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de HIT-UAV, a 640 px, con Ultralytics `val` (conf 0,001, IoU 0,7). Precisión y recall al mejor F1. Latencia medida con TensorRT bf16, lote 1, RTX 4070 SUPER, solo red (sin NMS); la precisión se midió en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 87,76 |
| mAP@50-95 | 58,63 |
| Precision | 87,77 |
| Recall | 83,47 |
| Parametros | 10,0 M |
| FLOPs | 22,8 B @ 640 px |
| Latencia | 0,87 ms (1156 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 93,43 | 51,76 |
| Car | 96,29 | 72,9 |
| Bicycle | 92,46 | 58,63 |
| OtherVehicle | 68,85 | 51,21 |

Comparativa del zoo HIT-UAV publicado por el autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| **YOLO26s** | **87,76** | **58,63** | **87,77** | **83,47** | **0,87** |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Latencia en TensorRT bf16, lote 1, RTX 4070 SUPER, solo red; YOLO y RF-DETR Nano/Small/Medium a 640 px, RF-DETR Large a 704 px. NMS de YOLO no incluido; RF-DETR no lo necesita.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 10,0 M de parámetros en bf16 el peso ocupa aproximadamente 20 MB, por lo que la VRAM vendrá dominada por el tamaño de la imagen de entrada (640 px) y el tamaño de lote.
- GPU recomendadas: RTX 4070 SUPER (donde el autor midió 0,87 ms con TensorRT bf16), A100, H100 y GPU de gama media-alta para despliegue en borde.
- Cabe en GPU consumer: sí; cualquier GPU con soporte para TensorRT bf16/FP16 y al menos unos pocos GB de VRAM, incluidas las RTX 30/40 y modelos inferiores.
- Opciones de despliegue: Ultralytics (PyTorch) y TensorRT bf16 (medido por el autor). Otras opciones como ONNX, OpenVINO o vLLM no se mencionan en la información disponible; vLLM no aplica a un modelo de detección.
- Latencia y throughput: 0,87 ms de red por imagen (1156 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hituav-yolo26s | 10,0 M | 640 px | 87,76 | 58,63 | AGPL-3.0 | Hugging Face |
| YOLO26m (HIT-UAV) | no disponible | 640 px | 89,34 | 60,45 | AGPL-3.0 | zoo DetectionBench |
| RF-DETR Small (HIT-UAV) | no disponible | 640 px | 87,22 | 57,54 | no disponible | zoo DetectionBench |
| YOLOv8s (HIT-UAV) | no disponible | 640 px | 87,19 | 57,7 | AGPL-3.0 | zoo DetectionBench |
| YOLO11x (HIT-UAV) | no disponible | 640 px | 86,85 | 58,34 | AGPL-3.0 | zoo DetectionBench |

YOLO26s ocupa la cuarta posición en mAP@50 del zoo publicado y es el segundo más rápido (0,87 ms) por detrás de YOLO26n (0,53 ms); RF-DETR Small ofrece 10,36 ms de latencia mayor a cambio de 0,54 puntos menos de mAP@50.

## Limitaciones y advertencias

- Entrenado y evaluado solo con imágenes térmicas infrarrojas capturadas por UAV a 60-130 m; no se ha probado con imágenes RGB ni con otras cámaras térmicas.
- El objeto mediano ocupa aproximadamente 20 px de ancho, por lo que la detección de objetos muy pequeños o muy lejanos puede degradarse.
- El split oficial de HIT-UAV incluye fotogramas del mismo vuelo en entrenamiento y test, por lo que se esperan puntuaciones más bajas en vuelos nuevos.
- El vídeo de demostración utiliza dos clips publicados por los autores de HIT-UAV, algunos de cuyos fotogramas están en el conjunto de entrenamiento.
- `OtherVehicle` es una clase muy rara (102 de 17.518 cajas en entrenamiento y 34 de 4.780 en test) pero cuenta para una cuarta parte del mAP; las diferencias pequeñas entre modelos pueden deberse solo a esta clase.
- Con la cabeza sin NMS (`nms=False`) la puntuación baja a 57,24 mAP@50-95.
- La precisión y el recall declarados están al mejor F1 y siguen la convención de cada framework; pueden no ser directamente comparables entre familias.
- Licencia AGPL-3.0: impone obligaciones de copyleft para usos comerciales y de red; revisar antes de integrar en productos propietarios. HIT-UAV es CC BY 4.0, por lo que hay que acreditar a los autores del dataset.
- Existe riesgo de alucinación de detecciones en escenas térmicas fuera de dominio (objetos con firmas térmicas inusuales, oclusiones, condiciones extremas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-yolo26s
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLO26: https://arxiv.org/abs/2606.03748
- Paper HIT-UAV (Scientific Data, 2023): https://doi.org/10.1038/s41597-023-02066-6
