# aufklarer/ISSEN-EOT-CoreML

## Resumen

ISSEN-EOT Core ML INT8 es una conversion a Core ML del detector de fin de turno (end-of-turn, EOT) ISSEN-EOT, desarrollado por Soniqo (publicado bajo el usuario de Hugging Face `isseninc`) y convertido a formato Core ML por `aufklarer`. El modelo resuelve un problema concreto en sistemas de voz conversacionales: decidir si un hablante ha terminado su turno o solo ha hecho una pausa, a partir de hasta 15 segundos de audio PCM mono a 16 kHz y, opcionalmente, del utterance previo del asistente. Se invoca cuando un detector de actividad de voz (VAD) reporta una pausa.

La relevancia practica esta en el bucle de turn-taking de asistentes de voz full-duplex: un VAD basado solo en silencio produce falsos cortes cuando el usuario duda, mientras que un clasificador semantico-acustico como este reduce la latencia de respuesta sin interrumpir al hablante. El backbone es Qwen3-ASR-1.7B con adaptadores acusticos y de texto de ISSEN, con 2.049.278.114 parametros fusionados, cuantizados a INT8 con escalas simetricas por canal y activaciones FP16.

El paquete se distribuye como tres modelos Core ML compilados (1,93 GiB en total) y esta pensado para ejecucion en CPU en Apple Silicon, con un runner de referencia en Python para macOS y soporte en el paquete Swift de Soniqo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3-ASR-1.7B con adaptadores acusticos y de texto de ISSEN; tres submodelos Core ML (audio encoder, text front, text readout) |
| Parametros totales | 2.049.278.114 (pesos fusionados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 15 segundos de audio y 2.048 tokens de prompt |
| Tipos de cuantizacion | INT8 con escalas simetricas por canal y activaciones FP16; existe variante FP16 en el perfil de referencia |
| Idiomas soportados | en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`), tres bundles; tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio construido sobre el backbone Qwen3-ASR-1.7B, al que se le anaden adaptadores acusticos y de texto de ISSEN. La inferencia se reparte en tres grafos Core ML: `audio_encoder.mlmodelc` (310,0 MiB) extrae caracteristicas acusticas, `text_front.mlmodelc` (970,6 MiB) contiene el embedding de tokens y las capas 1-14 del decoder, y `text_readout.mlmodelc` (679,7 MiB) contiene las capas 15-28 y la cabeza de puntuacion. La salida es una probabilidad de fin de turno.

Los pesos se cuantizan a INT8 con escalas simetricas por canal y activaciones en FP16, lo que reduce el tamano del bundle a 1,93 GiB. La validacion se realizo en un Apple M5 Pro con 48 GiB ejecutando Core ML solo en CPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada.

## Capacidades

- Clasificacion binaria de fin de turno: devuelve una probabilidad de que el hablante haya terminado su intervencion.
- Entrada de audio PCM mono a 16 kHz con hasta 15 segundos de duracion.
- Entrada opcional de contexto textual: el utterance previo del asistente, con hasta 2.048 tokens de prompt.
- Integracion con VAD: disenado para invocarse cuando el VAD reporta una pausa (por ejemplo, confirmacion de pausa de 0,2 s y fallback de silencio de 2 s en el replay de desarrollo).
- Multilingue: 16 codigos de idioma declarados (incluidos arabe, hindi, indonesio, japones, coreano, chino y cantonés).
- Ejecucion en CPU mediante Core ML, sin requerir GPU.
- Soporte de dos runtimes: runner de referencia en Python para macOS (Python 3.11 en Apple Silicon) y runtime en Swift a traves del paquete `speech-swift` de Soniqo (`TurnCompletionProvider`).

## Casos de uso

- Asistentes de voz full-duplex: el modelo se invoca tras cada pausa detectada por VAD para decidir si el usuario ha terminado; con una latencia mediana de decision de 237 ms y un RTF de 0,128 en replay, permite respuestas rapidas sin cortar al hablante.
- Atencion al cliente automatizada: en conversaciones multi-turno, el contexto opcional del utterance previo del asistente (hasta 2.048 tokens) ayuda a distinguir pausas de duda de finales reales de turno en llamadas telefonicas o VoIP.
- Integracion en aplicaciones iOS y macOS: al estar en Core ML y con runtime Swift, puede embeberse en apps nativas de Apple ejecutando la puntuacion en un worker de procesamiento de audio.
- Pipelines de transcripcion con diarizacion: como filtro previo al envio de audio al ASR, evita segmentar utterances a mitad de frase y reduce reintentos de transcripcion.
- Sistemas de kiosco o interfaz por voz en entornos ruidosos: el umbral configurable (0,30 en el replay de desarrollo) y el fallback de silencio permiten ajustar el compromiso entre falsos cortes y latencia.
- Evaluacion de sistemas conversacionales: el modelo puede usarse como referencia para medir la calidad de turn-taking de otros asistentes en benchmarks tipo Full-Duplex Leaderboard.
- Agentes de voz con tool calling: al detectar con fiabilidad el final de turno, el orquestador puede lanzar la llamada a herramientas antes, reduciendo la latencia percibida del agente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Turnos finalizados detectados | 225/238 (94,5 %) |
| Falsas alarmas | 72/202 (35,6 %) |
| Youden's J x100 | 58,9 |
| Latencia mediana de decision | 237 ms |
| Latencia del clasificador en replay, p50 / p95 | 317 / 674 ms |
| RTF del clasificador en replay | 0,128 |
| RSS pico en Swift, INT8 / FP16 | 3,48 / 3,92 GiB |
| RTF del clasificador en Swift, INT8 / FP16 | 0,076 / 0,075 |

El replay de desarrollo de cinco conversaciones uso Silero v6.2.1, confirmacion de pausa de 0,2 s, umbral ISSEN-EOT de 0,30 y fallback de silencio de 2 s. El perfil en Swift puntuo 14 clips de 0,1 a 15 segundos, cada bundle en un proceso separado con Core ML solo en CPU. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle INT8 ocupa 1,93 GiB en disco; el RSS pico medido en Swift es de 3,48 GiB (INT8) y 3,92 GiB (FP16).
- GPU recomendadas: no requiere GPU; la validacion se hizo con Core ML solo en CPU sobre Apple M5 Pro con 48 GiB.
- Cabe en hardware consumer: si, en Macs con Apple Silicon; el requisito practico es disponer de al menos ~4 GiB de RAM libre para el proceso.
- Opciones de despliegue: Core ML (`.mlmodelc`) en macOS/iOS; runner de referencia en Python (`run_coreml.py`, Python 3.11 en Apple Silicon); runtime Swift mediante `speech-swift` (`IssenEOTCoreMLModel.fromPretrained()`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: latencia mediana de decision de 237 ms; latencia del clasificador en replay p50 317 ms y p95 674 ms; RTF 0,128 en replay y 0,076 en Swift (INT8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISSEN-EOT Core ML INT8 (este) | 2.049.278.114 | 15 s audio + 2.048 tokens | 94,5 % de turnos detectados, 35,6 % falsas alarmas, J=58,9 | Apache 2.0 | Core ML, Python y Swift |
| ISSEN-EOT (checkpoint original) | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face (`isseninc/issen-eot`) |
| Qwen3-ASR-1.7B (backbone) | ~1,7 B | no disponible | no disponible (es un ASR, no un detector EOT) | no disponible en la informacion | Hugging Face (`Qwen/Qwen3-ASR-1.7B`) |
| Silero VAD v6.2.1 (componente del pipeline) | no disponible | no disponible | usado como VAD previo en el replay | no disponible en la informacion | no disponible |

La comparativa con otros detectores de end-of-turn especificos no esta disponible en la informacion proporcionada; el modelo base y el backbone se incluyen como referencias directas del linaje.

## Limitaciones y advertencias

- Tasa de falsas alarmas del 35,6 % (72/202) en el replay de desarrollo: el umbral de 0,30 debe calibrarse por caso de uso para no cortar al usuario.
- El replay de evaluacion es pequeno (cinco conversaciones), por lo que las metricas pueden no generalizar a otros dominios, acentos o condiciones de ruido.
- El modelo esta empaquetado exclusivamente en Core ML y validado en Apple Silicon con CPU; no hay soporte documentado para GPU NVIDIA, CUDA ni otros runtimes.
- El runner en Python requiere macOS con Apple Silicon y Python 3.11, y descarga en el primer uso codigo fijado de ISSEN (prompt y prosodia), lo que anade una dependencia externa en produccion.
- El contexto de audio esta limitado a 15 segundos y el prompt a 2.048 tokens; utterances mas largos deben segmentarse.
- No se dispone de informacion sobre sesgos por idioma o acento; los 16 idiomas declarados no implican el mismo rendimiento en todos ellos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-ASR-1.7B y de ISSEN-EOT; conviene verificar las condiciones de los checkpoints originales antes de distribuirlo en producto.
- No es un modelo generativo: no transcribe ni responde, solo puntua la probabilidad de fin de turno, por lo que debe combinarse con un ASR y un LLM en el pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/ISSEN-EOT-CoreML
- Checkpoint base ISSEN-EOT: https://huggingface.co/isseninc/issen-eot/tree/ec7edd4ec63ca6b5feed00bef7aa7785530a5513
- Backbone Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Full-Duplex Leaderboard: https://huggingface.co/spaces/aufklarer/full-duplex-leaderboard
- Paquete Swift speech-swift: https://github.com/soniqo/speech-swift
- Documentacion de Soniqo: https://soniqo.audio/getting-started
- Web de Soniqo: https://soniqo.audio
- Blog de Soniqo: https://soniqo.audio/blog
