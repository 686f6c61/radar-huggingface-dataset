# anan19990108/yolov8x-cls-int8-onnx-tflite-qnn

## Resumen

`yolov8x-cls-int8-onnx-tflite-qnn` es una conversión cuantizada a INT8 del clasificador de imágenes YOLOv8X de Ultralytics, orientada a inferencia en el borde (edge) y en aceleradores Qualcomm Hexagon (HTP). El autor, `anan19990108`, publica tres artefactos equivalentes: un grafo ONNX con cuantización QDQ, un modelo TFLite y un contexto nativo QNN compilado para SoC ID 603 (Linux AArch64, QAIRT 2.47). La entrada es una imagen RGB de 224×224 en formato NHWC y la salida son logits cuantizados de 1.000 clases de ImageNet, no probabilidades.

La relevancia de esta ficha radica en que demuestra un flujo completo de despliegue INT8 con pérdida de precisión inferior a un punto porcentual respecto a FP32 en varias distribuciones de evaluación (ImageNetV2 MatchedFrequency, Threshold0.7 y TopImages), con latencias p95 de 2,3 a 5,2 ms por imagen en hardware Qualcomm. El paquete pesa 0,3 GB e incluye `config.json` con etiquetas, nombres de tensor, escalas y puntos cero, además de scripts de ejemplo y de reconstrucción.

Se trata de un modelo de visión por computador, no de un modelo de lenguaje: no tiene parámetros de lenguaje, contexto textual ni capacidades generativas. La licencia AGPL-3.0 heredada de Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8X classification (CNN, Ultralytics v8.4.0) |
| Parametros totales | no disponible (el checkpoint original `yolov8x-cls.pt` no declara cifra en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, entrada 224×224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones), sesgo y acumulación INT32 en HTP; entrada UINT8 o INT8 según runtime; salida de logits cuantizados |
| Idiomas soportados | no aplica (clasificación de imágenes; 1.000 clases de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ, pesos externos empaquetados en un único archivo), TFLite, contexto QNN binario (`context.bin`) |

Formatos y tamaños concretos:

| Artefacto | Tamano | Entrada | Salida | Compatibilidad |
|---|---:|---|---|---|
| ONNX | 55,22 MiB | UINT8 RGB NHWC | UINT8 logits | ONNX QDQ; QNN EP en Linux validado |
| TFLite | 55,31 MiB | INT8 RGB menos 128, NHWC | INT8 logits | QNN delegate en Linux validado |
| QNN context | 55,25 MiB | UINT8 RGB NHWC | UINT8 logits | SoC ID 603, QTI Linux AArch64, QAIRT 2.47 |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLOv8X en su variante de clasificación, derivada del checkpoint oficial `yolov8x-cls.pt` de la release v8.4.0 de Ultralytics (SHA-256 original: `78eee110c8dddafcd5b0b7742eba9a351f117a2f67944c86019bd53138f00954`). La entrada es una imagen RGB de 224×224 en layout NHWC y la salida son 1.000 logits correspondientes a las clases de ImageNet. No hay datos sobre el número de tokens, composición del dataset de entrenamiento ni si hubo RLHF/DPO, porque no es un modelo de lenguaje; el entrenamiento original corresponde a Ultralytics y la información proporcionada no detalla su receta.

La innovación técnica de esta conversión es el contrato de salida: en lugar de aplicar Softmax y devolver probabilidades cuantizadas, el grafo elimina la cuantización terminal de Softmax/probabilidad y devuelve logits enteros. Esto preserva el orden Top-5 en puntuaciones pequeñas. La decodificación se realiza como `(code − zero_point) × scale`; los valores resultantes no son probabilidades, y los empates se resuelven ordenando códigos de forma descendente y desempatando por class ID. Los pesos y activaciones se ejecutan como W8A8 en HTP con sesgo y acumulación INT32, mientras que la decodificación de JPEG y el ranking se ejecutan en el host. El paquete incluye instrucciones de reconstrucción para reproducir los dos grafos (ONNX y TFLite) a partir de artefactos fijados por versión.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet sobre entradas RGB de 224×224.
- Inferencia cuantizada INT8 W8A8 con salida de logits enteros, apta para ranking Top-1/Top-5 sin pérdida de orden.
- Ejecución en tres runtimes: ONNX Runtime (con QNN Execution Provider en Linux), TFLite (con QNN delegate en Linux) y QNN nativo sobre Hexagon HTP.
- Soporte de entrada nativa en bruto (`--write-native-input rgb.raw`) y lectura de logits nativos (`--read-native-scores output/logits.raw`) para integrarse en pipelines C/C++ o nativos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es un clasificador de imágenes.
- No dispone de modo de visión generativo, audio ni ninguna capacidad de lenguaje.

## Casos de uso

- Clasificación en dispositivos móviles y edge con acelerador Qualcomm: el contexto QNN compilado para SoC ID 603 y QAIRT 2.47 permite ejecutar inferencia W8A8 en Hexagon HTP con latencias p95 de 2,3 a 5,2 ms por imagen, adecuado para apps Android/Linux embebido que necesitan clasificar fotogramas en tiempo real.
- Filtrado y enrutado de imágenes en pipelines de datos: usar los logits Top-5 para etiquetar o descartar imágenes antes de un modelo mayor, aprovechando que el modelo devuelve logits enteros que preservan el orden Top-5 incluso con puntuaciones pequeñas.
- Control de calidad en líneas de producción: clasificación rápida de piezas o productos en cámaras industriales con latencia sub-10 ms, integrándose mediante el script `examples/classify.py` o el flujo nativo `run-native.sh`.
- Moderación y triaje de contenido visual: clasificación preliminar de imágenes subidas por usuarios para dirigirlas a revisión humana o a modelos más costosos, con un coste computacional de 55 MiB de pesos.
- Benchmarking de cuantizadores y runtimes: el paquete incluye `evaluation/results.json`, `SHA256SUMS` y scripts de reconstrucción, lo que permite comparar ONNX QDQ, TFLite y QNN nativo sobre el mismo checkpoint y las mismas imágenes.
- Investigación en despliegue INT8: útil como referencia reproducible para estudiar el impacto de eliminar la cuantización terminal de Softmax y comparar contratos de salida entre runtimes.
- Clasificación offline en dispositivos sin conexión: al caber en 55 MiB por artefacto y no requerir login para su descarga, es viable en equipos con recursos limitados y sin acceso a red.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, prediciendo las 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 67,78% / 87,40% | 67,58% / 87,39% | 67,62% / 87,44% | 67,58% / 87,39% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,01% / 93,44% | 75,47% / 93,44% | 75,68% / 93,44% | 75,47% / 93,44% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 84,03% / 97,29% | 83,87% / 97,11% | 83,77% / 97,16% | 83,87% / 97,11% |

Cada runtime se mantiene dentro de un punto porcentual respecto a FP32 en cada métrica y distribución. Threshold0.7 y TopImages son subconjuntos disjuntos fijos; TopImages se evaluó tras superar las dos puertas anteriores. El solapamiento con el entrenamiento original es desconocido y estos no son resultados oficiales de validación de ImageNet.

Latencia en Linux (JPEG a Top-5, p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,834 ms | 3,032 ms | 6,54% |
| TFLite QNN delegate | 2,352 ms | 2,399 ms | 1,95% |
| QNN nativo | 5,153 ms | 5,495 ms | 6,23% |

Mediciones emparejadas sobre el mismo checkpoint en Linux: orden ABBABAAB, diez calentamientos, 500 imágenes por ejecución, core 7; mediana de cuatro valores p95 por brazo. Incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. No hay mediciones de potencia, temperatura ni memoria.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita. Cada artefacto pesa aproximadamente 55 MiB, por lo que la huella de pesos es de unos 55 MB en INT8; la memoria de trabajo adicional depende del runtime y no se documenta.
- GPU recomendadas: no se especifican GPU de escritorio. El objetivo principal es el acelerador Hexagon HTP de Qualcomm (SoC ID 603) en Linux AArch64 con QAIRT 2.47.
- Compatibilidad con GPU de consumo: no disponible. Los ejemplos Python usan backends de CPU; no se documenta ejecución en RTX 4090, A100 ni H100.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider, TFLite con QNN delegate, QNN nativo vía `examples/run-native.sh`, y backends CPU para ONNX y TFLite mediante `examples/classify.py`.
- Latencia y throughput: p95 de 2,352 ms (TFLite QNN delegate), 2,834 ms (ONNX QNN EP) y 5,153 ms (QNN nativo) por imagen en el hardware de referencia. El throughput no se publica de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolov8x-cls-int8-onnx-tflite-qnn` | no disponible | no aplica (224×224 RGB) | 67,58%–67,78% Top-1 en ImageNetV2 MatchedFrequency (INT8) | AGPL-3.0 | Hugging Face, 40 descargas |
| `yolov8x-cls.pt` (Ultralytics v8.4.0, FP32) | no disponible | no aplica (224×224 RGB) | 67,78% Top-1 en ImageNetV2 MatchedFrequency (FP32) | AGPL-3.0 | GitHub Ultralytics assets |
| Otras conversiones INT8 de YOLOv8X-cls | no disponible | no aplica | no disponible | AGPL-3.0 (heredada) | no disponible en la información proporcionada |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la comparativa se limita al checkpoint FP32 de origen y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado sobre ImageNet, hereda los sesgos de etiquetado y cobertura de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o imágenes fuera de distribución; los logits no son probabilidades y no deben interpretarse como calibración.
- Limitaciones de contexto o idioma: no aplica contexto textual ni idioma; la entrada está fijada a 224×224 RGB y a 1.000 clases de ImageNet, sin detección de objetos ni segmentación.
- Restricciones de licencia: AGPL-3.0 heredada de Ultralytics; el uso comercial en productos propietarios requiere evaluar las obligaciones de copyleft o contactar con Ultralytics para una licencia comercial.
- El contexto QNN es específico del target (SoC ID 603, QAIRT 2.47); no es portable a otros SoC ni versiones de SDK sin recompilación.
- El solapamiento del entrenamiento original con las distribuciones de evaluación es desconocido; los resultados no son validación oficial de ImageNet.
- No hay mediciones de potencia, temperatura ni memoria, lo que limita la planificación de despliegues con restricciones térmicas o energéticas.
- Los ejemplos Python incluidos usan backends de CPU; el camino nativo HTP requiere instalar un runtime QNN compatible no incluido en el paquete.
- El modelo tiene 40 descargas y 0 likes; no hay evidencia de adopción ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn
- ONNX: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/yolov8x-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original YOLOv8X-cls (Ultralytics v8.4.0): https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8x-cls.pt
