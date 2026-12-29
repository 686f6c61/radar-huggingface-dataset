# jrymarskiTT/qwen4-35b-a3b-qb2-voice

## Resumen

El repositorio `jrymarskiTT/qwen4-35b-a3b-qb2-voice` es un *bundle* de despliegue creado por el usuario `jrymarskiTT` que empaqueta el modelo Qwen4-35B-A3B (el motor `regen` de Mark O'Connor, `moconnor/qwen4-35b-a3b-qb2-regen`, commit `11ba6f5`) junto con dos modelos de voz: `distil-whisper/distil-large-v3` para reconocimiento de voz y `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice` para síntesis de voz. El objetivo es ejecutar un asistente conversacional por voz, con visión y *tool calling*, sobre las cuatro chips Tenstorrent Blackhole de una QuietBox 2.

El motor y los modelos de voz se sirven desde un único servidor OpenAI-compatible en `http://127.0.0.1:20000/v1`, de modo que los agentes de código pueden consumirlo por texto mientras el usuario interactúa por voz. El paquete incluye scripts de arranque (`start.sh`, `voice.sh`, `install.sh`) y un agente por voz (Hermes Agent v1.0.8) que delega tareas grandes en Claude Code.

La relevancia es experimental: es un ejemplo de *thin* bundle de despliegue para hardware Tenstorrent con *speech-to-text*, *text-to-speech*, visión y agentes, publicado el 29 de diciembre de 2026. Tiene 0 descargas y 0 likes en el momento de la consulta y su tamaño de repositorio es de 0,0 GB (los pesos se descargan en el primer arranque, unos 47 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el bundle agrega Qwen4-35B-A3B más Whisper distil-large-v3 y Qwen3-TTS-12Hz-0.6B-CustomVoice; la arquitectura interna del motor no se detalla) |
| Parametros totales | 35B (Qwen4-35B-A3B) + 0,6B (Qwen3-TTS) + distil-large-v3 (parámetros no indicados) |
| Parametros activos | 3B (indicado en el nombre del modelo, patrón MoE) |
| Longitud de contexto | 1M tokens (según la sección "What runs where") |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (limitación explícita: "English only") |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (los pesos se descargan en el primer arranque; unos 47 GB) |

## Arquitectura y entrenamiento

El bundle no documenta el entrenamiento de Qwen4-35B-A3B, que se hereda del modelo base `Qwen/Qwen4-35B-A3B`. Este repositorio es un *thin bundle* de despliegue sobre el motor `qwen4 regen` de Mark O'Connor (commit `11ba6f5`) que se amplía con los modelos de voz. La ejecución se reparte de forma explícita entre chips y CPU del *host*:

- Qwen4-35B-A3B (texto, visión y herramientas; 8 usuarios, contexto de 1M, MTP 3) corre en las 4 chips Blackhole.
- El codificador de Whisper corre en las 4 chips; el decodificador ejecuta las *matmuls* en las chips y la atención, las normas y la elección de token en la CPU.
- El *talker* y el *code predictor* de Qwen3-TTS ejecutan *matmuls* en las chips y atención, normas y muestreo en la CPU (aproximadamente 42 ms por cada 80 ms de audio).
- El constructor de *prompts* de TTS, el códec de audio, el micrófono y la reproducción corren en la CPU del *host* (`voice/`).

No se dispone de datos sobre tokens de entrenamiento, composición del *dataset* ni uso de RLHF/DPO. La innovación técnica destacable es la co-localización de texto, visión, herramientas y voz en una QuietBox 2 con un único servidor OpenAI-compatible, junto con el uso de MTP 3 y el soporte de 1M de contexto.

## Capacidades

- Generación de texto con contexto de 1M tokens y soporte de hasta 8 usuarios concurrentes.
- Visión (etiqueta `image-text-to-text` en el pipeline).
- *Tool calling* / *function calling*.
- Agentes y razonamiento en varios pasos: el bundle arranca Hermes Agent v1.0.8 y delega tareas mayores en Claude Code.
- Reconocimiento de voz (*speech-to-text*) con Whisper distil-large-v3, orientado a inglés.
- Síntesis de voz (*text-to-speech*) con Qwen3-TTS-12Hz-0.6B-CustomVoice.
- Conversación por voz manos libres con *barge-in*: el usuario puede interrumpir hablando encima.
- Modo `--mode auto` y `--mode think` en `voice.sh` para preguntas de razonamiento y planificación.
- Endpoint OpenAI-compatible en `http://127.0.0.1:20000/v1` con cualquier API key.
- Notificaciones habladas y confirmaciones verbales ("sí") antes de enviar mensajes.

## Casos de uso

- Asistente de voz para programar en local: `bash start.sh --voice` abre una conversación hablada con Qwen4 en la QuietBox 2; el contexto de 1M tokens permite mantener largas sesiones de planificación sin perder estado. El retardo medido de fin de habla a primer sonido es de 0,9–1,2 s.
- Agentes de código con interfaz de voz: Hermes Agent v1.0.8 recibe las peticiones habladas y delega tareas grandes a Claude Code (`agent/claude-task.sh`), devolviendo la respuesta a la misma sesión de Claude; resulta adecuado porque el servidor es un endpoint OpenAI-compatible con *tool calling*.
- Atención por voz en un puesto de trabajo o laboratorio: con 8 usuarios de texto y una conversación de voz simultánea, el modelo puede atender consultas habladas mientras otros usuarios envían peticiones por API.
- Automatización de documentación y páginas web: Hermes construye páginas web visibles en `http://localhost:8080`; la combinación de visión y generación de texto permite iterar sobre capturas o contenidos existentes.
- Evaluación e investigación de hardware Tenstorrent: el bundle es un caso reproducible para medir *throughput* (281 tokens/s con 1 usuario, 903 tokens/s con 8) y consumo (692–700 W en las dos tarjetas) con modelos de voz y texto.
- Prototipos de agentes multimodales con visión: el pipeline `image-text-to-text` permite experimentar con entrada de imagen y texto junto a la capa de voz, sin montar infraestructura propia.
- Pruebas de *speech-to-text* + TTS en inglés: usar `./voice.sh --wav a.wav b.wav --no-play` para procesar grabaciones y validar el reconocimiento y la síntesis sin micrófono en directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos son los siguientes:

| Medición | Resultado |
|---|---|
| Fin de habla a primer sonido | 0,9–1,2 s (10 preguntas grabadas, servidor inactivo) |
| Generación de texto, 1 usuario / 8 usuarios | 281 / 903 tokens por segundo |
| Potencia de las tarjetas mientras genera | 692–700 W (ambas tarjetas; no incluye el *host*) |
| 40 minutos con cuatro agentes de código y voz | 80 de 80 ejecuciones de agente superaron sus tests, 200 turnos de voz, sin errores del servidor |
| Qwen3-TTS (CPU en atención y muestreo) | ~42 ms por cada 80 ms de audio |

## Requisitos de hardware

- Hardware objetivo: una QuietBox 2 con cuatro chips Tenstorrent Blackhole. No se describen requisitos en GPU convencionales.
- Pesos: aproximadamente 47 GB que se descargan en el primer arranque; el bundle inicial ocupa 22 MB.
- Entorno de voz: instalación Python de unos 2 GB en el primer arranque.
- Potencia: 692–700 W mientras genera (ambas tarjetas, sin contar el *host*).
- No se indica si cabe en GPU de consumo; el diseño está pensado para el hardware Blackhole de la QuietBox 2.
- Despliegue: `tt-model pull` para descargar, `tt-model serve <repo> --port 20000` o `tt serve <repo>` para arrancar, `tt-model check --no-tools` para verificar y `tt-model stop` para detener. También funciona sin `tt-model` con `./install.sh && ./run.sh --port 20000`.
- Clientes: cualquier cliente OpenAI-compatible contra `http://127.0.0.1:20000/v1`.
- Latencia y *throughput*: los valores medidos figuran en la sección de benchmarks; el primer arranque tarda varios minutos y, después, el servidor arranca en 1–2 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Voz | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrymarskiTT/qwen4-35b-a3b-qb2-voice` | 35B (3B activos en MoE) + 0,6B TTS | 1M | Sí (Whisper distil-large-v3 + Qwen3-TTS) | Sí | Apache-2.0 | Hugging Face, 0 descargas |
| `moconnor/qwen4-35b-a3b-qb2-regen` | 35B (3B activos) | 1M | No | Sí | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (base) | 35B (3B activos) | No disponible | No | No disponible | No disponible | Hugging Face |
| `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice` | 0,6B | No disponible | Sí (solo TTS) | No | No disponible | Hugging Face |
| `distil-whisper/distil-large-v3` | No disponible | No disponible | Sí (solo ASR) | No | No disponible | Hugging Face |

La diferencia principal del bundle frente al motor `regen` es la capa de voz (ASR + TTS) y los scripts de arranque. Frente a los modelos individuales de voz, el bundle ofrece la integración con el modelo de lenguaje y la visión en un único servidor.

## Limitaciones y advertencias

- Solo inglés: tanto Whisper distil-large-v3 como las voces de Qwen3-TTS son en inglés.
- El reconocimiento de voz confunde algunos nombres (por ejemplo, "Claude" como "cloud"); conviene pronunciarlos con claridad.
- Solo se admite una conversación de voz a la vez; los usuarios de texto y agentes sí pueden ejecutarse en paralelo.
- Qwen3-TTS a veces mantiene un mismo sonido varios segundos; una guarda la corta o regenera la frase, lo que añade unos 0,2 s antes del primer sonido.
- Partes de los modelos de voz (atención, muestreo y el códec de audio) siguen ejecutándose en la CPU del *host*.
- Carácter experimental: solo se ha probado en una QuietBox 2, desde una carpeta limpia y con `tt-model pull`; no hay soporte ni garantías, igual que el propio tt-model-manager v6.
- Los datos de licencia y rendimiento del modelo base Qwen4-35B-A3B no están disponibles en la información proporcionada; la licencia del bundle es Apache-2.0, pero conviene verificar las licencias de cada componente antes de uso comercial.
- El bundle requiere Claude Code instalado y autenticado para delegar tareas grandes; sin él, Hermes sigue conversando y construyendo páginas web.
- El nivel de *barge-in* viene configurado para un altavoz EMEET OfficeCore Luna (`HERMES_VOICE_PLAYBACK_MIN_TRIGGER=400`); otros altavoces que se filtren al micrófono necesitarán un nivel más alto.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/jrymarskiTT/qwen4-35b-a3b-qb2-voice
- Motor `regen` de Mark O'Connor: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Modelo base texto/visión: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo de ASR: https://huggingface.co/distil-whisper/distil-large-v3
- Agente de voz Hermes Agent: https://github.com/NousResearch/hermes-agent
