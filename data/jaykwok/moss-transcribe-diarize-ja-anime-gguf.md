# jaykwok/MOSS-Transcribe-Diarize-JA-Anime-GGUF

## Resumen

MOSS-Transcribe-Diarize-JA-Anime-GGUF es la distribucion en formato GGUF del modelo jaykwok/MOSS-Transcribe-Diarize-JA-Anime, un sistema de reconocimiento automatico del habla (ASR) en japones con diarizacion de hablantes integrada, especializado en audio de anime, galgame y visual novels. Lo publica el usuario jaykwok y deriva del modelo MOSS-Transcribe-Diarize, reentrenado o ajustado sobre datos de dominio japones. El paquete incluye tanto los pesos del decoder como el proyector de audio necesario para la inferencia multimodal.

El modelo combina un encoder de audio basado en Whisper-Medium (con fusion temporal 4x y un adaptador VQ) con un decoder de lenguaje Qwen3-0.6B, sumando unos 596 millones de parametros totales. Esta arquitectura encoder-decoder permite transcribir audio y, al mismo tiempo, asignar etiquetas de hablante, resolviendo el problema de la diarizacion en un solo paso sin pipeline externo.

Su relevancia actual radica en dos factores: por un lado, la especializacion en un dominio (voz de anime y videojuegos japoneses) donde los ASR genericos rinden peor por solapamiento de voces y registros interpretativos; por otro, la publicacion en GGUF con un adaptador Python puro sobre llama.cpp oficial, lo que permite ejecutarlo sin PyTorch ni Transformers, en hardware modesto y con cuantizaciones desde BF16 hasta Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder multimodal: encoder de audio Whisper-Medium con fusion temporal 4x y VQAdaptor + decoder de lenguaje Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q4_K_M (decoder); BF16 y F16 para el proyector de audio (mmproj) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue un diseno encoder-decoder. El encoder de audio es un Whisper-Medium con fusion temporal 4x y un adaptador VQ (VQAdaptor), que procesa la senal acustica y la proyecta al espacio del decoder. El decoder es Qwen3-0.6B, que genera el texto transcrito intercalando anclas temporales de 5 segundos en formato digital, lo que permite alinear la salida con marcas de tiempo. La inferencia se realiza con decodificacion greedy (temperature=0) y una penalizacion de repeticion de 1.10, replicando el comportamiento de Hugging Face.

El adaptador incluido ejecuta el encoder de audio directamente sobre el backend GGML usando SDPA en precision F32 (ggml_soft_max_ext) para evitar desbordamiento de atencion en FP16 en las capas profundas de Whisper. El paquete GGUF incluye el proyector de audio (mmproj) como fichero separado y obligatorio, que debe emparejarse con cualquiera de los decoders cuantizados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en japones con salida de texto transcrito.
- Diarizacion de hablantes integrada: asigna etiquetas de hablante en la misma pasada que la transcripcion.
- Generacion de subtitulos en formato `.srt`, con opcion de prefijar etiquetas `[S01]` por hablante mediante `--speaker-labels`.
- Salida estructurada en JSON.
- Segmentacion automatica basada en pausas para audio largo, con longitud de chunk configurable (`--chunk-max-s`, por defecto 180 segundos).
- Soporte de hotwords para sesgar la transcripcion hacia terminos concretos (`--hotwords`).
- Procesamiento de audio en multiples formatos (WAV, MP3, MP4, MKV mediante ffmpeg).
- Ejecucion en CPU o GPU (CUDA) mediante llama.cpp, sin dependencia de PyTorch ni Transformers.
- Capacidad conversacional segun los tags del repositorio (campo `conversational`), aunque el uso principal documentado es ASR con diarizacion.

## Casos de uso

- Subtitulado de series de anime: el modelo transcribe y separa voces de multiples personajes en una sola pasada, generando ficheros `.srt` con etiquetas de hablante listos para revision, gracias a su ajuste especifico sobre `japanese-anime-speech-v2`.
- Localizacion de videojuegos y visual novels: procesa audio de galgame y eroge (dominio OOD documentado) con CER en torno al 16 %, adecuado para extraer dialogos y atribuirlos a personajes en pipelines de traduccion.
- Archivado y catalogacion de bibliotecas de voz: transcripcion por lotes de grabaciones largas con chunking automatico por pausas y salida JSON estructurada para indexar por hablante y marca temporal.
- Investigacion en diarizacion: banco de pruebas reproducible para comparar MAE de hablante y CER en dominios japoneses especificos, con cuantizaciones que permiten iterar en hardware modesto.
- Generacion de datasets etiquetados: al producir JSON con hablante y tiempo, sirve para crear corpus de entrenamiento o evaluacion de otros sistemas ASR en japones.
- Despliegue en entornos sin GPU dedicada: las cuantizaciones Q4_K_M (378 MB) y Q6_K (472 MB) permiten ejecutar el decoder en CPU o GPUs de gama baja, util para prototipos o estaciones de trabajo sin acelerador.
- Transcripcion de contenido de creadores: procesamiento de directos o videos de YouTube en japones con separacion de voces cuando hay colaboraciones entre varios hablantes.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base frente a la variante JA-Anime (BF16). CER es error de caracteres (menor es mejor); MAE de hablante mide el error medio en la asignacion de hablantes (menor es mejor).

| Suite | Modelo | CER micro (%) | MAE hablante | Truncamientos |
|---|---|---:|---:|---:|
| Anime SFW, hablante no visto (8 streams) | Base MOSS | 21,51 | 2,38 (max 9) | 0 |
| Anime SFW, hablante no visto (8 streams) | JA-Anime | 20,17 | 0,38 (max 3) | 0 |
| Anime NSFW, hablante no visto (4 streams) | Base MOSS | 57,86 | 0,25 (max 3) | 0 |
| Anime NSFW, hablante no visto (4 streams) | JA-Anime | 45,23 | 0,50 (max 2) | 0 |
| Galgame/Visual Novel (6 streams) | Base MOSS | 16,51 | 2,00 (max 6) | 0 |
| Galgame/Visual Novel (6 streams) | JA-Anime | 16,61 | 0,83 (max 3) | 0 |
| Galgame/Visual Novel ampliado (10 streams) | Base MOSS | 15,87 | 1,40 (max 6) | 0 |
| Galgame/Visual Novel ampliado (10 streams) | JA-Anime | 16,46 | 0,70 (max 3) | 0 |
| Japones general multihablante (6 streams) | Base MOSS | 8,65 | 0,00 (max 3) | 0 |
| Japones general multihablante (6 streams) | JA-Anime | 8,21 | 0,67 (max 3) | 0 |
| Estudio japones estandar (JSUT basic5000, 30 clips) | Base MOSS | 10,80 | — | 0 |
| Estudio japones estandar (JSUT basic5000, 30 clips) | JA-Anime | 10,90 | — | 0 |
| TV broadcast japones (ReazonSpeech, 30 clips) | Base MOSS | 18,97 | — | 0 |
| TV broadcast japones (ReazonSpeech, 30 clips) | JA-Anime | 18,40 | — | 0 |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el decoder en Q4_K_M ocupa 378 MB y en Q8_0 610 MB; el proyector de audio (mmproj) anade 600 MB, por lo que el total en Q4_K_M ronda 1 GB y en Q8_0 unos 1,2 GB. En BF16/F16 el decoder ocupa 1,12 GB mas 600 MB del proyector, alrededor de 1,7 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM libre es suficiente; A100 o H100 no aportan ventaja significativa por el tamano del modelo, y una RTX 4090 o RTX 3060 ya lo ejecutan con holgura.
- Cabe en practicamente cualquier GPU consumer, incluidas las de gama baja, y tambien en CPU.
- Opciones de despliegue: llama.cpp oficial v1.1.0 (b12774) mediante el adaptador Python incluido en `inference/`; no se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Dependencias minimas: numpy y soundfile; ffmpeg en el PATH para decodificar MP3/MP4/MKV.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas genericas de la misma categoria (ASR con diarizacion en japones), marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Diarizacion | Licencia | Formato |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-JA-Anime-GGUF | 596 M | No disponible | Si, integrada | Apache 2.0 | GGUF |
| Whisper-Medium (referencia del encoder) | 769 M | 30 s por ventana | No nativa | MIT | Safetensors, GGUF |
| Modelos ASR genericos japoneses | No disponible | No disponible | Variable | Variable | Variable |

## Limitaciones y advertencias

- El modelo esta entrenado y ajustado exclusivamente para japones; no se garantiza calidad en otros idiomas.
- El ajuste esta orientado a anime, galgame y visual novels; el rendimiento en dominios muy alejados (acentos regionales, audio telefónico, ruido industrial) no esta documentado.
- El CER en anime NSFW supera el 45 % incluso tras el ajuste, lo que indica una calidad limitada en ese subdominio.
- La diarizacion puede degradarse con solapamiento de voces; los benchmarks publicados usan streams con 0 % de solapamiento en varios casos.
- Riesgo de alucinacion y de repeticiones en pasajes ambiguos, mitigado parcialmente con penalizacion de repeticion 1.10 y decodificacion greedy, pero no eliminado.
- El adaptador `inference/` esta fijado a la version exacta de llama.cpp v1.1.0 (b12774) por enlace ABI via ctypes; actualizar llama.cpp puede romper la compatibilidad.
- El proyector de audio (mmproj) es obligatorio y debe descargarse aparte del decoder; olvidarlo impide la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de audio subyacentes antes de desplegar en produccion.
- No hay informacion sobre sesgos especificos ni sobre el proceso de entrenamiento (datos, alineamiento) en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-Anime-GGUF
- Modelo base (safetensors): https://huggingface.co/jaykwok/MOSS-Transcribe-Diarize-JA-Anime
- llama.cpp release v1.1.0 (b12774): https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
