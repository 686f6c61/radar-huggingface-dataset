# justin0711/LFM3-Omni-2B-TW

## Resumen

LFM3-Omni-2B-TW es un ajuste fino (fine-tuning) del modelo multimodal LiquidAI/LFM3-Omni-2B, desarrollado por el usuario justin0711, orientado a la localizacion completa en chino tradicional y acento taiwanes (zh-TW). El modelo base es un modelo omni de aproximadamente 2.166 millones de parametros (2.166.928.384 pesos en el Hub) con arquitectura "liquid" de LiquidAI, capaz de procesar texto, imagen y audio, y de generar texto y voz a 24 kHz. El ajuste anade ASR en chino tradicional con acento taiwanes y TTS con dos voces (femenina y masculina).

El problema que resuelve es concreto: el modelo base, al transcribir audio en chino, mezcla caracteres simplificados (tasa de caracteres simplificados en ASR del 27,62 %), y al sintetizar voz con caracteres exclusivos del chino tradicional produce pronunciaciones erroneas (CER de Whisper de 0,4282 en voz femenina). Tras el ajuste, la tasa de simplificados en ASR baja al 0,30 % y el CER medio de TTS femenino baja a 0,1077 (mediana 0,000), manteniendo las capacidades de vision, tool calling y descripcion de imagenes del modelo base.

Es relevante para desarrolladores que necesitan un modelo omni pequeno (2B) desplegable en local con soporte real de chino tradicional taiwanes, incluyendo speech-to-speech, ASR y TTS, con versiones GGUF publicadas para llama.cpp. La licencia es LFM 1.0 (licencia "other" en el Hub), por lo que conviene revisar sus terminos antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (arquitectura "liquid" de LiquidAI, multimodal any-to-any) |
| Parametros totales | 2.166.928.384 (~2,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (en el repo GGUF asociado, con archivo mmproj) |
| Idiomas soportados | zh (chino tradicional, acento taiwanes), en |
| Licencia | lfm1.0 (license: other en el Hub) |
| Formato de pesos | safetensors (transformers); GGUF en el repo justin0711/LFM3-Omni-2B-TW-GGUF |
| Pipeline | any-to-any (image-text-to-text, audio, speech-to-speech) |
| Tamano del repositorio | 4,5 GB |
| Modelo base | LiquidAI/LFM3-Omni-2B |
| Libreria | transformers (requiere trust_remote_code, custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura omni de LiquidAI/LFM3-Omni-2B, etiquetada como "liquid" y de tipo any-to-any: acepta texto, imagen y audio como entrada y produce texto y audio (TTS a 24 kHz) como salida. El ajuste fino se realizo mediante alineacion multitarea sobre el modelo base, usando un corpus de voz taiwanesa de voz femenina y masculina unica sin contaminacion de conversion simplificado-tradicional, corpus ASR con acento taiwanes real y dialogos completos en chino tradicional con imagenes y tool calling.

Los conjuntos de datos declarados son justin0711/taiwan-mandarin-tts-24k (TTS en mandarin taiwanes a 24 kHz) y JacobLinCool/common_voice_25_zh-TW_taiwan_accent (ASR con acento taiwanes). El autor indica que el ajuste preserva las capacidades de vision y function calling del base, y que el enrutado de voz y audicion del modelo depende del system prompt oficial en ingles; si no se configura correctamente, la calidad de TTS y la salida ASR en chino tradicional se degradan. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en chino tradicional y en ingles.
- ASR (reconocimiento de voz) en chino con acento taiwanes, con salida en chino tradicional (tasa de simplificados del 0,30 % en la evaluacion del autor).
- TTS (sintesis de voz) a 24 kHz con dos voces seleccionables (femenina y masculina) mediante system prompt.
- Speech-to-speech (entrada de audio y salida de voz en un mismo modelo).
- Vision: descripcion de imagenes y respuesta a preguntas visuales (Vision QA), con salida en chino tradicional.
- Tool calling / function calling: el autor reporta 8/8 disparos correctos de herramienta y 2/2 de repregunta ante parametros faltantes en su evaluacion.
- Razonamiento multi-paso y resumen de resultados de herramientas (tool result summarization).
- Capacidad de rechazo honesto en preguntas trampa (el autor menciona mejor comportamiento que el base en preguntas de "trampa" y estadistica microscopica).

## Casos de uso

- Atencion al cliente en Taiwan: el modelo gestiona conversaciones multi-turno en chino tradicional y puede responder por voz (TTS) con acento taiwanes, lo que encaja con usuarios locales que esperan zh-TW y no chino simplificado.
- Transcripcion de llamadas y reuniones con acento taiwanes: el ASR del ajuste reduce la mezcla de caracteres simplificados al 0,30 %, adecuado para generar actas y subtitulos en chino tradicional sin postprocesado de conversion.
- Asistentes de voz locales (speech-to-speech): al ser un modelo omni de 2B con salida de audio a 24 kHz, permite construir asistentes por voz desplegables en hardware modesto, con dos voces disponibles.
- Accesibilidad y lectura de pantalla: descripcion de imagenes en chino tradicional (Vision QA) para usuarios con discapacidad visual, con salida de texto o de voz.
- Automatizacion con agentes y herramientas: el soporte de tool calling (8/8 en la evaluacion del autor) permite integrarlo en pipelines que consultan APIs, bases de datos o servicios internos y resumen resultados.
- Generacion de contenido en chino tradicional: redaccion de textos, correos y documentacion en zh-TW con tasa de simplificados nula en la evaluacion de texto puro del autor (0/8.247 caracteres).
- Prototipado de TTS para productos en Taiwan: sintesis de locuciones con voz femenina o masculina para audiolibros, avisos o menus telefonicos, con CER mediano 0,000 en la evaluacion del autor.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del propio autor, con faster-whisper large-v3 como evaluador independiente (ASR 200 frases, TTS femenino 40 frases, TTS masculino 10 frases, texto puro 100 preguntas), comparando contra LiquidAI/LFM3-Omni-2B en su formato oficial:

| Metrica | Base (formato oficial) | LFM3-Omni-2B-TW |
|---|---|---|
| CER TTS femenino (media / mediana) | 0,4282 / 0,359 | 0,1077 / 0,000 |
| TTS femenino CER <= 0,2 / CER = 0 | 22,5 % / no disponible | 80 % / 62,5 % (25/40) |
| TTS femenino duracion media / RMS | 2,51 s / -23,35 dBFS | 2,07 s / -21,57 dBFS |
| CER TTS masculino (media / mediana) | 0,3456 / 0,3889 | 0,1556 / 0,000 |
| TTS masculino CER <= 0,2 / CER = 0 | no disponible | 80 % / 60 % (6/10) |
| TTS masculino duracion media / RMS | 2,30 s / -23,85 dBFS | 1,90 s / -18,07 dBFS |
| CER ASR con acento taiwanes | 0,1262 | 0,1199 |
| Tasa de simplificados en ASR | 0,27622 (453/1640) | 0,00304 (5/1643) |
| Tasa de simplificados en texto puro | 0,01565 (149/9521) | 0,0 (0/8247) |
| Vision QA (muestra de 10) | 2/10 | 4/10 |
| Simplificados en descripcion de imagen | 0/218 | 0/201 |
| Tool calling (disparo + repregunta) | 8/8 + 2/2 | 8/8 + 2/2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, alrededor de 4,5 GB de pesos mas overhead de activaciones y audio; en cuantizaciones GGUF (Q4_K_M, Q4_0) el peso baja a aproximadamente 1,3-1,5 GB, por lo que cabe en GPUs de consumo de 8 GB o incluso menos.
- GPU recomendadas: para BF16, una RTX 4090, L40S, A100 o H100 ofrecen margen sobrado; para cuantizaciones GGUF, una RTX 3060/4060 de 8 GB o superior es suficiente.
- Cabe en GPU de consumo: si, en cuantizaciones GGUF desde 6-8 GB de VRAM; en BF16 requiere al menos 8 GB.
- Opciones de despliegue: transformers con trust_remote_code (segun la model card, requiere transformers de main, kernels==0.19.1, accelerate, torch, soundfile y pillow), y llama.cpp mediante el repo justin0711/LFM3-Omni-2B-TW-GGUF con archivos mmproj para las modalidades multimodales. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-TW (este) | ~2,2B | no disponible | zh (TW), en | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-Omni-2B (base) | ~2,2B | no disponible | zh, en | lfm1.0 | Hugging Face |
| Alternativas omni de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: el ajuste mejora el CER de TTS femenino de 0,4282 a 0,1077, reduce la tasa de simplificados en ASR de 27,62 % a 0,30 % y duplica los aciertos de Vision QA (2/10 a 4/10), manteniendo tool calling. No se dispone de datos de otros modelos omni comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El enrutado de voz y audicion depende del system prompt oficial en ingles; si no se configura, la calidad de TTS y la salida ASR en chino tradicional se degradan notablemente.
- El modelo esta especializado en chino tradicional con acento taiwanes; el rendimiento en otros dialectos o acentos del chino no esta evaluado.
- Riesgo de alucinacion: como modelo de 2B, puede generar contenido incorrecto, especialmente en razonamiento complejo o vision; el autor reporta solo 4/10 aciertos en Vision QA.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia lfm1.0 (license: other): es necesario revisar los terminos de LFM 1.0 antes de uso comercial; no se garantiza uso comercial libre.
- La evaluacion de rendimiento la realiza el propio autor con faster-whisper large-v3; no hay evaluacion independiente ni benchmarks estandar publicados.
- Requiere trust_remote_code y versiones concretas de transformers y kernels, lo que anade complejidad de despliegue.
- No se dispone de informacion sobre longitud de contexto, latencia, throughput ni requisitos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin0711/LFM3-Omni-2B-TW
- Version GGUF: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset TTS: https://huggingface.co/datasets/justin0711/taiwan-mandarin-tts-24k
- Dataset ASR: https://huggingface.co/datasets/JacobLinCool/common_voice_25_zh-TW_taiwan_accent
- Licencia: https://huggingface.co/justin0711/LFM3-Omni-2B-TW/blob/main/LICENSE
