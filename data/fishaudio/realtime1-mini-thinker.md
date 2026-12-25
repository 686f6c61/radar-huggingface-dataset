# fishaudio/realtime1-mini-thinker

## Resumen
Fish Audio Realtime1-Mini-Thinker es el modelo de pesas abiertas (speech-in, text-out) que hay detras de Fish Audio Realtime1-Mini, el agente de voz full-duplex en tiempo real de Fish Audio. Lo desarrolla Fish Audio y esta disenado para escuchar audio crudo del interlocutor a traves de un codificador de audio causal con streaming, razonar dentro de etiquetas think y emitir o bien una respuesta hablable o bien una llamada a herramienta estructurada.

Es un modelo hibrido Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token (35B-A3B), con 40 capas: 30 capas de atencion lineal Gated DeltaNet y 10 capas de atencion completa con gate. Dispone de una ventana de contexto de 262.144 tokens y de un cabezal MTP de 1 capa para decodificacion especulativa de 3 tokens.

Su relevancia ahora radica en que elimina el transcrito ASR intermedio (razona directamente sobre el audio) y se integra con el detector de turno ATD de Fish Audio (320 ms) y un motor TTS en streaming para construir agentes de voz full-duplex compatibles con la API Realtime de OpenAI. El modelo se distribuye con licencia de comunidad fish-audio-community-license-1.1 y soporta ingles y chino.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `fish_omni` / `FishOmniModel` (hibrido MoE; 30 capas Gated DeltaNet linear-attention + 10 capas gated full-attention, 40 capas en total) |
| Parametros totales | 36.169.431.552 (~35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.1 (categoria "other") |
| Formato de pesos | safetensors (`bfloat16`); tamano del repo 144,7 GB |

## Arquitectura y entrenamiento
El frontend de audio consume 16 kHz con 128 bins log-mel (`n_fft=400`, `win_length=400`, `hop_length=160`, `pad_multiple=640`, `mel_center=false`). Tres convoluciones 2D stride-2 (`downsample_hidden_size=480`) procesan bloques de 1 segundo y generan ~13 tokens/s (~780 tokens/min). El codificador de audio causal `fish_qwen3_audio_encoder` deriva de Qwen3-Omni-30B-A3B-Captioner: 32 capas, `d_model=1280`, 20 cabezas, FFN de 5.120 con GELU, RoPE (`rope_base=10000`, hasta 32.000 posiciones) y ventana deslizante solo-pasada `[255, 0]` (~20 s). Un proyector MLP de dos capas (`1280 -> 2048`) inyecta los tokens de audio en el espacio de embeddings del modelo de lenguaje, inicializado desde Qwen3.5-35B-A3B (`hidden_size=2048`, `vocab_size=252.288`).

El backbone combina atencion lineal Gated DeltaNet (16 cabezas key / 32 value, `dim=128`, kernel de convolucion corta 4) con atencion completa (16 cabezas Q, 2 KV con GQA, `head_dim=256`, QK-norm, RoPE parcial `0.25`, `rope_theta=1e7`), de modo que la cache KV solo crece en 10 de las 40 capas. El bloque MoE usa 256 expertos enrutados (top-8, `moe_intermediate_size=512`) y 1 experto compartido con gate tambien de 512 en cada capa. No hay decoder de audio: el modelo es audio-entrada, texto/llamada-a-herramienta-salida.

El entrenamiento consta de cuatro fases: (1) conversion del codificador bidireccional a causal (RoPE, ventana solo-pasada, mel no centrado) y alineacion primero solo con proyector y luego con proyector + codificador frente al Thinker congelado, dejando el cuerpo del codificador congelado en adelante; (2) mid-training audio-texto mezclando secuencias de audio y texto para aprender comprension de audio manteniendo el razonamiento textual; (3) SFT en dos etapas (re-anclar el razonamiento en etiquetas think sobre prompts de audio y despues entrenar comportamiento multi-turno de agente telefonico: tool calling, confirmacion de identificadores, recuperacion de errores y respuestas concisas tras interrupciones); y (4) RL con GRPO sin penalizacion KL en tres fases (comprension de audio, dialogo y comportamiento agentico) sobre llamadas simuladas ruidosas a 8 kHz con interlocutores que interrumpen, optimizando de forma conjunta exito de tarea, restricciones de estilo hablado y presupuesto de razonamiento por turno. Incluye un cabezal MTP de 1 capa para borrador especulativo de 3 tokens.

## Capacidades
- Entrada directa de audio (speech-in) sin transcrito ASR intermedio y salida de texto o llamadas a herramientas.
- Razonamiento explicito dentro de etiquetas think antes de emitir respuesta; los turnos previos del asistente eliminan los bloques think pasados para acotar la longitud de la llamada.
- Llamada a herramientas / function calling estructurado mediante bloques `<tool_call>`.
- Operacion de agente conversacional multi-paso en escenarios telefonicos: confirmacion de identificadores, recuperacion de errores y respuestas breves tras interrupciones.
- Deteccion de turno en streaming (320 ms) cuando se empareja con Fish Audio ATD.
- Capacidades multilingues limitadas a ingles y chino.
- Codificador de audio causal de streaming con ventana de ~20 s (255 tokens) y tasa de ~13 tokens/s.
- Decodificacion especulativa nativa via cabezal MTP (3 tokens de borrador).
- Compatible con el stack de agentes de voz full-duplex estilo OpenAI Realtime al combinarse con un TTS en streaming (Fish Audio Drama 3 o Fish Audio S2-Pro).

## Casos de uso
- Atencion al cliente telefonica automatizada: el modelo escucha audio crudo del cliente y mantiene conversaciones multi-turno con deteccion de turno de 320 ms y soporte de interrupciones, apropiado para el escenario de telecomunicaciones en el que el modelo puntua 95,3 en tau-Voice 2.0.
- Agentes de voz que ejecutan acciones: gracias a la llamada a herramientas estructurada en bloques `<tool_call>`, puede confirmar un identificador, invocar endpoints de back office (reservas, estados de pedido) y recuperarse de errores en llamadas simuladas ruidosas a 8 kHz.
- Soporte en vivo con contexto largo: su ventana de 262.144 tokens permite mantener el historial completo de una llamada extensa sin truncar, eliminando los bloques think pasados para ahorrar contexto.
- Comprension y razonamiento de audio (MMAR): util como modulo de razonamiento sobre senales acusticas no speech (eventos sonoros, caracteristicas del entorno), que obtiene 72,0 en MMAR.
- Transcripcion y analisis de reuniones con resumen hablado: la salida en texto hablable la convierte directamente un TTS de streaming (Drama 3 / S2-Pro), reduciendo la latencia total del bucle.
- Interfaz de voz para agentes en ingles y chino: el soporte nativo de ambos idiomas cubre sitios bilingues sin modelo separado.
- Despliegue en produccion de agentes full-duplex: al emparejarse con ATD y TTS se obtiene un stack compatible con la API Realtime de OpenAI, con un indice S2S de 84,9 en Artificial Analysis Speech-to-Speech v2.1.

## Benchmarks y rendimiento
Los resultados publicados corresponden a la evaluacion oficial de Artificial Analysis sobre el endpoint de produccion de Fish Audio (Realtime1-mini-Thinker + ATD + TTS en streaming), no aisladamente sobre el modelo:

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Speech-to-Speech v2.1 (S2S Index) | 84,9 |
| Big Bench Audio | 99,7 |
| tau-Voice 2.0 | 80,7 |
| tau-Voice 2.0 (telecom) | 95,3 |
| MMSU | 84,3 |
| MMAR | 72,0 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, los pesos en `bfloat16` son 36,17e9 parametros (~72 GB), mas el codificador de audio causal (`d_model=1280`, 32 capas) y la cache KV limitada a 10 de las 40 capas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; con pesos `bfloat16` de ~72 GB el modelo completo no cabe en una consumer GPU unica de VRAM habitual. No se publican cuantizaciones disponibles.
- Opciones de despliegue: el stack de Fish Audio menciona la API Realtime de OpenAI y motores TTS en streaming propios (Drama 3, S2-Pro); no se indican soportes concretos como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: deteccion de turno de 320 ms con ATD; codificador de audio a ~13 tokens/s; decodificacion especulativa de 3 tokens via MTP. No se publica throughput end-to-end.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fish Audio Realtime1-Mini-Thinker | 35B totales / 3B activos (MoE) | 262.144 tokens | fish-audio-community-license-1.1 | Audio-in / texto-out; razonamiento think; tool calling; MTP 1 capa |
| Qwen3-Omni-30B-A3B-Captioner (modelo base del codificador) | 30B MoE (activos no disponibles) | no disponible | Apache 2.0 | Origen del codificador de audio causal; no es un agente de voz full-duplex |
| Qwen3.5-35B-A3B (modelo base del lenguaje) | 35B MoE | no disponible | no disponible | Backbone textual del Thinker; sin capacidades de audio |
| Otros modelos abiertos de tamano similar o menor | — | — | — | El repositorio afirma que lidera en MMSU (84,3) y MMAR (72,0) frente a modelos abiertos de tamano similar o menor |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; en agentes de voz con tool calling conviene validar respuestas de herramientas criticas.
- Idiomas: solo ingles y chino; no se garantiza buen rendimiento en otros idiomas.
- Ambito de audio: codificador causal con ventana solo-pasada de 255 tokens (~20 s); no revisa contexto de audio anterior.
- Licencia: fish-audio-community-license-1.1 (categoria "other"), no es Apache/MIT estandar; requiere revision del fichero LICENSE antes de uso comercial.
- Pesos: 144,7 GB en el repositorio anuncian la inclusion de safetensors completos en `bfloat16`; sin cuantizaciones publicadas en la informacion disponible, lo que limita el despliegue en infraestructura pequena.
- Salida: no genera audio (audio decoder null); requiere TTS externo en streaming (Drama 3 / S2-Pro) para convertirse en respuesta hablada.
- Benchmarks: los resultados publicados (84,9 S2S Index, Big Bench Audio, tau-Voice 2.0, MMSU, MMAR) corresponden al stack completo de produccion con ATD y TTS, no al modelo aislado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Fish Audio: https://fish.audio
- Realtime1-Mini (pagina del producto): https://fish.audio/realtime1-mini/
- Live Agents: https://fish.audio/agents
- Detector de turno ATD: https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Drama 3 (TTS en streaming): https://huggingface.co/fishaudio/drama-3
- S2-Pro (TTS en streaming): https://huggingface.co/fishaudio/s2-pro
- Modelo base del codificador de audio: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Captioner
- Modelo base del backbone de lenguaje: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Kitta Audio (demo de TTS con Fish Audio): https://fishaudio.org/en
- Sitio comunitario en frances: https://fishaudio.art/fr/
- Sitio comunitario en frances: https://fishaudio.pro/fr/
