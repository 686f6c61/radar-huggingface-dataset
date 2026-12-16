# abdullah090809/whisper-small-urdu-fyp-v6

## Resumen

whisper-small-urdu-fyp-v6 es un modelo de reconocimiento automático del habla (ASR) especializado en urdu, desarrollado por abdullah090809 como proyecto de fin de grado (FYP). Se trata de un fine-tuning de openai/whisper-small (241,7 millones de parámetros) orientado a mejorar la transcripción de urdu espontáneo y de habla con code-switching urdu-inglés, un fenómeno muy frecuente en el urdu real donde se insertan préstamos léxicos en inglés.

El modelo se entrena en tres fases encadenadas sobre cachés del Hub (v3c-cache, cs-addon y open-addon-v2) que incluyen urdu espontáneo de YouTube, diálogo coloquial y urdu de estudio, incorporando destilación por divergencia KL a nivel de logits desde un modelo profesor de mayor tamaño (whisper-medium-urdu-fyp-v4). La innovación principal es la combinación de datos realistas con code-switching y destilación de conocimiento para reducir drásticamente el error en préstamos ingleses.

Su relevancia radica en que el urdu es un idioma con recursos limitados y escasa cobertura en modelos ASR generalistas; este modelo ofrece una alternativa ligera (small) con licencia Apache 2.0 y un rendimiento documentado en benchmarks como Common Voice, FLEURS y UrduSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper de OpenAI en su variante small, con 241,7 millones de parámetros. Se ha fine-tuneado a partir de openai/whisper-small, con warm-start desde abdullah090809/whisper-small-urdu-fyp-v5, sobre tres cachés de datos: v3c-cache (urdu espontáneo de YouTube, yodas_ur000), cs-addon (diálogo coloquial con emoción, emotion_voice) y open-addon-v2 (urdu de estudio realista con mezcla limitada, nzg73_realistic).

La técnica destacada es la destilación de conocimiento con divergencia KL a nivel de logits y conciencia de fuente (source-aware) desde un modelo profesor de mayor tamaño, whisper-medium-urdu-fyp-v4. El checkpoint seleccionado es V6_small_open_s1, elegido sobre validación. La decodificación recomendada es beam5_lp085_nr6 (beam search de 5, length penalty 0,85, no_repeat_ngram_size=6) con language=ur y task=transcribe.

## Capacidades

- Reconocimiento automático del habla (ASR) en urdu, incluyendo habla espontánea y coloquial.
- Transcripción de code-switching urdu-inglés con manejo de préstamos léxicos en inglés.
- Decodificación con beam search y control de repetición (no_repeat_ngram_size).
- Salida de texto transcrito en urdu.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Soporte multilingüe limitado al urdu (etiqueta de idioma ur).

## Casos de uso

- Transcripción de contenido de YouTube en urdu espontáneo: el modelo se entrenó específicamente con datos de YouTube (yodas_ur000), por lo que es adecuado para subtitular vídeos con habla informal y préstamos en inglés.
- Atención al cliente en urdu: permite transcribir llamadas o mensajes de voz de usuarios urdu-parlantes con mezcla de términos ingleses habituales en soporte técnico.
- Generación de subtítulos para medios de estudio: el entrenamiento incluye urdu de estudio (nzg73_realistic), útil para transcribir entrevistas o programas con dicción más formal.
- Análisis de diálogo coloquial y emocional: la caché emotion_voice lo hace apto para transcripción de conversaciones con carga emocional, útil en investigación de ciencias sociales.
- Sistemas de accesibilidad: dictado y transcripción para usuarios con discapacidad que hablan urdu, con despliegue ligero gracias a sus 241,7 M de parámetros.
- Pipelines de búsqueda y minería de audio: indexación de archivos de audio en urdu para búsqueda por texto, aprovechando la ventana de 30 s de Whisper.
- Evaluación de calidad ASR en investigación: sirve como baseline ligero y reproducible (Apache 2.0) para comparar técnicas de destilación en idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER normalizado en %):

| Modelo | common_voice | fleurs | urduspeech | csalt_voice | urduspeech_cs_bench | Std-3 Mean | CS-2 Mean | All-5 Mean |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Small v3d | 19.87 | 114.55 | 19.12 | 16.60 | 34.48 | 51.18 | 25.54 | 40.92 |
| Small v4 CS | 19.47 | 114.47 | 18.03 | 16.06 | 23.28 | 50.66 | 19.67 | 38.26 |
| Small v5 Distill CS | 19.51 | 19.24 | 18.01 | 16.17 | 22.70 | 18.92 | 19.43 | 19.12 |
| Small v6 Open Max (greedy_nr6) | 19.32 | 19.28 | 17.69 | 16.17 | 22.16 | 18.76 | 19.16 | 18.92 |
| Small v6 Open Max (beam5_lp085_nr6) | 18.36 | 18.98 | 17.07 | 15.10 | 21.05 | 18.14 | 18.08 | 18.11 |

Rendimiento en préstamos ingleses (urduspeech_cs_bench_test):

| Modelo | WER_norm_pct | CER_norm_pct | English_Tokens | Missed | Loanword_Err_pct | Latin_Pred_pct |
|---|---:|---:|---:|---:|---:|---:|
| Small v3d | 34.48 | 18.9 | 15068 | 10224 | 67.85 | 0.0 |
| Small v4 CS | 23.28 | 12.35 | 15068 | 4727 | 31.37 | 0.0 |
| Small v5 Distill CS | 22.7 | 12.09 | 15068 | 4381 | 29.07 | 0.0 |
| Small v6 Open Max (greedy_nr6) | 22.16 | 11.86 | 15068 | 4189 | 27.8 | 0.0 |
| Small v6 Open Max (beam5_lp085_nr6) | 21.05 | 11.28 | 15068 | 4037 | 26.79 | 0.0 |

La destilación (v5) reduce el WER de FLEURS de 114,47 a 19,24, y la v6 con beam search reduce el error en préstamos ingleses del 67,85 % al 26,79 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 241,7 M de parámetros; en FP16 requiere en torno a 0,5 GB de pesos más overhead de activaciones y beam search (aproximadamente 1-2 GB en total). El tamaño del repo es de 1,0 GB (incluye pesos en safetensors).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema, aunque el modelo es tan pequeño que no aprovecha GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer reciente (GTX 1060 6 GB o superior) e incluso en CPU con inferencia en tiempo real para audio corto.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), faster-whisper, Whisper.cpp, vLLM no aplica (no es un modelo de texto generativo), TGI no aplica. Se recomienda faster-whisper o Whisper.cpp para producción.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-urdu-fyp-v6 | 241,7 M | 30 s | ur | apache-2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s | multilingüe (99 idiomas) | apache-2.0 | Hugging Face |
| whisper-small-urdu-fyp-v5 | 241,7 M | 30 s | ur | apache-2.0 | Hugging Face |
| whisper-medium-urdu-fyp-v4 (profesor) | no disponible | 30 s | ur | no disponible | Hugging Face |

whisper-small-urdu-fyp-v6 mejora a v5 en todos los benchmarks (All-5 Mean 18,11 frente a 19,12) y supera a openai/whisper-small en urdu según los resultados del autor, aunque no se dispone de cifras directas del whisper-small original en la información proporcionada.

## Limitaciones y advertencias

- Modelo de proyecto de fin de grado (FYP) con 0 descargas y 0 likes en el momento de la ficha: no tiene validación comunitaria ni mantenimiento garantizado.
- Especializado exclusivamente en urdu; no debe usarse para otros idiomas.
- El WER en FLEURS (18,98 %) y en urduspeech_cs_bench (21,05 %) sigue siendo elevado para producción de alta precisión.
- El 26,79 % de error en préstamos ingleses indica que el code-switching sigue siendo un punto débil.
- No se documentan sesgos específicos, pero al entrenarse con datos de YouTube y diálogo coloquial puede reflejar sesgos de esas fuentes.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o ruido.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- No se especifican cuantizaciones ni formatos GGUF; habría que convertirlo para despliegue en CPU.
- La decodificación recomendada (beam5_lp085_nr6) es específica y debe replicarse para obtener los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v6
- Modelo base: https://huggingface.co/openai/whisper-small
- Versión previa v5: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v5
- Modelo profesor v4: https://huggingface.co/abdullah090809/whisper-medium-urdu-fyp-v4
- Versión v3d: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v3d
- Versión v4: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v4
