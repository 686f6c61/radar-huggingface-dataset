# anan19990108/pp-ocrv6-small-rec-48x320-htp

## Resumen

PP-OCRv6 Small Recognition 48×320 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto, derivado de `PaddlePaddle/PP-OCRv6_small_rec_onnx` y redistribuido por el usuario anan19990108 en formatos optimizados para ejecución en dispositivos edge. El modelo toma un recorte de línea de 48×320 píxeles y devuelve la secuencia de texto reconocida, utilizando decodificación CTC en el host.

La relevancia de esta publicación radica en que ofrece múltiples artefactos cuantizados y compilados para distintos runtimes: TFLite (INT8 y FP32), ONNX Runtime (con Execution Provider QNN) y contextos nativos QNN para el NPU HTP v73 del SoC Qualcomm QCS8550. Esto permite desplegar OCR de línea en dispositivos con aceleración NPU sin necesidad de reentrenar ni convertir el modelo, algo poco habitual en el ecosistema open source.

El repositorio ocupa aproximadamente 0,1 GB e incluye scripts de inferencia, diccionario de caracteres, configuración de entrada/salida y evaluaciones de calidad y latencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente de reconocimiento de texto (PP-OCRv6 small rec), salida CTC; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de imagen 48×320 píxeles |
| Tipos de cuantizacion | FP32, INT8 (W8A8 con normalización INT32 en TFLite; W8A8 QDQ en ONNX); variante podada y destilada en INT8 |
| Idiomas soportados | no disponible (el diccionario de caracteres incluido determina el alfabeto; no se especifica el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`.tflite`), ONNX (`.onnx`), QNN context binary (`.bin`) |

Tamaños de artefacto publicados:

| Formato | Variante | Tamano |
|---|---|---|
| TFLite | INT8 | 16,82 MB |
| TFLite | FP32 | 21,13 MB |
| TFLite | Podada + destilada INT8 | 15,92 MiB |
| ONNX | FP32 | 21,10 MB |
| ONNX | INT8 | 6,02 MB |
| QNN nativo | Float context (Android) | 11,30 MB |
| QNN nativo | INT8 context (Android) | 6,17 MB |
| QNN nativo | INT8 context (Linux) | 6,05 MB |

## Arquitectura y entrenamiento

El modelo es una versión "small" del reconocedor de líneas de PP-OCRv6, pensada para recortes de 48×320 píxeles. La salida se decodifica mediante CTC en el host, lo que significa que la red produce logits por paso temporal y la conversión a texto se realiza fuera del grafo compilado. No se proporcionan en la información disponible detalles sobre el número de capas, canales, tokens de entrenamiento ni composición del dataset.

El autor no ha entrenado el modelo desde cero: parte del checkpoint `inference.onnx` de `PaddlePaddle/PP-OCRv6_small_rec_onnx` (revisión `b8f84f0b80c529de40b4fbb3544b84fa7233a513`) y realiza un trabajo de conversión, cuantización y compilación para HTP. Además, incluye un estudio de compresión que compara poda de canales, factorización de bajo rango y reconstrucción guiada por profesor, del que surge una variante podada y destilada en INT8 TFLite de 15,92 MiB que mantiene el mismo contrato de tensores y CTC.

## Capacidades

- Reconocimiento de texto en recortes de línea de 48×320 píxeles (image-to-text).
- Decodificación CTC en el host a partir de los logits del modelo.
- Ejecución en CPU (ONNX Runtime, TFLite), en NPU HTP v73 de QCS8550 (QNN EP, QNN nativo, TFLite delegate) y en Android o Linux aarch64 según el artefacto.
- Variantes cuantizadas INT8 W8A8 para reducir huella de memoria y latencia.
- Variante podada y destilada con el mismo contrato de entrada/salida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio; el modelo está acotado a OCR de línea.

## Casos de uso

- Digitalización de documentos en dispositivos móviles: el modelo reconoce líneas de texto en recortes de 48×320 y puede ejecutarse en el HTP de un QCS8550 con latencias p95 de 2,5 ms en INT8, lo que permite procesar páginas completas línea a línea en tiempo real sin depender de la nube.
- Lectura de matrículas, etiquetas o códigos impresos en cámaras industriales: la entrada fija de 48×320 encaja con recortes de líneas obtenidos tras una etapa de detección, y la variante INT8 de 16,82 MB cabe en memoria de dispositivos embebidos.
- Extracción de texto en escáneres de mano o terminales PDA: el artefacto TFLite INT8 con delegación QNN permite integrar OCR en aplicaciones Android con QAIRT 2.47 y TFLite C 2.11.1.
- Procesamiento por lotes en servidores Linux aarch64: la variante ONNX FP32 (21,10 MB) o INT8 (6,02 MB) con ONNX Runtime 1.24.4 y QNN EP sirve para pipelines de digitalización masiva con CER medido del 10,62% en FP32 CPU sobre un subconjunto de 128 recortes.
- Reconocimiento de texto en bordes de bajo consumo: la variante podada y destilada INT8 TFLite (15,92 MiB) reduce el coste manteniendo CER del 10,31% frente al 9,19% de la INT8 TFLite original en 128 recortes reservados.
- Componente de un pipeline OCR completo: al ser un reconocedor de línea, se combina con un detector de texto previo; el diccionario de caracteres incluido (`assets/characters.json`) define el alfabeto de salida y permite adaptar el postprocesado.

## Benchmarks y rendimiento

Recheck sobre 128 recortes con la misma entrada (subconjunto distinto de las tablas históricas):

| Ruta | CER |
|---|---|
| FP32 CPU | 10,62% |
| ONNX / HTP nativo original | 11,91% |
| TFLite HTP | 13,92% |
| INT8 ONNX CPU | 49,35% |

Tabla de latencias y precisión en HTP (float → INT8):

| Ambito Linux HTP | Subconjunto | Exact accuracy | CER | p50 / p95 ms, float → INT8 |
|---|---|---|---|---|
| ONNX QNN EP `Session.Run` | 100 recortes | 69,00% → 66,00% | 12,34% → 13,61% | 21,248 / 22,115 → 2,468 / 2,495 |
| QNN native backend execute | 100 recortes | 69,00% → 66,00% | 12,34% → 13,61% | 21,495 / 21,706 → 2,441 / 2,553 |
| TFLite QNN `Invoke` | 256 recortes reservados | 74,22% → 73,05% | 12,14% → 13,37% | 7,676 / 7,746 → 5,497 / 5,674 |

Estudio de compresión (128 recortes reservados):

| Variante | p95 Invoke (ms) | CER |
|---|---|---|
| INT8 TFLite existente | 5,619 | 9,19% |
| Podada + destilada INT8 TFLite | 5,535 | 10,31% |

Las mediciones de latencia usan 10 calentamientos y excluyen el preprocesado y la decodificación en host. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo OCR.

## Requisitos de hardware

- VRAM/RAM de inferencia: entre 6,02 MB (ONNX INT8) y 21,13 MB (TFLite FP32) de pesos; el consumo total depende del runtime y del búfer de activaciones.
- GPU recomendadas: no se documentan GPU; el modelo está orientado a CPU, NPU HTP v73 (QCS8550) y aceleradores integrados.
- Cabe en cualquier GPU consumer por tamaño, aunque no hay soporte GPU documentado en la información disponible.
- Opciones de despliegue: TFLite C 2.11.1 con delegado QNN, ONNX Runtime 1.24.4 con QNN EP, QNN nativo con QAIRT 2.47.0.260601, y ejecución CPU con ONNX Runtime o ai-edge-litert.
- Latencia estimada: p95 de 2,495 ms (ONNX QNN EP INT8) y 5,674 ms (TFLite QNN INT8) sobre los subconjuntos evaluados; en FP32 las latencias p95 rondan 21,7–22,1 ms en ONNX QNN EP y 7,7 ms en TFLite QNN.
- Throughput: no disponible de forma explícita; puede inferirse a partir de las latencias p50/p95 anteriores.
- Requisitos de plataforma: Linux aarch64 con QCS8550 HTP v73 y QAIRT 2.47.0.260601 para las variantes HTP; Android solo para los contextos QNN nativos de Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 Small Recognition 48×320 (este) | no disponible | Imagen 48×320 | CER 10,62%–13,92% según ruta; p95 2,5–5,7 ms en HTP INT8 | Apache 2.0 | Hugging Face, múltiples formatos |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | no disponible | Imagen 48×320 | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face (ONNX) |
| PP-OCRv6 Small Recognition (variante podada y destilada INT8 TFLite) | no disponible | Imagen 48×320 | CER 10,31%, p95 5,535 ms | Apache 2.0 | Incluida en este repositorio |

No se dispone de datos de otros reconocedores OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce líneas de texto ya recortadas a 48×320 píxeles; requiere una etapa de detección previa.
- La ruta INT8 ONNX en CPU muestra un CER del 49,35%, muy superior al resto; el propio autor advierte que su comportamiento en CPU no debe usarse para describir la calidad de QNN EP.
- La cuantización INT8 introduce degradación medible: en ONNX QNN EP la exactitud baja de 69,00% a 66,00% y el CER sube de 12,34% a 13,61%; en TFLite QNN la exactitud baja de 74,22% a 73,05%.
- Los contextos QNN nativos de Android solo funcionan en QCS8550 HTP v73 con QAIRT 2.47; los de Linux requieren aarch64.
- No se especifican los idiomas soportados ni el alfabeto cubierto; el diccionario de caracteres incluido condiciona la salida y puede no cubrir todos los caracteres esperados.
- No hay información sobre sesgos del modelo ni sobre dominios de imagen fuera de los recortes de validación del proyecto upstream.
- Riesgo de alucinación en OCR: el modelo puede producir caracteres incorrectos en recortes de baja calidad, como muestra el ejemplo documentado donde INT8 ONNX CPU lee "Edg6 2I026" en lugar de "Edge AI 2026".
- Aunque la licencia es Apache 2.0, el modelo base es de PaddlePaddle; conviene revisar las condiciones del proyecto upstream antes de uso comercial.
- El repositorio tiene pocas descargas (196) y ningún like en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp
- Repositorio de artefactos y ejemplos: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Checkpoint upstream: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx/blob/b8f84f0b80c529de40b4fbb3544b84fa7233a513/inference.onnx
- Evaluación de calidad y diferencias entre runtimes: `evaluation/runtime-quality.md` (en el repositorio)
- Estudio de compresión: `evaluation/compression-study.md` (en el repositorio)
- Resultados completos: `evaluation/results.json` (en el repositorio)
- Guías de ejecución: `examples/LINUX_INT8.md`, `examples/LINUX_QNN_INT8.md`, `examples/ANDROID.md`, `examples/ANDROID_INT8.md` (en el repositorio)
