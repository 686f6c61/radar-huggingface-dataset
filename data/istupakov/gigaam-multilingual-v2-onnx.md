# istupakov/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por el equipo de Salute Developers (Sber) y empaquetado por el desarrollador independiente istupakov para su uso con la librería `onnx-asr`. El modelo resuelve el problema de transcripción de voz multilingüe en 21 idiomas, con especial énfasis en ruso y lenguas de la órbita postsoviética, aunque también cubre idiomas europeos como español, francés, alemán, italiano, neerlandés y portugués.

La arquitectura es un sistema RNN-T (Recurrent Neural Network Transducer) con dos cabezas que comparten un único encoder: una para transcripción cruda y otra para transcripción extremo a extremo (E2E) que incluye puntuación, mayúsculas y normalización de texto. Esta dualidad permite elegir entre salida literal o salida lista para publicación sin cargar dos modelos distintos. El paquete ONNX facilita el despliegue en CPU y entornos sin GPU, con soporte de cuantización dinámica INT8.

La relevancia actual del modelo radica en su combinación de cobertura lingüística amplia (21 idiomas, incluyendo varias lenguas minoritarias), licencia MIT permisiva y formato ONNX optimizado para inferencia en producción. El repositorio ocupa 3,9 GB e incluye tanto los pesos FP32 como las variantes cuantizadas INT8, lo que lo hace adecuado para despliegues en servidores sin aceleración hardware dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder compartido y dos cabezas de decodificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | FP32 (original) e INT8 dinámico (UINT8 para MatMul/Gemm y DynamicQuantizeLSTM en los predictores RNN-T) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20, exportado con Dynamo); archivos `.onnx` y `.onnx.data` para el encoder, más `.int8.onnx` para las variantes cuantizadas |

## Arquitectura y entrenamiento

El modelo base GigaAM Multilingual v2 emplea una arquitectura RNN-T (Recurrent Neural Network Transducer), un paradigma clásico de ASR que combina un encoder acústico, un predictor (decoder) y una red conjunta que produce la distribución sobre el vocabulario en cada paso temporal. La innovación principal de esta versión es el uso de dos cabezas RNN-T que comparten el mismo encoder: la primera genera transcripción cruda (texto literal sin normalizar) y la segunda produce transcripción E2E con puntuación, mayúsculas y normalización de texto. Esto permite al usuario elegir el nivel de post-procesado sin necesidad de ejecutar dos modelos independientes.

El export a ONNX se realizó con Dynamo y opset 20 en precisión FP32, e incluye el encoder compartido, ambas cabezas RNN-T, los vocabularios y un `config.json`. La cuantización INT8 dinámica se aplica sobre las operaciones MatMul/Gemm (pesos UINT8) y sobre los predictores RNN-T mediante DynamicQuantizeLSTM, lo que reduce el tamaño y acelera la inferencia en CPU. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR).

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas, con selección automática de idioma o especificación explícita de uno o varios idiomas (por ejemplo, `"ru-en"` para mezcla ruso-inglés).
- Dos modos de salida: transcripción cruda (texto literal) y transcripción E2E con puntuación, mayúsculas y normalización de texto.
- Selección de idioma por lote: el mismo ajuste de idioma se aplica a todas las grabaciones de un batch.
- Alias `"kz"` aceptado para kazajo (`"kk"`).
- Inferencia en CPU mediante cuantización INT8 dinámica, sin necesidad de GPU.
- Integración con la librería `onnx-asr` para carga y reconocimiento simplificados.
- Procesamiento por lotes (batch) de grabaciones.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y actas en entornos corporativos multilingües: el modelo puede procesar audio en ruso, inglés o mezclas de ambos con la cabeza E2E, generando texto con puntuación y mayúsculas listo para revisión, gracias a la selección de idioma combinada (`"ru-en"`).
- Subtitulado automático de contenido audiovisual: la cabeza de transcripción cruda permite obtener el texto literal para alinear subtítulos, mientras que la cabeza E2E sirve para generar subtítulos legibles con puntuación.
- Atención al cliente y centros de llamadas: transcripción por lotes de grabaciones en los 21 idiomas soportados, con despliegue en CPU mediante INT8 para reducir costes de infraestructura.
- Archivado y búsqueda de audio histórico: conversión de archivos de voz a texto indexable en lenguas minoritarias como baskír, tártaro, turcomano, azerí o tayiko, que rara vez están cubiertas por modelos ASR comerciales.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios con discapacidad auditiva o motriz, ejecutándose localmente en CPU sin depender de servicios en la nube.
- Investigación lingüística y corpus de habla: generación de transcripciones para estudios comparativos entre lenguas túrquicas (kazajo, kirguís, uzbeko, azerí, turcomano, tártaro, baskír) y eslavas (ruso, bielorruso), aprovechando la cobertura multilingüe en un único modelo.
- Integración en pipelines de datos: uso del formato ONNX con `onnx-asr` para incorporar ASR en flujos ETL o sistemas de análisis de voz sin depender de frameworks de deep learning pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 3,9 GB, incluyendo pesos FP32 e INT8; la variante INT8 reduce el uso de memoria y acelera la inferencia en CPU.
- Inferencia diseñada para CPU: la cuantización dinámica INT8 (UINT8 en MatMul/Gemm y DynamicQuantizeLSTM) está pensada explícitamente para ejecución en CPU.
- GPU no requerida; no se proporcionan datos de VRAM estimada ni de rendimiento en GPU.
- Despliegue mediante la librería `onnx-asr` (instalación desde GitHub con `pip install "onnx-asr[cpu,hub] @ git+https://github.com/istupakov/onnx-asr.git"`).
- No se especifican latencia ni throughput estimados en la información disponible.
- El encoder requiere mantener el archivo `.onnx.data` junto al `.onnx` correspondiente.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX (este) | 21 | RNN-T con encoder compartido y dos cabezas | MIT | ONNX (FP32/INT8) | Hugging Face, vía onnx-asr |
| Whisper (OpenAI) | ~99 | Transformer encoder-decoder | MIT | PyTorch, ONNX, GGUF | Amplia |
| Vosk | ~20+ | Kaldi-based | Apache 2.0 | Kaldi/ONNX | Amplia |
| Wav2Vec2 (varios) | Variable | Transformer CTC | Variable | PyTorch | Amplia |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias cuantitativas de precisión (WER) frente a estas alternativas.

## Limitaciones y advertencias

- No se han publicado datos de sesgos en la información disponible; al tratarse de un modelo entrenado mayoritariamente con datos en ruso y lenguas de la órbita postsoviética, es previsible un rendimiento desigual entre idiomas, con mayor precisión en ruso que en lenguas minoritarias.
- Riesgo de alucinación inherente a los modelos ASR: posible generación de texto no presente en el audio en segmentos ruidosos o con habla solapada; no se documentan medidas específicas de mitigación.
- La selección de idioma se aplica por lote completo, lo que impide mezclar idiomas distintos dentro de un mismo batch.
- No se especifican límites de duración de audio ni de longitud de contexto; se desconoce el comportamiento en grabaciones muy largas.
- Aunque la licencia es MIT (permisiva para uso comercial), conviene verificar las condiciones del modelo base `ai-sage/GigaAM-Multilingual-v2` en su repositorio original, ya que la información proporcionada no detalla posibles restricciones adicionales del autor original.
- El paquete depende de una versión de `onnx-asr` instalada desde GitHub (no desde una release estable) hasta que se publique soporte oficial para Multilingual v2, lo que introduce riesgo de inestabilidad en producción.
- No se proporcionan métricas de latencia ni throughput, por lo que el dimensionamiento de infraestructura debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#gigachat-gigaam-v2v3v4-and-multilingual-v1v2
