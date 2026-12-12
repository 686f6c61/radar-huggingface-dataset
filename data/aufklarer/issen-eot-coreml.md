# aufklarer/ISSEN-EOT-CoreML

## Resumen

ISSEN-EOT CoreML es una conversión a Core ML del modelo ISSEN-EOT, un clasificador de audio especializado en detectar el final de turno (end-of-turn, EOT) en conversaciones de voz. Lo desarrolla el usuario aufklarer sobre el checkpoint original de isseninc/issen-eot, que a su vez se construye sobre el backbone Qwen3-ASR-1.7B con adaptadores acústicos y de texto propios. El modelo resuelve un problema concreto en sistemas de voz interactivos: decidir si el hablante ha terminado su turno cuando el detector de actividad de voz (VAD) reporta una pausa, evitando tanto interrupciones prematuras como esperas innecesarias.

La relevancia de esta versión reside en su empaquetado para despliegue en Apple Silicon. Se distribuye como tres modelos Core ML compilados con cuantización INT4 weight-only (bloques de 64 elementos, activaciones FP16) que suman 1,04 GiB, frente a los 2.049.278.114 pesos fusionados del modelo completo. Incluye un runner de referencia en Python para macOS y soporte en Swift mediante el paquete speech-swift, lo que permite integrarlo en aplicaciones nativas con un consumo de memoria moderado (3,47 GiB de pico en INT4 según el perfil Swift del autor).

La entrada es hasta 15 segundos de PCM mono a 16 kHz más un contexto opcional de hasta 2.048 tokens de prompt (la utterance previa del asistente). La salida es una única probabilidad de final de turno. La licencia es Apache 2.0 y cubre 15 idiomas, incluidos español, inglés, francés, alemán, italiano, portugués, neerlandés, turco, árabe, hindi, indonesio, japonés, coreano, chino y cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-ASR-1.7B con adaptadores acústicos y de texto ISSEN), empaquetado en tres modelos Core ML compilados |
| Parametros totales | 2.049.278.114 pesos fusionados (modelo completo); bundle Core ML de 1,04 GiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 15 segundos de audio (16 kHz mono PCM) y 2.048 tokens de prompt |
| Tipos de cuantizacion | INT4 weight-only con bloques de 64 elementos y activaciones FP16 |
| Idiomas soportados | en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`): audio_encoder (172,9 MiB), text_front (515,4 MiB), text_readout (361,1 MiB), más tokenizer.json y config.json |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio construido sobre el backbone Qwen3-ASR-1.7B, al que se incorporan adaptadores acústicos y de texto de ISSEN. La conversión a Core ML fusiona el adaptador publicado de ISSEN en el backbone y divide el grafo en tres piezas: un codificador de audio que extrae características acústicas, un front de texto que cubre el embedding de tokens y las capas 1 a 14 del decodificador, y un readout que cubre las capas 15 a 28 y la cabeza de puntuación que emite la probabilidad de final de turno. La entrada combina audio PCM mono a 16 kHz de hasta 15 segundos con un prompt opcional de hasta 2.048 tokens (la utterance previa del asistente), lo que permite condicionar la decisión al contexto conversacional.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información corresponde al checkpoint original isseninc/issen-eot y no se reproduce en esta conversión. La innovación técnica destacable es el empaquetado: cuantización INT4 weight-only por bloques de 64 elementos con activaciones FP16, división del modelo en tres subgrafos Core ML para reducir el pico de memoria y un runner de referencia en Python (macOS, Apple Silicon, Python 3.11) que obtiene el prompt y el código de prosodia fijados de ISSEN en el primer uso.

## Capacidades

- Clasificación binaria de final de turno: emite una probabilidad de que el hablante haya terminado su turno, pensada para invocarse cuando el VAD reporta una pausa.
- Entrada de audio de hasta 15 segundos de PCM mono a 16 kHz, con manejo de clips cortos (el perfil Swift del autor cubre clips de 0,1 a 15 segundos).
- Contexto textual opcional de hasta 2.048 tokens con la utterance previa del asistente, lo que permite desambiguar pausas según lo que se acaba de decir.
- Multilingüe: 15 idiomas declarados (en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue).
- Integración con detección de actividad de voz: el flujo de referencia usa Silero v6.2.1 con confirmación de pausa de 0,2 s y umbral de decisión de 0,30.
- Fallback por silencio: el runner acepta un parámetro `silence_s` (2 s de silencio como respaldo en el replay de referencia).
- Despliegue nativo en Apple Silicon vía Core ML, con API Swift (`IssenEOTCoreMLModel.fromPretrained()`, `TurnCompletionProvider`) y runner Python.
- No soporta tool calling, function calling, generación de texto, visión ni agentes; es exclusivamente un clasificador de audio.

## Casos de uso

- Atención al cliente con voz interactiva: el modelo se invoca cuando el VAD detecta una pausa para decidir si el usuario ha terminado de hablar; con una latencia mediana de decisión de 233 ms y un 95,0% de finales de turno capturados, reduce las interrupciones prematuras en agentes telefónicos.
- Asistentes de voz en dispositivos Apple: al ejecutarse como Core ML en Apple Silicon con 3,47 GiB de pico en INT4 (perfil Swift), puede integrarse en aplicaciones macOS o iOS mediante speech-swift sin depender de servidores externos.
- Dictado y transcripción por turnos: en pipelines de ASR, el clasificador segmenta el audio en turnos antes de enviar cada segmento al modelo de reconocimiento, evitando cortes a mitad de frase.
- Sistemas de conversación manos libres (automoción, kioscos): la ventana de 15 segundos de audio y el contexto de 2.048 tokens permiten gestionar pausas largas y referencias a lo dicho por el asistente sin disparar falsos positivos por pausas naturales.
- Evaluación de sistemas full-duplex: el autor publica un Full-Duplex Leaderboard y un `benchmark.json` con política y perfil nativo, de modo que el modelo sirve como componente de referencia para comparar estrategias de turn-taking.
- Filtrado previo en pipelines de reuniones y transcripción diarizada: al puntuar el final de turno con un umbral configurable (0,30 en el replay de referencia), se pueden agrupar fragmentos de habla antes de la diarización.
- Prototipado rápido en macOS: el runner Python (`run_coreml.py`) permite validar la integración con un WAV de prueba antes de portar la lógica a Swift en producción.

## Benchmarks y rendimiento

Datos publicados en la model card (replay de cinco conversaciones con Silero v6.2.1, confirmación de pausa de 0,2 s, umbral ISSEN-EOT de 0,30 y fallback de 2 s de silencio; dispositivo de validación Apple M5 Pro, 48 GiB, Core ML solo CPU):

| Metrica | Valor |
|---|---:|
| Finales de turno capturados | 226/238 (95,0%) |
| Falsas alarmas | 99/202 (49,0%) |
| Youden's J ×100 | 45,9 |
| Retardo mediano de decisión | 233 ms |
| Latencia del clasificador en replay, p50 / p95 | 333 / 865 ms |
| RTF del clasificador en replay | 0,146 |
| Pico de RSS en replay | 6,62 GiB |
| Pico de RSS en Swift, INT4 / FP16 | 3,47 / 3,92 GiB |
| RTF del clasificador en Swift, INT4 / FP16 | 0,078 / 0,074 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador de audio y no un modelo generativo.

## Requisitos de hardware

- VRAM/memoria: el bundle Core ML ocupa 1,04 GiB en disco; el pico de RSS medido en Swift es de 3,47 GiB en INT4 y 3,92 GiB en FP16. El replay en Python alcanza 6,62 GiB de pico, incluyendo el runtime de Python, Silero VAD y una conversación de datos de benchmark a la vez.
- GPU recomendadas: el modelo está validado en Core ML solo CPU sobre Apple M5 Pro (48 GiB). No hay datos publicados de ejecución en GPU NVIDIA (A100, H100) ni en RTX 4090; el formato Core ML está orientado a hardware Apple.
- Consumer GPU: no aplica en el sentido habitual; el objetivo son chips Apple Silicon (validado en M5 Pro). No hay datos de compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: Core ML nativo en macOS con el runner Python incluido (`run_coreml.py`, Python 3.11 en Apple Silicon) y el paquete Swift speech-swift (módulo Qwen3ASR). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: RTF de 0,078 en Swift (INT4) y 0,074 (FP16); RTF de 0,146 en el replay Python; latencia p50/p95 de 333/865 ms en replay y retardo mediano de decisión de 233 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISSEN-EOT CoreML (este) | 2.049.278.114 pesos fusionados; bundle 1,04 GiB | 15 s audio + 2.048 tokens | Clasificación end-of-turn | Apache 2.0 | Core ML (Apple Silicon) |
| isseninc/issen-eot (base) | No disponible en la información | No disponible | Clasificación end-of-turn | No disponible en la información | Hugging Face (checkpoint original) |
| Qwen3-ASR-1.7B (backbone) | 1,7B (aproximado por nombre) | No disponible | Reconocimiento de voz | No disponible en la información | Hugging Face |
| Silero VAD v6.2.1 (componente del pipeline) | No disponible | No aplica | Detección de actividad de voz | No disponible en la información | Usado como dependencia en el replay |

No se dispone de datos de benchmarks comparativos con otros clasificadores de end-of-turn en la información proporcionada.

## Limitaciones y advertencias

- Tasa de falsas alarmas elevada: 99/202 (49,0%) en el replay de referencia, lo que implica que aproximadamente la mitad de las pausas que no eran final de turno se clasificaron como tal con el umbral de 0,30. El umbral debe calibrarse por aplicación.
- El rendimiento se midió en un único entorno (Apple M5 Pro, Core ML solo CPU) y con un replay de cinco conversaciones; la generalización a otros dominios, acentos y calidades de audio no está documentada.
- Dependencia de componentes externos: el runner obtiene el prompt y el código de prosodia fijados de ISSEN en el primer uso, y el replay usa Silero VAD v6.2.1; cambios en esas dependencias pueden alterar el comportamiento.
- Solo entrada de audio PCM mono a 16 kHz y ventana máxima de 15 segundos; clips más largos deben segmentarse.
- El contexto textual está limitado a 2.048 tokens; utterances previas más largas deben truncarse.
- Formato Core ML: no es desplegable directamente en infraestructura NVIDIA ni en servidores Linux estándar sin conversión adicional, que no se documenta.
- No es un modelo generativo: no produce transcripciones ni texto, solo una probabilidad; no debe usarse para ASR ni para generación.
- Riesgo de sesgo lingüístico y acústico: aunque declara 15 idiomas, no se publican métricas desagregadas por idioma, por lo que el rendimiento en español, árabe o cantonés puede diferir del inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base isseninc/issen-eot y el backbone Qwen3-ASR-1.7B tienen sus propias condiciones que deben verificarse antes de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/ISSEN-EOT-CoreML
- Checkpoint base ISSEN-EOT: https://huggingface.co/isseninc/issen-eot/tree/ec7edd4ec63ca6b5feed00bef7aa7785530a5513
- Backbone Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Full-Duplex Leaderboard: https://huggingface.co/spaces/aufklarer/full-duplex-leaderboard
- Paquete Swift speech-swift: https://github.com/soniqo/speech-swift
- Documentación: https://soniqo.audio/getting-started
- Sitio de Soniqo: https://soniqo.audio
- Blog: https://soniqo.audio/blog
