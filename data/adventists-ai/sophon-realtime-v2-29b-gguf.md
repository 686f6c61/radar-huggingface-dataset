# adventists-ai/Sophon-Realtime-v2-29B-GGUF

## Resumen

Sophon-Realtime v2 es un asistente de voz full-duplex de 29B parámetros (26.896 millones reales) desarrollado por adventists-ai. A diferencia de los pipelines tradicionales de voz, el audio entra directamente al modelo sin una etapa intermedia de speech-to-text: un peso principal de 27B actúa como juez de turno, razonador y hablante, mientras un modelo auxiliar de 2B (Sophon-TTS-Flash) le proporciona la voz. El modelo escucha, decide cuándo hablar, piensa mientras habla y puede ser interrumpido.

Este repositorio contiene la versión GGUF para llama.cpp, pensada para ejecución local y despliegue sobre hardware de consumo y servidor. Incluye tanto el cerebro (DuplexJev-27B) como el talker (Sophon-TTS-Flash), junto con los proyectores multimodales de audio y un parche específico para llama.cpp que habilita el encoder de audio, las voces personalizadas y la síntesis de voz en streaming.

La relevancia de este lanzamiento radica en su enfoque full-duplex nativo: no hay turnos rígidos ni VAD externo, sino que el propio modelo decide cuándo intervenir y procesa audio de entrada y salida de forma simultánea. Está licenciado bajo Apache 2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-a-audio (cerebro DuplexJev-27B + talker Sophon-TTS-Flash 2B) |
| Parametros totales | 26.895.998.464 (~29B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16, F16 (proyectores) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Sophon-Realtime v2 se compone de dos modelos acoplados. El cerebro, DuplexJev-27B, integra un encoder de audio heredado de Qwen3-ASR (identificador `qwen3a` en llama.cpp) junto con un proyector propio que apila frames de dos en dos, aplica RMSNorm, un MLP SwiGLU, otra RMSNorm y una capa lineal, sin tokens de inicio ni fin de audio. Este proyector es distinto del de Qwen3-ASR y requiere el parche incluido. El talker, Sophon-TTS-Flash r15 (2B), genera la voz y dispone de voces integradas mediante filas de códec `<|spk_NAME|>`, sin encoder de hablante.

El parche `llama.cpp-sophon.patch` añade tres capacidades: el oído de DuplexJev (proyector personalizado ejecutado por `mtmd`), soporte para voces personalizadas del talker (seleccionables con `QWEN3TTS_SPEAKER`) y decodificación de voz en streaming. El decodificador de audio del talker originalmente operaba en ventanas de 72 frames (5,8 s), lo que retrasaba el primer sonido; al ser causal, el grafo se reconstruye para el número real de frames, emitiendo audio tras `QWEN3TTS_DYN_FIRST` frames y luego cada `QWEN3TTS_DYN_STEP` frames. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversación de voz full-duplex: escucha y habla simultáneamente, decide cuándo intervenir y acepta interrupciones (barge-in).
- Razonamiento durante el habla: el modelo piensa mientras emite audio, sin esperar a terminar el turno.
- Entrada de audio directa sin transcripción intermedia (audio-to-audio).
- Salida de voz sintetizada en streaming con baja latencia por frame.
- Selección de voz entre varias integradas (por ejemplo, `chelsie`) mediante `QWEN3TTS_SPEAKER`.
- Soporte de modo sin razonamiento explícito (`enable_thinking: false`) para respuestas directas.
- Interfaz compatible con OpenAI (`/v1/chat/completions` con `input_audio`) y endpoint TTS (`/tts`).
- Multilingüe en inglés y chino.
- Cancelación de eco integrada (`aec.py`) para uso con micrófono y altavoces.

## Casos de uso

- Agentes de voz en atención al cliente: el motor full-duplex gestiona conversaciones multi-turno con interrupciones naturales, sin depender de VAD externo ni de pipelines STT+TTS separados.
- Asistentes telefónicos o de call center: al procesar audio directamente y decidir cuándo hablar, reduce la latencia percibida frente a arquitecturas en cascada.
- Pruebas automatizadas de voz: el script `sim.py` permite inyectar speech grabado a velocidad real y medir respuestas, útil para benchmarking y regresión de agentes conversacionales.
- Asistentes embebidos en local: con cuantización Q4_K_M y el talker BF16 ocupa unos 36 GB, lo que permite desplegarlo en estaciones de trabajo con GPU de 48 GB o en Mac con memoria unificada amplia.
- Investigación en interacción full-duplex: sirve como banco de pruebas para estudiar turn-taking, barge-in y razonamiento concurrente con la síntesis.
- Aplicaciones de accesibilidad: conversación por voz manos libres con cancelación de eco para usuarios con movilidad reducida.
- Prototipos de agentes con tool calling sobre voz: los dos servidores son `llama-server` estándar, por lo que pueden integrarse con clientes existentes que hablen la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria total: unos 36 GB con cerebro Q4_K_M y talker BF16 (dos procesos: 28 GB + 8 GB). Con cerebro Q8_0, unos 12 GB adicionales.
- GPU probada: NVIDIA H100 80 GB (CUDA 13, Linux), con 33 GB de memoria GPU en uso.
- Alternativa probada: AWS EC2 `mac2-m1ultra` (M1 Ultra, 128 GB, macOS 26.7, Metal).
- Cabe en GPU de consumo de gama alta solo con cuantizaciones reducidas y reparto entre VRAM y RAM; no se especifican modelos concretos.
- Despliegue: llama.cpp en el commit `4f9c6e7` (2026-12-08) con el parche `llama.cpp-sophon.patch`, dos procesos `llama-server` (puertos 8091 y 8092) más el motor Python (`engine.py`).
- Python 3.10+, transformers 5 recomendado (4.5x funciona con jinja2 >= 3.1).
- Latencia y throughput: no se proporcionan cifras concretas; el arranque de los servidores tarda unos 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime v2 29B | ~29B (27B + 2B) | no disponible | audio-a-audio full-duplex | Apache 2.0 | GGUF, vLLM, MLX |
| Qwen3-ASR | no disponible | no disponible | audio-a-texto | no disponible | llama.cpp (`qwen3a`) |
| Sophon-TTS-Flash r15 | 2B | no disponible | texto-a-voz | no disponible | GGUF |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado de castellano.
- Requiere un parche específico de llama.cpp en un commit concreto; no funciona con versiones estándar sin aplicar el parche.
- El consumo de memoria es elevado (~36 GB mínimo), lo que limita su uso en GPU de consumo.
- No se han publicado datos de benchmarks, por lo que el rendimiento real frente a alternativas no está verificado de forma independiente.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se documentan mitigaciones específicas.
- No se detalla la composición del dataset de entrenamiento ni posibles sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes base (encoder Qwen3-ASR y talker) antes de producción.
- El repositorio no registra descargas ni interacciones, lo que sugiere un ecosistema aún sin validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Modelo base (vLLM): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Versión MLX para Mac: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Código: https://github.com/adventists-ai/sophon-realtime
- llama.cpp: https://github.com/ggml-org/llama.cpp
