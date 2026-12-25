# dronefreak/brackish-yolov8m

## Resumen

YOLOv8m ajustado (fine-tuned) sobre el conjunto de datos Brackish Underwater para detección de objetos en vídeo subacuático de agua salobre. Lo desarrolla el usuario dronefreak a partir de la arquitectura Ultralytics YOLOv8m, y la receta de entrenamiento y evaluación se publica en el repositorio DetectionBench. El modelo resuelve la localización y clasificación de seis clases de fauna marina (cangrejo, pez, medusa, gamba, pez pequeño y estrella de mar) en imágenes captadas a 9 metros de profundidad.

Es relevante porque demuestra que un detector de 25,9 millones de parámetros puede alcanzar 86,04 de mAP@50-95 en un dominio difícil (baja visibilidad, agua salobre y desequilibrio severo de clases) con una latencia de red de 1,93 ms en TensorRT bf16 sobre una RTX 4070 SUPER, lo que abre la puerta a inferencia en tiempo real (518 FPS) en hardware de consumo para monitorización marina.

El contexto y los idiomas no aplican: es un modelo de visión por computador sin componente de lenguaje. Los pesos se distribuyen en el repositorio de Hugging Face (0,1 GB) bajo licencia AGPL-3.0 y se usan mediante la librería Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8m (Ultralytics), deteccion de objetos de una etapa |
| Parametros totales | 25.892.914 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; ventana de imagen de entrenamiento a 640 px) |
| Tipos de cuantizacion | No especificados en la model card; los pesos se publican como `best.pt` (PyTorch). Se menciona un motor TensorRT bf16 solo en la medicion de latencia |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`); tags del Hub incluyen `safetensors` |
| Coste computacional | 78,9 GFLOPs a 640 px |
| Clases detectadas | crab, fish, jellyfish, shrimp, small_fish, starfish |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una etapa de la familia Ultralytics, con backbone convolucional, cuello de tipos de característica agregada y cabeza de detección sin anclas (anchor-free). El modelo parte de los pesos preentrenados de Ultralytics/YOLOv8 y se ajusta sobre el conjunto Brackish Underwater, exportado a formato YOLO mediante Roboflow y pre-redimensionado a 1920x1080.

La configuración de entrenamiento reportada es: 500 épocas, paciencia 100, tamaño de lote 32, resolución de entrada 640 px con ajuste automático, tasa de aprendizaje 0,001 y semilla 0. La evaluación oficial usa el comando `val` de Ultralytics con confianza mínima 0,001 e IoU 0,7; la precisión y la recocha se miden en el punto de mejor F1.

El conjunto está fuertemente desbalanceado: `crab` (34,6 %) y `small_fish` (30,4 %) representan cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases minoritarias. Aproximadamente el 15 % de las imágenes no contienen ningún objeto anotado (fotogramas solo de fondo, parte del diseño de visibilidad variable del conjunto).

## Capacidades

- Detección de objetos en imágenes subacuáticas de agua salobre con seis clases: cangrejo, pez, medusa, gamba, pez pequeño y estrella de mar.
- Localización con cajas delimitadoras y puntuaciones de confianza por detección (salida estándar de YOLOv8).
- Inferencia en tiempo real: 518 FPS en red (sin NMS) con TensorRT bf16, lote 1, en RTX 4070 SUPER.
- Ejecución sobre imágenes individuales o vídeo mediante la API `model.predict` de Ultralytics.
- No soporta lenguaje natural, tool calling, razonamiento multi-paso ni agentes.
- No dispone de modo de pensamiento ni de capacidades de audio.
- Capacidades multilingües: no aplican.

## Casos de uso

- Monitorización de fauna marina en tiempo real: el modelo puede procesar flujos de vídeo de cámaras subacuáticas fijas a 640 px y detectar cangrejos, peces y estrellas de mar con 98,69 de precisión y 98,71 de recocha, adecuado para censos automáticos en instalaciones como la del Limfjords bridge (Dinamarca).
- Investigación ecológica en agua salobre: con 99,19 de mAP@50 en el conjunto de prueba, sirve como línea base reproducible (receta DetectionBench) para comparar futuros detectores en el mismo dataset.
- Sistemas de alerta para acuicultura: la detección de `shrimp` y `jellyfish`, aunque con menor exactitud por el desequilibrio de clases, permite prototipar alertas de presencia de medusas o gambas en estanques y viveros.
- Vigilancia de biodiversidad con drones o ROV: el tamaño de 25,9 M parámetros y la latencia de 1,93 ms permiten embeber el modelo en plataformas con GPU de consumo (RTX 4090, RTX 4070, Jetson) para inspecciones remotas.
- Automatización de etiquetado: el alto mAP@50 permite preanotar fotogramas de nuevas campañas subacuáticas y reducir el trabajo manual de anotadores antes del ajuste fino.
- Clasificación de estrellas de mar y cangrejos con alta exactitud: la clase `starfish` alcanza 99,4 de mAP@50-95 y `crab` 95,2 de mAP@50-95, lo que permite usos concretos como conteo de individuos en transectos de fondo marino.
- Integración en pipelines de visión con Ultralytics: la API `YOLO` estándar permite desplegar el modelo junto a otros modelos del zoo Brackish (YOLOv8s, YOLO11x, YOLO26m) para comparar familias con la misma receta.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test, 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precisión y recocha en mejor F1; latencia TensorRT bf16, lote 1, RTX 4070 SUPER, red sin NMS; exactitud medida en PyTorch, no en el motor bf16):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 99,19 |
| mAP@50-95 (%) | 86,04 |
| Precision (%) | 98,69 |
| Recall (%) | 98,71 |
| Parametros | 25,9 M |
| FLOPs | 78,9 B @ 640 px |
| Latencia | 1,93 ms (518 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,2 |
| fish | 99,49 | 90,19 |
| jellyfish | 97,86 | 73,83 |
| shrimp | 99,5 | 79,27 |
| small_fish | 99,27 | 78,37 |
| starfish | 99,5 | 99,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la model card. Con 25,9 M parámetros en precisión FP32 los pesos ocupan aproximadamente 104 MB, y en FP16/bf16 unos 52 MB; con activaciones a 640 px la inferencia en lote 1 cabe holgadamente en cualquier GPU de consumo (estimación del editor, no dato del autor).
- GPU recomendadas: RTX 4070 SUPER (referencia de latencia declarada). Por tamaño y latencia, cabe en RTX 4090, RTX 3090, RTX 4070, A100, H100 y Jetson Orin.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para inferencia a 640 px en lote 1 (estimación; no confirmado por el autor).
- Opciones de despliegue: Ultralytics (PyTorch), TensorRT (bf16, medido por el autor), y en general los formatos de exportación de Ultralytics (ONNX, TFLite, CoreML, OpenVINO); no se menciona llama.cpp ni Ollama porque no aplica.
- Latencia y throughput: 1,93 ms por imagen y 518 FPS con TensorRT bf16 en RTX 4070 SUPER, sin incluir NMS.

## Comparativa con modelos similares

Modelos del zoo Brackish Underwater (misma receta DetectionBench, mismo split de test, latencia TensorRT bf16 en RTX 4070 SUPER a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Parametros aprox. |
|---|---:|---:|---:|---:|---:|---|
| YOLOv8s | 99,30 | 85,65 | 99,36 | 98,53 | 0,79 | ~11 M (no declarado) |
| **YOLOv8m** | **99,19** | **86,04** | **98,69** | **98,71** | **1,93** | **25,9 M** |
| YOLO11x | 98,89 | 86,30 | 98,84 | 98,25 | 4,32 | no declarado |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 | no declarado |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 | no declarado |

YOLOv8m ocupa el segundo mejor mAP@50-95 (86,04) del zoo, solo por detrás de YOLO11x (86,30) que es más lento (4,32 ms) y del que no se declaran parámetros. Frente a YOLOv8s, pierde 0,11 puntos de mAP@50 pero gana 0,39 en mAP@50-95 y en recocha (98,71 frente a 98,53), a costa de 2,4 veces más latencia. Frente a YOLO26m, gana 0,45 puntos de mAP@50 y 0,11 en mAP@50-95 con 1,4 puntos más de recocha y 0,2 ms de latencia adicional.

## Limitaciones y advertencias

- Sesgo geográfico y de captura: todo el material procede de una única cámara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca). No se ha probado la generalización a otras cámaras, localidades ni tipos de agua (salobre frente a marina o dulce).
- Desequilibrio severo de clases: `crab` (34,6 %) y `small_fish` (30,4 %) dominan el conjunto; `shrimp` (1,46 %) y `jellyfish` (1,82 %) son raras. La precisión por clase en las minoritarias se mide sobre muy pocos ejemplos, por lo que las métricas de `jellyfish` (73,83 de mAP@50-95) pueden ser poco estables.
- Riesgo de falsos positivos y negativos en escenas con poca visibilidad: el 15 % de las imágenes del conjunto son fotogramas solo de fondo, lo que ayuda a calibrar el modelo pero no elimina el riesgo de alucinación de detecciones en fondos complejos.
- Procedencia de dos saltos: el conjunto se convirtió a formato YOLO mediante una exportación de terceros de Roboflow, no directamente del vídeo anotado original, y las imágenes están pre-redimensionadas a 1920x1080.
- Licencia AGPL-3.0: impone obligaciones de compartir código fuente derivado si se distribuye el modelo o un servicio que lo use; para uso comercial cerrado es necesario revisar estas condiciones. El dataset Brackish es CC BY-SA 4.0 (atribución y compartir igual).
- Métricas de precisión y recocha dependen del umbral de confianza en el mejor F1; mAP@50-95 es la métrica recomendada para comparaciones.
- No se han publicado resultados de benchmarks en otros dominios (COCO, VisDrone ni similares).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8m
- Conjunto de datos Brackish: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (CVPR Workshops 2019): Pedersen, Haurum, Gade, Moeslund y Madsen, "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility"
