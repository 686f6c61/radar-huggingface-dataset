# anan19990108/resnet26d-bt-int8

## Resumen

ResNet26d-bt INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/resnet26d.bt_in1k`, publicado por el usuario anan19990108. Se trata de un ResNet de 26 capas con arquitectura "deep" (d), entrenado originalmente sobre ImageNet-1k con el esquema de aumento de datos B.T. (Bag of Tricks) y distribuido a través de la librería `timm`. El modelo clasifica recortes RGB de 224x224 píxeles en 1.000 clases de ImageNet.

El aporte de esta ficha no es un modelo nuevo, sino un paquete de artefactos cuantizados en tres formatos (ONNX, TFLite y QNN context) con pesos y activaciones de 8 bits, orientados al despliegue en dispositivos edge y aceleradores Qualcomm Hexagon (HTP). Incluye la normalización dentro del grafo, acepta píxeles RGB en bruto como entrada y publica mediciones de precisión y latencia sobre ImageNetV2 y sobre un SoC QCS8550.

Es relevante para desarrolladores que necesiten un clasificador de imágenes ligero (aproximadamente 15,5 MiB por artefacto) ejecutable en CPU, LiteRT o NPU Qualcomm, con una pérdida de precisión inferior a 1 punto porcentual respecto al modelo FP32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet26d (ResNet de 26 capas con variante "deep", familia CNN residual) |
| Parametros totales | no disponible (el repo pesa 0.0 GB; los artefactos INT8 ocupan ~15,5 MiB cada uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (~15,53 MiB), TFLite (~15,70 MiB), QNN context (~15,51 MiB) |

## Arquitectura y entrenamiento

El modelo base es `timm/resnet26d.bt_in1k`, un ResNet de 26 capas en su variante "deep" (d), que redistribuye los bloques respecto al ResNet estándar para aumentar la profundidad efectiva sin incrementar mucho el coste computacional. El sufijo `bt_in1k` indica que fue entrenado sobre ImageNet-1k con las técnicas de "Bag of Tricks" (mejoras de aumento de datos, regularización y optimización) empleadas en la colección de modelos de `timm`. No se dispone de detalles sobre el número exacto de tokens/imágenes de entrenamiento, composición del dataset ni si hubo etapas de ajuste fino adicionales.

La innovación de esta publicación es la cadena de cuantización y empaquetado: se generan tres artefactos INT8 (ONNX, TFLite y QNN context) con pesos y activaciones de 8 bits, normalización embebida en el grafo y contrato de entrada en píxeles RGB en bruto (NCHW para ONNX/nativo y NHWC con signo para TFLite). Los tres formatos se validaron de forma independiente sobre el HTP de un QCS8550 con QAIRT 2.47.0.260601114230.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Inferencia en CPU mediante ONNX Runtime y LiteRT, y en acelerador Qualcomm HTP mediante el backend QNN.
- Normalización integrada en el modelo: la entrada son bytes RGB sin preprocesar.
- Devuelve los cinco IDs de clase principales, etiquetas y probabilidades cuantizadas.
- Ejecución nativa en Linux aarch64 con `qnn-net-run` y librerías QNN/HTP proporcionadas aparte.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el paquete ONNX/TFLite de ~15,5 MiB cabe en memoria de sistemas embebidos y se ejecuta en CPU o LiteRT sin GPU, adecuado para cámaras inteligentes y sensores industriales.
- Aceleración en NPU Qualcomm: el artefacto QNN context permite ejecutar la inferencia en el HTP de un QCS8550 con latencias p95 de ~1 ms (ONNX) a ~2,3 ms (nativo), útil en pipelines de visión en tiempo real sobre dispositivos con ese SoC.
- Filtrado y etiquetado masivo de imágenes: al aceptar bytes RGB en bruto y devolver Top-5 con probabilidades, se integra en scripts de curación de datasets o moderación de contenido con procesamiento por lotes.
- Prototipado rápido de clasificadores: al estar basado en un checkpoint de `timm`, sirve como línea base cuantizada para comparar el impacto de INT8 frente a FP32 antes de entrenar modelos propios.
- Inferencia en el borde con presupuesto de memoria reducido: los ~15,5 MiB por formato permiten desplegar el clasificador en dispositivos con RAM limitada donde un modelo FP32 no cabría.
- Benchmarking de cuantización: los datos de precisión y latencia publicados (ImageNetV2 y QCS8550) sirven como referencia para evaluar pipelines de cuantización W8A8 propios con Qualcomm AI Hub.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles):

| Split | Imágenes | FP32 Top-1 / Top-5 | ONNX / TFLite / Nativo Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 63,50% / 84,85% | 63,68% / 84,68% |
| disjoint | 3.902 | 72,73% / 91,82% | 72,76% / 91,44% |
| topimages-confirm | 3.869 | 80,98% / 96,23% | 81,08% / 96,28% |

Latencia p95 medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,495 | 1,095 | 26,8% |
| tflite | 1,237 | 0,955 | 22,8% |
| nativo | 2,996 | 2,347 | 21,7% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes existente. No se midió la validación completa de ImageNet-1k y se desconoce el solapamiento con el pretraining.

## Requisitos de hardware

- VRAM/RAM estimada: los artefactos INT8 ocupan ~15,5 MiB cada uno; la inferencia en CPU o NPU requiere muy poca memoria adicional.
- GPU recomendadas: no aplica para los formatos publicados; la ejecución verificada es en CPU (ONNX Runtime, LiteRT) y en NPU Qualcomm HTP (QCS8550).
- Cabe en GPU consumer: no se documenta despliegue en GPU; el modelo está orientado a CPU y NPU.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y QNN delegate), y ejecución nativa con `qnn-net-run` en Linux aarch64.
- Latencia y throughput: p95 de 0,955 ms (TFLite), 1,095 ms (ONNX) y 2,347 ms (nativo) en QCS8550 HTP, con 10 calentamientos y 500 imágenes por ejecución en orden ABBABAAB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/resnet26d-bt-int8 | no disponible (INT8 ~15,5 MiB) | 224x224 RGB | ImageNetV2 mf 63,68% Top-1 | Apache-2.0 | Hugging Face (ONNX, TFLite, QNN) |
| timm/resnet26d.bt_in1k (FP32) | no disponible | 224x224 RGB | ImageNetV2 mf 63,50% Top-1 | Apache-2.0 | Hugging Face (safetensors) |
| Referencia W8A8 Qualcomm AI Hub | no disponible | 224x224 RGB | no disponible en detalle | no disponible | Reconstruida localmente |

## Limitaciones y advertencias

- La validación se realizó sobre subconjuntos de ImageNetV2, no sobre la validación completa de ImageNet-1k; el solapamiento con el pretraining es desconocido.
- El preprocesamiento difiere del usado en benchmarks del publicador/paper, por lo que las cifras no son directamente comparables con las publicadas para el modelo original.
- La referencia de latencia es una reconstrucción local con W8A8 por defecto de Qualcomm AI Hub, no un modelo publicado por Qualcomm; la comparación refleja presupuestos de optimización distintos, no algoritmos de cuantización aislados.
- El despliegue nativo requiere librerías QNN/HTP proporcionadas aparte (`qnn-net-run`, `libQnnHtp.so`) y un entorno Linux aarch64 con QAIRT 2.47.0.260601114230; no es portable a otras plataformas sin recompilación.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas de WordNet tienen su propia licencia (ver `THIRD_PARTY_LICENSES.txt`).
- Al ser un clasificador de 1.000 clases fijas, no admite prompts, tool calling ni tareas generativas; su uso está limitado a clasificación de imagen.
- Riesgo de sesgo heredado del dataset ImageNet-1k y del checkpoint original de `timm`, no evaluado en esta publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet26d-bt-int8
- Paquete de artefactos: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet26d.bt_in1k
- Checkpoint original: https://huggingface.co/timm/resnet26d.bt_in1k/resolve/56e8d0a94adb195dfff8525f3eac6b5f415d4444/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/assets/labels.json
- Resultados de evaluación: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/evaluation/results.json
