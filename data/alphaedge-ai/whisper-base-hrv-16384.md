# alphaedge-ai/whisper-base-hrv-16384

## Resumen

`whisper-base-hrv-16384` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-base`, especializada en croata (codigo `hr`). El autor del repositorio es `alphaedge-ai`, que aplica la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 16.384 tokens, eliminando los tokens poco relevantes para el croata. El resultado es un modelo un 25,02 % mas pequeno en numero de parametros (54.427.648 frente a 72.593.920) y con una huella de memoria notablemente inferior.

La relevancia de este modelo es practica: Whisper base es un modelo pequeno y rapido, y al recortar su vocabulario para un unico idioma se obtiene un ASR mas ligero y con menor coste de memoria, adecuado para despliegues en el borde o en entornos con recursos limitados donde solo se necesita transcripcion en croata. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria `transformers` y con la pipeline `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 54.427.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | croata (`hr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un transformer encoder-decoder con un encoder de audio que procesa espectrogramas mel de 80 canales y un decoder autoregresivo que genera tokens de texto. Whisper fue entrenado originalmente por OpenAI mediante supervision debil a gran escala sobre pares audio-transcripcion, segun el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022).

La innovacion de esta variante es el trimming: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en croata y se recorto el vocabulario del tokenizador a 16.384 tokens (una reduccion del 68,41 % en tamano de vocabulario). Esto elimina los embeddings correspondientes a tokens no utilizados y reduce el numero total de parametros en un 25,02 %. No se indica que el modelo haya sido reentrenado tras el recorte; el autor afirma que deberia comportarse de forma similar al original para el idioma seleccionado.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en croata.
- Generacion de texto a partir de audio en formato speech-to-text (pipeline `automatic-speech-recognition`).
- Procesamiento de audio muestreado a 16 kHz (requisito de Whisper).
- Compatibilidad con `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Tarea de transcripcion configurable mediante `generate_kwargs` (`language: croatian`, `task: transcribe`).
- No se documentan capacidades de traduccion, diarizacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de audio en croata en entornos con recursos limitados: el modelo pesa un 25 % menos que `whisper-base` y puede desplegarse en dispositivos con poca memoria para transcribir grabaciones de voz en croata.
- Subtitulado automatico de contenido en croata: integrable en pipelines de procesamiento de video para generar subtitulos a partir de la pista de audio.
- Atencion al cliente por voz en croata: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento.
- Archivado y busqueda de audio: conversion de grabaciones historicas o reuniones en croata a texto indexable.
- Prototipado rapido de aplicaciones ASR: al ser un modelo pequeno y compatible con `transformers`, sirve para validar pipelines de reconocimiento de voz antes de escalar a modelos mayores.
- Investigacion sobre trimming de vocabularios: util como referencia para estudiar el impacto del recorte de vocabulario en el rendimiento de ASR para idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo de 54,4 M de parametros, es previsible que quepa en GPU de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el tamano del repositorio (0,1 GB) sugiere que es viable en hardware modesto.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-hrv-16384` | 54.427.648 | 30 s (Whisper) | croata | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | 72.593.920 | 30 s | multilingue | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la informacion | 30 s | multilingue | Apache 2.0 | Hugging Face |

El modelo podado reduce parametros un 25,02 % respecto a `openai/whisper-base`, a cambio de perder cobertura multilingue: solo esta optimizado para croata.

## Limitaciones y advertencias

- El modelo esta especializado en croata; el autor advierte explicitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- No se han publicado benchmarks que confirmen que el rendimiento en croata iguale al de `whisper-base`.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de audio con ruido o silencio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base `openai/whisper-base`.
- No se documentan sesgos conocidos especificos de esta variante.
- El modelo tiene pocas descargas (21) y ningun like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se especifican cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hrv-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
