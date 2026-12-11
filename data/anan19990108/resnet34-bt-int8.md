# anan19990108/resnet34-bt-int8

## Resumen

`anan19990108/resnet34-bt-int8` es una versión cuantizada a INT8 de ResNet-34, concretamente del checkpoint `timm/resnet34.bt_in1k`, un ResNet-34 entrenado con recetas de `timm` sobre ImageNet-1k. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet. Lo publica el usuario anan19990108 como artefacto de despliegue, no como investigación nueva: el valor está en los formatos empaquetados y en la cuantización W8A8 (pesos y activaciones de 8 bits).

El paquete incluye tres formatos: ONNX (para ONNX Runtime en CPU y el Execution Provider QNN de Qualcomm en Linux), TFLite (para LiteRT en CPU y el delegado QNN) y un contexto QNN nativo para el HTP del SoC QCS8550 en Linux aarch64. La motivación es el despliegue en dispositivos con acelerador Hexagon, donde el modelo ofrece latencias p95 de entre 1,1 y 2,4 ms según runtime, con una pérdida de precisión inferior a 1 punto porcentual respecto a FP32.

Es relevante para quien necesite un clasificador de imagen ligero y listo para producción en hardware Qualcomm o en CPU, con licencia Apache-2.0 y artefactos ya cuantizados y verificados. No aporta arquitectura ni entrenamiento nuevos: es una conversión y optimización de despliegue de un modelo preexistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual, convoluciones 3x3, conexiones skip) |
| Parámetros totales | no disponible (ResNet-34 estándar: ~21,8 M, no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantización | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (`context.bin`) |

## Arquitectura y entrenamiento

La arquitectura es un ResNet-34 estándar: red neuronal convolucional residual con bloques básicos (dos convoluciones 3x3 por bloque) y conexiones de identidad, diseñada para clasificación de imágenes. El modelo base `timm/resnet34.bt_in1k` procede de la librería `timm` y está entrenado sobre ImageNet-1k con la receta "bt" (B-Team) del proyecto, aunque la información proporcionada no detalla el número de tokens, aumentos de datos ni hiperparámetros exactos del preentrenamiento.

La innovación de esta publicación no está en el entrenamiento sino en la cuantización y el empaquetado. Los tres formatos usan 8 bits para pesos y activaciones y ejecutan la misma operación de recorte bilineal de 224 píxeles. El modelo incorpora la normalización internamente, de modo que la entrada son bytes RGB crudos: NCHW para ONNX y nativo, NHWC con signo para TFLite. La calibración se realizó con un conjunto de 400 imágenes y se comparó contra una referencia reconstruida con el W8A8 por defecto de Qualcomm AI Hub. No se documenta el uso de RLHF/DPO (no aplica) ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Salida de las cinco clases más probables con identificadores, etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT.
- Inferencia acelerada en el HTP de Qualcomm (QCS8550) mediante el EP QNN, el delegado QNN y el runtime nativo.
- Normalización integrada en el grafo (entrada en bytes crudos, sin preprocesado externo de media/desviación).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general ni audio: es exclusivamente un clasificador de imagen.

## Casos de uso

- Clasificación en el borde en dispositivos con SoC Qualcomm: el contexto QNN nativo permite inferencia en el HTP con latencia p95 de ~2,4 ms, adecuada para pipelines de cámara en tiempo real en el QCS8550.
- Filtrado y etiquetado masivo de imágenes en servidores CPU: el ONNX INT8 ejecuta en ONNX Runtime sin GPU y con una pérdida mínima de precisión, útil para indexar catálogos o datasets.
- Aplicaciones móviles y embebidas con LiteRT: el modelo TFLite se integra en apps Android o Linux con el delegado QNN, ofreciendo clasificación on-device sin conexión.
- Preprocesado en pipelines de visión por computador: como primer clasificador para enrutar imágenes (por ejemplo, separar categorías antes de un modelo mayor o de un OCR).
- Moderación y triaje de contenido visual: clasificación rápida de imágenes entrantes para decidir qué requiere revisión humana o modelos más costosos.
- Prototipado y validación de despliegues cuantizados: sirve como referencia reproducible para comparar latencias entre ONNX, TFLite y QNN nativo en hardware Qualcomm antes de invertir en modelos propios.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5), comparando FP32 con los tres artefactos INT8 (que coinciden entre sí):

| Split | Imágenes | FP32 Top-1 / Top-5 | INT8 (ONNX/TFLite/nativo) |
|---|---:|---|---|
| mf | 10.000 | 62,16% / 83,25% | 62,09% / 83,32% |
| disjoint | 3.902 | 70,53% / 91,36% | 70,48% / 91,34% |
| topimages-confirm | 3.869 | 80,77% / 95,97% | 80,72% / 96,07% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5; mediana de cuatro valores p95 por brazo:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,559 | 1,191 | 23,6% |
| tflite | 1,403 | 1,125 | 19,8% |
| native | 3,024 | 2,367 | 21,7% |

La referencia es una reconstrucción propia con el W8A8 por defecto de Qualcomm AI Hub, no un modelo publicado por Qualcomm. No se midió la validación completa de ImageNet-1k, y el solapamiento con el preentrenamiento es desconocido.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU no se documenta. El repo pesa 0,1 GB, coherente con pesos INT8 (~22 MB) más artefactos.
- GPU recomendadas: no se documentan; el foco es CPU y aceleradores Qualcomm.
- Cabe en GPU de consumo: sí por tamaño, pero no se ofrecen artefactos ni pruebas para CUDA.
- Despliegue: ONNX Runtime (CPU y EP QNN), LiteRT/TFLite (CPU y delegado QNN), runtime nativo QNN (`qnn-net-run` con `libQnnHtp.so` y librerías DSP aportadas aparte) en QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230.
- Latencia: p95 de 1,125 a 2,367 ms según runtime en QCS8550 HTP (ver tabla). Throughput no documentado de forma explícita.
- Entorno de referencia: Python 3.12 en host Linux para los ejemplos de inferencia y decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión (ImageNetV2 mf, Top-1) | Licencia | Formatos |
|---|---|---|---|---|---|
| resnet34-bt-int8 (este) | ~21,8 M (no confirmado) | 224x224 | 62,09% (INT8) | Apache-2.0 | ONNX, TFLite, QNN |
| timm/resnet34.bt_in1k (FP32 base) | ~21,8 M | 224x224 | 62,16% (FP32) | Apache-2.0 | safetensors |
| MobileNetV3 / EfficientNet-lite | menor | 224x224 | no disponible en la información | variable | TFLite, ONNX |

La información proporcionada no incluye comparaciones con otros clasificadores cuantizados ni datos de modelos móviles alternativos, por lo que la comparativa con terceros queda como "no disponible" más allá del modelo base FP32.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet; no es un modelo de propósito general ni admite texto, audio o visión abierta.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en clases visualmente próximas; las probabilidades cuantizadas deben calibrarse si se usan como umbral.
- Sesgos heredados de ImageNet-1k (desequilibrio de clases, sesgos culturales y geográficos del dataset) y del checkpoint `timm` original.
- No se midió la validación completa de ImageNet-1k y se desconoce el solapamiento con el preentrenamiento, por lo que las cifras de ImageNetV2 pueden estar infladas.
- La latencia reportada es específica del QCS8550 con QAIRT 2.47.0.260601114230; no es extrapolable a otros SoC ni versiones de runtime.
- El despliegue nativo exige conservar la estructura del paquete y aportar por separado `qnn-net-run`, `libQnnHtp.so` y las librerías DSP del target.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen licencia propia recogida en `THIRD_PARTY_LICENSES.txt`; conviene revisarla para uso comercial.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet34-bt-int8
- Modelo base: https://huggingface.co/timm/resnet34.bt_in1k
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet34.bt_in1k/blob/d8ef89ebcdbfdf4ce555688d810f034f783ded3f/README.md
- Checkpoint original: https://huggingface.co/timm/resnet34.bt_in1k/resolve/d8ef89ebcdbfdf4ce555688d810f034f783ded3f/model.safetensors
- Licencia: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/evaluation/results.json
