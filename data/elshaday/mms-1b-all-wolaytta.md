# Elshaday/mms-1b-all-wolaytta

## Resumen

Elshaday/mms-1b-all-wolaytta es un modelo de reconocimiento automático del habla (ASR) para el wolaytta, una lengua etíope de bajos recursos, desarrollado por el usuario Elshaday a partir del modelo multilingüe `facebook/mms-1b-all` de Meta. Adapta la arquitectura Masivamente Multilingüe del Habla (MMS) de Meta a una única lengua, con el objetivo de cubrir una carencia notable de tecnología del habla en idiomas africanos poco representados.

El modelo resuelve el problema de la transcripción de audio en wolaytta mediante una arquitectura Wav2Vec2 con cabeza CTC (Connectionist Temporal Classification), heredada del modelo base. Se distribuye como un fine-tuning del checkpoint multilingüe de 1.000 millones de parámetros de Meta, lo que permite reutilizar el preentrenamiento multilingüe y adaptarlo a una lengua concreta con recursos limitados.

Es relevante por su enfoque en lenguas de bajos recursos: el wolaytta (código ISO `wal`) cuenta con muy pocos modelos ASR públicos, y este checkpoint contribuye a la investigación en reconocimiento de voz multilingüe y al desarrollo de aplicaciones de voz para lenguas etíopes. El repositorio ocupa 3,9 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabeza CTC (Connectionist Temporal Classification) |
| Parametros totales | Heredados de `facebook/mms-1b-all` (aprox. 1.000 millones; no verificado en este repositorio) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (no aplica a ASR; ventana dependiente de la longitud del audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original; cuantizacion no especificada) |
| Idiomas soportados | wolaytta (`wal`), con identificadores de escritura `wal-script_ethiopic` y `wal-script_latin` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria Transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MMS-1B-All de Meta, un backbone Wav2Vec2 que procesa audio a 16.000 Hz y produce logits mediante una capa de salida CTC. El modelo base `facebook/mms-1b-all` fue preentrenado de forma masiva y multilingüe por Meta AI en miles de lenguas, y este repositorio representa un ajuste fino (fine-tune) sobre ese checkpoint para el wolaytta. La model card no detalla los datos de entrenamiento utilizados para el fine-tuning, el número de horas de audio, la composición del dataset ni si se emplearon técnicas de alineación o adapters de idioma específicos.

No se documentan innovaciones técnicas adicionales en la model card: el pipeline estándar para MMS-1b-all implica seleccionar el identificador de idioma correspondiente en el procesador (`target_lang`) para activar los adapters de idioma del modelo; el código de ejemplo del autor usa `wal-script_ethiopic`. No hay información sobre RLHF, DPO ni decodificación especulativa, que no aplican de forma estándar a modelos ASR.

## Capacidades

- Reconocimiento automático del habla en wolaytta: transcripción de audio mono a 16 kHz a texto.
- Soporte de dos convenciones de escritura mediante identificadores: `wal-script_ethiopic` y `wal-script_latin`.
- Entrada de audio a 16 kHz, mono; salida de transcripción de texto.
- Integración con la librería `transformers` (clases `AutoProcessor` y `Wav2Vec2ForCTC`).
- Hereda del modelo base MMS la arquitectura de adapters de idioma para selección de lengua objetivo.
- No dispone de capacidades de generación de texto libre, visión, tool calling, razonamiento multi-paso ni modo de reflexión (es un modelo ASR puro).

## Casos de uso

- Transcripción de grabaciones de investigación en wolaytta: el modelo convierte archivos de audio de entrevistas, corpus lingüísticos o grabaciones de campo en texto para estudios sociolingüísticos y construcción de datasets.
- Subtitulado y accesibilidad de contenido en wolaytta: se puede usar para generar subtítulos de vídeos o podcasts en esta lengua, facilitando el acceso a personas con discapacidad auditiva.
- Investigación en reconocimiento de voz de bajos recursos: sirve como punto de partida para fine-tunings adicionales y para comparar metodologías de adaptación en lenguas etíopes.
- Desarrollo de aplicaciones de voz para comunidades wolayttahablantes: asistentes de dictado o transcripción de notas de voz, una vez validada la calidad en el dominio concreto.
- Evaluación de modelos multilingües frente a monolingües: permite medir cuánto mejora un fine-tune específico respecto al modelo base MMS en el mismo test set.
- Generación de datos etiquetados: transcripción asistida de audio para construir corpus de texto en wolaytta, que a su vez pueden alimentar modelos de traducción o TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que el modelo debería evaluarse sobre un conjunto de test de wolaytta retenido usando WER (Word Error Rate) y CER (Character Error Rate), pero no incluye los resultados ni el número de utterances del test set.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB en fp32 para los ~1.000 millones de parámetros del backbone; el repositorio ocupa 3,9 GB en disco en safetensors, por lo que en fp32 la VRAM está en ese orden de magnitud (estimación no verificada, ya que la model card no proporciona cifras).
- GPU recomendadas: una GPU con al menos 4-8 GB de VRAM para inferencia en fp32, como RTX 3060, RTX 4070 o RTX 4090; GPUs de clase A100 o H100 para cargas por lotes y alto throughput.
- Consumo por lotes: con batching de audio largo la memoria crece con la duración de los audios, por lo que conviene segmentar audios extensos.
- Opciones de despliegue: Hugging Face `transformers` en Python (serie `Wav2Vec2ForCTC`); opciones de cuantizacion o exportación como ONNX no están documentadas en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Elshaday/mms-1b-all-wolaytta | ~1.000 millones (heredados de MMS-1b-all) | no aplica (ASR) | wolaytta (`wal`) | MIT | Fine-tune monoidioma de MMS-1b-all; sin benchmarks publicados |
| facebook/mms-1b-all | ~1.000 millones | no aplica (ASR) | miles de lenguas | CC-BY-NC (según model card del modelo base) | Modelo base multilingüe de Meta; incluye wolaytta entre sus lenguas |
| facebook/wav2vec2-large-xlsr-53 | ~300 millones | no aplica (ASR) | 53 lenguas (preentrenamiento) | Apache 2.0 / no disponible en concreto | Modelo base alternativo para fine-tuning en lenguas de bajos recursos |
| Whisper (large / medium) de OpenAI | 769M / 1550M | no aplica (ASR) | ~99 lenguas (no todas las etíopes) | MIT (código) / pesos con licencia propia | No cubre wolaytta de forma garantizada |

## Limitaciones y advertencias

- La calidad del reconocimiento puede variar según hablante, acento, entorno de grabación y estilo de habla; la propia model card lo advierte.
- El rendimiento en habla espontánea puede diferir del obtenido en habla leída.
- El wolaytta tiene varias convenciones de escritura; la salida de transcripción puede depender del script usado durante el entrenamiento del adapter de idioma.
- No debe asumirse un rendimiento igual en otras lenguas: el modelo está especializado en wolaytta.
- No hay datos de evaluación publicados (WER/CER): antes de uso en producción se recomienda una evaluación independiente sobre un test set propio.
- Riesgo de alucinación: no es un modelo generativo libre, pero pueden producirse transcripciones erróneas en segmentos ambiguos o con ruido; se recomienda revisión humana en aplicaciones sensibles.
- La licencia del checkpoint es MIT, pero el modelo base `facebook/mms-1b-all` tiene su propia licencia; Verificar las condiciones del modelo base antes de uso comercial del fine-tune.
- El recuento de parámetros no está verificado en este repositorio; el tamaño de 3,9 GB corresponde al repo completo con pesos safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elshaday/mms-1b-all-wolaytta
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Paper de MMS (Meta AI): https://arxiv.org/abs/2305.15425 (Massively Multilingual Speech; referencia del proyecto MMS-1b-all)
