# Arm/yolov8s-seg-int8-xnnpack-executorch

## Resumen

Este repositorio contiene una versión optimizada para Arm de yolov8s-seg, un modelo de segmentación de instancias de la familia YOLOv8 desarrollada por Ultralytics. La versión que nos ocupa ha sido cuantizada a INT8 mediante post-training quantization estática y exportada al formato ExecuTorch (`.pte`), con el objetivo de ejecutarse de forma eficiente en sistemas Edge Linux basados en arquitecturas Arm. El trabajo lo publica el equipo de Arm dentro de su programa de modelos optimizados para su ecosistema.

El modelo resuelve el problema de la segmentación de instancias (detección de objetos más máscaras por instancia) en dispositivos de bajos recursos, como una Raspberry Pi 5 con CPU Cortex-A76. Frente al baseline FP32, la versión optimizada reduce el tamano del modelo de 45,26 MB a 19,19 MB (2,36x menor) y la latencia p50 de 1390,54 ms a 773,70 ms (1,80x más rápida), con una pérdida de precisión de aproximadamente 1,28 puntos porcentuales en Segm mAP@0.5:0.95 sobre COCO 2017.

Es relevante porque demuestra un flujo completo de conversión, cuantización y validación de un modelo de visión popular en un runtime de borde (ExecuTorch con delegado XNNPACK y KleidiAI), ofreciendo métricas reproducibles de latencia, memoria y precisión en hardware Arm de consumo. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-seg (detector de instancias con cabeza de segmentación), exportado a ExecuTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | INT8 estática (PTQ): pesos simétricos por canal, activaciones afines por tensor |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de clase en inglés según COCO) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ExecuTorch (`.pte`) |
| Resolucion de entrada | 640x640 |
| Tamano del modelo | 19,19 MB (INT8) frente a 45,26 MB del baseline |
| Memoria pico | 103,41 MB |
| Runtime | ExecuTorch 1.1.0, backend XNNPACK + KleidiAI (CPU, 1 hilo) |

## Arquitectura y entrenamiento

El modelo base es yolov8s-seg de Ultralytics, una red de la familia YOLOv8 orientada a segmentación de instancias. La arquitectura combina un backbone y una neck de tipo CNN con una cabeza que produce simultáneamente cajas, clases y prototipos de máscara; la salida final se compone de predicciones y proto-máscaras. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición exacta del dataset de entrenamiento original ni si hubo fases de RLHF o ajuste fino adicional, más allá de que el modelo base se entrena sobre COCO y otros conjuntos habituales de Ultralytics.

La innovación técnica de esta versión reside en el pipeline de optimización de Arm: conversión a ExecuTorch mediante captura PT2E, preparación y conversión, con lowering a XNNPACK; las predicciones y proto-máscaras se envuelven en un único tensor de salida combinado (ExecuTorch requiere salida de un solo tensor), seguido de cirugía de grafo post-cuantización para eliminar pares Q/DQ residuales. La cuantización INT8 estática se realiza con `XNNPACKQuantizer` y observador de histograma, calibrada sobre 2000 imágenes de COCO 2017 seleccionadas aleatoriamente. Se excluyen de la cuantización la cabeza de segmentación (salvo el bloque autocontenido `proto.cv2`) y la primera convolución, para mantener la precisión dentro de rangos aceptables.

## Capacidades

- Segmentación de instancias: genera máscaras por instancia además de cajas y clases sobre imágenes de entrada de 640x640.
- Detección de objetos: la cabeza de YOLOv8s proporciona localización y clasificación de las instancias segmentadas.
- Inferencia en dispositivos de borde: pensado para ejecutarse en CPU Arm (Cortex-A76 y similares) mediante ExecuTorch y XNNPACK/KleidiAI.
- Ejecución single-thread: el benchmark de referencia se midió con 1 hilo, lo que facilita su despliegue en sistemas con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión adicional ni audio; sus capacidades se limitan a la segmentación de imágenes.

## Casos de uso

- Vigilancia y conteo en el borde: desplegar el modelo en una Raspberry Pi 5 o dispositivo Arm similar para segmentar personas u objetos en tiempo casi real (aproximadamente 1,29 fps en la referencia) sin depender de la nube, gracias a su tamano de 19,19 MB y 103,41 MB de memoria pico.
- Automatización industrial con visión: inspección de piezas o detección de defectos en líneas de producción donde el cómputo debe residir localmente y el presupuesto de memoria es reducido.
- Robótica de bajo consumo: segmentación de escenas para navegación o manipulación en robots con CPU Arm, aprovechando la latencia p50 de 773,70 ms en la configuración de referencia.
- Análisis de imágenes en dispositivos IoT: procesamiento de imágenes de cámaras conectadas en el propio dispositivo, reduciendo ancho de banda y preservando la privacidad al no enviar datos a servidores externos.
- Prototipado y evaluación de pipelines de cuantización: usar los ficheros de benchmark y el ejemplo de inferencia incluidos para reproducir el flujo de conversión a ExecuTorch y validar el impacto de INT8 en precisión y latencia antes de adoptarlo en producción.
- Aplicaciones de conteo y segmentación en agricultura o medio ambiente: segmentación de cultivos, frutos o fauna en imágenes capturadas por drones o sensores desplegados en campo con hardware Arm de bajo consumo.
- Preprocesado en pipelines de visión mayores: usar las máscaras y cajas generadas como entrada para etapas posteriores (seguimiento, análisis de área, clasificación) en sistemas empotrados.

## Benchmarks y rendimiento

Resultados medidos en Raspberry Pi 5 (Cortex-A76, 4 núcleos a 2,4 GHz, 8 GB de RAM, Raspberry Pi OS 64-bit basado en Debian 13) con ExecuTorch 1.1.0, XNNPACK + KleidiAI, 1 hilo, batch 1 y entrada 640x640.

| Metrica | Baseline (FP32) | Arm optimizado (INT8) | Mejora |
|---|---:|---:|---:|
| Tamano del modelo (MB) | 45,26 | 19,19 | 2,36x menor |
| Latencia p50 (ms) | 1390,54 | 773,70 | 1,80x más rápida |
| Latencia p90 (ms) | 1391,94 | 774,23 | 1,80x más rápida |
| Latencia p99 (ms) | 1395,78 | 775,93 | 1,80x más rápida |
| Tiempo de carga (ms) | 84,74 | 36,48 | 2,32x más rápido |
| Tiempo hasta primera inferencia (ms) | 1415,03 | 797,45 | 1,77x más rápido |
| Memoria pico (MB) | 147,70 | 103,41 | 1,43x menos |
| Memoria media (MB) | 146,97 | 102,48 | 1,43x menos |
| FPS | 0,72 | 1,29 | 1,79x |

Precisión sobre COCO 2017 val2017 (5000 imágenes):

| Metrica | Baseline | Arm optimizado | Cambio |
|---|---:|---:|---:|
| Segm mAP@0.5:0.95 (%) | 36,46 | 35,18 | -1,28 pp |
| Segm mAP@0.5 (%) | 57,61 | 56,32 | -1,29 pp |
| Segm mAP@0.75 (%) | 38,65 | 37,41 | -1,24 pp |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Memoria pico medida de 103,41 MB en la configuración de referencia.
- GPU recomendadas: no aplica; el backend es XNNPACK + KleidiAI sobre CPU Arm.
- Cabe en hardware de consumo: sí, validado en Raspberry Pi 5 (Cortex-A76, 8 GB de RAM). Debería funcionar en otras CPUs Arm con soporte de ExecuTorch y XNNPACK.
- Opciones de despliegue: ExecuTorch 1.1.0 con delegado XNNPACK y KleidiAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: p50 de 773,70 ms y 1,29 fps en la referencia (1 hilo, batch 1, 640x640). El modelo se midió con 1 hilo; el rendimiento puede variar en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Arm/yolov8s-seg-int8-xnnpack-executorch | no disponible | 640x640 | ExecuTorch (.pte) INT8 | AGPL-3.0 | Optimizado para Arm Edge Linux; 19,19 MB, 773,70 ms p50 en RPi 5 |
| Ultralytics/YOLOv8 (yolov8s-seg base) | no disponible | 640x640 | PyTorch | AGPL-3.0 | Modelo original FP32; 45,26 MB, 1390,54 ms p50 en la misma referencia |
| Otros modelos de segmentación de instancias (Mask R-CNN, etc.) | no disponible | variable | PyTorch/ONNX | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa con alternativas fuera de la familia YOLOv8.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: aproximadamente 1,28 puntos porcentuales en Segm mAP@0.5:0.95 respecto al baseline; debe reevaluarse sobre datos propios antes de usar en producción.
- Rendimiento medido únicamente en Raspberry Pi 5 con 1 hilo; no se garantiza un rendimiento idéntico en otras plataformas Arm.
- Modelo de visión limitado a segmentación de instancias; no genera texto ni razona, y no soporta tool calling ni agentes.
- Clases limitadas al conjunto de COCO (80 categorías); no está pensado para dominios fuera de esa taxonomía sin reentrenamiento.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; revisar implicaciones antes de uso comercial.
- Riesgo de alucinación en el sentido de detecciones falsas o máscaras imprecisas en escenas con oclusiones, objetos pequenos o condiciones de iluminación adversas.
- El formato ExecuTorch `.pte` requiere el runtime adecuado; no es directamente compatible con ecosistemas como PyTorch, ONNX o llama.cpp.
- No se dispone de información sobre sesgos específicos del modelo base más allá de los inherentes al dataset COCO.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Arm/yolov8s-seg-int8-xnnpack-executorch
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/yolov8s-seg-int8-xnnpack-executorch/yolov8s-seg-int8-v2-pte
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLOv8
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html
