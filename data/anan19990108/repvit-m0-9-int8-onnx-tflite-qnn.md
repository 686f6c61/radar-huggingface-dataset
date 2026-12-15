# anan19990108/repvit-m0-9-int8-onnx-tflite-qnn

## Resumen

RepViT M0.9 INT8 es una versión cuantizada a 8 bits del clasificador de imágenes RepViT M0.9 (checkpoint destilado `timm/repvit_m0_9.dist_450e_in1k`), publicada por el usuario anan19990108. El modelo clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

El interés de esta ficha radica en que no es una conversión automática: el autor aplica reparameterización de despliegue, ecualización de canales, cabezas clasificadoras promediadas, corrección de sesgo solo en entrenamiento, QAT con reproducción de activaciones y promediado de checkpoints en código entero. El resultado son artefactos de entre 5,35 y 5,49 MiB con pesos y activaciones de 8 bits, pensados para inferencia en el borde (edge) sobre hardware Qualcomm.

La relevancia actual es doble: por un lado, demuestra un flujo completo de cuantización con pérdida medida inferior a 1 punto porcentual en Top-1 y Top-5; por otro, documenta latencias p95 en un SoC concreto (QCS8550) y compara contra una línea base PTQ reconstruida por el propio autor, lo que permite evaluar el coste real de desplegar visión en dispositivos empotrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (vision transformer híbrido con bloques de atención reparametrizados sobre CNN) |
| Parametros totales | no disponible (el checkpoint base M0.9 de RepViT ronda los 5,1 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits, sesgos y acumuladores INT32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (5,46 MiB), TFLite (5,49 MiB), QNN context bin (5,35 MiB) |

## Arquitectura y entrenamiento

El modelo base es RepViT M0.9 en su variante destilada durante 450 épocas sobre ImageNet-1k (`repvit_m0_9.dist_450e_in1k`). RepViT es una arquitectura de visión que combina la eficiencia de las CNN con mecanismos de atención inspirados en transformers, con reparameterización estructural para plegar operaciones en tiempo de inferencia. El checkpoint original se distribuye en safetensors con licencia Apache-2.0 y SHA-256 `c2dd32622df856ea7a68d6b241c1623f0e6fbec8acde381a3519cb5a5463e9cf`.

Sobre ese checkpoint, el autor aplica un pipeline de cuantización que incluye reparameterización de despliegue, ecualización de canales, promediado de cabezas clasificadoras, corrección de sesgo exclusiva en entrenamiento, QAT (quantization-aware training) con reproducción de activaciones y promediado de checkpoints en código entero. La línea base de comparación es un PTQ por defecto de Qualcomm AI Hub reconstruido por el propio autor (no un modelo publicado por Qualcomm), calibrado con 400 imágenes; este derivado emplea además datos de entrenamiento y selección adicionales, por lo que la comparación de precisión no es de presupuestos iguales.

La entrada es RGB en bytes, en formato NCHW para ONNX/nativo y NHWC con signo para TFLite; la normalización media/desviación está integrada en el grafo. La salida son logits cuantizados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Inferencia completamente en INT8 (W8A8) con acumuladores INT32, apta para aceleradores de bajo consumo.
- Tres backends de ejecución: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y delegado QNN) y contexto nativo QNN sobre HTP.
- Ejemplos de inferencia incluidos que devuelven top-5 de IDs de clase, etiquetas y logits.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Clasificación en dispositivos móviles y SoC Qualcomm: el contexto QNN de 5,35 MiB se ejecuta sobre el HTP de un QCS8550 con latencia p95 de 2,578 ms (decodificación JPEG en memoria incluida), lo que permite clasificar fotogramas en tiempo real en cámaras de borde.
- Moderación de contenido en el dispositivo: el modelo clasifica recortes 224x224 en categorías ImageNet y puede filtrar imágenes antes de subirlas a la nube, reduciendo ancho de banda y coste de servidor.
- Clasificación de productos en retail o logística: con un recorte centrado del objeto, el modelo devuelve las cinco clases más probables en menos de 2 ms en TFLite (p95 0,934 ms), adecuado para líneas de inspección.
- Prototipado rápido con ONNX Runtime en CPU: el artefacto ONNX de 5,46 MiB se ejecuta en portátiles sin GPU mediante `examples/infer.py onnx`, útil para validar pipelines antes de portar a hardware empotrado.
- Integración en aplicaciones Android vía TFLite/LiteRT: el archivo `model.tflite` de 5,49 MiB con entrada NHWC con signo encaja en el flujo estándar de LiteRT y su delegado QNN.
- Clasificación de fauna o flora en aplicaciones de campo: el modelo cabe en memoria de dispositivos aislados y ofrece top-5 con etiquetas WordNet, suficiente para asistencia a observadores.
- Benchmarking de pipelines de cuantización: el repositorio incluye métricas, hashes y comandos de medición que sirven como referencia reproducible para evaluar técnicas de QAT en visión.

## Benchmarks y rendimiento

Resultados de precisión medidos por el autor sobre subconjuntos de ImageNetV2 (no se midió la validación completa de ImageNet-1k):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf (MatchedFrequency) | 10.000 | 67,18% / 87,27% | 66,43% / 86,80% |
| Threshold0.7 (disjunto, validación) | 3.902 | 75,47% / 93,75% | 74,83% / 93,77% |
| TopImages (confirmación) | 3.869 | 84,23% / 97,47% | 83,28% / 97,21% |

Cada split cumple el límite de pérdida de 1 punto porcentual en Top-1 y Top-5. El conjunto de diagnóstico de 500 imágenes dio 71,2% / 93,4% para este modelo frente a 42,8% / 69,6% (ONNX/nativo) y 42,2% / 70,2% (TFLite) para la línea base PTQ reconstruida, aunque con presupuestos de calibración y entrenamiento desiguales.

Latencias p95 en Linux sobre QCS8550 HTP (mediana de cuatro p95 por brazo, 500 JPEG por ejecución, 10 calentamientos, orden ABBABAAB; incluye decodificación JPEG en memoria hasta top-5, excluye E/S de archivo e inicialización):

| Runtime Linux | Línea base p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,604 | 1,312 | 18,2% |
| tflite | 1,153 | 0,934 | 19,0% |
| native | 3,110 | 2,578 | 17,1% |

Las operaciones neuronales se ejecutan íntegramente en HTP con aritmética W8A8; decodificación JPEG, recorte, empaquetado y ranking corren en CPU.

## Requisitos de hardware

- VRAM/almacenamiento: los artefactos ocupan entre 5,35 y 5,49 MiB; la huella en memoria es mínima y cabe en cualquier dispositivo con unas decenas de MiB libres.
- GPU recomendadas: no requiere GPU; el diseño apunta a CPU y aceleradores NPU/HTP. En servidor, ONNX Runtime en CPU es suficiente.
- Consumer GPU: cabe sobradamente en cualquier GPU de consumo, aunque no es el escenario previsto.
- Despliegue: ONNX Runtime 1.26.0 (CPU) y QNN EP 1.24.4 con QAIRT 2.47.0; LiteRT 2.1.2 y TFLite C 2.11.1 con delegado QNN; contexto nativo QNN sobre QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230 exclusivamente.
- Latencia y throughput: p95 de 0,934 ms (TFLite), 1,312 ms (ONNX) y 2,578 ms (nativo) en QCS8550 con el pipeline de decodificación incluido; el throughput exacto no está publicado.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; el contexto nativo exige `qnn-net-run`, `libQnnHtp.so` y librerías de runtime/DSP del SDK que no se incluyen en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepViT M0.9 INT8 (este) | no disponible (base ~5,1 M, no confirmado) | 224x224 RGB | ImageNetV2 mf 66,43% Top-1 INT8 | Apache-2.0 | ONNX, TFLite, QNN |
| timm/repvit_m0_9.dist_450e_in1k (FP32) | no disponible | 224x224 RGB | ImageNetV2 mf 67,18% Top-1 | Apache-2.0 | safetensors |
| Línea base PTQ Qualcomm AI Hub (reconstruida por el autor) | mismo checkpoint | 224x224 RGB | 42,8% / 69,6% en diagnóstico de 500 imágenes | no disponible | ONNX/TFLite/nativo |
| Otras variantes RepViT (M0.9, M1.0, M2.3) | no disponible en la información proporcionada | 224x224 RGB | no disponible | Apache-2.0 (según timm) | safetensors en timm |

La comparación con modelos de la misma categoría (clasificadores de imagen de ~5 M de parámetros) no está disponible en la información proporcionada más allá del propio checkpoint base y la línea base PTQ.

## Limitaciones y advertencias

- Solo se han publicado métricas sobre subconjuntos de ImageNetV2; la validación completa de ImageNet-1k no se midió, y el solapamiento con datos de preentrenamiento es desconocido.
- La comparación de precisión frente a la línea base PTQ emplea presupuestos de calibración y entrenamiento desiguales (400 imágenes en la línea base frente a datos adicionales en este derivado), por lo que no es una comparación controlada.
- El contexto nativo QNN está restringido a QCS8550 HTP, Linux aarch64 y la versión exacta QAIRT 2.47.0.260601114230; no es portable a otros SoC sin regenerar el contexto.
- Los componentes del SDK de Qualcomm (`qnn-net-run`, `libQnnHtp.so`, librerías de DSP) no se incluyen y deben obtenerse aparte.
- El modelo es un clasificador cerrado de 1.000 clases ImageNet; no generaliza a categorías fuera de ese vocabulario ni ofrece detección, segmentación o descripción textual.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen su propia licencia recogida en `THIRD_PARTY_LICENSES.txt`, que debe revisarse antes de uso comercial.
- El repositorio figura con tamaño 0.0 GB y 18 descargas; el autor no ha publicado parámetros totales explícitos ni datos de sesgo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en clases visualmente próximas; conviene validar con un conjunto propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn
- Modelo base en Hugging Face: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k
- Model card fijada del modelo base: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k/blob/c073717dd84b5af671dd51b187b99ac55b2af4f0/README.md
- Pesos originales: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k/resolve/c073717dd84b5af671dd51b187b99ac55b2af4f0/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Métricas y hashes: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/repvit-m0-9-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
