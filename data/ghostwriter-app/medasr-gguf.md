# ghostwriter-app/medasr-gguf

## Resumen

MedASR es un modelo de reconocimiento automático del habla (ASR) desarrollado por Google dentro de su familia Health AI Developer Foundations (HAI-DEF), especializado en dictado médico en inglés. Esta ficha concreta corresponde a `ghostwriter-app/medasr-gguf`, una conversión a formato GGUF del modelo original `google/medasr`, publicada por el usuario ghostwriter-app para su uso con la librería transcribe.cpp. No se trata de un modelo nuevo, sino de una cuantización del modelo base orientada a inferencia local y offline.

El modelo resuelve el problema del dictado clínico en dominios como radiología, medicina interna y medicina de familia. Su arquitectura es un encoder Conformer de 17 capas con atención RoPE, FFNs tipo macaron y una cabeza CTC con vocabulario SentencePiece de 512 tokens. Con 105.316.112 parámetros totales, es un modelo pequeño que prioriza latencia baja y despliegue en hardware modesto frente a cobertura generalista.

Su relevancia actual reside en que permite transcripción médica en inglés completamente offline, sin dependencia de servicios en la nube, con tamaños de archivo que van de 83 MB (Q4_K_M) a 421 MB (F32). La contrapartida es un WER absoluto alto en dominios generales (17,88 % en LibriSpeech test-clean), coherente con su especialización en vocabulario clínico y no en habla general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder de 17 capas con atención RoPE, FFNs macaron y cabeza CTC |
| Parametros totales | 105.316.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Health AI Developer Foundations (HAI-DEF) |
| Formato de pesos | GGUF |
| Tamano del repo | 1,0 GB |
| Libreria de inferencia | transcribe.cpp |
| Modelo base | google/medasr |
| Decodificacion | CTC greedy, sin LM externo ni beam search |
| Timestamps | a nivel de token |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer, una arquitectura que combina convoluciones y auto-atención para capturar dependencias locales y globales en secuencias de audio. En concreto, consta de 17 capas con atención RoPE (rotary position embeddings), FFNs de tipo macaron (estructura intermedia en dos mitades alrededor de la atención) y una cabeza CTC con vocabulario SentencePiece de 512 tokens. La decodificación es CTC greedy, sin modelo de lenguaje externo ni búsqueda en haz, lo que simplifica el pipeline y reduce latencia a costa de cierta precisión en casos ambiguos.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (poco habituales en modelos ASR). La model card indica que el modelo está ajustado para dictado médico y que en los conjuntos internos del publicador (RAD-DICT, GENERAL-DICT y FM-DICT) obtiene entre 6,6 % y 9,3 % de WER, aunque esos conjuntos no son públicamente reproducibles. La conversión GGUF se realizó a partir del commit `ae1e484` del modelo base, fijado el 2026-06-04, y se validó numéricamente contra la referencia de transformers en el commit `65dc2615` (v5.0.0 aún no publicada) usando transcribe.cpp en el commit `782abfd`.

## Capacidades

- Transcripción de voz a texto en inglés, offline, sobre audio de 16 kHz mono WAV.
- Especialización en dictado médico: radiología, medicina interna y medicina de familia.
- Decodificación CTC greedy con timestamps a nivel de token.
- Inferencia local en CPU (con soporte Vulkan) y en GPU Apple vía Metal.
- No soporta streaming: procesa el audio completo por lotes.
- No soporta traducción ni detección de idioma.
- No incluye modelo de lenguaje externo ni beam search, por lo que no hay post-procesado lingüístico integrado.
- No dispone de tool calling, function calling ni capacidades de agente (es un modelo ASR puro).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado radiológico en estaciones de trabajo locales: el modelo transcribe informes dictados en inglés con vocabulario clínico específico, y su tamaño (83-128 MB en cuantizaciones recomendadas) permite ejecutarlo en el mismo equipo del radiólogo sin enviar audio a la nube.
- Documentación clínica en consulta de medicina de familia: integrado en una aplicación de escritorio, transcribe notas dictadas durante o después de la consulta, reduciendo el tiempo de tecleo del profesional.
- Transcripción de notas de medicina interna en entornos con conectividad limitada: al ser offline y funcionar en CPU con Vulkan o en Apple Metal, es viable en portátiles sin GPU dedicada.
- Pre-procesado de audio para pipelines de NLP clínico: la salida CTC con timestamps a nivel de token permite alinear transcripción y audio para tareas posteriores de extracción de entidades o resumen.
- Herramientas de accesibilidad para personal sanitario con movilidad reducida: dictado por voz en inglés para rellenar formularios clínicos en aplicaciones de escritorio.
- Evaluación y prototipado de ASR médico en investigación: al ser GGUF y ejecutable con transcribe.cpp, permite reproducir resultados y comparar cuantizaciones sin depender de infraestructura cloud.
- Despliegue en entornos con requisitos de privacidad estrictos (por ejemplo, hospitales que no permiten salida de datos): el procesamiento local elimina la exposición de audio identificable.

## Benchmarks y rendimiento

Resultados publicados en la model card del repositorio GGUF:

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| WER LibriSpeech test-clean (%) | 17,88 | 17,88 | 17,86 | 17,93 | 17,91 | 18,14 |
| WER FLEURS en (%) | no disponible | no disponible | 37,48 | no disponible | no disponible | no disponible |

Los valores de WER en LibriSpeech test-clean corresponden al split completo (2.620 enunciados), batch size 1, sin timestamps. La referencia F32 con transformers sobre Mac MPS es 17,88 %, y la conversión F32 de transcribe.cpp coincide exactamente. El Q8_0 es la cuantización recomendada por el autor (sin degradación estadísticamente detectable); Q4_K_M presenta una degradación real de +0,26 pp y no se recomienda.

Rendimiento (RTF, real-time factor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 65,34 |
| Apple M4 Max | Metal | 786,75 |
| AMD Ryzen 7 4750U | CPU | 25,87 |
| AMD Ryzen 7 4750U | Vulkan | 71,26 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas de texto, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 83 MB (Q4_K_M) y 421 MB (F32) de pesos; el consumo total de memoria es moderado y cabe en cualquier equipo moderno.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Se beneficia de Apple Metal en chips M-series y de Vulkan en GPUs AMD/Intel integradas o dedicadas.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria libre; también en CPU sin GPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR y no un LLM.
- Latencia y throughput: RTF de 65,34 en CPU de M4 Max, 786,75 en Metal de M4 Max, 25,87 en CPU de Ryzen 7 4750U y 71,26 en Vulkan sobre Ryzen 7 4750U. Un RTF mayor indica mayor velocidad relativa al tiempo real.
- Formato de entrada: WAV mono a 16 kHz; para otros formatos hay que convertir con ffmpeg (`-ar 16000 -ac 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| medasr-gguf (este) | 105 M | no disponible | 17,88 % (F32) | HAI-DEF | Hugging Face, GGUF |
| Whisper base | ~74 M | 30 s | ~5 % (referencia generalista citada en la model card) | MIT | Hugging Face, múltiples formatos |
| Whisper small | ~244 M | 30 s | no disponible en la información | MIT | Hugging Face, múltiples formatos |
| google/medasr (original) | 105 M | no disponible | 17,88 % (F32, referencia) | HAI-DEF | Hugging Face, safetensors |

La comparación con Whisper debe interpretarse con cautela: el WER de Whisper (~5 %) corresponde a habla general, mientras que MedASR está especializado en dictado médico y su WER en dominios clínicos internos baja al 6,6 %-9,3 %. No se dispone de datos comparativos directos en el mismo conjunto médico.

## Limitaciones y advertencias

- WER absoluto alto en habla general (17,88 % en LibriSpeech test-clean), muy superior al de ASR generalista como Whisper base (~5 %). No es adecuado para transcripción general.
- Solo inglés; no soporta otros idiomas ni detección de idioma.
- No soporta streaming: requiere el audio completo de antemano.
- No incluye modelo de lenguaje ni beam search, lo que limita la corrección de errores en palabras ambiguas.
- Los conjuntos internos donde el modelo rinde bien (RAD-DICT, GENERAL-DICT, FM-DICT) no son públicamente reproducibles, por lo que las cifras de 6,6 %-9,3 % no son verificables de forma independiente.
- Licencia HAI-DEF con restricciones de uso: sujeto a la Sección 3.2 de los Términos de Uso y a la Prohibited Use Policy de Health AI Developer Foundations. No debe usarse de forma que pueda llevar a una autoridad reguladora sanitaria a considerar a Google fabricante de un dispositivo médico.
- El uso clínico puede requerir autorización de la autoridad sanitaria correspondiente.
- Riesgo de alucinación y errores de transcripción en vocabulario no clínico o en audio con ruido, acentos no ingleses o solapamiento de hablantes.
- Sesgos no documentados en la información disponible; al estar entrenado para dictado médico en inglés, probablemente tenga peor rendimiento en variedades dialectales no representadas.
- La cuantización Q4_K_M degrada el WER en +0,26 pp; el autor recomienda Q8_0 o, si se necesita menor tamaño, Q5_K_M.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/medasr-gguf
- Modelo base: https://huggingface.co/google/medasr
- Commit del modelo base: https://huggingface.co/google/medasr/commit/ae1e484
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/782abfd
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/medasr.md
- Documentación MedASR (Google): https://developers.google.com/health-ai-developer-foundations/medasr
- Google Cloud Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/medasr
- Repositorio GitHub MedASR: https://github.com/google-health/medasr
- Notebook de inicio rápido: https://github.com/google-health/medasr/blob/main/notebooks/quick_start_with_hugging_face.ipynb
- Notebook de fine-tuning: https://github.com/google-health/medasr/blob/main/notebooks/fine_tune_with_hugging_face.ipynb
- Términos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Política de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Licencia en el repo: https://huggingface.co/handy-computer/medasr-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/medasr-gguf/blob/main/NOTICE
- Preprint técnico: https://arxiv.org/abs/2605.16555 (referencia incompleta en la model card; verificar disponibilidad)
- Referencias citadas en tags: arXiv:2005.08100 (Conformer), arXiv:2304.13134, arXiv:2309.08105
