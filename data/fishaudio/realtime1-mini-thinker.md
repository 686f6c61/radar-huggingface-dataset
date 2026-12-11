# fishaudio/realtime1-mini-thinker

## Resumen

Fish Audio Realtime1-mini-Thinker es un modelo de razonamiento de voz a texto (speech-in, text-out) de pesos abiertos, desarrollado por Fish Audio, que constituye el nucleo cognitivo de su agente de voz full-duplex Realtime1-mini. El modelo escucha audio crudo del interlocutor a traves de un codificador de audio causal en streaming, razona dentro de un bloque de etiquetas think y emite una respuesta hablable o una llamada a herramienta estructurada. Con 35B parametros totales y 3B activos por token, emplea una arquitectura hibrida Mixture-of-Experts sobre un backbone Qwen3.5-35B-A3B.

La relevancia tecnica del modelo reside en tres decisiones de diseno: un codificador de audio causal con ventana deslizante solo-pasado de 255 tokens (~20 s) que procesa bloques de 1 segundo sin revisar nunca el pasado, un contexto de 262.144 tokens que permite conversaciones telefonicas largas, y una cabeza de prediccion multi-token (MTP) integrada que habilita decodificacion especulativa de 3 tokens. El modelo esta pensado para integrarse en un stack de agente de voz junto a un detector de turno (Fish Audio ATD) y un motor TTS en streaming.

El modelo se publica bajo la licencia comunitaria Fish Audio Community License 1.0, soporta ingles y chino, y esta disenado especificamente para razonamiento sobre audio y llamadas a herramientas en entornos de telefonia con ruido y callers que interrumpen. Su publicacion amplia las capacidades de agentes de voz open-weight mas alla de los modelos de ASR seguidos de LLM, eliminando la transcripcion intermedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE con atencion lineal Gated DeltaNet y atencion completa; encoder de audio causal Transformer |
| Parametros totales | 36.169.431.552 (35B) |
| Parametros activos | 3B por token (256 expertos enrutados, top-8 + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone linguistico, `fish_omni_text`, se inicializa desde Qwen3.5-35B-A3B: 40 capas con `hidden_size=2048` y `vocab_size=252.288`, siguiendo el patron `10 x [3 capas Gated DeltaNet de atencion lineal + 1 capa de atencion completa con puerta]`, de modo que la cache KV solo crece en 10 de las 40 capas. La atencion completa usa 16 cabezas Q, 2 cabezas KV (GQA), `head_dim=256`, QK-norm y RoPE parcial (`0.25`, `rope_theta=1e7`). El bloque MoE contiene 256 expertos enrutados (top-8, `moe_intermediate_size=512`) mas un experto compartido con puerta en cada capa. Se incluye una capa MTP de 1 nivel que redacta 3 tokens especulativos.

El frontend de audio procesa 16 kHz con log-mel de 128 bins (`n_fft=400`, `win_length=400`, `hop_length=160`, `mel_center=false`), pasa por tres convoluciones 2D stride-2 (`downsample_hidden_size=480`) sobre cada bloque de 1 segundo (~13 tokens/s, ~780 tokens/min) y entra en `fish_qwen3_audio_encoder`: 32 capas, `d_model=1280`, 20 cabezas, FFN de 5.120, GELU, RoPE hasta 32.000 posiciones y ventana deslizante solo-pasado `[255, 0]` (~20 s). Un proyector MLP de dos capas (`1280 -> 2048`) alinea los tokens de audio con el espacio de embeddings del modelo de lenguaje. No hay decodificador de audio: la salida es texto o llamada a herramienta.

El entrenamiento se desarrollo en cuatro fases: (1) conversion del encoder bidireccional a causal y alineacion con el Thinker congelado (primero solo proyector, luego encoder + proyector), manteniendo el cuerpo del encoder congelado despues; (2) mid-training audio-texto sobre secuencias mixtas; (3) SFT en dos etapas, re-anclando el razonamiento con etiquetas think sobre prompts de audio y entrenando comportamiento de agente telefonico multi-turno (tool calling, confirmacion de identificadores, recuperacion de errores, respuestas concisas tras interrupcion); y (4) RL con GRPO sin penalizacion KL en tres etapas (comprension de audio, dialogo y agente) sobre llamadas telefonicas simuladas a 8 kHz con ruido e interrupciones.

## Capacidades

- Comprension directa de audio crudo sin transcripcion ASR intermedia, con encoder causal en streaming.
- Razonamiento explicito dentro de etiquetas think antes de emitir respuesta o llamada a herramienta.
- Generacion de texto hablable y bloques de llamada a herramienta (`tool_call`) estructurados.
- Tool calling y function calling en el contexto de agentes de voz.
- Razonamiento multi-paso y comportamiento agentico en dialogos telefonicos (confirmacion de datos, recuperacion de errores).
- Capacidades multilingues limitadas a ingles y chino.
- Gestion de conversaciones largas gracias a contexto de 262.144 tokens y descarte de bloques de pensamiento de turnos anteriores.
- Decodificacion especulativa integrada mediante cabeza MTP de 3 tokens.
- No dispone de salida de audio (sin decodificador); la sintesis se delega a un motor TTS externo.

## Casos de uso

- Agente de voz en atencion al cliente telefonica: el modelo escucha audio en streaming y mantiene conversaciones multi-turno largas gracias a su contexto de 262.144 tokens y al descarte de pensamientos previos, adecuado para gestionar llamadas de soporte con identificacion de cliente y resolucion de incidencias.
- Reservas y gestion de citas por telefono: con tool calling integrado, puede confirmar identificadores, consultar disponibilidad y ejecutar acciones estructuradas mientras mantiene un tono hablable y conciso.
- Triaje y derivacion en call centers: el razonamiento agentico entrenado en llamadas simuladas a 8 kHz con ruido le permite clasificar la intencion del caller y derivar a un humano o a otro flujo.
- Asistente de voz para entornos con interrupciones: el entrenamiento GRPO sobre callers que interrumpen y la deteccion de turno externa (ATD, 320 ms) permiten respuestas breves tras interrupcion.
- Automatizacion de soporte tecnico guiado: combinado con un motor TTS, puede guiar al usuario paso a paso por diagnosticos, invocando herramientas para consultar estado de servicios.
- Investigacion en agentes de voz full-duplex: su encoder causal y su arquitectura open-weight permiten experimentar con pipelines speech-in/text-out sin depender de ASR intermedio.
- Moderacion y analisis de llamadas: puede razonar sobre el contenido de audio y emitir evaluaciones estructuradas mediante tool calls.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluacion oficial de Artificial Analysis sobre el endpoint de produccion completo de Fish Audio (que combina Realtime1-mini-Thinker, Fish Audio ATD y TTS en streaming), no al modelo aislado.

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Speech-to-Speech v2.1 (S2S Index) | 84.9 |
| Big Bench Audio | 99.7 |
| τ-Voice 2.0 | 80.7 |
| τ-Voice 2.0 (telecom) | 95.3 |
| MMSU | 83.0 |
| MMAR | 72.0 |

No se han publicado en la informacion disponible resultados de benchmarks de lenguaje aislados (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 suman aproximadamente 72 GB (tamano del repo), por lo que se requiere al menos una GPU de 80 GB para inferencia completa en precision nativa.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para servir el modelo completo; el modelo base Qwen3.5-35B-A3B sugiere que variantes cuantizadas podrian caber en GPUs consumer de gama alta, pero no se dispone de datos oficiales de cuantizacion para este checkpoint.
- Cabe en GPU consumer: no disponible de forma oficial; con cuantizacion a 4 bits el backbone de 35B podria aproximarse a 20 GB, pero el encoder de audio y el proyector anaden requisitos y no hay confirmacion del autor.
- Opciones de despliegue: no se especifican en la model card; por la clase `FishOmniModel` y el formato safetensors, requeriria un runtime compatible con la arquitectura `fish_omni` (no disponible en vLLM, llama.cpp u Ollama de forma estandar segun la informacion disponible).
- Latencia y throughput: no disponibles; el modelo esta disenado para operar en tiempo real con decodificacion especulativa de 3 tokens y deteccion de turno de 320 ms en el stack completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Fish Audio Realtime1-mini-Thinker | 35B total / 3B activos | 262.144 | Audio entrada, texto salida | Fish Audio Community 1.0 | Encoder causal en streaming, MTP, tool calling |
| Qwen3-Omni-30B-A3B-Captioner | 30B total / 3B activos | no disponible | Audio/texto | no disponible | Modelo base del encoder de audio |
| Qwen3.5-35B-A3B | 35B total / 3B activos | no disponible | Texto | no disponible | Backbone linguistico del modelo |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- No genera audio: requiere un motor TTS externo para producir voz, lo que anade latencia y complejidad al stack.
- El encoder de audio es causal con ventana de ~20 s; no puede revisar audio pasado, lo que puede limitar la comprension de referencias lejanas en la conversacion.
- Riesgo de alucinacion inherente a modelos de lenguaje y de audio; el razonamiento en etiquetas think no garantiza correccion factual.
- Licencia Fish Audio Community 1.0: es una licencia "other" con posibles restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Los benchmarks publicados corresponden al stack completo de produccion, no al modelo aislado, por lo que no reflejan su rendimiento independiente.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en runtimes de inferencia estandar, lo que puede complicar el despliegue.
- El modelo esta optimizado para llamadas telefonicas a 8 kHz con ruido; su rendimiento en audio de alta fidelidad o dominios no telefonicos no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Sitio de Fish Audio: https://fish.audio
- Live Agents: https://fish.audio/agents
- Detector de turno (ATD): https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Motor TTS Drama 3: https://huggingface.co/fishaudio/drama-3
- Motor TTS S2-Pro: https://huggingface.co/fishaudio/s2-pro
- Modelo base linguistico: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base del encoder de audio: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Captioner
