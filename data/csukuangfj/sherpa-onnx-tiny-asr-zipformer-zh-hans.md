# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans

## Resumen

TinyASR Zipformer (zh-Hans) es una exportación a ONNX del checkpoint en chino (mandarín simplificado) de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por TelegramMessenger y exportado por csukuangfj para el ecosistema sherpa-onnx. El modelo resuelve la transcripción de voz a texto en chino con una huella reducida, pensada para ejecutarse en local sin depender de servicios en la nube.

La relevancia de esta ficha radica en su formato: los grafos ONNX (encoder, decoder y joiner, en FP32 e INT8) permiten desplegar ASR en C++, Python, Android, iOS o dispositivos embebidos mediante sherpa-onnx. El paquete INT8 mantiene el decoder recurrente en FP32 y cuantiza encoder y joiner, lo que equilibra tamaño y precisión en un repositorio de aproximadamente 0,3 GB.

Se trata de una adaptación/exportación, no de un entrenamiento nuevo: la arquitectura subyacente es Zipformer (un encoder tipo conformer con atención reducida) y la licencia heredada es GPL-3.0, dato crítico para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder + decoder recurrente + joiner, topología transducer/RNN-T) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming/utterance ASR; no se especifica ventana) |
| Tipos de cuantizacion | FP32 y INT8 (cuantización dinámica de ONNX Runtime; decoder recurrente mantenido en FP32) |
| Idiomas soportados | chino (zh, mandarín simplificado, zh-Hans) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `joiner.int8.onnx`, `decoder.onnx` en FP32) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transducer (RNN-T) con encoder Zipformer, un diseño derivado de conformer que reduce el coste computacional mediante atención con resolución decreciente y conexiones tipo U-Net entre bloques. Al ser un transducer, la salida se compone de tres grafos separados —encoder, decoder predictivo y joiner— que se exportan individualmente a ONNX para permitir decodificación incremental y streaming.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o ajuste supervisado. El checkpoint de origen en `TelegramMessenger/TinyASR` es la versión `float32/zh/model.dequantized.safetensors` (SHA-256 `f875fb6aae8cde09a5df1f503e88560db878f52d5c324ba59590c3938f0bdb15`). La exportación a ONNX se realizó con `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que además aplica cuantización dinámica INT8 de ONNX Runtime sobre los grafos FP32.

## Capacidades

- Reconocimiento automático del habla en mandarín simplificado (transcripción de audio a texto en chino).
- Inferencia local mediante sherpa-onnx, incluyendo builds nativos con soporte específico de TinyASR Zipformer.
- Ejecución en versiones FP32 e INT8 (esta última con decoder en FP32).
- Modelo pequeño orientado a dispositivos con recursos limitados (repo de ~0,3 GB).
- No se documentan capacidades de traducción, diarización, detección de idioma, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripción de voz en aplicaciones móviles o escritorio sin conexión: el formato ONNX y sherpa-onnx permiten integrar el modelo en apps nativas y transcribir audio en local, evitando enviar voz a servidores externos.
- Subtitulado en tiempo real de contenido audiovisual en mandarín: la arquitectura transducer permite decodificación incremental adecuada para flujos continuos de audio.
- Asistentes de voz para dispositivos embebidos: el tamaño reducido y la variante INT8 encajan en hardware con memoria limitada (por ejemplo, sistemas basados en Raspberry Pi o SoCs).
- Dictado y entrada de texto por voz en herramientas de productividad: transcripción de notas o campos de formulario en chino simplificado, lista para invocar desde un proceso local.
- Pipelines de análisis de llamadas o encuestas en chino: transcripción por lotes de audios breves a texto para búsqueda o índice posterior.
- Prototipado de investigación en ASR ligero: permite probar el comportamiento de TinyASR en distintos entornos de ejecución y comparar cuantizaciones FP32 frente a INT8 sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño estimado: no disponible cifra exacta; el repositorio completo ocupa ~0,3 GB y la variante INT8 es la más ligera.
- GPU recomendadas: no se especifican; al ser un modelo pequeño basado en ONNX Runtime, puede ejecutarse razonablemente en CPU y en GPUs consumer (GTX/RTX de gama media o superior), aunque no hay datos oficiales.
- Ejecución en hardware consumer: viable en CPU y en GPUs consumer, así como en dispositivos embebidos, por la naturaleza ONNX y el tamaño reducido; sin cifras oficiales de latencia.
- Opciones de despliegue: sherpa-onnx (build con soporte de TinyASR Zipformer, PR #4641) y ONNX Runtime; no se documentan conversiones a GGUF ni a otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans | ASR transducer ONNX (zh-Hans) | repo ~0,3 GB, parámetros no disponibles | GPL-3.0 | ONNX (FP32/INT8) | Hugging Face + sherpa-onnx |
| TelegramMessenger/TinyASR (upstream) | ASR transducer (base) | no disponible | GPL-3.0 (según original) | safetensors | Hugging Face |
| Otras alternativas ASR zh | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han localizado en la información disponible otros modelos comparables con datos concretos de parámetros o benchmarks para esta tabla.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones copyleft relevantes para uso comercial y productos derivados; revisar antes de integrar en software propietario.
- Es una exportación derivada; su soporte depende del proyecto sherpa-onnx y de la versión concreta que incluya el soporte TinyASR Zipformer (PR #4641).
- Solo cubre mandarín simplificado (zh-Hans); no hay soporte declarado de otros idiomas ni dialectos.
- Riesgo de alucinación en transcripciones con ruido, acentos marcados, habla solapada o vocabulario técnico no visto en entrenamiento (comportamiento general de modelos ASR; no hay informes específicos para esta versión).
- No se documentan sesgos concretos ni métricas de WER/CER en la información disponible.
- El paquete INT8 requiere mantener `decoder.onnx` en FP32; mezclar cuantizaciones incorrectamente puede degradar la precisión o fallar la carga.
- Repo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans
- Modelo base (TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (float32 zh): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs
- Audio de test referenciado: https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/cmn_hans_cn/audio/test.tar.gz
