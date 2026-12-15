# anan19990108/mobilenetv4-conv-small-int8

## Resumen

`anan19990108/mobilenetv4-conv-small-int8` es una conversión cuantizada a INT8 del checkpoint `timm/mobilenetv4_conv_small.e2400_r224_in1k` de Ross Wightman, un clasificador de imágenes MobileNetV4 en su variante convolucional pequeña entrenada sobre ImageNet-1k. El autor publica el modelo en tres formatos de despliegue (ONNX, TFLite y contexto nativo QNN para el HTP de Qualcomm) junto con scripts de inferencia y datos de evaluación medidos sobre hardware real.

El problema que resuelve es llevar un clasificador de 1.000 clases de ImageNet a dispositivos de borde con aceleración NPU/DSP, manteniendo la precisión del modelo FP32 original (la pérdida medida es de unas 0,5 décimas en Top-1 sobre ImageNetV2 MatchedFrequency) y ofreciendo latencias p95 por debajo del milisegundo en el HTP de un QCS8550. Es relevante porque documenta de forma reproducible el pipeline de cuantización post-entrenamiento (PTQ) con 400 imágenes de calibración, compara contra la cuantización por defecto de Qualcomm AI Hub y publica el contrato exacto de entrada/salida.

La entrada es un recorte RGB de 224 × 224 píxeles y la salida son 1.000 puntuaciones ordenables para obtener el Top-5. Los pesos pesan menos de 4 MiB en cada formato, lo que lo hace apto para despliegues embebidos con memoria muy restringida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4 Conv Small (red neuronal convolucional, familia MobileNetV4) |
| Parámetros totales | no disponible (el checkpoint FP32 de referencia es de ~3,8 MiB en INT8; el número exacto de parámetros no se indica en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 RGB) |
| Tipos de cuantización | INT8 (cuantización post-entrenamiento, PTQ) con normalización RGB entera y ecualización de canales |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (3,82 MiB), TFLite (3,96 MiB), contexto QNN nativo para HTP Linux aarch64 (3,98 MiB) |

## Arquitectura y entrenamiento

El modelo base es `timm/mobilenetv4_conv_small.e2400_r224_in1k`, entrenado por Ross Wightman sobre ImageNet-1k con resolución de entrada de 224 × 224. MobileNetV4 es una familia de CNN diseñada para eficiencia en dispositivos móviles y de borde, con bloques convolucionales optimizados para hardware acelerado; la variante "Conv Small" es la de menor coste computacional de la familia.

La conversión aplicada por el autor consiste en ecualización de canales, normalización RGB en aritmética entera y cuantización post-entrenamiento a INT8, calibrada con 400 fotografías. El grafo resultante incorpora la normalización RGB, de modo que la entrada ONNX y la nativa son bytes NCHW sin signo, mientras que TFLite espera bytes NHWC con signo. La salida son 1.000 puntuaciones que deben ordenarse de forma descendente desempatando por ID de clase. No se indica en la información disponible si hubo ajuste fino posterior a la cuantización ni detalles del dataset de calibración más allá del número de imágenes.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224.
- Devuelve el Top-5 con etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en el HTP de Qualcomm (QCS8550, Linux aarch64, QAIRT 2.47.0) mediante el execution provider de QNN o el delegado de LiteRT.
- Contrato de entrada/salida documentado y reproducible (normalización RGB embebida en el grafo).
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación en tiempo real en dispositivos de borde: con latencias p95 de 0,643 ms (TFLite) a 1,891 ms (QNN nativo) sobre el HTP de un QCS8550, el modelo puede procesar vídeo a decenas o cientos de fotogramas por segundo en un móvil o cámara inteligente.
- Etiquetado automático de catálogos de producto: clasificar recortes de imagen contra las 1.000 clases de ImageNet para pre-etiquetar inventarios y reducir el trabajo manual de anotación.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa rápida que descarta imágenes irrelevantes antes de pasar a un modelo más grande y costoso.
- Control de calidad industrial: detectar categorías de objetos o defectos visuales en líneas de producción con hardware embebido sin GPU, aprovechando el tamaño inferior a 4 MiB.
- Aplicaciones de accesibilidad: describir el contenido de una escena a partir de una foto en un dispositivo móvil sin conexión a la nube.
- Prototipado y validación de cuantización: servir como referencia reproducible para comparar el impacto de INT8 frente a FP32 en un clasificador convolucional antes de cuantizar modelos propios.
- Moderación de contenido basada en imagen: clasificación rápida en el dispositivo para marcar contenido antes de enviarlo a un servidor.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre subconjuntos de ImageNetV2, comparando FP32 con los tres runtimes INT8 en Linux HTP:

| Conjunto de evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo QNN |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 59,85% / 81,92% | 59,31% / 81,14% | 59,31% / 81,14% | 59,31% / 81,14% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 68,94% / 89,36% | 68,45% / 88,75% | 68,45% / 88,75% | 68,45% / 88,75% |
| ImageNetV2 TopImages (subconjunto no usado) | 3869 | 79,22% / 95,37% | 79,32% / 95,17% | 79,32% / 95,17% | 79,32% / 95,17% |

El subconjunto TopImages se bloqueó después de seleccionar el modelo y cubre 900 clases tras eliminar solapamientos con los splits anteriores y con los registros de entrenamiento disponibles.

Latencia p95 en el HTP de Linux, comparando este modelo con la cuantización INT8 por defecto de Qualcomm AI Hub (mismo checkpoint FP32 y mismas 400 fotos de calibración):

| Runtime HTP Linux | Modelo p95 | Qualcomm por defecto p95 |
|---|---:|---:|
| ONNX Runtime | 0,704 ms | 1,097 ms |
| TFLite | 0,643 ms | 0,894 ms |
| QNN nativo | 1,891 ms | 2,522 ms |

La medición incluye decodificación JPEG, redimensionado, inferencia en HTP y ranking Top-5; se ejecutaron cuatro pasadas por brazo con 10 calentamientos y 500 JPEG por pasada.

## Requisitos de hardware

- Tamaño del modelo: entre 3,82 y 3,98 MiB por formato, por lo que cabe holgadamente en cualquier dispositivo con unos pocos megabytes de memoria libre.
- VRAM/GPU: no requiere GPU; está pensado para CPU (ONNX Runtime, LiteRT) y para el HTP de Qualcomm.
- Aceleración específica: QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0, incluyendo `qnn-net-run` y `libQnnHtp.so`.
- Despliegue: ONNX Runtime (CPU y execution provider QNN), LiteRT (CPU y delegado QNN), QNN nativo con `qnn-net-run`.
- Latencia p95 medida en HTP: 0,643 ms (TFLite), 0,704 ms (ONNX Runtime) y 1,891 ms (QNN nativo), incluyendo preprocesado de imagen y ranking.
- Throughput: no se publica de forma explícita; a partir de las latencias p95 se puede estimar del orden de cientos de inferencias por segundo, pero la cifra no está en la información disponible.
- Host de referencia para los scripts: Linux con Python 3.12.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión ImageNetV2 MatchedFrequency (Top-1 / Top-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/mobilenetv4-conv-small-int8` | no disponible (INT8 < 4 MiB) | 224 × 224 RGB | 59,31% / 81,14% (INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| `timm/mobilenetv4_conv_small.e2400_r224_in1k` (FP32) | no disponible | 224 × 224 RGB | 59,85% / 81,92% | Apache-2.0 | Hugging Face, safetensors |
| Cuantización INT8 por defecto de Qualcomm AI Hub (mismo checkpoint) | no disponible | 224 × 224 RGB | no disponible | Apache-2.0 (hereda del base) | AI Hub |

La diferencia principal frente al checkpoint FP32 es la pérdida de precisión (0,54 puntos de Top-1 en MatchedFrequency) a cambio de un formato desplegable en NPU con latencias inferiores al milisegundo. Frente a la cuantización por defecto de Qualcomm, el modelo publica latencias p95 más bajas en los tres runtimes (por ejemplo, 0,643 ms frente a 0,894 ms en TFLite).

## Limitaciones y advertencias

- Solo clasifica las 1.000 clases de ImageNet-1k; no es un detector, segmentador ni modelo de descripción de imágenes.
- La cuantización INT8 introduce una degradación medible de precisión (hasta 0,54 puntos de Top-1 en ImageNetV2 MatchedFrequency respecto a FP32).
- El contrato de entrada es estricto: 224 × 224 RGB, NCHW sin signo para ONNX y nativo, NHWC con signo para TFLite; un preprocesado incorrecto invalida los resultados.
- El contexto QNN nativo está probado únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0; no hay garantía de portabilidad a otros SoC o versiones de QAIRT.
- El modelo hereda los sesgos de ImageNet-1k en cuanto a distribución de clases y representación de personas y objetos.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza cuando la imagen queda fuera de la distribución de entrenamiento; no se publican métricas de calibración.
- No se publican datos de idiomas ni de robustez frente a dominios desplazados (imágenes médicas, satelitales, etc.).
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribución del modelo base de `timm`.
- El repositorio tiene un tamaño declarado de 0,0 GB y muy pocas descargas (19) y likes (1), por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8
- Repositorio de descargas (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn
- Modelo base en Hugging Face: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Model card del modelo base: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k/blob/331fb803779522b685cf942e15f914fb6741c1eb/README.md
- Pesos FP32 fijados (safetensors): https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k/resolve/331fb803779522b685cf942e15f914fb6741c1eb/model.safetensors
- Detalles de medición (evaluation/results.json): https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Contrato de entrada y salida (config.json): https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/blob/main/config.json
- Licencia: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/blob/main/LICENSE
- Checksums: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
