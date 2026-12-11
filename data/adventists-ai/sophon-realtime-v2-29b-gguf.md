# adventists-ai/Sophon-Realtime-v2-29B-GGUF

## Resumen

Sophon-Realtime-v2-29B-GGUF es la versión cuantizada en formato GGUF para llama.cpp de Sophon-Realtime v2, un asistente de voz full-duplex desarrollado por adventists-ai. A diferencia de los pipelines clásicos de voz (ASR → LLM → TTS), este modelo recibe audio directamente y decide por sí mismo cuándo hablar, pudiendo ser interrumpido y razonando mientras emite la respuesta. La arquitectura combina un cerebro de 27B parámetros (que actúa como juez de turno, razonador y hablante) con un talker de 2B que le da voz, sumando 26.895.998.464 parámetros totales.

La relevancia de esta ficha radica en que es la variante GGUF del modelo principal, lo que permite ejecutarlo con llama.cpp en lugar de requerir vLLM. El paquete incluye los pesos cuantizados (Q4_K_M y Q8_0), el codificador de audio y proyector (mmproj), el modelo TTS, un parche para llama.cpp, y un motor en Python que gestiona el turn-taking, el pensamiento durante el habla y el barge-in (interrupción del usuario).

El modelo soporta 14 idiomas según la model card (en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue), aunque el campo de idiomas de Hugging Face solo lista en y zh. Se distribuye bajo licencia Apache 2.0 y está pensado para agentes de voz en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech; cerebro DuplexJev-27B (juez de turno, razonador y hablante) + talker Sophon-TTS-Flash (2B) con codificador de audio Qwen3-ASR |
| Parámetros totales | 26.895.998.464 (dato real de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q8_0 (cerebro y talker); F16 y BF16 en componentes auxiliares (mmproj, TTS) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue (según model card); el campo de idiomas de HF lista en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un sistema full-duplex de audio a audio. El componente principal, DuplexJev-27B, integra tres funciones en un único peso de 27B: juez de turno (decide cuándo intervenir), pensador (razonamiento) y hablante. Un segundo modelo, Sophon-TTS-Flash (2B, r15, las voces de v2), actúa como talker y genera la voz. La entrada de audio pasa por un codificador basado en Qwen3-ASR (tipo `qwen3a`, ya presente en llama.cpp) junto con un proyector propio de DuplexJev que transforma los frames de audio en embeddings consumibles por el cerebro. El talker incorpora además un codificador de hablante en su mmproj, lo que habilita la clonación de voz.

El motor se ejecuta sobre dos procesos estándar de `llama-server` (con un parche incluido, `llama.cpp-sophon.patch`) y un script Python que orquesta el turn-taking, el pensamiento durante el habla y la interrupción. El parche añade a llama.cpp el "oído" de DuplexJev. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el razonamiento concurrente con la emisión de voz y la capacidad de barge-in sin un paso previo de transcripción.

## Capacidades

- Conversación de voz full-duplex: escucha y habla de forma simultánea, decide cuándo intervenir y puede ser interrumpido a mitad de respuesta.
- Razonamiento durante el habla ("thinking while speaking"): el cerebro razona mientras el talker emite audio.
- Audio a audio directo: no hay paso intermedio de speech-to-text; el audio entra directamente al modelo.
- Entrada de texto mezclada con voz: mientras se ejecuta `live.py` se puede escribir un mensaje que se responde por voz y permanece en la conversación.
- Clonación de voz: con una grabación de 3-12 s de un único hablante (`--voice my_voice.wav`), el talker reproduce esa voz.
- Multilingüe: 14 idiomas declarados en la model card.
- Servidores independientes: el cerebro expone una API compatible con OpenAI (`/v1/chat/completions` con `input_audio`) y el talker un endpoint `/tts` que devuelve PCM en streaming con `stream=true`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-step: no disponible en la información proporcionada.

## Casos de uso

- Agentes de voz en tiempo real: el modelo gestiona la conversación sin transcripción intermedia, decide cuándo hablar y admite interrupciones, lo que encaja en asistentes telefónicos o de atención al cliente donde la latencia y la naturalidad del turn-taking son críticas.
- Atención al cliente automatizada: al poder ser interrumpido y mantener el contexto de la conversación (incluyendo entradas de texto mezcladas con voz), resulta adecuado para soporte multi-turno por voz.
- Asistentes personales con clonación de voz: la función `--voice` permite que el asistente hable con la voz del propio usuario, útil en aplicaciones de accesibilidad o asistentes domésticos.
- Pruebas y evaluación de sistemas de voz: el script `sim.py` permite inyectar audio grabado a velocidad real y simular interrupciones (`wait_audio:2.5`), lo que sirve para benchmarks reproducibles de turn-taking y barge-in.
- Despliegue en hardware de consumo o Apple Silicon: al ser GGUF y estar probado en un M1 Ultra de 128 GB con Metal, permite montar un agente de voz local sin GPU de datacenter.
- Integración en pipelines existentes: los dos `llama-server` exponen APIs estándar (compatible OpenAI para el cerebro, `/tts` para el talker), de modo que otros clientes pueden consumirlos sin usar el motor Python.
- Prototipado de interfaces conversacionales multimodales: la mezcla de texto y voz en la misma sesión facilita construir demos donde el usuario alterna escritura y habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: aproximadamente 36 GB con el cerebro Q4_K_M y el talker BF16 (dos procesos: 28 GB + 8 GB). Con el cerebro Q8_0, unos 12 GB más.
- VRAM en GPU: 33 GB de memoria GPU en uso en el caso probado con H100.
- GPU probadas: NVIDIA H100 80 GB (CUDA 13, Linux). También probado en AWS EC2 `mac2-m1ultra` (M1 Ultra, 128 GB, macOS 26.7, Metal).
- GPU de consumo: no se documenta explícitamente compatibilidad con GPUs consumer; el requisito de ~36 GB de memoria total y 33 GB de VRAM en el caso probado excede la VRAM de una RTX 4090 (24 GB) para la configuración por defecto. El parámetro `NGL=` de `serve.sh` permite regular las capas en GPU.
- Opciones de despliegue: llama.cpp en el commit `4f9c6e7` (2026-12-08) con `patches/llama.cpp-sophon.patch`; dos procesos `llama-server` orquestados por `serve.sh` y `engine.py`. También existe una versión MLX para Mac y una versión principal para vLLM en una GPU.
- Latencia y throughput: no disponibles. El arranque de los servidores imprime "is ready" tras unos 30 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio autor publica variantes del mismo modelo para otros runtimes (vLLM y MLX), que comparten arquitectura y parámetros pero difieren en formato y backend de despliegue.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sophon-Realtime-v2-29B-GGUF | 26.895.998.464 | no disponible | apache-2.0 | GGUF |
| Sophon-Realtime-v2-29B (vLLM) | no disponible | no disponible | apache-2.0 | safetensors |
| Sophon-Realtime-v2-29B-MLX | no disponible | no disponible | apache-2.0 | MLX |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta de forma específica; al tratarse de un modelo generativo de voz, existe riesgo inherente de respuestas incorrectas o inventadas.
- Idiomas: la model card declara 14 idiomas, pero el campo de idiomas de Hugging Face solo lista en y zh; conviene validar el rendimiento en el resto antes de usarlos en producción.
- Licencia: Apache 2.0 permite uso comercial, pero la clonación de voz debe limitarse a la propia voz o a voces con permiso explícito, tal como advierte el autor.
- Dependencia de un parche: requiere llama.cpp en el commit exacto `4f9c6e7` más `llama.cpp-sophon.patch`; otras versiones pueden no funcionar.
- Requisitos de memoria elevados: ~36 GB en la configuración por defecto, lo que limita el despliegue en GPUs de consumo sin ajustar `NGL` o usar cuantizaciones menores.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas.
- Sin datos de benchmarks: no hay métricas publicadas de calidad, latencia ni throughput en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Versión MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Código: https://github.com/adventists-ai/sophon-realtime
- Paper 1: https://arxiv.org/abs/2612.12517
- Paper 2: https://arxiv.org/abs/2612.14317
