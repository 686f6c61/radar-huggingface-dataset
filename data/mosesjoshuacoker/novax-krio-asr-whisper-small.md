# MosesJoshuaCoker/novax-krio-asr-whisper-small

## Resumen

Novax Krio ASR (Whisper Small) es un modelo de reconocimiento automatico del habla especializado en krio de Sierra Leona (codigo ISO 639-3 `kri`), desarrollado por MosesJoshuaCoker. Se trata de un ajuste fino completo de `openai/whisper-small`, un transformer encoder-decoder de 241,7 millones de parametros, entrenado para transcribir audio en krio usando la ortografia propia de la lengua, incluidos los caracteres `ɛ`, `ɔ` y `ŋ`. El modelo transcribe, no traduce: la salida es krio, no ingles.

El interes principal reside en que el krio es una lengua criolla de base inglesa con muy pocos recursos ASR publicos. Whisper no dispone de token de idioma para krio, de modo que el modelo se ejecuta forzando el prefijo de decodificacion en ingles (`language="en"`, `task="transcribe"`) como simple etiqueta de condicionamiento, mientras que la salida real es krio. El autor reporta un WER del 4,79 % y un CER del 2,01 % sobre un split de test reservado del corpus `MosesJoshuaCoker/30_hours_krio_voice`.

La relevancia es doble: por un lado, cubre una lengua de bajos recursos con una licencia permisiva (Apache 2.0); por otro, las cifras deben interpretarse con cautela porque el test procede del mismo corpus que el entrenamiento y no se dispone de identificadores de hablante para garantizar separacion estricta entre train y test. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por llamada; sin tokens de timestamp |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | krio (Sierra Leona, `kri`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-small |
| Dataset de entrenamiento | MosesJoshuaCoker/30_hours_krio_voice |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-small`, que sigue la arquitectura transformer encoder-decoder caracteristica de la familia Whisper, con entrada de espectrograma mel de 80 canales y ventana de audio de 30 segundos. El entrenamiento se realizo con Hugging Face Trainer sobre 2 GPUs en modo DDP, precision mixta FP16, gradient checkpointing, optimizador AdamW, batch efectivo de 32, learning rate de 1e-05, warm-up ratio de 0,05, weight decay de 0,01 y hasta 5 epocas con early stopping sobre WER de validacion (mejor checkpoint: `checkpoint-774`).

El corpus de entrenamiento consta de 5443 utterances (21,194 horas) en train, 686 (2,65 horas) en validation y 677 (2,652 horas) en test, con un total aproximado de 30 horas. La particion se hizo con `grouped_duration_greedy` (semilla 42), agrupando por parent, speaker, session, pcm, text_link y pares casi duplicados. Se aplico aumento de datos solo en entrenamiento (velocidad 0,3, ganancia 0,5, ruido 0,3, reverberacion 0,1, limitacion de banda 0,05) y SpecAugment. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre transcripciones.

Una particularidad tecnica importante es el prefijo de decodificacion: al no existir token de krio en Whisper, el modelo debe ejecutarse con `<|startoftranscript|> <|en|> <|transcribe|> <|notimestamps|>`, es decir, `generate(..., language="en", task="transcribe")`. El token de ingles actua solo como condicionamiento. El `generation_config.json` guardado ya incorpora estos ajustes. Al entrenarse sin tokens de timestamp, el audio largo debe trocearse externamente.

## Capacidades

- Transcripcion de voz a texto en krio de Sierra Leona con ortografia nativa (`ɛ`, `ɔ`, `ŋ`).
- Salida en krio, sin traduccion al ingles.
- Procesamiento de audio de hasta 30 segundos por llamada.
- Funcion auxiliar `krio_asr.inference.transcribe_krio` para grabaciones largas, que divide el audio en pausas en fragmentos de hasta 28 segundos y omite fragmentos silenciosos.
- Robustez parcial a condiciones de grabacion variables gracias al aumento de datos (ruido, reverberacion, limitacion de banda, cambios de velocidad y ganancia).
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de ASR.
- Sin capacidad multilingue: unicamente krio.

## Casos de uso

- Subtitulado de contenido audiovisual en krio: el modelo transcribe entrevistas, reportajes o videos comunitarios en krio, y la funcion de troceado por pausas permite procesar grabaciones de cualquier duracion.
- Digitalizacion de archivos orales: transcripcion de grabaciones historicas o etnograficas en krio para construir corpus textuales consultables, aprovechando la ortografia nativa que preserva caracteres como `ɛ` y `ɔ`.
- Atencion ciudadana y servicios publicos en Sierra Leona: conversion de mensajes de voz de usuarios en krio a texto para su enrutado o registro en sistemas administrativos.
- Investigacion linguistica y sociolinguistica: generacion de transcripciones alineadas para estudios de variacion dialectal, con la advertencia de que la cobertura dialectal esta limitada al corpus de entrenamiento.
- Accesibilidad: subtitulado en tiempo casi real de reuniones o eventos comunitarios en krio para personas con discapacidad auditiva.
- Punto de partida para ajustes posteriores: al ser un fine-tune Apache 2.0 de Whisper Small, sirve como base para ampliar dominio, dialectos o vocabulario en proyectos de ASR de bajos recursos.
- Preprocesado para pipelines de NLP en krio: convertir audio a texto antes de tareas posteriores de traduccion, resumen o busqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test reservado de `MosesJoshuaCoker/30_hours_krio_voice` (677 utterances, 2,652 horas), medidos una sola vez tras la seleccion de modelo. La normalizacion de scoring aplica NFC Unicode, normalizacion de entrenamiento krio, minusculas y eliminacion de puntuacion, preservando las letras krio y sin usar el normalizador ingles de Whisper.

| Metrica | Valor |
|---|---|
| Test WER | 4,79 % (IC bootstrap 95 %: 4,43–5,18 %) |
| Test CER | 2,01 % |
| Test WER ortografico (mayusculas + puntuacion) | 4,86 % |
| Mejor WER de validacion (seleccion de modelo) | 4,97 % |
| Utterances / horas de test | 677 / 2,652 |

Comparacion con `MosesJoshuaCoker/best_for_now` (677 utterances comunes):

| Metrica | novax-krio-asr-whisper-small | best_for_now |
|---|---|---|
| WER | 4,79 % | 1,56 % |
| CER | 2,01 % | 0,80 % |
| Utterances donde gana | 18 | 376 |
| Empates | 283 | 283 |

El autor advierte que esta comparacion no es justa: `best_for_now` se entreno con aproximadamente el 90 % de este dataset (6126 de 6807 filas), por lo que es probable que las utterances de test estuvieran en su entrenamiento. Los resultados no estan verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 1 GB para los pesos (241,7 M de parametros) mas overhead de activaciones y del procesador de audio; en la practica cabe holgadamente en GPUs de 4 GB o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; A100 o H100 no son necesarias salvo para procesamiento masivo en lote.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados), y servidores de inferencia compatibles con Whisper. No se documentan integraciones con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novax-krio-asr-whisper-small | 241,7 M | 30 s por llamada | krio | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s por llamada | ~99 idiomas (sin krio) | Apache 2.0 | Hugging Face |
| MosesJoshuaCoker/best_for_now | no disponible | no disponible | krio | no disponible | Hugging Face |

Frente a `openai/whisper-small`, el modelo base no cubre krio y no puede transcribirlo con ortografia nativa; el fine-tune anade esa capacidad a costa de perder el multilingue. Frente a `best_for_now`, las cifras de WER son peores pero la comparacion no es valida por contaminacion del test. No se dispone de otros modelos ASR publicos para krio en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con unas 30 horas de un unico corpus: la cobertura de dialectos, hablantes y condiciones de grabacion esta limitada a ese material.
- El test procede del mismo corpus que el entrenamiento; aunque las grabaciones estan agrupadas, no habia identificadores de hablante, por lo que los mismos hablantes pueden aparecer en train y test. Los WER reales seran mas altos con hablantes nuevos, conversacion espontanea, ruido y temas fuera del corpus.
- Puede alucinar en silencios o audio no vocal; la funcion de audio largo omite fragmentos silenciosos para mitigarlo.
- Numeros, nombres y palabras en ingles siguen las convenciones ortograficas de las transcripciones de entrenamiento.
- No traduce al ingles: solo transcribe en krio.
- Requiere forzar `language="en"` y `task="transcribe"`; ejecutarlo con otra configuracion produce salidas incorrectas.
- No soporta timestamps; el audio largo debe trocearse externamente.
- Antes de publicar modelos derivados, conviene confirmar que los terminos del dataset permiten la redistribucion.
- Licencia Apache 2.0 permisiva para uso comercial, pero las cifras de rendimiento no estan verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MosesJoshuaCoker/novax-krio-asr-whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/MosesJoshuaCoker/30_hours_krio_voice
- Modelo base: https://huggingface.co/openai/whisper-small
- Modelo de comparacion: https://huggingface.co/MosesJoshuaCoker/best_for_now
