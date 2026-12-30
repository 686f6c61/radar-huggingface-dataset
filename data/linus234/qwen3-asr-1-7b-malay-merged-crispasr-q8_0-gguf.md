# linus234/qwen3-asr-1.7b-malay-merged-crispasr-q8_0-gguf

## Resumen

`linus234/qwen3-asr-1.7b-malay-merged-crispasr-q8_0-gguf` es una cuantizacion en formato GGUF `q8_0` de un modelo de reconocimiento automatico del habla (ASR) derivado de `Qwen/Qwen3-ASR-1.7B`, afinado para malayo e ingles y volcado a un unico fichero compatible con el runtime C++ `CrispASR` (backend `qwen3`). Lo publica el usuario `linus234` el 30 de diciembre de 2026 y su checkpoint base es `duclvQ/qwen3-asr-1.7b-malay-merged`.

El modelo resuelve un problema muy concreto: la transcripcion offline de audio en malayo con cambio de codigo hacia el ingles (*code-switching* o *Manglish*), un fenomeno muy frecuente en Malasia y poco cubierto por los ASR multilingues genericos. Para ello se ha afinado sobre conjuntos como `mesolitica/malaya-speech-malay-stt`, `emhaihsan/Synth-Manglish`, `google/fleurs` y el corpus conversacional coloquial de BabelSpeech.

Es relevante porque empaqueta en un solo GGUF el codificador de audio, los metadatos de filtros mel y el decodificador LLM, con 2.349.243.536 parametros en pesos y 2,9 GB de repositorio, lo que permite inferencia local sin GPU de gama alta. La contrapartida es que no es un modelo de texto de `llama.cpp`: requiere el runtime `CrispASR` 0.8.61 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio `qwen_omni` (24 capas, `d_model=1024`, 16 cabezas, `n_mels=128`, `n_window=50`) + decoder LLM Qwen3 (28 capas, `output_dim=2048`, QKV fusionado) |
| Parametros totales | 2.349.243.536 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8_0` mixta (316 de 710 tensores cuantizados); `output.weight` fijado a F16; `audio.mel_filters`, `audio.mel_window`, capas convolucionales, normas y sesgos en F16/F32 |
| Idiomas soportados | Malayo (`ms`) e ingles (`en`), con enfasis en habla code-switched Manglish |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF monolitico (fichero `qwen3-asr-1.7b-malay-merged-q8_0.gguf`, 2,91 GB); checkpoint base en safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de audio tipo `qwen_omni` de 24 capas con `d_model=1024`, 16 cabezas de atencion, 128 filtros mel y ventana de 50, que alimenta un decodificador LLM Qwen3 de 28 capas y dimension de salida 2048 con proyecciones QKV fusionadas. El vocabulario tiene 151.936 tokens (62 tokens anadidos o especiales parcheados desde `tokenizer_config.json`) y 151.291 merges. La entrada es audio de 16 kHz mono en WAV, con soporte nativo de `mp3`, `flac` y `ogg`, y conversion previa con `ffmpeg` para `m4a`, `aac`, `opus`, `webm` y `wma`.

El proceso de publicacion parte del checkpoint fusionado en BF16: se convierte a un GGUF F16 monolitico de 4,70 GB con 707 tensores y 0 omitidos mediante `models/convert-qwen3-asr-to-gguf.py`, y despues se cuantiza a `q8_0` con `crispasr-quantize.exe` fijando `output.weight` a F16. No se dispone de datos sobre el numero de tokens de audio utilizados en el afinado, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. Los datasets declarados son `mesolitica/malaya-speech-malay-stt`, `emhaihsan/Synth-Manglish`, `google/fleurs` y `BabelSpeech/50hours_Malay_Real-world_Colloquial_Conversation_and_Monologue_Speech_Dataset`.

## Capacidades

- Reconocimiento automatico del habla en malayo, ingles y habla mezclada (Manglish).
- Transcripcion robusta ante cambio de codigo dentro de una misma frase, el caso de uso principal del afinado.
- Entrada de audio a 16 kHz mono con soporte nativo de varios contenedores y conversion con `ffmpeg` para el resto.
- Ejecucion completamente offline en un unico fichero GGUF de 2,91 GB.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo exclusivamente ASR.
- No se documentan capacidades de vision ni de audio clasificacion/asignatura, solo transcripcion.

## Casos de uso

- Subtitulado de contenido malayo con mezcla de ingles: el modelo transcribe audio de 16 kHz mono en un solo fichero GGUF, adecuado para generar subtitulos offline de videos, podcasts y emisiones donde el hablante alterna malayo e ingles.
- Atencion al cliente en call centers malayos: los registros de llamadas en Manglish pueden transcribirse localmente y con `q8_0`, reduciendo el coste de almacenamiento y cumplimiento normativo al no enviar audio a terceros.
- Actas de reuniones bilingues: transcripcion de reuniones en las que los participantes hablan malayo con terminos tecnicos en ingles, con despliegue en un portatil o estacion de trabajo.
- Fuerza de ventas y trabajo de campo: transcripcion en equipos con GPU consumer o sin GPU, ya que el modelo se ejecuta en el runtime C++ `CrispASR` sin dependencias pesadas de Python.
- Generacion de datos de entrenamiento: transcripcion masiva de conversaciones coloquiales malayas para construir corpus de ASR o de modelos de dialogo en `ms`/`en`.
- Accesibilidad y transcripcion en tiempo cuasi real: integracion en aplicaciones de notas por voz para usuarios malayos que cambian de idioma de forma natural.
- Investigacion en code-switching: al estar cuantizado y ser reproducible (conversion y cuantizacion documentadas), sirve como linea base ligera para experimentos de normalizacion de transcripciones mixtas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del fichero cuantizado: 2,91 GB en `q8_0`, más el overhead del runtime `CrispASR` y del estado de activaciones y KV.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del fichero se espera que encaje holgadamente en GPU de 8 GB en adelante con `q8_0`.
- GPU recomendadas: no disponible de forma específica; para el backend `qwen3` de `CrispASR` cualquier GPU con soporte ggml (CUDA, Metal, Vulkan) debería ser compatible.
- GPU consumer: con 2,91 GB de pesos en `q8_0` previsiblemente cabe en tarjetas de 8 GB (RTX 3060, RTX 4060, RTX 4070) y también en Apple Silicon con memoria unificada; no hay datos confirmados de medición.
- Opciones de despliegue: `CrispASR` 0.8.61 o superior con backend `qwen3`/`qwen3-1.7b`. No es compatible como modelo de texto con `llama.cpp`, `vLLM`, `Ollama` ni `TGI`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este modelo (`qwen3-asr-1.7b-malay-merged-crispasr-q8_0-gguf`) | 2.349.243.536 | no disponible | `ms`, `en` (Manglish) | `q8_0` GGUF | Apache-2.0 | CrispASR |
| `duclvQ/qwen3-asr-1.7b-malay-merged` (base) | no disponible | no disponible | `ms`, `en` | safetensors BF16 | Apache-2.0 | Python / diffsusers habituales |
| `Qwen/Qwen3-ASR-1.7B` (upstream) | no disponible | no disponible | multiplengua | safetensors | no disponible | transformadores habituales |

No se dispone de más datos comparativos para modelos ASR con especialización en malayo e inglés code-switched.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero está construido específicamente para `CrispASR` 0.8.61 o superior (backend `qwen3`) y empaqueta encoder, filtros mel y decodificador en un solo GGUF; no funciona como modelo de texto de `llama.cpp`.
- Ámbito lingüístico estrecho: solo malayo e inglés con mezcla; no hay garantía de rendimiento en otros idiomas ni en malayo dialectal no representado en los datasets.
- Licencia Apache-2.0 heredada del modelo base; se recomienda verificar los términos del modelo Qwen3-ASR original en caso de redistribución.
- Riesgo de alucinación en ASR: como cualquier modelo basado en LLM decoder, puede generar transcripciones plausibles pero incorrectas en audio muy ruidoso o con solapamiento de hablantes; no se han publicado métricas WER/CER.
- Sin datos de benchmarks ni de evaluación: no se puede verificar la calidad de la cuantización `q8_0` respecto al checkpoint BF16.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de uso o validación por terceros.
- Formato de entrada estricto: audio mono a 16 kHz en primer lugar; para otros formatos requiere `ffmpeg` externo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linus234/qwen3-asr-1.7b-malay-merged-crispasr-q8_0-gguf
- Modelo base: https://huggingface.co/duclvQ/qwen3-asr-1.7b-malay-merged
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Dataset `mesolitica/malaya-speech-malay-stt`: https://huggingface.co/datasets/mesolitica/malaya-speech-malay-stt
- Dataset `emhaihsan/Synth-Manglish`: https://huggingface.co/datasets/emhaihsan/Synth-Manglish
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
- Dataset BabelSpeech Malayo coloquial: https://huggingface.co/datasets/BabelSpeech/50hours_Malay_Real-world_Colloquial_Conversation_and_Monologue_Speech_Dataset
