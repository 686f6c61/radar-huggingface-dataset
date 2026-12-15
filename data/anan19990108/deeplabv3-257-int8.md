# anan19990108/deeplabv3-257-int8

## Resumen

DeepLabv3 257 INT8 es una exportación cuantizada en INT8 del modelo TensorFlow DeepLabv3 (variante default-v1) para segmentación semántica de 21 clases sobre el conjunto PASCAL VOC. Lo publica el usuario anan19990108 en Hugging Face y distribuye los pesos en tres formatos: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. El modelo resuelve el problema de segmentación semántica densa por píxel sobre imágenes RGB reescaladas a 257×257, devolviendo una máscara PNG del tamaño original con identificadores de clase como valores de píxel.

Su relevancia práctica radica en el despliegue en dispositivos con recursos limitados: los artefactos ocupan menos de 1,2 MiB cada uno (0,82 MiB en ONNX, 0,98 MiB en TFLite y 1,13 MiB en QNN), lo que permite inferencia en CPU o en el HTP de un SoC Qualcomm QCS8550 con latencias p95 inferiores a 10 ms. La cuantización W8A8 con acumulación en INT32 reduce la huella de memoria y el coste computacional manteniendo una caída de mIoU de solo 0,56 puntos porcentuales respecto al modelo FP32 de origen.

No es un modelo generativo ni de lenguaje: no tiene parámetros de lenguaje, ventana de contexto textual ni capacidades de razonamiento. Es un modelo de visión por computador clásico, con arquitectura convolucional y tarea única de segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabv3 (red convolucional con módulos de convolución dilatada y pooling piramidal; variante default-v1 de TensorFlow) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de una imagen RGB de 257×257) |
| Tipos de cuantizacion | INT8 (W8A8 con sesgo y acumulación en INT32 en HTP) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, 0,82 MiB), TFLite (model.tflite, 0,98 MiB), QNN nativo (context_qnn.bin, 1,13 MiB) y contexto ORT opcional (context.onnx) |

## Arquitectura y entrenamiento

El modelo deriva de TensorFlow DeepLabv3, una arquitectura convolucional para segmentación semántica que combina convoluciones dilatadas con un módulo de pooling piramidal (ASPP) para capturar contexto multi-escala. La variante exportada corresponde a la versión default-v1 de la colección de modelos de Kaggle de TensorFlow, configurada para 21 clases de PASCAL VOC. La entrada es una imagen RGB reescalada a 257×257 y la salida es una máscara de segmentación por píxel.

El proceso de cuantización a INT8 se realizó con 128 imágenes de entrenamiento para la calibración y 64 imágenes adicionales de entrenamiento para la selección, sin usar etiquetas de validación en el ajuste. La ejecución en HTP emplea aritmética W8A8 con acumulación en INT32 y metadatos de forma constantes. No se dispone de información sobre el número de tokens, composición del dataset de origen ni si hubo etapas de ajuste fino adicionales más allá del entrenamiento original de TensorFlow. El modelo original declara Apache-2.0 en su model card, aunque el solapamiento del entrenamiento upstream no fue auditado de forma independiente.

## Capacidades

- Segmentación semántica densa de 21 clases sobre imágenes RGB de entrada de 257×257.
- Generación de máscaras PNG del tamaño original de la imagen, con valores de píxel iguales a los identificadores de clase.
- Inferencia en CPU mediante ONNX y TFLite, y en acelerador HTP de Qualcomm mediante QNN nativo, ONNX QNN EP o TFLite QNN delegate.
- Decodificación de JPEG y de máscaras de imagen nativa en la CPU del host.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de visión generativa, audio o vídeo.

## Casos de uso

- Segmentación de escenas en dispositivos embebidos: el modelo cabe en menos de 1 MiB en formato TFLite y puede ejecutarse en CPU o en el HTP de un QCS8550, lo que lo hace adecuado para cámaras inteligentes o dispositivos IoT con memoria muy limitada.
- Preprocesado para pipelines de visión en producción: la máscara de 21 clases de PASCAL VOC sirve como entrada intermedia para tareas posteriores como detección de objetos, seguimiento o análisis de escenas en sistemas de videovigilancia.
- Prototipado rápido de segmentación semántica: con los ejemplos de inferencia incluidos (infer.py con --runtime onnx o tflite) se puede obtener una máscara de segmentación en pocos minutos sin infraestructura GPU.
- Validación de flujos de cuantización INT8: el repositorio documenta calibración, selección y evaluación con resultados de mIoU y latencia, por lo que sirve como referencia reproducible para equipos que quieran replicar el flujo W8A8 en otros modelos.
- Despliegue en Android o Linux embebido con Qualcomm: el contexto QNN nativo está orientado a QCS8550/HTP v73 sobre aarch64 QTI Linux con QAIRT 2.47, lo que permite integrar la segmentación en aplicaciones de borde con latencias p95 por debajo de 10 ms.
- Evaluación comparativa de runtimes: al ofrecer ONNX, TFLite y QNN nativo con el mismo checkpoint, permite medir diferencias de latencia y precisión entre runtimes en un mismo dispositivo.
- Docencia e investigación en visión por computador: el tamaño reducido y la licencia Apache-2.0 facilitan su uso en laboratorios y cursos para ilustrar segmentación semántica y cuantización.

## Benchmarks y rendimiento

Evaluación sobre el split oficial de validación de PASCAL VOC2012 (1.449 imágenes):

| Modelo / runtime | mIoU | Pixel accuracy |
|---|---:|---:|
| Origen FP32 | 64,294 % | 91,405 % |
| INT8 TFLite HTP | 63,733 % | 91,308 % |
| INT8 ONNX / nativo HTP | 63,730 % | 91,308 % |

Latencia p95 (de JPEG codificado en memoria a máscara de clases a tamaño original, incluyendo lectura y postprocesado; excluye IO de disco/red, carga de modelo y compilación):

| Runtime | Referencia p95 (ms) | Esta exportación p95 (ms) | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 9,686 | 9,481 | 2,11 % |
| TFLite QNN delegate | 10,349 | 9,547 | 7,74 % |
| QNN nativo | 9,671 | 9,422 | 2,57 % |

Cada brazo se ejecutó cuatro veces sobre las mismas 128 imágenes de validación en orden ABBABAAB, con 10 calentamientos, CPU 7 y ajustes HTP emparejados. Los valores son medianas de p95 por ejecución. La referencia es una reconstrucción propia del flujo W8A8 por defecto de Qualcomm AI Hub, no un modelo oficial publicado por Qualcomm.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa menos de 1,2 MiB en disco y su huella en memoria es muy reducida, apta para dispositivos con RAM limitada.
- GPU recomendadas: no requiere GPU. Funciona en CPU mediante ONNX y TFLite. Para aceleración, el contexto QNN nativo está orientado a Qualcomm QCS8550 con HTP v73.
- Cabe en cualquier GPU de consumo, aunque no es su escenario objetivo; el despliegue previsto es CPU o acelerador HTP.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite (CPU y QNN delegate), QNN nativo con qnn-net-run, y el wrapper de contexto ORT opcional.
- Latencia y throughput: p95 de 9,42 a 9,55 ms en HTP según runtime (ver tabla de benchmarks); no se proporcionan cifras de throughput ni latencias en CPU.
- Requisitos de entorno: Python 3.12 para los ejemplos; para HTP en Linux se necesitan las librerías externas QNN, ORT 1.24.4 y TFLite C 2.11.1, además de ADB y acceso al dispositivo.
- El contexto QNN nativo no es universal: apunta a QCS8550/HTP v73, aarch64 QTI Linux y QAIRT 2.47.0.260601114230.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepLabv3 257 INT8 (este) | Segmentación semántica 21 clases | 257×257 RGB | ONNX, TFLite, QNN | Apache-2.0 | Hugging Face |
| TensorFlow DeepLabv3 default-v1 (origen) | Segmentación semántica 21 clases | 257×257 RGB | TFLite / SavedModel | Apache-2.0 | Kaggle Models |
| Flujo W8A8 por defecto de Qualcomm AI Hub | Segmentación semántica 21 clases | 257×257 RGB | QNN | no disponible | Qualcomm AI Hub (referencia reconstruida, no oficial) |

No se dispone de datos comparativos con otras alternativas de segmentación (por ejemplo, modelos de la familia DeepLabv3+ o segmentadores basados en transformers) en la información proporcionada.

## Limitaciones y advertencias

- Modelo fijo de 21 clases de PASCAL VOC: no es extensible a otras taxonomías sin reentrenamiento.
- Entrada restringida a 257×257 RGB: las imágenes se deforman a esa resolución, lo que puede degradar la precisión en objetos pequeños o escenas de alta resolución.
- Caída de precisión por cuantización: mIoU pasa de 64,294 % a 63,733 % (INT8 TFLite HTP) y 63,730 % (INT8 ONNX/nativo HTP), una pérdida de aproximadamente 0,56 puntos.
- El contexto QNN nativo está ligado a QCS8550/HTP v73, aarch64 QTI Linux y QAIRT 2.47; no es un binario QNN universal y requiere cabeceras y binarios del proveedor que no se incluyen.
- La ejecución en HTP exige argumentos explícitos --serial y --board-runtime, ADB y un directorio temporal aislado; no funciona sin esas dependencias.
- El solapamiento del entrenamiento upstream con los datos de evaluación no fue auditado de forma independiente.
- La referencia de latencia es una reconstrucción propia del flujo W8A8 de Qualcomm AI Hub, no un modelo oficial publicado por Qualcomm.
- No hay información sobre sesgos del modelo, riesgo de alucinación (no aplica a un modelo discriminativo) ni limitaciones idiomáticas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio.
- El repositorio figura con tamaño 0,0 GB en la ficha de Hugging Face, aunque los artefactos declarados suman algo más de 2,9 MiB; conviene verificar la descarga completa del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/deeplabv3-257-int8
- Repositorio con los artefactos (ONNX, TFLite, QNN): https://huggingface.co/anan19990108/deeplabv3-257-int8-onnx-tflite-qnn
- Modelo de origen en Kaggle Models: https://www.kaggle.com/models/tensorflow/deeplabv3/tfLite/default/1
- Ejemplo de inferencia y reproducción: assets/demo/README.md (dentro del repositorio)
- Resultados de evaluación: evaluation/results.json (dentro del repositorio)
- Script de ejecución en dispositivo: examples/run_device.sh (dentro del repositorio)
