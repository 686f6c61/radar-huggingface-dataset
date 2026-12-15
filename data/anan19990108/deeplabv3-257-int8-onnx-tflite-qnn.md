# anan19990108/deeplabv3-257-int8-onnx-tflite-qnn

## Resumen

DeepLabv3 257 INT8 es una exportación cuantizada a 8 bits (INT8) del modelo de segmentación semántica TensorFlow DeepLabv3 por defecto (variante 1), orientado a la segmentación de 21 clases del conjunto PASCAL VOC. Lo publica el usuario anan19990108 en Hugging Face y ofrece el mismo modelo en tres formatos de despliegue: ONNX, TFLite y un contexto nativo de Qualcomm QNN para aceleración en el HTP (Hexagon Tensor Processor). El modelo recibe una imagen RGB redimensionada a 257×257 y devuelve una máscara de segmentación del mismo tamaño que la imagen original, con los valores de píxel como identificadores de clase.

La relevancia práctica de esta ficha reside en su orientación a despliegue en el borde (edge): los artefactos pesan menos de 1,2 MiB cada uno y están pensados para ejecutarse en CPU o en aceleradores Qualcomm (concretamente HTP v73 en QCS8550, Linux aarch64 y QAIRT 2.47). Incluye una evaluación comparativa frente a una referencia W8A8 reconstruida a partir del flujo de Qualcomm AI Hub, con métricas de precisión (mIoU y precisión por píxel) y latencias p95 sobre las 1.449 imágenes de validación oficial de PASCAL VOC2012.

No es un modelo generativo ni de lenguaje: es un modelo de visión por computador clásico (encoder-decoder con convoluciones dilatadas y módulo ASPP) cuantizado, con licencia Apache 2.0 y sin datos de idiomas aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabv3 (encoder-decoder con convoluciones dilatadas y ASPP, red neuronal convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 257×257) |
| Tipos de cuantizacion | INT8 (W8A8 en HTP, con bias/acumulación INT32); calibración con 128 imágenes de entrenamiento |
| Idiomas soportados | no disponible (modelo de visión, sin idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (0,82 MiB), TFLite (0,98 MiB), QNN nativo `context_qnn.bin` (1,13 MiB) y wrapper ORT `context.onnx` |
| Entrada | Imagen RGB redimensionada a 257×257 |
| Salida | Máscara de segmentación del tamaño original, con IDs de clase (21 clases PASCAL VOC) |
| Tarea | Segmentación semántica (`image-segmentation`) |
| Runtime probado | CPU (ONNX/TFLite), QNN EP (Linux), QNN delegate (Linux), QNN nativo (HTP v73) |
| Tamaño del repositorio | 0,0 GB (artefactos ligeros) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del checkpoint TensorFlow DeepLabv3 `tfLite/default/1`, una red convolucional de segmentación semántica con arquitectura DeepLabv3: columna vertebral de extracción de características seguida de un módulo ASPP (Atrous Spatial Pyramid Pooling) con convoluciones dilatadas a múltiples tasas y un decodificador que reconstruye la máscara a resolución de entrada. La entrada es una imagen RGB de 257×257 y la salida son 21 clases de PASCAL VOC.

La cuantización es INT8 (W8A8 en HTP, con bias y acumulación en INT32 y metadatos de forma constantes). La calibración se realizó con 128 imágenes de entrenamiento y la selección con 64 imágenes adicionales de entrenamiento; las etiquetas de validación no se usaron para el ajuste. No se dispone de información sobre el número de tokens (no aplica), composición del dataset de entrenamiento original ni si hubo RLHF/DPO (no aplica a un modelo de visión). La innovación técnica destacable es el empaquetado multi-runtime (ONNX, TFLite y QNN nativo) con un `config.json` que define nombres, formas, cuantización, etiquetas y preprocesado, y un flujo de evaluación reproducible con hashes de artefactos.

## Capacidades

- Segmentación semántica de imágenes RGB en 21 clases de PASCAL VOC.
- Entrada de imagen fija a 257×257 con salida redimensionada al tamaño original.
- Ejecución en CPU mediante ONNX Runtime y TFLite (rutas de portabilidad).
- Ejecución acelerada en Qualcomm HTP (v73) mediante QNN EP, QNN delegate o QNN nativo.
- Preprocesado y postprocesado en host CPU (decodificación JPEG y de máscara).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Segmentación de escenas en dispositivos móviles o embebidos: el modelo pesa menos de 1 MiB en cada formato y puede ejecutarse en CPU o en el HTP de un SoC Qualcomm, lo que permite segmentar imágenes en el propio dispositivo sin conexión.
- Automoción y robótica de bajo consumo: la segmentación de 21 clases de PASCAL VOC (personas, vehículos, mobiliario urbano, etc.) sirve como componente de percepción en sistemas con presupuesto de cómputo reducido y latencias p95 en torno a 9-10 ms en HTP.
- Segmentación de imágenes médicas o industriales con clases personalizadas: aunque el modelo está fijado a 21 clases, puede servir como base para fine-tuning o como referencia de un pipeline de cuantización INT8 reproducible.
- Prototipado de pipelines de visión en el borde: los formatos ONNX y TFLite permiten integrar el modelo en aplicaciones de escritorio, Android o Linux sin dependencias de GPU.
- Evaluación y benchmarking de cuantización: el repositorio incluye `evaluation/results.json` con precisión y latencias, útil para comparar flujos de cuantización W8A8 en HTP.
- Aplicaciones de recorte o edición de imagen basadas en máscaras: la salida de IDs de clase a tamaño original facilita el postprocesado para seleccionar regiones (por ejemplo, fondo o personas) en herramientas de edición.
- Despliegue en cámaras inteligentes o sistemas de vigilancia con SoC Qualcomm: el contexto QNN nativo permite ejecutar la inferencia en el HTP sin pasar por capas de abstracción adicionales.

## Benchmarks y rendimiento

Evaluación sobre el split de validación oficial de PASCAL VOC2012 (1.449 imágenes):

| Modelo/runtime | mIoU | Precisión por píxel |
|---|---:|---:|
| Fuente FP32 | 64,294 % | 91,405 % |
| INT8 TFLite HTP | 63,733 % | 91,308 % |
| INT8 ONNX / nativo HTP | 63,730 % | 91,308 % |

Latencias p95 (de JPEG codificado en memoria a máscara de clase a tamaño original, excluyendo IO de disco/red, carga y compilación del modelo):

| Runtime | Referencia p95 (ms) | Esta exportación p95 (ms) | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 9,686 | 9,481 | 2,11 % |
| TFLite QNN delegate | 10,349 | 9,547 | 7,74 % |
| QNN nativo | 9,671 | 9,422 | 2,57 % |

Cada brazo se ejecutó cuatro veces sobre las mismas 128 imágenes de validación en orden ABBABAAB, con 10 warmups, CPU 7 y ajustes HTP emparejados; los valores son medianas de p95 por ejecución. La referencia es una reconstrucción propia del flujo W8A8 por defecto de Qualcomm AI Hub con el mismo checkpoint y las mismas 128 imágenes de calibración, no un modelo oficial publicado por Qualcomm.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; los artefactos ocupan entre 0,82 MiB (ONNX) y 1,13 MiB (QNN nativo), por lo que la huella de memoria es mínima y cabe en cualquier dispositivo.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está orientado a CPU y a aceleradores Qualcomm HTP (v73).
- Cabe en GPU de consumo: sí, por tamaño, aunque no se documenta una ruta GPU de escritorio concreta; la ruta probada es CPU y HTP.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite (CPU y QNN delegate), QNN nativo (`qnn-net-run`), con Python 3.12 y `requirements.txt` incluido.
- Requisitos específicos de HTP: QCS8550/HTP v73, Linux aarch64 de QTI, QAIRT 2.47.0.260601114230, ORT 1.24.4 y TFLite C 2.11.1; el binario nativo no es universal.
- Latencia y throughput estimados: p95 de 9,4-9,5 ms en HTP para las rutas ONNX/nativo y TFLite (ver tabla de benchmarks); no se documenta throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | mIoU (VOC2012) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepLabv3 257 INT8 (este) | no disponible | 257×257 | 63,73 % (INT8 HTP) | Apache 2.0 | Hugging Face (ONNX/TFLite/QNN) |
| DeepLabv3 FP32 (TensorFlow, origen) | no disponible | 257×257 | 64,294 % | Apache 2.0 | Kaggle Models |
| Referencia W8A8 Qualcomm AI Hub (reconstruida) | no disponible | 257×257 | no disponible en la información | no disponible | Reconstrucción propia |

No se dispone de datos de otros modelos comparables (por ejemplo, segmentadores de la familia SegFormer o MobileNet) en la información proporcionada, por lo que la comparativa se limita al modelo fuente y a la referencia de cuantización.

## Limitaciones y advertencias

- Modelo fijo de 21 clases de PASCAL VOC; no es extensible a otras clases sin reentrenamiento.
- Entrada fija de 257×257: la precisión puede degradarse en imágenes con objetos pequeños o relaciones de aspecto extremas.
- La cuantización INT8 introduce una pérdida de precisión de aproximadamente 0,56 puntos de mIoU frente a la fuente FP32.
- El binario QNN nativo está atado a QCS8550/HTP v73, Linux aarch64 y QAIRT 2.47; no es portable a otros aceleradores sin recompilación.
- La superposición del entrenamiento original con el conjunto de validación no se auditó de forma independiente.
- No se documentan sesgos conocidos ni riesgos de alucinación (no es un modelo generativo), pero la segmentación puede fallar en dominios fuera de PASCAL VOC.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- En producción, el preprocesado y postprocesado se ejecutan en CPU host; la latencia total depende del pipeline de decodificación de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/deeplabv3-257-int8-onnx-tflite-qnn
- Modelo fuente (TensorFlow DeepLabv3 tfLite/default/1): https://www.kaggle.com/models/tensorflow/deeplabv3/tfLite/default/1
- ONNX: https://huggingface.co/anan19990108/deeplabv3-257-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/deeplabv3-257-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN nativo: https://huggingface.co/anan19990108/deeplabv3-257-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp-v73-qairt2.47/context_qnn.bin?download=true
- Wrapper ORT: https://huggingface.co/anan19990108/deeplabv3-257-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp-v73-qairt2.47/context.onnx?download=true
