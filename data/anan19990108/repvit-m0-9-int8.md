# anan19990108/repvit-m0-9-int8

## Resumen

RepViT M0.9 INT8 es una versión cuantizada a 8 bits del clasificador de imágenes RepViT M0.9, publicado por el usuario anan19990108 sobre el checkpoint destilado `timm/repvit_m0_9.dist_450e_in1k`. El modelo clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX (5,46 MiB), TFLite (5,49 MiB) y un contexto nativo QNN para el acelerador HTP de Qualcomm (5,35 MiB).

La relevancia de esta ficha radica en que no es una cuantización genérica: el autor aplica reparametrización de despliegue, ecualización de canales, cabezas clasificadoras promediadas, corrección de sesgo solo en entrenamiento, QAT con repetición de activaciones y promediado de checkpoints en código entero. El resultado es un modelo W8A8 que ejecuta todas las operaciones neuronales en el HTP de un QCS8550 con pérdidas de precisión inferiores a 1 punto porcentual frente al modelo FP32 de referencia.

Se trata de un modelo pequeño (en torno a 1 millón de parámetros en el backbone RepViT M0.9) orientado a inferencia en el borde, no a un modelo generativo. Su utilidad principal es el despliegue de clasificación de imágenes en dispositivos móviles y placas embebidas con aceleradores Qualcomm, manteniendo una precisión Top-1 cercana al 66 % en ImageNetV2 MatchedFrequency.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RepViT (RepVGG-style Vision Transformer híbrido CNN/Transformer) |
| Parámetros totales | no disponible (checkpoint base RepViT M0.9, del orden de 1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantización | INT8 (W8A8: pesos y activaciones de 8 bits, sesgos y acumuladores INT32) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (binario nativo para HTP) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `timm/repvit_m0_9.dist_450e_in1k`, un RepViT M0.9 destilado durante 450 épocas sobre ImageNet-1k. RepViT combina bloques convolucionales con estructura de reparametrización tipo RepVGG y mecanismos de atención propios de Vision Transformer, lo que permite un coste computacional bajo manteniendo una precisión competitiva para su tamaño.

Sobre ese checkpoint, el autor aplica un pipeline de cuantización que incluye reparametrización de despliegue, ecualización de canales, promediado de cabezas clasificadoras, corrección de sesgo solo en fase de entrenamiento, QAT (quantization-aware training) con repetición de activaciones y promediado de checkpoints en código entero. La calibración y selección usan datos adicionales respecto al baseline PTQ por defecto de Qualcomm AI Hub (que emplea 400 imágenes de calibración). El resultado son tres artefactos INT8 con contrato de tensores documentado en `config.json`: entrada RGB en NCHW para ONNX/nativo o NHWC con signo para TFLite, normalización media/desviación interna y salida de logits cuantizados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet sobre recortes RGB de 224x224 píxeles.
- Inferencia W8A8 completamente en HTP de Qualcomm (operaciones neuronales en el DSP, decodificación JPEG, recorte, empaquetado y ranking en CPU).
- Tres formatos de despliegue intercambiables: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y delegado QNN) y contexto nativo QNN para QCS8550.
- Salida de logits cuantizados con utilidades de ejemplo para resizing, recorte centrado y ranking top-5 estable.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles con SoC Qualcomm: el contexto QNN de 5,35 MiB se ejecuta íntegramente en el HTP de un QCS8550 con latencia p95 de 2,578 ms por imagen (decodificación JPEG incluida), lo que lo hace adecuado para apps de cámara o galería que necesitan etiquetado instantáneo sin salir del dispositivo.
- Moderación de contenido en el borde: al clasificar en 1.000 clases de ImageNet con un modelo de ~5 MiB, se puede integrar en pipelines de filtrado previo en cámaras IP o dispositivos IoT antes de enviar imágenes a la nube.
- Indexación y búsqueda visual en aplicaciones de fototeca: los logits de las 1.000 clases sirven como características de alto nivel para agrupar o filtrar imágenes localmente sin coste de red.
- Automatización industrial con visión: en placas Linux aarch64 con acelerador Qualcomm, el modelo ONNX o TFLite con delegado QNN permite inspección de piezas o clasificación de productos con latencias sub-2 ms en CPU/HTP.
- Prototipado de pipelines de visión en Python: los ejemplos `examples/infer.py` para ONNX y TFLite sobre CPU permiten validar el contrato de tensores y el ranking top-5 en un portátil Linux antes de portar a hardware objetivo.
- Benchmarking de cuantización: el paquete incluye `evaluation/results.json` con métricas, hashes y detalles de medición, útil como referencia reproducible para comparar técnicas de QAT frente a PTQ por defecto en modelos RepViT.

## Benchmarks y rendimiento

Resultados de precisión medidos por el autor sobre ImageNetV2 (mismo recorte bilineal de 224 píxeles que FP32):

| Split ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf (MatchedFrequency) | 10.000 | 67,18 % / 87,27 % | 66,43 % / 86,80 % |
| Threshold0.7, disjoint | 3.902 | 75,47 % / 93,75 % | 74,83 % / 93,77 % |
| TopImages, confirmation | 3.869 | 84,23 % / 97,47 % | 83,28 % / 97,21 % |

Todos los splits cumplen el límite de pérdida de 1 punto porcentual en Top-1 y Top-5. La validación completa de ImageNet-1k no se midió.

Latencia p95 en Linux (mediana de cuatro p95 por brazo, 500 JPEG por ejecución, 10 warmups, orden ABBABAAB; incluye decodificación JPEG en memoria hasta top-5, excluye E/S de fichero e inicialización):

| Runtime Linux | Baseline PTQ por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,604 | 1,312 | 18,2 % |
| tflite | 1,153 | 0,934 | 19,0 % |
| native (QNN HTP) | 3,110 | 2,578 | 17,1 % |

En el conjunto diagnóstico de 500 imágenes, este modelo obtiene 71,2 % / 93,4 % frente a 42,8 % / 69,6 % (ONNX/nativo) y 42,2 % / 70,2 % (TFLite) del baseline PTQ por defecto. El autor advierte que la comparación usa presupuestos de calibración y entrenamiento desiguales.

## Requisitos de hardware

- VRAM/almacenamiento: el modelo pesa entre 5,35 y 5,49 MiB según formato, por lo que cabe en cualquier dispositivo con unos pocos MiB de memoria libre.
- GPU/acelerador recomendado: Qualcomm QCS8550 con HTP (contexto QNN nativo, QAIRT 2.47.0.260601114230). Para ONNX y TFLite se ha probado en CPU Linux y con el EP/delegado QNN de QAIRT 2.47.0.
- Cabe en hardware de consumo: sí, en cualquier móvil o placa con Qualcomm Snapdragon reciente; también en CPU de portátil Linux para los ejemplos ONNX/TFLite.
- Opciones de despliegue: ONNX Runtime 1.26.0 (CPU y QNN EP 1.24.4), LiteRT 2.1.2, TFLite C 2.11.1 con delegado QNN, y `qnn-net-run` con `libQnnHtp.so` para el contexto nativo.
- Latencia estimada: p95 de 0,934 ms (TFLite), 1,312 ms (ONNX) y 2,578 ms (nativo QNN) por imagen de 224x224 en el hardware medido, incluyendo decodificación JPEG.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; para inferencia nativa, `RUNTIME_DIR` debe contener `qnn-net-run`, `lib/libQnnHtp.so` y las librerías de runtime/DSP del SDK, que no se incluyen en el paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión ImageNet | Licencia | Formatos |
|---|---|---|---|---|---|
| RepViT M0.9 INT8 (este) | ~1 M (no disponible exacto) | 224x224 | 66,43 % Top-1 en ImageNetV2 mf (INT8) | Apache-2.0 | ONNX, TFLite, QNN |
| RepViT M0.9 FP32 (`timm/repvit_m0_9.dist_450e_in1k`) | ~1 M | 224x224 | 67,18 % Top-1 en ImageNetV2 mf (FP32) | Apache-2.0 | safetensors |
| Baseline PTQ por defecto de Qualcomm AI Hub (M0.9) | ~1 M | 224x224 | 42,8 % / 69,6 % en conjunto diagnóstico de 500 imágenes | no disponible | ONNX, TFLite, QNN |

No se dispone de datos comparativos frente a otros clasificadores móviles (MobileNetV3, EfficientNet-Lite, MobileViT) en la información proporcionada.

## Limitaciones y advertencias

- La validación completa de ImageNet-1k no se ha medido; las cifras proceden de subconjuntos de ImageNetV2 con posible solapamiento desconocido con el pretraining.
- El conjunto diagnóstico de 500 imágenes muestra una caída grande del baseline PTQ por defecto, pero la comparación no es equitativa en presupuesto de calibración/entrenamiento.
- El contexto QNN nativo está probado exclusivamente en QCS8550 HTP con QAIRT 2.47.0.260601114230 sobre Linux aarch64; otras versiones de SDK o hardware pueden no ser compatibles.
- El paquete no incluye las librerías del SDK de Qualcomm (`qnn-net-run`, `libQnnHtp.so`, runtime/DSP); el usuario debe aportarlas.
- Al ser un clasificador de 1.000 clases de ImageNet, hereda los sesgos y limitaciones de etiquetas de WordNet (licencia de etiquetas incluida en `THIRD_PARTY_LICENSES.txt`).
- No apto para tareas fuera de clasificación de imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribución (`NOTICE`) y las licencias de terceros.
- El repositorio tiene un tamaño reportado de 0,0 GB y muy pocas descargas (18) y likes (0); no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/repvit-m0-9-int8
- Repositorio de descargas (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn
- Modelo base en timm: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k
- Model card del modelo base (commit fijado): https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k/blob/c073717dd84b5af671dd51b187b99ac55b2af4f0/README.md
- Pesos originales FP32: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k/resolve/c073717dd84b5af671dd51b187b99ac55b2af4f0/model.safetensors
- Contrato de tensores: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Métricas y mediciones: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
