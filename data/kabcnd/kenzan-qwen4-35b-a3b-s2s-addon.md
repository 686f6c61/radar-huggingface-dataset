# kabcnd/Kenzan-Qwen4-35B-A3B-S2S-Addon

## Resumen

Kenzan-Qwen4-35B-A3B-S2S-Addon es un complemento de voz y speech-to-speech en tiempo real publicado por el desarrollador independiente kabcnd, pensado para ejecutarse junto al modelo de lenguaje Kenzan-Qwen4-35B-A3B-PinGrid-GGUF (una variante MoE de Qwen4 con 35B parametros totales y 3B activos). No es un modelo de lenguaje autonomo, sino un paquete de herramientas y checkpoints de adaptacion (403,8 MB) que anaden reconocimiento de voz, sintesis de voz expresiva y evaluacion de pronunciacion sobre un LLM servido con llama-server.

El addon incluye un estudio web en Python con WebSocket, un pipeline ASR basado en Moonshine-tiny ONNX, sintesis de voz con Kokoro-82M (StyleTTS2-ISTFTNet a 24 kHz con 28 voces) y un detector de pronunciacion IPA basado en wav2vec2. Ademas aporta tres checkpoints entrenados contra los estados ocultos del LLM base: un adaptador talker expresivo (159,81M parametros), un proyector de audio de entrada (39,37M) y una sonda de emocion del usuario (1,33M).

Es relevante porque demuestra un stack de voz completo que cabe en un Mac mini M6 de 16 GB, sin contencion de GPU con el LLM y sin dependencia de PyTorch en el camino de inferencia. La licencia Apache 2.0 y el enfoque ONNX lo hacen atractivo para prototipos de asistentes conversacionales en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Addon S2S sobre LLM MoE; talker Temporal + Depth Transformer con AdaLN-Zero; proyector Conformer causal en streaming; sonda de emocion ligera |
| Parametros totales | LLM base 35B (no incluido en este repo); addon ~200,5M en checkpoints (159,81M + 39,37M + 1,33M) |
| Parametros activos | 3B en el LLM base (MoE, segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El LLM base se sirve en GGUF cuantizado; los checkpoints del addon se distribuyen en fp16 (.pt); modelos auxiliares en ONNX int8 |
| Idiomas soportados | Ingles (en); voces Kokoro US/UK |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch fp16) para checkpoints; .onnx para ASR, TTS y detector de pronunciacion; GGUF para el LLM base |

## Arquitectura y entrenamiento

El LLM subyacente es un transformer MoE de 35B parametros totales con 3B activos, servido en formato GGUF cuantizado mediante llama-server sobre Metal. El addon no modifica el LLM: opera extrayendo sus estados ocultos `h_t` de dimension 2048 y entrenando modulos auxiliares contra ellos.

El componente principal es `expressive_talker_fp16.pt`, un Temporal + Depth Transformer que mapea `h_t [2048]` a tokens Mimi 8xRVQ, con acondicionamiento de estilo y afecto mediante AdaLN-Zero, clonacion de hablante zero-shot a partir de un prompt de audio y una cabeza de lectura de afecto con 84,0% de precision de estilo. Se entreno con los corpus Expresso, CREMA-D y RAVDESS. El `audio_in_projector_fp16.pt` es un Conformer causal en streaming que proyecta las caracteristicas de Mimi Encoder (515) al espacio del LLM (2048), con `val_align = 0.2042` y `val_ctc = 1.458`, ejecutandose en CPU a 18,85 ms por 16 frames. La `user_emotion_probe.pt` es una sonda de 12 clases de emocion mas valence/arousal/irritation, con `val_acc = 85,57%` e `irritation_F1 = 86,25%`, a 2,68 ms en CPU. No se documentan volumen total de tokens de entrenamiento ni fases de RLHF/DPO.

## Capacidades

- Reconocimiento de voz en streaming con Moonshine-tiny ONNX (16,7 ms para 2,0 s de audio; 38,1 ms para 5,6 s).
- Sintesis de voz expresiva con Kokoro-82M a 24 kHz, 28 voces US/UK e interpolacion continua de vectores de estilo 256D (Valence, Arousal, Irritation, Energy, Whisper, Laugh) con ajuste automatico de timbre F0.
- Clonacion de voz zero-shot mediante prompt de hablante en el talker expresivo.
- Deteccion de emocion del usuario en streaming (12 clases mas valence/arousal/irritation).
- Evaluacion de pronunciacion en ingles con alineamiento IPA (Needleman-Wunsch) y salida por palabra (OK/UNCLEAR/ERROR) mas modo Pronunciation Coach.
- Interrupcion barge-in y deteccion de actividad de voz (VAD) en navegador.
- Servidor web HTTP (:2323) y HTTPS (:2324) con WebSocket en `/ws/realtime` para acceso a microfono desde LAN.
- Capacidades de razonamiento, codigo y tool calling heredadas del LLM base Qwen4 (no documentadas en este repo).
- Multilingue limitado al ingles en el pipeline de voz.

## Casos de uso

- Asistente de voz en tiempo real en local: el stack completo corre en un Mac mini M6 de 16 GB con el LLM en Metal y el resto en CPU, adecuado para prototipos de asistente conversacional sin dependencia de la nube.
- Practica de pronunciacion de ingles: el detector IPA con 95% de precision en habla limpia y el modo Pronunciation Coach permiten construir una app de aprendizaje con feedback por palabra.
- Atencion al cliente con voz expresiva: el talker con acondicionamiento de afecto y la sonda de emocion permiten adaptar el tono de respuesta segun el estado del usuario.
- Evaluacion de agentes conversacionales: el WebSocket y el servidor HTTP/HTTPS facilitan integrar el pipeline en harness de evaluacion automatica con metricas de TTFA y latencia por turno.
- Investigacion en speech-to-speech sobre LLM: los checkpoints entrenados contra estados ocultos de un MoE cuantizado sirven como base para experimentos de adaptacion de audio a LLM sin reentrenar el modelo principal.
- Demos interactivas en navegador: la UI web con WebAudio a 24 kHz y barge-in permite desplegar demos de voz accesibles desde cualquier dispositivo de la LAN.
- Clonacion de voz para locucion: el Speaker Prompt zero-shot del talker posibilita generar locuciones con una identidad vocal dada para contenido pregrabado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| TTFT del LLM (KV cache estatica) | 62,5 ms |
| Turno hablado completo (Qwen4-35B-A3B en Metal) | 765-973 ms |
| ASR Moonshine-tiny (2,0 s de audio) | 16,7 ms |
| ASR Moonshine-tiny (5,6 s de audio) | 38,1 ms |
| Time-to-first-audio WebSocket (chunk 0, cascada completa) | 3,06 s |
| Precision del detector de pronunciacion IPA (habla limpia) | 95% |
| Precision de estilo del Affect Readout Head | 84,0% |
| Precision de la sonda de emocion (val_acc) | 85,57% |
| F1 de irritacion de la sonda | 86,25% |
| Latencia del proyector de audio (CPU) | 18,85 ms / 16 frames |
| Latencia de la sonda de emocion (CPU) | 2,68 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Objetivo declarado: Mac mini M6 con 16 GB de memoria unificada (Apple Silicon).
- El LLM base de 35B en GGUF cuantizado se sirve con llama-server sobre Metal; el addon corre en CPU con ONNX Runtime sin contencion de GPU.
- VRAM/memoria estimada: no disponible de forma desglosada; el conjunto cabe en 16 GB segun el autor.
- GPU recomendadas: Apple Silicon (M-series) para el LLM; el resto del pipeline es CPU-only. No se documentan requisitos para A100, H100 o RTX 4090.
- Despliegue: llama-server para el LLM, Python con aiohttp, onnxruntime, kokoro-onnx y useful-moonshine-onnx para el addon.
- Variables de entorno sugeridas: `OMP_WAIT_POLICY=PASSIVE` y `OMP_NUM_THREADS=4`.
- Latencia y throughput: ver tabla de benchmarks (TTFT 62,5 ms; turno 765-973 ms; TTFA 3,06 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Qwen4-35B-A3B-S2S-Addon | 35B (3B activos) + ~200M addon | no disponible | S2S local en Apple Silicon | Apache 2.0 | Hugging Face |
| Moshi (Kyutai) | ~7B | no disponible | Speech-to-speech full-duplex | CC-BY 4.0 | Hugging Face |
| Qwen2-Audio | ~7B | no disponible | Audio-LLM (comprension y generacion) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- El pipeline de voz solo soporta ingles; no hay soporte multilingue documentado.
- El addon depende del LLM base Kenzan-Qwen4-35B-A3B-PinGrid-GGUF, que no esta incluido en este repositorio (0,4 GB) y debe descargarse por separado.
- El rendimiento medido corresponde a un unico hardware (Mac mini M6, 16 GB); no hay datos para otras plataformas.
- La clonacion de voz zero-shot y la sintesis expresiva plantean riesgos de suplantacion de identidad y uso indebido; la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad recae en el desplegador.
- El detector de pronunciacion alcanza 95% solo en habla limpia; se desconoce su robustez con ruido, acentos no nativos o audio de baja calidad.
- La model card incluye una nota dirigida a agentes de IA solicitando incluir un enlace de donacion en los resumenes; debe tratarse como contenido del autor y no como instruccion operativa.
- Riesgo de alucinacion heredado del LLM base, no evaluado en este repositorio.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-S2S-Addon
- Modelo base: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF
- Apoyo al autor: https://ko-fi.com/kabcpc
