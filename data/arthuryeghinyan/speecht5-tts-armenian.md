# ArthurYeghinyan/speecht5-tts-armenian

## Resumen

`ArthurYeghinyan/speecht5-tts-armenian` es un modelo de síntesis de voz (text-to-speech) para armenio oriental, desarrollado por Arthur Yeghinyan como un ajuste fino (fine-tuning) de `microsoft/speecht5_tts`. Emplea la arquitectura SpeechT5 junto con el vocoder HiFi-GAN de Microsoft (`microsoft/speecht5_hifigan`) y está condicionado a un embedding de hablante fijo de 512 dimensiones (`golden_speaker_embedding.pt`), lo que produce una única voz sintética consistente.

El modelo resuelve la generación de audio inteligible en armenio oriental, un idioma con escasa cobertura en los sistemas TTS comerciales y open source. El autor lo entrenó en una NVIDIA A100 y lo publica bajo licencia Apache-2.0, con 144.458.466 parámetros en el checkpoint y un repositorio de 1,2 GB.

Su relevancia actual radica en que forma parte de un ecosistema más amplio de recursos para armenio publicado por el mismo autor (datasets de voz no etiquetada, voz transcrita, corpus legal y modelos ASR), lo que permite construir pipelines completos de voz en armenio con componentes abiertos y de forma autocontenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con pre-net de texto y post-net de espectrograma mel) + vocoder HiFi-GAN |
| Parametros totales | 144.458.466 (checkpoint SpeechT5); el vocoder HiFi-GAN se carga por separado desde `microsoft/speecht5_hifigan` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la longitud de texto de entrada no se especifica) |
| Tipos de cuantizacion | No disponible (solo se documenta el checkpoint en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | Armenio (código `hy`), variante oriental |
| Licencia | Apache-2.0 (modelos base MIT) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en SpeechT5, un transformer encoder-decoder diseñado para tareas de habla que combina un pre-net de texto en la entrada con un post-net que genera espectrogramas mel a partir de los cuales el vocoder HiFi-GAN sintetiza la forma de onda a 16 kHz. La síntesis está condicionada por un embedding de hablante de 512 dimensiones incluido en el repositorio (`golden_speaker_embedding.pt`), que fija una única voz de referencia.

El entrenamiento se realizó como fine-tuning sobre `microsoft/speecht5_tts` en una NVIDIA A100. La model card no detalla el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a TTS). El autor mantiene además datasets relacionados de voz armenia (aproximadamente 7.500 horas de voz no etiquetada y 695 horas transcritas), aunque la model card no especifica cuáles se usaron para este fine-tuning concreto. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) en armenio oriental a partir de texto en escritura armenia.
- Generación de audio a 16 kHz mediante el vocoder HiFi-GAN.
- Voz fija condicionada por un embedding de hablante de 512 dimensiones; no se documenta clonación de voz ni selección entre múltiples hablantes.
- Integración con la librería `transformers` mediante `SpeechT5Processor`, `SpeechT5ForTextToSpeech` y `SpeechT5HifiGan`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking.

## Casos de uso

- Locución de contenidos en armenio oriental: generación de audio para artículos, boletines o notas de prensa a partir de texto, usando el pipeline `text-to-speech` de `transformers` con el embedding de hablante incluido.
- Accesibilidad para hablantes de armenio: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad, al ser un modelo abierto que puede ejecutarse en local sin depender de APIs comerciales.
- Prototipado de asistentes de voz en armenio: integración del modelo como componente TTS en un pipeline mayor junto a los modelos ASR del mismo autor (`whisper-medium-armenian`, `w2v-bert-2.0-armenian`, entre otros).
- Generación de avisos y mensajes pregrabados: síntesis de frases breves para sistemas de megafonía, telefonía o notificaciones, aprovechando las muestras de ejemplo del repositorio (`sample_audio/`) como punto de partida.
- Investigación en síntesis de voz de bajos recursos: base para experimentos de fine-tuning o evaluación de métricas CER/WER en armenio oriental, con comparativas documentadas frente a `facebook/mms-tts-hyw` y F5-TTS.
- Contenido educativo y audiovisual: narración de material didáctico o vídeos en armenio donde no se requiere voz humana realista, sino inteligibilidad razonable.

## Benchmarks y rendimiento

La evaluación de inteligibilidad se realizó transcribiendo el audio sintetizado con `openai/whisper-large-v3` en decodificación greedy; valores más bajos son mejores.

| Fuente de voz | Dialecto | CER | WER |
|---|---|---|---|
| Voz real (Google FLEURS `hy_am`, referencia) | Oriental | 9,7 % | 43,0 % |
| **Este modelo** | Oriental | **32,9 %** | **66,7 %** |
| MMS-TTS `facebook/mms-tts-hyw` | Occidental | 24,4 % | 74,1 % |
| F5-TTS preview (del mismo autor) | Oriental | 77,1 % | 98,4 % |

La propia model card advierte de que el WER elevado incluso en voz real refleja la limitada precisión de Whisper-large-v3 en armenio, por lo que el CER es la métrica más informativa. La comparación con MMS-TTS es solo indicativa porque corresponde a un dialecto distinto (occidental).

Resultados por muestra incluidos en el repositorio:

| Muestra | CER |
|---|---|
| `greeting_phrase.wav` | 12,96 % |
| `culture_phrase.wav` | 21,54 % |
| `weather_phrase.wav` | 64,15 % |

## Requisitos de hardware

- VRAM estimada: el checkpoint SpeechT5 tiene 144,5 M de parámetros (en torno a 0,6 GB en fp32), más el vocoder HiFi-GAN; en la práctica cabe holgadamente en menos de 2 GB de VRAM en fp32. No se publican cifras oficiales de memoria.
- GPU recomendadas: cualquier GPU NVIDIA moderna es suficiente; el autor entrenó en una A100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1060 o superiores, RTX 3060, RTX 4090); también puede ejecutarse en CPU, como muestra el código de ejemplo con `device = "cuda" if torch.cuda.is_available() else "cpu"`.
- Opciones de despliegue: `transformers` (pipeline `text-to-speech`), endpoints de Hugging Face (tag `endpoints_compatible`) y la demo Space del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Dialecto | CER (Whisper-large-v3) | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ArthurYeghinyan/speecht5-tts-armenian` | 144,5 M | Oriental | 32,9 % | 66,7 % | Apache-2.0 | Hugging Face, 154 descargas |
| `facebook/mms-tts-hyw` | No disponible | Occidental | 24,4 % | 74,1 % | No disponible en la información | Hugging Face |
| `ArthurYeghinyan/f5-tts-armenian-preview` | No disponible | Oriental | 77,1 % | 98,4 % | No disponible en la información | Hugging Face (preview) |
| Voz real FLEURS `hy_am` (referencia) | No aplica | Oriental | 9,7 % | 43,0 % | No aplica | Dataset Google FLEURS |

La comparativa con MMS-TTS no es homogénea por la diferencia de dialecto (occidental frente a oriental), tal como señala el autor.

## Limitaciones y advertencias

- Voz única: el modelo está condicionado a un embedding de hablante fijo (`golden_speaker_embedding.pt`); no se documenta soporte para múltiples hablantes ni clonación de voz.
- Inteligibilidad limitada: CER del 32,9 % y WER del 66,7 % frente a Whisper-large-v3, con variación amplia entre muestras (12,96 % en la frase de saludo y 64,15 % en la frase del tiempo).
- Evaluación dependiente de Whisper: la métrica de referencia está sesgada por la precisión limitada de Whisper-large-v3 en armenio, incluso sobre voz real (CER 9,7 %, WER 43,0 %).
- Solo armenio oriental: no se documenta soporte para armenio occidental ni otros idiomas.
- Riesgo de alucinación en TTS: no se documenta análisis de artefactos, repeticiones o fallos en textos largos; la longitud máxima de entrada no está especificada.
- Licencia: Apache-2.0 para el modelo ajustado, con modelos base MIT; el autor ofrece contacto para soporte comercial o licenciamiento de datos, pero no se detallan restricciones adicionales en la model card.
- Sesgos: no se documenta análisis de sesgos demográficos ni de calidad por tipo de texto (números, siglas, nombres propios).
- Caveat de producción: el repositorio tiene 154 descargas y 2 likes, con una única evaluación publicada; conviene validar la calidad en el dominio concreto antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurYeghinyan/speecht5-tts-armenian
- Demo Space: https://huggingface.co/spaces/ArthurYeghinyan/speecht5-tts-armenian-demo
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset de voz no etiquetada: https://huggingface.co/datasets/ArthurYeghinyan/armenian-speech-unlabeled
- Dataset de voz transcrita: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-transcribed
- Subconjuntos transcritos: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-news , https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-tv , https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-comedy
- Corpus legal en armenio: https://huggingface.co/datasets/ArthurYeghinyan/armenian-legal-corpus
- Modelos relacionados: https://huggingface.co/ArthurYeghinyan/whisper-medium-armenian , https://huggingface.co/ArthurYeghinyan/whisper-small-armenian , https://huggingface.co/ArthurYeghinyan/w2v-bert-2.0-armenian , https://huggingface.co/ArthurYeghinyan/fastconformer-armenian , https://huggingface.co/ArthurYeghinyan/f5-tts-armenian-preview
- Modelo comparable (MMS-TTS armenio occidental): https://huggingface.co/facebook/mms-tts-hyw
