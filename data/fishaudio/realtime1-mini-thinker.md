# fishaudio/realtime1-mini-thinker

## Resumen

Fish Audio Realtime1-Mini-Thinker es un modelo de lenguaje de audio (speech-in, text-out) de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por Fish Audio. Es el componente de razonamiento que hay detras de Realtime1-Mini, el agente de voz full-duplex en tiempo real de la compania, y esta disenado para escuchar audio crudo del interlocutor a traves de un codificador de audio causal en streaming, razonar en un bloque explicito de pensamiento y emitir una respuesta hablada o una llamada a herramienta estructurada.

El modelo parte de Qwen3.5-35B-A3B para el backbone de lenguaje y de Qwen3-Omni-30B-A3B-Captioner para el codificador de audio, al que convierte en causal con ventana deslizante de 255 tokens (unos 20 segundos) sobre tramas log-mel de 16 kHz. La arquitectura hibrida combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa, 256 expertos enrutados con top-8 y un experto compartido, y una ventana de contexto de 262.144 tokens. Su relevancia actual radica en que ofrece pesos abiertos para un caso de uso historicamente cerrado: agentes de voz full-duplex con deteccion de turno, razonamiento y tool calling integrados en un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE transformer + audio encoder causal (clase `fish_omni` / `FishOmniModel`) |
| Parametros totales | 36.169.431.552 (~36,2 B) |
| Parametros activos | ~3 B por token (256 expertos enrutados top-8 + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | `fish-audio-community-license-1.1` (categoria `other`) |
| Formato de pesos | safetensors (`bfloat16`) |

Especificaciones adicionales del backbone de lenguaje: 40 capas, `hidden_size=2048`, `vocab_size=252.288`. Codificador de audio: 32 capas, `d_model=1280`, 20 cabezas, FFN de 5.120, GELU, RoPE con `rope_base=10000` hasta 32.000 posiciones. Proyector MLP de dos capas (1280 -> 2048). Cabeza MTP de 1 capa para decodificacion especulativa de 3 tokens.

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer hibrido con un patron de capas de `10 x [3 capas Gated DeltaNet de atencion lineal + 1 capa de atencion completa con puerta]`. Solo 10 de las 40 capas acumulan KV cache, lo que reduce el coste de memoria en conversaciones largas. La atencion completa usa 16 cabezas Q y 2 cabezas KV (GQA), `head_dim=256`, QK-norm y RoPE parcial (0,25, `rope_theta=1e7`). El bloque MoE tiene 256 expertos enrutados con top-8 (`moe_intermediate_size=512`) mas un experto compartido con puerta en cada capa. Incluye una cabeza Multi-Token Prediction de una capa que permite redactar 3 tokens especulativos.

El frontend de audio recibe 16 kHz con 128 bins log-mel (`n_fft=400`, `win_length=400`, `hop_length=160`, `pad_multiple=640`, `mel_center=false`), pasa por tres convoluciones 2D con stride 2 (`downsample_hidden_size=480`) sobre bloques de 1 segundo y produce unos 13 tokens de audio por segundo (~780 tokens/minuto). El codificador causal, derivado de Qwen3-Omni-30B-A3B-Captioner, aplica una ventana deslizante solo-pasado `[255, 0]` (~20 s) y cada bloque de 1 segundo se codifica una unica vez sin revisiones posteriores. El modelo no tiene decodificador de audio (`audio_decoder_config: null`): entra voz y sale texto o llamada a herramienta.

El entrenamiento se estructuro en cuatro fases: (1) conversion del codificador bidireccional a causal y alineacion con el Thinker congelado (primero solo proyector, luego codificador + proyector, quedando el cuerpo del codificador congelado en adelante); (2) mid-training audio-texto sobre secuencias mixtas; (3) SFT en dos etapas, primero reanclando el razonamiento en prompts de audio y despues entrenando comportamiento de agente telefonico multi-turno (tool calling, confirmacion de identificadores, recuperacion de errores, respuestas concisas tras interrupcion); y (4) RL con GRPO sin penalizacion KL en tres etapas (comprension de audio, dialogo y agente) sobre llamadas simuladas ruidosas a 8 kHz con interlocutores que interrumpen, optimizando conjuntamente resultado de la tarea, restricciones de estilo hablado y presupuesto de pensamiento por turno.

## Capacidades

- Razonamiento de audio directo: procesa voz cruda sin transcripcion ASR intermedia y razona en un bloque de pensamiento antes de responder; los turnos previos del asistente eliminan sus bloques de pensamiento para mantener compactas las llamadas largas.
- Generacion de texto y razonamiento: hereda las capacidades de Qwen3.5-35B-A3B, con contexto de 262.144 tokens.
- Tool calling / function calling: emite bloques `<tool_call>` estructurados como alternativa a la respuesta hablada.
- Comportamiento de agente multi-turno: entrenado especificamente para llamadas telefonicas con confirmacion de identificadores, recuperacion de errores y respuestas concisas tras interrupciones.
- Full-duplex en streaming: el codificador causal procesa bloques de audio de 1 segundo segun llegan; combinado con Fish Audio ATD (deteccion de turno en 320 ms) y un motor TTS en streaming forma un agente compatible con OpenAI Realtime.
- Decodificacion especulativa integrada mediante cabeza MTP de 3 tokens.
- Multilingue limitado a ingles y chino.
- Sin capacidades de vision ni de generacion de audio (no hay decodificador de audio).

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo escucha audio crudo a 8-16 kHz, razona y emite respuestas habladas o tool calls; su SFT especifico en llamadas multi-turno con interrupciones y su contexto de 262.144 tokens lo hacen adecuado para gestionar conversaciones largas con identificacion de cliente y recuperacion de errores.
- Agentes de voz full-duplex en tiempo real: combinado con Fish Audio ATD para deteccion de turno en 320 ms y un TTS en streaming, permite construir agentes compatibles con la API OpenAI Realtime con pesos abiertos.
- Automatizacion de tareas con tool calling por voz: el modelo puede invocar funciones estructuradas (reservas, consultas de estado, transferencias) directamente desde la peticion hablada sin pipeline ASR + LLM separado.
- Analisis de llamadas y calidad: el bloque de razonamiento explicito permite auditar por que el agente tomo una decision, util para revision de cumplimiento en entornos regulados.
- Asistentes de voz para sectores con ruido (telecomunicaciones, campo): el RL se hizo sobre llamadas simuladas a 8 kHz con ruido e interrupciones, y el modelo reporta 95,3 en la dimension de telecomunicaciones de tau-Voice 2.0.
- Comprension de audio y clasificacion de contenido hablado: con 84,3 en MMSU y 72,0 en MMAR, sirve para tareas de comprension de audio que requieran razonamiento sobre lo escuchado, no solo transcripcion.
- Despliegue en produccion con contexto largo: la arquitectura hibrida con KV cache en solo 10 de 40 capas reduce el coste de memoria en sesiones prolongadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion oficial de Artificial Analysis Speech-to-Speech v2.1 sobre el endpoint completo de Fish Audio, que combina Realtime1-Mini-Thinker, Fish Audio ATD y TTS en streaming; los datos de otros sistemas no estaban completos en la informacion disponible):

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Speech-to-Speech v2.1 (S2S Index) | 84,9 |
| Big Bench Audio | 99,7 |
| tau-Voice 2.0 | 80,7 |
| tau-Voice 2.0 (telecom) | 95,3 |
| MMSU | 84,3 |
| MMAR | 72,0 |

La model card afirma que el modelo lidera entre modelos abiertos de tamano similar o menor en MMSU y MMAR. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de texto puro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 36,2 B de parametros en `bfloat16` los pesos ocupan unos 72 GB, por lo que la inferencia en precision nativa requiere al menos 80 GB de VRAM (o reparto entre varias GPU). No se documentan cuantizaciones oficiales; en GGUF de 4 bits el peso rondaria los 18-20 GB, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: para `bfloat16` completo, A100 80 GB, H100 80 GB o H200; en configuraciones multi-GPU, 2 x A100 40 GB o 2 x RTX 4090 24 GB con tensor parallelism.
- GPU de consumo: no cabe en una RTX 4090 en `bfloat16`; solo seria viable en consumer GPU con cuantizacion agresiva, no publicada oficialmente.
- Opciones de despliegue: no se especifican en la model card. El formato safetensors y la clase `FishOmniModel` apuntan a despliegue con la libreria de Fish Audio o frameworks compatibles con transformers; la integracion en produccion se hace a traves del stack de agente de Fish Audio (ATD + TTS en streaming). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Como referencia del stack, la deteccion de turno de ATD es de 320 ms y la decodificacion especulativa MTP redacta 3 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish Audio Realtime1-Mini-Thinker | 36,2 B totales / 3 B activos | 262.144 | Audio-in/text-out, agente de voz full-duplex | fish-audio-community-license-1.1 | Pesos abiertos en Hugging Face |
| Qwen3-Omni-30B-A3B-Captioner | 30 B A3B | No disponible | Audio-language bidirectional, captioning | No disponible | Pesos abiertos en Hugging Face |
| Qwen3.5-35B-A3B | 35 B A3B | No disponible | LLM MoE de texto | No disponible | Pesos abiertos en Hugging Face |

Frente a sus dos modelos base, la diferencia clave es la conversion a causal en streaming del codificador de audio y el entrenamiento especifico de agente telefonico (SFT + GRPO con interrupciones); Qwen3-Omni-Captioner usa un codificador bidireccional orientado a descripcion de audio, no a conversacion en tiempo real. No se dispone de comparativas publicadas frente a otros modelos de voz full-duplex de pesos abiertos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: `fish-audio-community-license-1.1` (categoria `other`); es necesario revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no estan detalladas en la informacion disponible.
- Alucinacion: como modelo de razonamiento sobre audio crudo sin transcripcion intermedia, los errores de percepcion pueden propagarse al razonamiento y a las tool calls; no se publican tasas de error.
- Codificador de audio congelado tras la alineacion: la calidad de percepcion queda limitada por el codificador derivado de Qwen3-Omni-Captioner y su ventana deslizante de ~20 segundos.
- Sin decodificador de audio: no genera voz por si mismo; requiere un motor TTS externo en streaming para completar el agente.
- Entrenamiento orientado a llamadas telefonicas a 8 kHz: el comportamiento puede no generalizar igual de bien a audio de alta fidelidad u otros dominios acusticos.
- Cuantizaciones no oficiales: no se publican versiones cuantizadas, lo que dificulta el despliegue en hardware de consumo.
- Datos de despliegue incompletos: no hay documentacion publicada sobre throughput, latencia por turno ni frameworks de inferencia soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Fish Audio: https://fish.audio
- Live Agents: https://fish.audio/agents
- Companion Turn Detector (ATD): https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Fish Audio Drama 3 (TTS): https://huggingface.co/fishaudio/drama-3
- Fish Audio S2-Pro (TTS): https://huggingface.co/fishaudio/s2-pro
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base del codificador de audio: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Captioner
