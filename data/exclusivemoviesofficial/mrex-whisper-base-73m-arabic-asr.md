# ExclusiveMoviesOfficial/mrex-whisper-base-73m-arabic-asr

## Resumen

`mrex-whisper-base-73m-arabic-asr` es un ajuste fino (fine-tune) de `openai/whisper-base` para reconocimiento automatico del habla (ASR) en arabe, desarrollado por la organizacion ExclusiveMoviesOfficial. El modelo transcribe audio de 16 kHz mono en ventanas de 30 segundos a texto en arabe y cuenta con 72.593.920 parametros, todos ellos entrenados. Se publica bajo una licencia propietaria de EXCLUSIVE MOVIES LTD, mientras que el modelo base conserva su licencia Apache-2.0.

El ajuste se realizo sobre el corpus MASC (Massive Arabic Speech Corpus) de la Universidad de Jordania, utilizando 12.000 enunciados (aproximadamente 16,67 horas) del split de entrenamiento. Segun la model card, el modelo reduce la tasa de error de palabras (WER) de 0,6285 a 0,4661 sobre las primeras 300 locuciones del split de test, lo que supone una reduccion relativa del 25,8%. Es relevante como ejemplo de fine-tune ligero de Whisper para un idioma con recursos limitados, aunque el propio autor lo describe como un trabajo de investigacion y no como un servicio ASR de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 72.593.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Propietaria (proprietary-exclusive-movies-ltd); modelo base Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper, disenada para tareas de reconocimiento de voz, con entrada de audio a 16 kHz y procesamiento en ventanas de 30 segundos. El fine-tune se ejecuto durante 12.543 pasos con un tamano de lote de 16, tasa de aprendizaje de 1e-05, precision fp16 y 17 epocas sobre 12.000 enunciados (200.688 pasadas de enunciado en total). El entrenamiento se llevo a cabo en una GPU Kaggle Tesla T4 durante 8.427,7 segundos, con una perdida final de entrenamiento (EMA) de 0,0064.

Los datos de entrenamiento provienen del corpus MASC (Al-Fetyani et al., Universidad de Jordania, IEEE DataPort, DOI 10.21227/e1qb-jv46, licencia Creative Commons Attribution), accedido a traves del espejo de Hugging Face `MohamedRashad/MASC-Arabic` (cc-by-4.0, con 875.873 filas de train, 19.521 de validacion y 18.006 de test). El corpus original contiene 1.000 horas de audio multi-dialecto a 16 kHz extraido de mas de 700 canales de YouTube; el ajuste utilizo unicamente enunciados de entre 1 y 30 segundos del split de entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en arabe a partir de audio de 16 kHz mono.
- Procesamiento de audio en ventanas de 30 segundos por pasada.
- Generacion de texto en arabe con normalizacion implicita de la ortografia durante la evaluacion (diacriticos, tatweel y puntuacion eliminados; variantes de alef, ya y ta-marbuta unificadas).
- No soporta traduccion, identificacion de hablantes, diarizacion ni marcas de tiempo a nivel de palabra.
- No soporta audio de mas de 30 segundos en una sola pasada.
- No dispone de desglose por dialecto ni de evaluacion fuera de dominio publicada.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de grabaciones cortas en arabe: el modelo convierte clips de audio de hasta 30 segundos en texto, adecuado para notas de voz, entrevistas breves o fragmentos de video.
- Investigacion sobre ASR en arabe: sirve como punto de partida reproducible para experimentos de fine-tune sobre MASC, dado que se publica el script de entrenamiento exacto (`train_whisper_masc.py`) y las metricas.
- Evaluacion comparativa de modelos ligeros: con 72,6 millones de parametros y 0,3 GB de repositorio, es util como linea base para comparar tecnicas de ajuste en idiomas con pocos recursos.
- Prototipado de pipelines de subtitulado: puede integrarse en un flujo que divida audio largo en segmentos de 30 segundos y concatene las transcripciones, siempre que se asuma la ausencia de marcas de tiempo.
- Docencia y formacion: por su tamano reducido y su script de entrenamiento abierto, es adecuado para demostrar el ciclo completo de fine-tune de Whisper en un entorno de GPU consumer.
- Generacion de datos etiquetados en arabe: las transcripciones pueden servir como pseudo-etiquetas para depurar o ampliar corpus de voz, con la cautela de que el modelo no es un servicio de produccion.

## Benchmarks y rendimiento

| Metrica | Antes (whisper-base) | Despues (fine-tune) | Utterances |
|---|---|---|---|
| WER | 0,6285 | 0,4661 | 300 |
| CER | 0,2622 | 0,167 | 300 |

Evaluacion sobre las primeras 300 locuciones del split de test de MASC, nunca vistas durante el entrenamiento. Puntuacion sobre texto arabe normalizado. La reduccion relativa de WER es del 25,8%. No hay resultados por dialecto ni evaluacion fuera de dominio (FLEURS `ar_eg` fallo por una ruta incorrecta y el campo figura como nulo en `metrics.json`).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 72,6 millones de parametros; en fp16 ocupa aproximadamente 145 MB de pesos, y en fp32 unos 290 MB. Con activaciones y buffers de audio, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia puntual; el entrenamiento se realizo en una Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), y por compatibilidad con el formato Whisper, potencialmente llama.cpp u otros runtimes que soporten Whisper, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrex-whisper-base-73m-arabic-asr | 72,6 M | 30 s de audio | Propietaria (base Apache-2.0) | Hugging Face |
| openai/whisper-base | 74 M (aprox.) | 30 s de audio | Apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M (aprox.) | 30 s de audio | Apache-2.0 | Hugging Face |

El fine-tune mejora el WER de `whisper-base` en arabe sobre MASC (0,4661 frente a 0,6285), pero no hay datos publicados que permitan compararlo con `whisper-small` ni con otros modelos ASR en arabe. No se dispone de comparativas con modelos como `whisper-large-v3` en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo describe explicitamente como un trabajo de investigacion sobre 16,7 horas de voz, no como un servicio ASR de produccion.
- No soporta traduccion, identificacion de hablantes, diarizacion ni marcas de tiempo a nivel de palabra.
- No maneja audio de mas de 30 segundos en una sola pasada.
- No hay desglose por dialecto: MASC es multi-dialecto pero carece de etiquetas por dialecto, por lo que el rendimiento puede variar significativamente segun la variante de arabe.
- No hay evaluacion fuera de dominio publicada (FLEURS `ar_eg` pendiente).
- La licencia es propietaria (EXCLUSIVE MOVIES LTD): el uso comercial requiere revisar los terminos, aunque el modelo base es Apache-2.0.
- El corpus de entrenamiento MASC es CC-BY y requiere atribucion a sus autores; el audio no se redistribuye.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no representados en el corpus.
- El modelo se publico tras un rechazo de subida privada por limite de almacenamiento, segun la model card; esto no afecta a la calidad pero si al contexto de publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-whisper-base-73m-arabic-asr
- Modelo base: https://huggingface.co/openai/whisper-base
- Corpus MASC en IEEE DataPort: https://ieee-dataport.org/open-access/masc-massive-arabic-speech-corpus
- Espejo de MASC en Hugging Face: https://huggingface.co/MohamedRashad/MASC-Arabic
