# ghostwriter-app/Voxtral-Mini-3B-2507-gguf

## Resumen

Voxtral-Mini-3B-2507 es un modelo de reconocimiento automatico del habla (ASR) y comprension de audio desarrollado por Mistral AI. Combina un codificador de audio bidireccional basado en Whisper-large-v3 con un decodificador de lenguaje causal Ministral-3B, unidos mediante un proyector de 4 grupos de frames que inyecta 375 tokens de audio por cada fragmento de 30 segundos. El resultado es un modelo audio-LLM capaz de transcribir, traducir y responder preguntas sobre audio en ocho idiomas.

La ficha que nos ocupa documenta la conversion a formato GGUF realizada por el usuario ghostwriter-app (con artefactos alojados originalmente en handy-computer) para su uso con transcribe.cpp, una implementacion en C++ orientada a inferencia local y offline. Se ofrecen seis niveles de cuantizacion, desde BF16 (9,37 GB) hasta Q4_K_M (2,98 GB), con una degradacion de WER minima: 1,88 % en BF16 frente a 1,94 % en Q4_K_M sobre LibriSpeech test-clean.

El modelo es relevante porque traslada capacidades de transcripcion de nivel Whisper-large-v3 a un decodificador de 3B parametros con contexto de 32k tokens, lo que permite transcribir hasta 30 minutos de audio en una sola pasada y ejecutar tareas de comprension (resumen, Q&A) sobre el contenido. Su licencia Apache-2.0 y su disponibilidad en GGUF lo hacen adecuado para despliegues en produccion y en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: codificador Whisper-large-v3 + proyector + decodificador Ministral-3B (transformer causal, 30 capas, GQA 32/8, NEOX RoPE, SwiGLU) |
| Parametros totales | 4.676.297.232 (4,68B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (hasta 30 min de audio para transcripcion, 40 min para comprension) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, it, pt, nl, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue un diseno de inyeccion de tokens de audio en un LLM causal. El frontend log-mel alimenta un codificador de audio bidireccional derivado de Whisper-large-v3; la salida del codificador pasa por un proyector que agrupa 4 frames y genera 375 tokens de audio por cada bloque de 30 segundos. Estos tokens se inyectan en el decodificador Ministral-3B (30 capas, atencion con GQA de 32 cabezas de consulta y 8 de clave/valor, RoPE en variante NEOX, activacion SwiGLU). El tokenizador es tekken, compartido con Voxtral Small 24B, que emplea el mismo codificador, proyector, frontend log-mel y tokenizador con un decodificador Mistral-Small-24B en lugar del de 3B.

La decodificacion es greedy y el modelo opera en modo offline (streaming: false). La traduccion de voz se gestiona mediante la plantilla instruct de mistral-common. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; el paper referenciado (arXiv:2507.13264) es la fuente autoritativa para esos datos. La conversion GGUF se valido contra la referencia de Transformers (VoxtralForConditionalGeneration, BF16, atencion eager) con paridad byte-exacta en la transcripcion y 43 tensores dentro de tolerancia numerica.

## Capacidades

- Transcripcion de voz a texto en ocho idiomas (en, fr, de, es, it, pt, nl, hi) con deteccion automatica del idioma de origen.
- Traduccion de voz a texto (translate: true) mediante la plantilla instruct de mistral-common.
- Comprension de audio: preguntas y respuestas y resumizacion sobre el contenido hablado (Built-in Q&A and summarization).
- Contexto largo de 32k tokens, que permite procesar hasta 30 minutos de audio para transcripcion y 40 minutos para comprension en una sola pasada.
- Modo de transcripcion dedicado que maximiza la precision del ASR.
- Deteccion de idioma integrada (lang_detect: true).
- Sin soporte de streaming (streaming: false).
- Sin marcas de tiempo en la salida (timestamps: none).
- No se documentan capacidades de tool calling, agentes, vision ni audio en tiempo real en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y actas: con 32k tokens de contexto, el modelo procesa hasta 30 minutos de audio en una sola pasada y permite generar actas o resumenes a partir de la transcripcion, sin trocear el audio.
- Subtitulado y traduccion de contenido audiovisual: la capacidad de traduccion de voz permite generar subtitulos en otro idioma a partir del audio original, util para localizacion de videos y podcasts.
- Atencion al cliente con analisis de llamadas: transcripcion offline de grabaciones telefonicas en varios idiomas y extraccion de informacion mediante Q&A sobre el audio, sin enviar datos a servicios en la nube.
- Investigacion cualitativa: transcripcion de entrevistas en espanol, frances, aleman o portugues con WER entre 2,56 % y 4,71 % en FLEURS (Q8_0), adecuado para analisis de contenido y codificacion de testimonios.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (2,98 GB) permite ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante transcribe.cpp, con RTF de 0,56 en CPU Ryzen 4750U.
- Accesibilidad: generacion de transcripciones de clases, conferencias o audios personales en local, con la privacidad que implica no depender de APIs externas.
- Procesamiento por lotes en servidor: con Q8_0 (5,00 GB) y aceleracion Metal (RTF 13,42 en M4 Max) o Vulkan (RTF 1,08 en Ryzen 4750U), se pueden encolar grandes volumenes de audio para transcripcion masiva.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card (Q8_0 salvo indicacion):

| Benchmark | bf16 | f16 | q8_0 | q6_k | q5_k_m | q4_k_m |
|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 1,88 % | 1,89 % | 1,87 % | 1,87 % | 1,91 % | 1,94 % |

WER en FLEURS con cuantizacion Q8_0:

| Idioma | WER (Q8_0) |
|---|---:|
| Italiano | 2,56 % |
| Espanol | 3,52 % |
| Portugues | 3,84 % |
| Ingles | 3,89 % |
| Frances | 4,51 % |
| Aleman | 4,71 % |
| Neerlandes | 6,57 % |
| Hindi | 8,93 % |

Rendimiento (factor de tiempo real, RTF):

| Plataforma | CPU | Aceleracion |
|---|---:|---:|
| Apple M4 Max | 2,12 | Metal 13,42 |
| AMD Ryzen 4750U | 0,56 | Vulkan 1,08 |

La referencia en Transformers (BF16, atencion eager, greedy) sobre LibriSpeech test-clean es 1,87 %, equivalente al GGUF BF16 dentro del redondeo. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo esta orientado a ASR y no a tareas de razonamiento textual general.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 9,37 GB (BF16), 9,38 GB (F16), 5,00 GB (Q8_0), 3,87 GB (Q6_K), 3,46 GB (Q5_K_M), 2,98 GB (Q4_K_M).
- GPU recomendadas: NVIDIA L40S (usada para la validacion), A100/H100 para lotes grandes; Apple Silicon con Metal para RTF alto (13,42 en M4 Max).
- Cabe en GPU de consumo: si, con Q4_K_M (2,98 GB) o Q5_K_M (3,46 GB) en tarjetas de 4-8 GB de VRAM; Q8_0 (5,00 GB) requiere al menos 6 GB.
- Despliegue: transcribe.cpp (compilacion con CMake, CLI `transcribe-cli`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: RTF 13,42 con Metal en M4 Max, 2,12 en CPU del mismo equipo; RTF 1,08 con Vulkan y 0,56 en CPU en Ryzen 4750U. Un RTF superior a 1 indica procesamiento mas rapido que tiempo real.
- Entrada: WAV mono a 16 kHz; para otros formatos se requiere conversion previa con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Voxtral-Mini-3B-2507 (este) | 4,68B | 32k tokens (30 min audio) | 8 | Apache-2.0 | GGUF, safetensors |
| Voxtral Small 24B | 24B (decodificador Mistral-Small-24B) | mismo contexto de audio | 8 | Apache-2.0 | safetensors |
| Whisper-large-v3 | 1,55B | 30 s por ventana | ~99 | MIT | safetensors, GGUF |

Voxtral Small 24B comparte codificador, proyector, frontend log-mel y tokenizador con este modelo, pero sustituye el decodificador de 3B por uno de 24B, lo que incrementa el coste de inferencia a cambio de mayor capacidad de comprension. Whisper-large-v3 es un modelo ASR puro sin decodificador LLM: transcribe en ventanas de 30 segundos y no soporta Q&A ni resumen sobre el audio, aunque cubre muchos mas idiomas. La ventaja de Voxtral-Mini es la combinacion de contexto largo, comprension semantica y licencia permisiva en un tamano que cabe en hardware de consumo.

## Limitaciones y advertencias

- El WER en hindi (8,93 %) y neerlandes (6,57 %) es notablemente superior al de las lenguas romanicas; no se recomienda para produccion en esos idiomas sin evaluacion adicional.
- Sin marcas de tiempo en la salida (timestamps: none), lo que limita su uso en subtitulado sincronizado y en tareas que requieran alineacion temporal.
- Sin soporte de streaming: el modelo procesa el audio completo de forma offline, lo que impide su uso en transcripcion en tiempo real.
- La decodificacion es greedy, sin busqueda ni muestreo; puede producir transcripciones menos robustas en audio con ruido o solapamiento de hablantes.
- Riesgo de alucinacion inherente a los modelos de lenguaje: en pasajes de silencio, ruido o audio ininteligible el decodificador puede generar texto no presente en el audio.
- Sesgos derivados de los datos de entrenamiento del modelo base (Ministral-3B y Whisper-large-v3); no se documentan evaluaciones de sesgo en la informacion disponible.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, y los artefactos se derivan de otra cuenta (handy-computer); conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- Requiere audio de entrada en WAV mono a 16 kHz; otros formatos necesitan preprocesado con ffmpeg.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/Voxtral-Mini-3B-2507-gguf
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Commit del modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507/commit/3060fe3
- Paper: https://arxiv.org/abs/2507.13264
- Blog de Mistral AI: https://mistral.ai/news/voxtral
- Blog de Ministral: https://mistral.ai/news/ministraux
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/483c122
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/voxtral-mini-3b-2507.md
- Artefactos originales: https://huggingface.co/handy-computer/Voxtral-Mini-3B-2507-gguf
