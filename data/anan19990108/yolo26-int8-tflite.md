# anan19990108/yolo26-int8-tflite

## Resumen

YOLO26n W8A8 TFLite es una exportación cuantizada a INT8 del detector de objetos YOLO26n de Ultralytics, publicada por el usuario anan19990108. No se trata de un modelo de lenguaje ni de un modelo fundacional nuevo, sino de un artefacto de despliegue: un grafo TFLite de 2,72 MiB que emplea pesos y activaciones de 8 bits (W8A8) manteniendo entradas y salidas en FP32. El modelo base es Ultralytics/YOLO26 en su variante "n" (nano), pensada para inferencia en CPU y dispositivos de borde.

El problema que resuelve es el de llevar un detector YOLO26 a entornos sin GPU y con presupuesto de memoria muy reducido, manteniendo el pipeline de pre/post-procesado del export original. La entrada es una imagen RGB FP32 de 640×640 normalizada a [0,1] con letterbox centrado, y las salidas son dos tensores separados: cajas `[1,4,8400]` y puntuaciones de clase `[1,80,8400]`, ambas FP32. El post-procesado (NMS, decodificación) corre a cargo del usuario.

Es relevante ahora porque YOLO26 es una familia reciente de Ultralytics y este repositorio documenta un ensayo de cuantización reproducible, con checksums, versión del conversor y un pequeño conjunto de validación. Aun así, la propia model card advierte de que la precisión etiquetada (AP) no está reportada y de que el holdout es de solo nueve fotogramas sin etiquetar, por lo que la calidad de la cuantización no está demostrada de forma rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de objetos de la familia YOLO26 (variante nano), exportada a grafo TFLite |
| Parametros totales | no disponible (el artefacto pesa 2,72 MiB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640×3) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones INT8; entrada y salidas FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (`.tflite`), más fichero de checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo es una red convolucional de detección de objetos de una sola etapa, correspondiente a la variante nano de YOLO26 de Ultralytics, convertida a TFLite con cuantización completa de pesos y activaciones a INT8. El grafo mantiene la interfaz del export FP32 de origen: entrada `[1,640,640,3]` en FP32 dentro de [0,1] y dos salidas FP32 separadas, cajas `[1,4,8400]` y puntuaciones de clase `[1,80,8400]`, lo que implica 8400 anclas y 80 clases (el conjunto COCO).

El entrenamiento no se ha realizado en este repositorio: el autor parte del checkpoint público `yolo26n.pt` de Ultralytics en la revisión `070ac3c51435984d992ba92eb3f234daf4e4500d`. La model card documenta que las 88 constantes convolucionales emparejadas coinciden con los pesos fusionados del checkpoint original con un error L2 relativo de 1e-6, lo que respalda la fidelidad de la conversión de pesos. La calibración para determinar los rangos de activación se realizó con un conjunto del que solo se indica el tamaño en el informe de evaluación, no su composición. No hay información sobre RLHF, DPO ni técnicas de alineación, por tratarse de un modelo de visión supervisado.

## Capacidades

- Detección de objetos en imágenes: 80 clases del conjunto COCO, con salida de cajas y puntuaciones por clase.
- Inferencia en CPU mediante el intérprete `ai-edge-litert` de Google, sin requisito de GPU.
- Ejecución en dispositivos de borde gracias al tamaño reducido del grafo (2,72 MiB) y a la aritmética INT8.
- Preprocesado definido: redimensionado con letterbox centrado y relleno negro, normalización a [0,1].
- Post-procesado delegado al usuario: el modelo no aplica NMS ni umbralizado internamente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión-lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Detección en dispositivos de borde sin GPU: el grafo INT8 de 2,72 MiB cabe en microcontroladores de gama alta o SBCs (Raspberry Pi, Coral) y permite ejecutar detección COCO a 640×640 con `ai-edge-litert`, sin dependencias de CUDA.
- Aplicaciones móviles Android/iOS con TFLite: integración directa del `.tflite` en el runtime de TensorFlow Lite para tareas de conteo de personas, detección de vehículos o señalización en tiempo real.
- Prefiltrado en pipelines de visión por computador: usar el detector como etapa rápida de propuesta de regiones antes de un modelo más pesado o de un clasificador específico de dominio.
- Monitorización de vídeo en cámaras IP con CPU limitada: al no requerir GPU, se puede desplegar en el propio dispositivo de captura y enviar solo las detecciones aguas arriba.
- Prototipado y validación de cuantización: sirve como referencia reproducible para comparar el impacto de W8A8 frente al export FP32 en tareas de detección, gracias a los checksums y al informe de evaluación incluidos.
- Sistemas de robótica o automatización de bajo consumo: detección de obstáculos u objetos en plataformas embebidas donde el consumo energético y la memoria son críticos.
- Docencia y experimentación: ejemplo mínimo y ligero para estudiar el flujo completo de exportación, calibración y despliegue de un detector YOLO en TFLite.

## Benchmarks y rendimiento

La model card no reporta AP etiquetada ("Labeled AP is unreported"). Solo se documenta una comparación sobre nueve fotogramas de holdout sin etiquetar:

| Metrica | FP32 | INT8 |
|---|---|---|
| Detecciones totales | 45 | 82 |
| Coincidencias misma clase a IoU ≥ 0,50 | — | 19 |
| AP etiquetada | no reportada | no reportada |

No se han publicado resultados de benchmarks estándar (COCO mAP, latencia, throughput) en la información disponible. El aumento de detecciones en INT8 (82 frente a 45) y el bajo número de coincidencias (19) sugieren un posible incremento de falsos positivos, pero sin etiquetas no puede cuantificarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU. En GPU, el grafo ocupa del orden de megabytes, pero no se documenta soporte GPU para este artefacto TFLite.
- GPU recomendadas: no disponibles; el flujo documentado es exclusivamente CPU con `ai-edge-litert`.
- ¿Cabe en GPU de consumo? Sí por tamaño, pero el runtime indicado es CPU; para GPU habría que recurrir a otros formatos (por ejemplo, export ONNX/TensorRT del modelo base).
- Opciones de despliegue: `ai-edge-litert` (documentado), TensorFlow Lite runtime, y potencialmente LiteRT en Android. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n W8A8 TFLite (este) | no disponible (2,72 MiB INT8) | 640×640×3 | INT8 W8A8 | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO26n (FP32) | no disponible | 640×640×3 | FP32 | AGPL-3.0 | Hugging Face (Ultralytics/YOLO26) |
| YOLOv8n / YOLO11n (referencia de la familia) | no disponible en esta información | 640×640×3 | FP32 / INT8 | AGPL-3.0 | Ultralytics |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de precisión ni latencia en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- La precisión etiquetada (AP/mAP) no está reportada; la validación se limita a nueve fotogramas sin etiquetar, insuficiente para certificar la calidad de la cuantización.
- El holdout muestra más detecciones en INT8 (82) que en FP32 (45) con solo 19 coincidencias, lo que apunta a posibles falsos positivos adicionales; debe validarse en el dominio de destino antes de producción.
- El post-procesado (NMS, umbrales de confianza, decodificación de cajas) no está incluido y debe implementarlo el usuario; errores aquí degradan directamente los resultados.
- Modelo limitado a las 80 clases de COCO; no detecta categorías fuera de ese conjunto sin reentrenamiento.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- La licencia AGPL-3.0 impone obligaciones de copyleft fuerte: el uso en servicios en red puede requerir la publicación del código fuente derivado; revisar los términos de Ultralytics antes de uso comercial.
- El repositorio tiene muy poca tracción (77 descargas, 1 like) y un único autor; no hay garantías de mantenimiento ni de soporte.
- El tamaño del repositorio reportado es 0,0 GB, lo que sugiere que solo contiene el artefacto y documentación, sin código de entrenamiento ni dataset de calibración.
- No hay información sobre sesgos del modelo base más allá de los inherentes al conjunto COCO (posibles sesgos demográficos y geográficos en las clases de personas y objetos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26-int8-tflite
- Descarga directa del TFLite: https://huggingface.co/anan19990108/yolo26-int8-tflite/resolve/main/yolo26n_w8a8.tflite
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Checkpoint de referencia: https://huggingface.co/Ultralytics/YOLO26/blob/070ac3c51435984d992ba92eb3f234daf4e4500d/yolo26n.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
