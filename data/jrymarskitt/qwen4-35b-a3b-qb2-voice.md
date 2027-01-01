# jrymarskiTT/qwen4-35b-a3b-qb2-voice

## Resumen
`jrymarskiTT/qwen4-35b-a3b-qb2-voice` es un paquete de despliegue (bundle) para Tenstorrent QuietBox 2 que empaqueta el modelo Qwen4-35B-A3B junto con dos modelos de voz: Whisper distil-large-v3 (reconocimiento de voz) y Qwen3-TTS 0.6B (síntesis de voz). El objetivo es levantar en un único servidor compatible con la API de OpenAI un asistente de voz completo (micrófono USB, transcripción, LLM, respuesta hablada) que además expone tool calling y visión para que agentes de programación pueda usarlo simultáneamente.

El bundle incluye el motor de inferencia `qwen4_regen` (engine `11ba6f5`) y scripts de arranque (`start.sh`, `start.sh --voice`, `start.sh --stop`) que configuran Hermes Agent v1.0.8 y, opcionalmente, delegan trabajo pesado a Claude Code. Todo salvo Claude Code se ejecuta sobre las cuatro tarjetas Blackhole de la QuietBox 2.

El modelo base declarado es `Qwen/Qwen4-35B-A3B`, pero el repositorio en HuGuin Face contiene únicamente metadatos y scripts de despliegue (tamaño del repo: 0.0 GB; los pesos son de descarga aparte, aproximadamente 47 GB). Es un proyecto experimental, sin soporte garantizado, orientado específicamente al hardware Tenstorrent QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; presumiblemente MoE por la nomenclatura A3B, no confirmado en la información) |
| Parametros totales | 35B en el nombre del modelo (no disponible como dato verificado) |
| Parametros activos | 3B en el nombre del modelo (no disponible como dato verificado) |
| Longitud de contexto | 1M (según la model card: "8 users, 1M context, MTP 3") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés únicamente (según límites conocidos: Whisper distil-large-v3 y las voces de Qwen3-TTS son en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (descarga de aproximadamente 47 GB de pesos no incluidos en el repo; el bundle son 18 MB de scripts y código) |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna del modelo Qwen4-35B-A3B ni sus datos de entrenamiento. Sí documenta el reparto de ejecución del bundle: Qwen4-35B-A3B (texto, visión, herramientas, 8 usuarios, contexto de 1M, MTP 3) corre íntegramente en las 4 tarjetas Blackhole; el encoder de Whisper se ejecuta en las 4 tarjetas, mientras que los matmuls del decoder de Whisper corren en las tarjetas y la atención, las normalizaciones y la elección de token se hacen en la CPU del host; el talker y el code predictor de Qwen3-TTS ejecutan matmuls en las tarjetas y atención, normalizaciones y muestreo en CPU (aproximadamente 42 ms por cada 80 ms de audio). El prompt builder de TTS, el códec de audio, el micrófono y la reproducción corren en la CPU del host.

El motor de inferencia es un "regen engine" de Qwen4 (fuente en `extra_code/qwen4_regen`, que construye `bin/tt-lab`). El bundle se instala y gestiona con `tt-model-manager` v6 y `tt-model-cache`. No se información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas adicionales del modelo base.

## Capacidades
- Generación de texto, visión (pipeline `image-text-to-text`) y tool calling en un mismo servidor compatible con OpenAI en `http://127.0.0.1:20000/v1`.
- Reconocimiento de voz mediante Whisper distil-large-v3 integrado en el endpoint de habla.
- Síntesis de voz mediante Qwen3-TTS 0.6B integrada en el mismo servidor.
- Conversación por voz con interrupción: se puede hablar encima de la respuesta para cortarla.
- Agente de voz "Hermes Agent" v1.0.8 que delega tareas mayores a Claude Code (`agent/claude-task.sh`): código, instalaciones y carpetas concretas.
- Supervisión de progreso de Claude Code mediante archivos del agente (`agent/claude-watch.sh`).
- Envío de mensajes con confirmación oral: el mensaje se lee primero y solo se envía tras un "sí"; la opción "draft" lo escribe en `agent/drafts/`.
- Ejecución de un servidor único con 8 usuarios simultáneos en texto y agentes, más una conversación de voz a la vez.
- Contexto de hasta 1M tokens y MTP 3 en el modelo de lenguaje.
- Construcción de páginas web sin Claude Code instalado (salida en `agent/site/index.html`).

## Casos de uso
- Asistente de voz local para desarrollo: un desarrollador habla con Hermes Agent a través de un micrófono USB; el sistema transcribe con Whisper, responde con Qwen4 y, si la tarea es grande, la delega a Claude Code. Es adecuado porque toda la pila (ASR, LLM y TTS) corre localmente en las cuatro tarjetas, sin enviar voz a servicios externos.
- Programación asistida por voz en la mesa de trabajo: `bash start.sh` permite pedir cambios de código o instalaciones hablando; el agente lee el mensaje antes de enviarlo y espera confirmación, lo que reduce errores por reconocimiento impreciso.
- Atención al cliente con varios usuarios de texto y un operador voz simultáneos: el servidor OpenAI-compatible admite 8 usuarios de texto junto a una conversación de voz; útil en pruebas de capacidad donde el texto y la voz comparten un mismo endpoint.
- Evaluación de pipelines de agentes con llamadas a herramientas: el endpoint expone tool calling; `tt model check` (sin `--no-tools`) ofrece una herramienta al modelo y avisa si una pregunta trivial no la invoca, lo que sirve para auditar el comportamiento agéntico.
- Generación de documentación o páginas web a partir de dictado: sin Claude Code, Hermes sigue conversando y escribiendo `agent/site/index.html`, por lo que se puede dictar contenido y obtener una web estática.
- Demostración de inferencia multimodal sobre hardware Tenstorrent: el bundle muestra el reparto de cargas entre chips Blackhole y CPU del host (matmuls en chip, atención y muestreo en CPU), útil para estudiar cuellos de botella en inferencia de voz y visión en aceleradores específicos.
- Pruebas de resistencia en producción experimental: la model card documenta 40 minutos con cuatro agentes de código y voz, con 80 de 80 ejecuciones de agente pasando sus tests y 200 turnos de voz sin errores de servidor; es un escenario replicable para validar estabilidad con `start.sh --stop` limpiando todo lo arrancado.

## Benchmarks y rendimiento

No se han publicado resultados académicos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones propias en una QuietBox 2:

| Aspecto | Resultado |
|---|---|
| Fin del habla a primer sonido, `--voice` | 0,9-1,2 s (10 preguntas grabadas, servidor en reposo) |
| Fin del habla a primer sonido, Hermes | 2-3 s en la mayoría de turnos; aproximadamente 8 s cuando lee la potencia de los chips (una ejecución, micrófono virtual) |
| Generación de texto, 1 usuario / 8 usuarios | 281 / 903 tokens por segundo |
| Potencia de la placa generando | 692-700 W (ambas tarjetas; no incluye el host) |
| Resistencia: 40 min con cuatro agentes de código y voz | 80 de 80 ejecuciones de agente pasaron sus tests; 200 turnos de voz; ningún error de servidor |
| Qwen3-TTS: coste de CPU | aproximadamente 42 ms por cada 80 ms de audio |
| Guarda de TTS ante sonidos mantenidos | cuesta aproximadamente 0,2 s antes del primer sonido |

## Requisitos de hardware
- Hardware objetivo: Tenstorrent QuietBox 2 con cuatro chips Blackhole; no está pensado para GPU convencionales.
- Memoria y almacenamiento: aproximadamente 47 GB de pesos descargados aparte del bundle de 18 MB; más un entorno Python de voz de unos 2 GB que se instala en el primer arranque.
- Consumo: 692-700 W en ambas tarjetas durante la generación, sin contar el host.
- Tiempos de arranque: el primer arranque instala dependencias y tarda varios minutos; los siguientes levantan el servidor en 1-2 minutos.
- No hay información sobre VRAM ni sobre GPUs de consumo (RTX 4090, A100, H100) para este bundle, ya que su despliegue es específico de Tenstorrent.
- Despliegue: `tt model pull jrymarskiTT/qwen4-35b-a3b-qb2-voice` (18 MB de bundle más unos 47 GB de pesos), `tt serve ... --port 20000`, o `hf download ...`. El servidor es OpenAI-compatible en `http://127.0.0.1:20000/v1`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este bundle concreto; la etiqueta `vllm` aparece en los tags, pero la información disponible no detalla su uso.
- Latencia y throughput: ver la tabla de la sección anterior (281 tokens/s con 1 usuario, 903 tokens/s con 8 usuarios; 0,9-1,2 s hasta el primer sonido con `--voice`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrymarskiTT/qwen4-35b-a3b-qb2-voice | 35B totales (3B activos según el nombre; no verificado) | 1M | 281/903 tok/s (1/8 usuarios); 0,9-1,2 s hasta primer sonido | Apache 2.0 | Hugging Face, bundle para QuietBox 2 |
| moconnor/qwen4-35b-a3b-qb2-regen | 35B (base Qwen4-35B-A3B) | 1M (herencia del bundle) | no disponible | no disponible | Hugging Face; es la base sin voz de la que deriva este bundle |
| Qwen/Qwen4-35B-A3B | 35B (3B activos según el nombre) | no disponible | no disponible | no disponible | Hugging Face; modelo base de referencia |

No hay datos de benchmarks publicados para comparar el rendimiento frente a modelos de la misma categoría.

## Limitaciones y advertencias
- Solo inglés: tanto Whisper distil-large-v3 como las voces de Qwen3-TTS son modelos en inglés, por lo que el asistente de voz no funciona en castellano ni en otros idiomas.
- El reconocimiento de voz confunde algunos nombres propios (la model card cita "Claude" transcrito como "cloud"); hay que pronunciarlos con claridad.
- Una sola conversación de voz a la vez; los usuarios de texto y los agentes pueden ejecutarse en paralelo, pero no así várias sesiones de voz.
- Qwen3-TTS a veces mantiene un sonido durante varios segundos; una guarda lo detecta y redibuja o corta la frase, con un coste de aproximadamente 0,2 s antes del primer sonido.
- Partes de los modelos de voz (atención, muestreo y códec de audio) todavía corren en la CPU del host, lo que limita la escalabilidad y añade latencia.
- Proyecto experimental, como el propio `tt-model-manager` v6: sin soporte ni garantías.
- Solo probado en una QuietBox 2, tanto desde carpeta limpia como instalado con `tt model pull` desde este repositorio.
- Dependencia externa de Claude Code para delegar tareas grandes: hay que instalarlo y autenticarse (`claude` una vez); sin él, Hermes sigue funcionando pero solo conversa y genera páginas web estáticas.
- Claude Code nunca debe tocar el firmware de la placa ni los chips que sirven el modelo (advertencia explícita de la model card).
- Licencia Apache 2.0 para el bundle; no se detallan restricciones específicas para los pesos de Qwen4-35B-A3B, Whisper o Qwen3-TTS en la información disponible.
- Riesgo de alucinación inherente al modelo de lenguaje: no se documenta evaluación específica de fiabilidad.
- La etiqueta `vllm` aparece en los tags del repositorio, pero la documentación describe únicamente el servidor `tt serve`/`tt-lab`; no hay confirmación de soporte vLLM.

## Enlaces
- Hugging Face (bundle): https://huggingface.co/jrymarskiTT/qwen4-35b-a3b-qb2-voice
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bundle de referencia sin voz: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Hermes Agent (NousResearch): https://github.com/NousResearch/hermes-agent
- Documentación de Claude Code: https://code.claude.com/docs/en/setup
- No se han encontrado más enlaces (papers, blogs, demos) en la información disponible.
