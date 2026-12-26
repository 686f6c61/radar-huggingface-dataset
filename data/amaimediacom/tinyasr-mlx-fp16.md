# AMAImediacom/TinyASR-MLX-fp16

## Resumen

TinyASR-MLX-fp16 es una conversión a FP16 y MLX del modelo de reconocimiento automático del habla TinyASR, cuyo repositorio original es TelegramMessenger/TinyASR. La publica AMAImediacom dentro de su plataforma NOESIS, orientada a doblaje multilingüe automatizado, y empaqueta en un único repositorio todo lo necesario para inferencia: 38 packs de idioma (26 Zapformer v10 y 12 Zipformer2), un identificador de idioma (`tinylid`, derivado de Whisper-tiny con 4 capas y 79 clases) y un detector de actividad de voz Silero VAD v5.

La relevancia del paquete reside en su portabilidad: elimina las dependencias de ONNX Runtime, librerías en Rust/C y ficheros `.tzf.gz`, y ofrece todos los pesos en `safetensors` con formato MLX y precisión F16 (el autor informa de 0 tensores BF16, F32 o U32). El repositorio ocupa 4 941 283 348 bytes (aproximadamente 4,94 GB) y cubre 94 códigos de idioma mapeados a 38 packs, lo que corresponde a 74 idiomas canónicos contando dialectos y variantes.

Está pensado para ejecutarse con MLX (el stack de Apple para Apple Silicon) mediante un runtime Python propio (`mlx_portable_runtime_20261224.py`), con detección de idioma y VAD integrados en el mismo pipeline. La licencia es GPL-3.0, heredada del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de reconocimiento de voz: 26 packs Zapformer v10 y 12 packs Zipformer2, más un LID de 4 capas (Whisper-tiny) y Silero VAD v5 |
| Parametros totales | No disponible por pack; el repositorio completo pesa 4,94 GB en FP16 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el pipeline usa codificación de contexto completo para segmentos finalizados, pero no se declara un límite de tokens) |
| Tipos de cuantizacion | Solo FP16 (los pesos están en F16; no se ofrecen variantes GGUF ni int8/int4 en este repositorio) |
| Idiomas soportados | 94 códigos de idioma en 38 packs (74 idiomas canónicos): en, ru, zh, ja, ko, ar, hi, fr, de, es, pt, it, vi, entre otros |
| Licencia | GNU GPL-3.0 |
| Formato de pesos | `safetensors` con `metadata={"format": "mlx"}` (FP16); también `manifest.json` con hashes SHA-256 por fichero |

## Arquitectura y entrenamiento

El modelo original TinyASR (TelegramMessenger) es un sistema de ASR multilingüe basado en bloques de encoders tipo Zipformer/Zapformer. Esta conversión no cambia la arquitectura: reorganiza 38 packs `.tzf.gz` (cuantización INT4 con QAT y escalas de grupo, formatos TZF3–TZF7) a FP16 mediante la herramienta `tzf_to_mlx`, preservando el redondeo de activaciones QAT. El modelo de identificación de idioma se obtiene de un Whisper-tiny de 4 capas cuantizado en INT4 (79 clases, 74 tensores), y el VAD es Silero VAD v5 a 16 kHz con 30 inicializadores.

La decodificación usa TDT greedy sobre la salida del encoder, con una segunda pasada de codificación a contexto completo para los segmentos ya cerrados, replicando el comportamiento de la implementación nativa en Rust (`full()`). El autor declara paridad verificada: 26/26 packs Zapformer cargados, similitud coseno de 0,99966 a 0,99982 frente a `ZapEncoder::encode`, y CER/WER de 0,0000 en tres muestras cortas nativas (vi, fr, ja) con tiempos de 0,23 a 0,37 s por muestra. No hay información sobre el dataset de entrenamiento, número de tokens ni fases de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 74 idiomas canónicos (94 códigos), incluyendo inglés, ruso, chino, japonés, coreano, árabe, hindi, francés, alemán, español, portugués, italiano y vietnamita.
- Detección automática de idioma integrada mediante el modelo `tinylid` (79 clases), con salida de etiqueta de idioma y puntuación de confianza.
- Detección de actividad de voz (VAD) con Silero VAD v5 para segmentar audio antes de transcribir.
- Inferencia puramente en MLX sobre Apple Silicon, sin ONNX Runtime, Rust ni librerías C.
- Pipeline de un solo paso: `PortablePipeline(...).transcribe(pcm16k)` devuelve texto, idioma, confianza y pack utilizado.
- Modo de comprobación estática (`--gate`) y modo CLI para ficheros WAV (`--wav speech.wav --lang vi`).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión: el modelo es exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en Apple Silicon: el pipeline incluye VAD y LID, de modo que se puede procesar audio bruto a 16 kHz y obtener transcripciones etiquetadas por idioma sin dependencias externas.
- Doblaje y localización multilingüe: es el caso de uso declarado por AMAImedia en su plataforma NOESIS; los 38 packs permiten transcribir guiones en varios idiomas y alimentar etapas posteriores de traducción y síntesis.
- Subtitulado automático de vídeo: la salida incluye idioma detectado y confianza, lo que permite generar pistas de subtítulos con metadatos de idioma por segmento.
- Análisis de audio de atención al cliente: con VAD integrado se puede segmentar conversación, transcribir cada turno y clasificar el idioma para enrutar a agentes humanos.
- Prototipado de ASR en local en macOS: al no requerir ONNX Runtime ni binarios Rust, se puede integrar en notebooks y scripts de investigación con MLX como único runtime.
- Generación de datasets etiquetados: el campo `pack` y la confianza de idioma facilitan filtrar y organizar corpus de audio por idioma antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K o WER agregado por idioma). El autor solo reporta comprobaciones internas de paridad:

| Comprobacion | Resultado |
|---|---|
| Resolucion estatica de codigos y packs | 94/94 codigos, 38/38 packs, 0 errores |
| Integridad de pesos | 100 % F16 (BF16=0, F32=0, U32=0) |
| Paridad de LID frente a Rust `tinylid_predict` | Delta p = +0,000421, coincidencia en top-3 |
| Paridad de encoder Zapformer frente a `ZapEncoder::encode` | Coseno 0,99966–0,99982, rel_l2 0,019–0,026, 26/26 packs |
| Paridad end-to-end en muestras cortas (vi, fr, ja) | CER 0,0000 y WER 0,0000, transcripcion identica, 0,23–0,37 s por muestra |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 4,94 GB en FP16; el pipeline carga VAD, LID y el pack del idioma solicitado, pero no se publica el desglose de memoria por pack.
- GPU recomendadas: Apple Silicon con MLX (M1/M2/M3/M4 en sus variantes). No se documenta soporte para CUDA ni para GPU de NVIDIA.
- Encaje en GPU de consumo: depende de la memoria unificada del chip Apple; no se indica un mínimo oficial, y el autor referencia su propio equipo de desarrollo (RTX 3060 Laptop de 6 GB) solo para trabajo de cuantización, no para inferencia MLX.
- Opciones de despliegue: runtime Python propio `mlx_portable_runtime_20261224.py`; no se ofrece integración con vLLM, TGI, llama.cpp ni Ollama, ni formato GGUF en este repositorio.
- Latencia estimada: 0,23–0,37 s por muestra corta en las pruebas de paridad declaradas. No hay cifras de throughput ni de latencia para audio largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-MLX-fp16 (este) | No disponible (repo de 4,94 GB) | No disponible | 94 codigos / 74 idiomas | GPL-3.0 | Hugging Face, MLX |
| TelegramMessenger/TinyASR (original) | No disponible | No disponible | Mismos 38 packs | GPL-3.0 | Hugging Face, formatos INT4 QAT / ONNX / Rust |
| Whisper-tiny (usado como LID) | 4 capas en la variante LID | No disponible | Multilingue | MIT (Whisper) | Hugging Face, mlx-whisper |
| Silero VAD v5 | 30 inicializadores | No disponible | Independiente del idioma | No disponible en la informacion | Hugging Face, ONNX |

No hay datos de rendimiento comparado (WER por idioma) para establecer una comparativa de calidad entre TinyASR y Whisper.

## Limitaciones y advertencias

- El autor reconoce explicitamente que el WER/CER en los 74 idiomas no se ha medido: solo hay tres WAV cortos nativos (vi, fr, ja). No se puede asumir paridad universal.
- Los pesos son únicamente FP16: no hay variantes cuantizadas en este repositorio, por lo que el peso en memoria no es reducible sin reconvertir.
- Dependencia de MLX restringe el despliegue a Apple Silicon; no se ha verificado funcionamiento en CUDA ni en CPU de otras plataformas.
- Licencia GPL-3.0: impone obligaciones de copyleft para cualquier redistribución o integración en producto derivado; conviene revisar el cumplimiento antes de uso comercial.
- No hay declaración de sesgos, tasas de alucinación ni comportamiento en audio con ruido, música o solapamiento de hablantes.
- La model card incluye banners de donación y enlaces personales del autor; no forman parte de la especificación técnica del modelo.
- El repositorio es reciente (creado el 2026-12-24) y con 23 descargas y 0 likes, por lo que la validación por parte de terceros es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/TinyASR-MLX-fp16
- Repositorio original TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio MOSS-Transcribe-Diarize (referenciado como "original repository"): https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones (referenciadas en la model card): https://boosty.to/amaimediacom , https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6 , https://www.donationalerts.com/r/djbionicl
