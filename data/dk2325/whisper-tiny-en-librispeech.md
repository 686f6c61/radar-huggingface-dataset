# dk2325/whisper-tiny.en-librispeech

## Resumen

`dk2325/whisper-tiny.en-librispeech` es un ajuste fino (fine-tuning completo) de `openai/whisper-tiny.en`, el modelo de reconocimiento automatico del habla (ASR) de 37,76 millones de parametros publicado por OpenAI. Lo desarrolla el usuario de Hugging Face dk2325 y esta especializado en ingles leido de estilo audiolibro, entrenado sobre transcripciones con puntuacion y mayusculas del corpus LibriSpeech-PC (derivado de LibriSpeech `train-other-500`).

El problema que resuelve es concreto: mejorar la precision del Whisper tiny original en habla inglesa leida y bien grabada sin aumentar el tamano del modelo. Segun el autor, reduce el error de palabra (WER) alrededor de un 30 % respecto al modelo base en LibriSpeech, pasando de 5,52 % a 3,84 % en `test-clean` y de 14,45 % a 9,91 % en `test-other`.

Es relevante porque demuestra que un modelo de menos de 40 millones de parametros puede alcanzar cifras de WER competitivas en dominios acotados y ejecutarse en hardware muy modesto (se entreno en una unica NVIDIA T4 en 69,5 minutos), lo que lo hace util para despliegues en el borde o en entornos con recursos limitados. La contrapartida es una especializacion estrecha: el propio autor advierte de que el rendimiento empeora de forma clara en acentos del sur de Asia y en dominios distintos del habla leida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder de tipo seq2seq para ASR) |
| Parametros totales | 37.760.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (chunking con `chunk_length_s=30`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona entrenamiento en fp16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper tiny: un transformer encoder-decoder que convierte espectrogramas Mel de audio en tokens de texto, con una ventana fija de 30 segundos por segmento. El modelo base es `openai/whisper-tiny.en`, la variante solo-ingles de 37,76 millones de parametros. El ajuste fue completo (encoder y decoder), no mediante adaptadores.

El entrenamiento uso 132.133 clips de LibriSpeech-PC durante 2 epocas, equivalentes a 4.130 pasos, con AdamW, tasa de aprendizaje 3,75e-5 con warm-up y decaimiento lineal, y tamano de lote 64. Se ejecuto en fp16 sobre una sola NVIDIA T4 en 69,5 minutos. Solo se incluyeron enunciados cuya transcripcion con puntuacion coincidia en palabras con la transcripcion oficial. El checkpoint final se selecciono por el mejor WER sobre 1.000 clips de `dev-other`: 12,64 % antes del entrenamiento y 9,37 % despues.

## Capacidades

- Reconocimiento automatico del habla en ingles, con salida de texto puntuado y con mayusculas (gracias a las transcripciones de LibriSpeech-PC).
- Transcripcion de audio de hasta 30 segundos por segmento; para audios mas largos se usa el chunking del pipeline de `transformers`.
- Especializacion en habla leida de estilo audiolibro (LibriSpeech), donde reduce el WER aproximadamente un 30 % frente al modelo base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene modo de vision, audio generativo ni capacidades multimodales mas alla de audio a texto.
- Capacidad multilingue limitada: solo ingles.

## Casos de uso

- Transcripcion de audiolibros y contenido narrado: es el dominio exacto de entrenamiento, con WER de 3,84 % en `test-clean`, por lo que resulta adecuado para digitalizar narraciones limpias y bien grabadas.
- Subtitulado de podcasts y videos con voz clara: el modelo genera texto puntuado y con mayusculas, lo que reduce el postprocesado necesario para publicar subtitulos.
- Despliegue en el borde o en dispositivos con poca memoria: con 37,76 millones de parametros y un repo de 0,2 GB, cabe en GPUs de consumo y en CPUs, lo que permite transcripcion local sin depender de la nube.
- Prototipado rapido de pipelines ASR: al cargarse con el pipeline `automatic-speech-recognition` de `transformers` en una linea, sirve para validar ideas antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de fine-tuning: el autor publica scripts de evaluacion en GitHub, por lo que el modelo sirve como referencia reproducible para estudiar el efecto del ajuste en dominios acotados.
- Transcripcion de clases o conferencias grabadas en ingles estandar: aunque el autor no lo valido en este dominio, el modelo puede usarse con cautela para material leido o preparado, verificando la salida por el riesgo de degradacion fuera de LibriSpeech.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER normalizado con el normalizador de ingles de Whisper; menor es mejor; mismos clips para ambos modelos, excluyendo los de mas de 30 s). El modelo `base` es `openai/whisper-tiny.en`.

| Conjunto de test | Clips | base | este modelo |
|---|---:|---:|---:|
| LibriSpeech test-clean (split oficial) | 2.611 | 5,52 % | 3,84 % |
| LibriSpeech test-other (split oficial) | 2.932 | 14,45 % | 9,91 % |
| Common Voice South Asian English, hablantes no vistos | 3.864 | 22,43 % | 27,19 % |
| Svarah, ingles con acento indio (dos tercios del dataset) | 4.403 | 16,79 % | 26,54 % |
| NPTEL lectures, acuerdo con transcripciones de Whisper large-v2 (no precision) | 712 | 9,95 % | 13,26 % |

Los dos primeros resultados son los que figuran en el `model-index` de la model card (WER normalizado de 3,84 y 9,91). El resto de filas provienen de la tabla del README y muestran la degradacion fuera del dominio de habla leida.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37,76 millones de parametros, en fp16 ocupa del orden de 75 MB de pesos, y en cuantizacion de 8 bits o 4 bits aun menos (estimacion a partir del numero de parametros; el autor no publica cifras de VRAM).
- GPU recomendadas: cualquier GPU moderna sirve; el propio autor entreno en una NVIDIA T4. Tambien es viable en RTX 4090, A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPUs, dado su tamano.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers` (uso documentado por el autor con `chunk_length_s=30`); tambien es compatible con servidores de inferencia basados en `transformers` y con conversiones a otros formatos, aunque el autor solo documenta el uso con `transformers`.
- Latencia y throughput: no disponible; el autor solo indica el tiempo de entrenamiento (69,5 minutos en una T4), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dk2325/whisper-tiny.en-librispeech` | 37,76 M | 30 s por segmento | 3,84 % | Apache 2.0 | Hugging Face |
| `openai/whisper-tiny.en` (base) | 37,76 M | 30 s por segmento | 5,52 % | Apache 2.0 | Hugging Face |
| `dk2325/whisper-tiny.en-indian-english` | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado por el autor) |

El modelo base es la comparacion directa y la unica con datos completos en la informacion disponible. El autor menciona `dk2325/whisper-tiny.en-indian-english` como alternativa recomendada para acentos del sur de Asia, pero no se proporcionan sus especificaciones ni resultados.

## Limitaciones y advertencias

- El autor advierte explicitamente: no usar el modelo con acentos indios u otros acentos del sur de Asia. El WER empeora frente al base (27,19 % frente a 22,43 % en Common Voice South Asian English; 26,54 % frente a 16,79 % en Svarah).
- Especializacion estrecha en habla leida de estilo audiolibro. Otros dominios (reuniones, llamadas telefonicas, grabaciones con ruido) no se probaron y pueden rendir peor que el modelo original.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de audio de 30 segundos por segmento: los audios mas largos requieren chunking, y los clips de mas de 30 s se excluyeron de la evaluacion.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio ruidoso o fuera de dominio.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el `model-index`).
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (LibriSpeech y LibriSpeech-PC) tienen licencia CC BY 4.0, lo que conviene revisar si se redistribuye el modelo en productos comerciales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dk2325/whisper-tiny.en-librispeech
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Alternativa para acentos del sur de Asia: https://huggingface.co/dk2325/whisper-tiny.en-indian-english
- Codigo y scripts de evaluacion: https://github.com/DK2325/ASR_Finetuning_openai-whisper-tiny.en
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12
- Dataset LibriSpeech-PC (OpenSLR SLR145): https://www.openslr.org/145
