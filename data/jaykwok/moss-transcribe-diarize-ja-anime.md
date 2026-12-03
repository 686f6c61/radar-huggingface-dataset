# jaykwok/MOSS-Transcribe-Diarize-JA-Anime

## Resumen

MOSS-Transcribe-Diarize-JA-Anime es un ajuste fino del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize (0,9B parametros) especializado en reconocimiento automatico del habla (ASR) y diarizacion de hablantes para japones en el dominio del anime y las novelas visuales. Lo publica el usuario jaykwok en Hugging Face y esta entrenado exclusivamente sobre flujos multi-hablante derivados del dataset joujiboi/japanese-anime-speech-v2, con etiquetas de hablante agrupadas (S01-S04) y marcas temporales de formato largo.

El modelo resuelve un problema concreto del ASR generico: la sobre-segmentacion de hablantes en voces de actuacion expresiva y los bucles de repeticion ante vocalizaciones intensas (gritos, exclamaciones prolongadas). Segun la model card, reduce el numero maximo de hablantes detectados de 6-9 a 3-4 como maximo y elimina las truncaciones en todas las suites evaluadas, manteniendo un CER competitivo frente al modelo base en benchmarks publicos de japones general (JSUT, ReazonSpeech).

Es relevante para pipelines de subtitulado, transcripcion de contenido audiovisual japones y catalogacion de archivos de voz, donde la precision en la atribucion de hablante importa tanto como la transcripcion literal. El repo ocupa 3,6 GB e incluye pesos en safetensors (BF16) y cuantizaciones GGUF publicadas en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (moss_transcribe_diarize) con codificador de audio y decodificador de texto; requiere `trust_remote_code` |
| Parametros totales | 908.513.280 (0,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card recomienda chunks de audio de 60-180 s y `max_new_tokens=2048`) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q4_K_M (GGUF), mas mmproj-BF16 y mmproj-F16 para el codificador de audio |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo jaykwok/MOSS-Transcribe-Diarize-JA-Anime-GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenMOSS-Team/MOSS-Transcribe-Diarize: un transformer multimodal que recibe audio a 16 kHz mono y genera texto con marcas temporales y etiquetas de hablante en el formato `[inicio][S01]texto[fin]`. El ajuste fino se realizo en BF16 sobre flujos multi-hablante construidos a partir de joujiboi/japanese-anime-speech-v2, agrupando segmentos por hablante para producir conversaciones sinteticas con hasta cuatro interlocutores (S01-S04).

La innovacion principal del ajuste es la normalizacion estricta de caracteres y prolongaciones durante el entrenamiento, disenada para evitar los bucles de repeticion de un solo caracter tipicos en ASR ante gritos y exclamaciones del anime. La model card reporta cero truncaciones en todas las suites evaluadas con decodificacion greedy y `repetition_penalty=1.10`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion ASR de japones con marcas temporales de inicio y fin por segmento.
- Diarizacion de hablantes integrada con etiquetas S01-S04 en la misma salida de texto.
- Manejo de audio de formato largo mediante chunks de 60-180 s.
- Robustez ante vocalizaciones expresivas (gritos, exclamaciones prolongadas) sin bucles de repeticion.
- Reduccion de sobre-segmentacion de hablantes en voces de anime (maximo de 3-4 hablantes frente a 6-9 del base).
- Procesamiento de audio de 16 kHz mono en WAV o FLAC.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Subtitulado de episodios de anime: el modelo transcribe cada linea con marca temporal y etiqueta de hablante, lo que permite generar subtitulos SRT/VTT con atribucion de personaje sin post-procesado manual de diarizacion.
- Catalogacion de archivos de voz de novelas visuales: al mantener un CER bajo en el benchmark OOD Japanese-Eroge-Voice-V2 (16,61% frente a 16,51% del base) y reducir el MAE de hablante de 2,00 a 0,83, sirve para indexar bancos de voces por personaje.
- Transcripcion de drama CDs y audio dramas: los chunks de 60-180 s y la resistencia a gritos permiten procesar escenas con actuacion intensa sin truncaciones.
- Analisis de contenido para plataformas de video: la salida estructurada `[inicio][S01]texto[fin]` facilita la extraccion automatica de quien habla y cuando para herramientas de edicion.
- Investigacion en ASR japones: el modelo sirve como punto de partida para estudiar diarizacion en dominios expresivos, con pesos Apache 2.0 y cuantizaciones GGUF para experimentacion en hardware modesto.
- Preprocesado para pipelines de TTS o doblaje: la transcripcion con etiquetas de hablante permite segmentar el audio original por personaje antes de re-sintetizar voz.
- Despliegue en local con llama.cpp u Ollama: las cuantizaciones Q4_K_M y Q6_K con mmproj permiten ejecutar el modelo en equipos sin GPU dedicada para transcripciones puntuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, `repetition_penalty=1.10`, 0% de solapamiento en todas las suites):

| Suite | Modelo | CER micro | MAE hablante | Truncaciones |
|---|---|---:|---:|---:|
| Anime SFW hablantes no vistos (8 streams) | Base MOSS | 21,51% | 2,38 (max 9) | 0 |
| Anime SFW hablantes no vistos (8 streams) | JA-Anime | 20,17% | 0,38 (max 3) | 0 |
| Anime NSFW hablantes no vistos (4 streams) | Base MOSS | 57,86% | 0,25 (max 3) | 0 |
| Anime NSFW hablantes no vistos (4 streams) | JA-Anime | 45,23% | 0,50 (max 2) | 0 |
| Galgame/Visual Novel OOD (6 streams) | Base MOSS | 16,51% | 2,00 (max 6) | 0 |
| Galgame/Visual Novel OOD (6 streams) | JA-Anime | 16,61% | 0,83 (max 3) | 0 |
| Galgame/Visual Novel OOD ampliado (10 streams) | Base MOSS | 15,87% | 1,40 (max 6) | 0 |
| Galgame/Visual Novel OOD ampliado (10 streams) | JA-Anime | 16,46% | 0,70 (max 3) | 0 |
| Japones general multi-hablante OOD (JSUT + ReazonSpeech, 6 streams) | Base MOSS | 8,65% | 0,00 (max 3) | 0 |
| Japones general multi-hablante OOD (JSUT + ReazonSpeech, 6 streams) | JA-Anime | 8,21% | 0,67 (max 3) | 0 |
| JSUT basic5000 test (30 clips reales) | Base MOSS | 10,80% | — | 0 |
| JSUT basic5000 test (30 clips reales) | JA-Anime | 10,90% | — | 0 |
| ReazonSpeech TV (30 clips reales) | Base MOSS | 18,97% | — | 0 |
| ReazonSpeech TV (30 clips reales) | JA-Anime | 18,40% | — | 0 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,8-2,0 GB para los pesos (0,9B parametros) mas overhead del codificador de audio y del contexto de generacion; en la practica, 3-4 GB de VRAM son suficientes para chunks de 60-180 s.
- Cuantizaciones GGUF: Q4_K_M reduce el peso a unos 0,5-0,6 GB; Q8_0 a unos 1,0 GB; con mmproj adicional para el codificador de audio.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) funciona en BF16; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas, y en CPU via llama.cpp con las cuantizaciones GGUF.
- Opciones de despliegue: transformers con `trust_remote_code=True` (via principal documentada), llama.cpp y Ollama mediante los GGUF del repo jaykwok/MOSS-Transcribe-Diarize-JA-Anime-GGUF. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Diarizacion | Licencia |
|---|---|---|---|---|---|
| jaykwok/MOSS-Transcribe-Diarize-JA-Anime | 0,9B | No disponible | Japones | Si (S01-S04) | Apache 2.0 |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | 0,9B | No disponible | Multilingue (no detallado) | Si | Apache 2.0 |
| Whisper large-v3 (referencia ASR) | 1,55B | 30 s por ventana | Multilingue | No nativa | MIT |

La comparativa con Whisper es orientativa: Whisper no realiza diarizacion nativa y requiere un modelo externo (pyannote, etc.), mientras que este ajuste integra ambas tareas en una sola pasada. Frente al base de OpenMOSS, la diferencia principal es el dominio (anime y novela visual) y la reduccion de sobre-segmentacion. No se dispone de datos de otros modelos ASR japoneses especializados en anime en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en japones y en el dominio del anime; el rendimiento fuera de ese dominio puede degradarse aunque los benchmarks OOD muestran una caida moderada.
- El CER en anime NSFW sigue siendo alto (45,23%) pese a mejorar al base (57,86%); no es adecuado para produccion en ese subdominio sin revision humana.
- El MAE de hablante empeora en algunas suites respecto al base (por ejemplo, 0,67 frente a 0,00 en JSUT + ReazonSpeech), lo que indica que la diarizacion no es perfecta en audio de estudio limpio.
- Riesgo de alucinacion y de bucles de repeticion fuera de las condiciones de decodificacion recomendadas; la model card exige greedy y `repetition_penalty=1.10`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- El parser debe normalizar dobles corchetes ocasionales (`re.sub(r'\[{2,}(S\d+)\]', r'[\1]', text)`) para interpretar correctamente las cabeceras `[inicio][S01]texto[fin]`.
- El dataset de entrenamiento deriva de contenido de anime, con posibles sesgos de estilo de habla y vocabulario propios del medio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado; la model card no detalla restricciones adicionales del dataset joujiboi/japanese-anime-speech-v2.
- Solo 168 descargas y 1 like en el momento de la consulta: ecosistema de validacion limitado, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-Anime
- Cuantizaciones GGUF: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-Anime-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Dataset de entrenamiento: https://huggingface.co/datasets/joujiboi/japanese-anime-speech-v2
