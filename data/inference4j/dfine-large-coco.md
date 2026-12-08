# inference4j/dfine-large-coco

## Resumen

D-FINE Large (COCO) en formato ONNX es la exportación del detector de objetos D-FINE en su variante *large*, entrenado sobre el conjunto COCO 2017 con 80 clases. D-FINE, acrónimo de *Redefine Bounding Box Regression for DETR-based Object Detection*, es un trabajo del grupo de Peng et al. en la USTC que reformula la regresión de cajas del DETR para mejorar precisión y velocidad de convergencia. Este repositorio concreto es un espejo sin modificaciones del export de `onnx-community`, publicado por `inference4j` para su uso desde una librería de inferencia en Java.

El modelo resuelve detección de objetos genérica en imágenes RGB de 640×640 píxeles, devolviendo hasta 300 detecciones con logits por clase y cajas normalizadas. Su interés principal es la licencia Apache-2.0: ofrece una alternativa comercialmente permisiva y no copyleft frente a detectores YOLO (YOLOv8, YOLO26) que se distribuyen bajo AGPL-3.0, lo que simplifica su integración en productos propietarios.

Arquitectónicamente es un transformer detector de la familia DETR, sin Non-Maximum Suppression en post-proceso, con un tamaño de repositorio de 0,1 GB en formato ONNX. No se dispone de información sobre el número exacto de parámetros en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE Large (transformer detector de la familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 640×640) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

D-FINE es un detector basado en transformer de la estirpe DETR. La innovación central del trabajo original es la redefinición de la regresión de cajas delimitadoras: en lugar de predecir directamente las coordenadas, el modelo reformula la tarea para estabilizar y acelerar el entrenamiento del decodificador DETR, mejorando la calidad de las cajas predichas. El export ONNX mantiene la arquitectura completa del detector, con entrada `pixel_values` de forma `[batch, 3, 640, 640]` en RGB normalizado a 0-1 (redimensionado bilineal, sin letterbox) y dos salidas: `logits` de forma `[batch, 300, 80]` (logits crudos, requieren sigmoide) y `pred_boxes` de forma `[batch, 300, 4]` en formato normalizado `[cx, cy, w, h]`.

El entrenamiento se realizó sobre COCO 2017 con 80 clases. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset más allá de COCO, ni si se aplicaron etapas de refinamiento posteriores. El post-proceso recomendado consiste en convertir `[cx, cy, w, h]` a `[x1, y1, x2, y2]` escalado a las dimensiones de la imagen y filtrar por umbral de confianza superior a 0,5; no se requiere NMS.

## Capacidades

- Detección de objetos en imágenes RGB con 80 clases del estándar COCO (personas, vehículos, animales, mobiliario, alimentos, etc.).
- Salida de hasta 300 detecciones por imagen con puntuación por clase y caja delimitadora.
- Inferencia sin Non-Maximum Suppression, lo que simplifica el pipeline de post-proceso.
- Ejecución en formato ONNX, compatible con runtimes ONNX (ONNX Runtime, entre otros) y con la librería Java inference4j mediante `DetrDetector.dfineLarge()`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual de detección.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje natural.
- No se documentan capacidades adicionales como segmentación, pose o clasificación de imagen completa.

## Casos de uso

- Moderación de contenido visual: el detector puede filtrar imágenes que contengan personas, armas u objetos sensibles antes de su publicación, aprovechando su licencia Apache-2.0 para integrarse en plataformas propietarias sin obligaciones copyleft.
- Analítica de videovigilancia: procesar fotogramas de cámaras de seguridad para contar personas o vehículos en escenas urbanas, con post-proceso directo por umbral de confianza y sin NMS.
- Inventario y logística: detectar productos o palés en imágenes de almacén para tareas de control de stock, usando las 80 clases COCO o afinando el modelo sobre un dataset propio.
- Automoción y conducción asistida: identificar peatones, vehículos, señales y semáforos en imágenes de cámara frontal, como componente de un pipeline de percepción.
- Procesamiento de imágenes en aplicaciones Java: integrar detección de objetos en servicios backend con JVM mediante inference4j, sin depender de Python en producción.
- Análisis de imágenes en investigación: servir como baseline reproducible para comparar detectores DETR frente a YOLO en experimentos académicos, con pesos ONNX estables y licencia permisiva.
- Pre-etiquetado de datasets: generar cajas candidatas automáticamente para acelerar el etiquetado humano en proyectos de visión por computador.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| COCO AP (val2017) | 54,0 |

El dato de COCO AP procede de los autores originales de D-FINE, según indica la model card. No se han publicado en la información disponible resultados desglosados por categoría, latencia ni throughput para este export ONNX concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,1 GB, por lo que los pesos en FP32 ocupan del orden de 100 MB y la inferencia con batch pequeño requiere pocos cientos de MB adicionales para activaciones.
- GPU recomendadas: no se especifican en la model card. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder ejecutar el modelo en FP32 con batch 1.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma con datos oficiales.
- Opciones de despliegue: ONNX Runtime (principal), inference4j para Java; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de detección.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | COCO AP | Licencia |
|---|---|---|---|---|---|
| D-FINE Large (este modelo) | Transformer DETR | no disponible | 640×640 | 54,0 | Apache-2.0 |
| YOLOv8 (variantes grandes) | CNN | no disponible en esta ficha | entrada configurable | no disponible | AGPL-3.0 |
| YOLO26 | CNN | no disponible en esta ficha | entrada configurable | no disponible | AGPL-3.0 |
| DETR original | Transformer DETR | no disponible en esta ficha | 800×1333 típico | no disponible | Apache-2.0 |

La comparativa se limita a lo indicado en la model card: D-FINE se presenta como alternativa no copyleft a YOLOv8 y YOLO26, cuya licencia AGPL-3.0 restringe el uso comercial cerrado. No se dispone de cifras de parámetros ni de AP de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; objetos fuera de ese vocabulario no se reconocerán correctamente.
- Entrada fija de 640×640 con redimensionado bilineal sin letterbox: objetos muy pequeños o con relaciones de aspecto extremas pueden degradarse.
- Es un modelo de visión sin capacidades de lenguaje, razonamiento ni tool calling; no debe confundirse con un modelo generativo.
- No se documentan sesgos específicos, pero al entrenarse sobre COCO hereda los desequilibrios de ese dataset (por ejemplo, sobrerrepresentación de escenas cotidianas y de determinadas categorías).
- Riesgo de falsos positivos y negativos inherente a la detección; el umbral de 0,5 es una recomendación, no un valor óptimo universal.
- No se dispone de información sobre cuantizaciones ni sobre rendimiento verificado del export ONNX frente al modelo PyTorch original.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución del trabajo original (USTC / Peng et al.).
- El repositorio tiene solo 50 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inference4j/dfine-large-coco
- Modelo original: https://huggingface.co/ustc-community/dfine-large-coco
- Export ONNX de referencia: https://huggingface.co/onnx-community/dfine_l_coco-ONNX
- Repositorio de código D-FINE: https://github.com/Peterande/D-FINE
- Librería inference4j: https://github.com/inference4j/inference4j
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
