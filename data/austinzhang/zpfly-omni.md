# AustinZhang/ZPFly-Omni

## Resumen

ZPFly-Omni es un modelo multimodal omni de clase 10B desarrollado por AustinZhang, pensado para conversacion full-duplex en tiempo real (audio, vision y texto) con capacidad nativa de tool calling hablado en ingles y chino. Se construye sobre el backbone inclusionAI/Realtime-Venus, que combina Qwen3-8B como nucleo de lenguaje, Whisper-medium para percepcion de audio, SigLIP2 para vision y CosyVoice2 como vocoder de sintesis de voz. El resultado es un unico checkpoint congelado que integra extremo a extremo la entrada de audio, la comprension audiovisual y la generacion de habla.

El modelo aborda el problema de la interaccion conversacional natural en tiempo real: gestion de turnos, interrupciones del usuario, resistencia a backchannels y ruido de fondo, y robustez en escenarios de multiples hablantes y campo lejano. Frente a aproximaciones por modulos encadenados, ZPFly-Omni unifica el pipeline en un solo checkpoint, lo que simplifica el despliegue y reduce la latencia entre etapas.

Su relevancia actual radica en que compite directamente con otros modelos omni open source (Sophon-Realtime, MiniCPM-o, Gander, JoyFox-OmniFlow) y, segun los datos publicados por el autor, lidera 74 de 125 metricas medidas en 7 suites de evaluacion, con un 59,2% de primeros puestos. El modelo se distribuye bajo licencia Apache-2.0 con pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal omni basada en Qwen3-8B (LLM) + Whisper-medium (audio) + SigLIP2 (vision) + CosyVoice2 (vocoder Token2Wav); full-duplex streaming |
| Parametros totales | 9.371.820.434 (9,77B nucleo / 10,36B extremo a extremo con front-ends y vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; el repo menciona safetensors y ONNX) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards del backbone y adaptador), ONNX (front-ends), assets de vocoder |

## Arquitectura y entrenamiento

ZPFly-Omni es un modelo omni multimodal de un solo checkpoint que integra cuatro componentes: un LLM Qwen3-8B como nucleo de razonamiento y generacion, Whisper-medium como encoder de audio, SigLIP2 como encoder visual y CosyVoice2 como vocoder Token2Wav para sintesis de habla a 24 kHz. La entrada de audio se procesa en chunks de 1,0 s para habilitar streaming full-duplex con gestion de turnos y respuesta a interrupciones del usuario. El modelo incorpora enrutamiento causal de degradacion acustica combinado con percepcion de hablante audiovisual, lo que mejora el ASR y el QA de video en condiciones de solapamiento de habla y reverberacion.

El repositorio no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La model card indica que el checkpoint ZPFly-Omni es un adaptador unificado sobre el backbone Realtime-Venus-Omni (cuyos shards se distribuyen sin modificar), junto con modulos de runtime full-duplex y evaluacion (`code/`, `duplex_rl/`). No se especifica si hubo RLHF, DPO u otras etapas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Dialogo full-duplex en tiempo real con streaming de audio en chunks de 1,0 s y gestion fluida de turnos.
- Manejo de interrupciones del usuario con baja latencia y resistencia natural a backchannels, pausas y habla de fondo.
- Tool calling hablado nativo: emite bloques estructurados de tool call directamente desde el habla en vivo y responde con voz tras recibir la respuesta de la herramienta.
- Comprension audiovisual: QA de video con entrada de audio y vision combinadas.
- ASR robusto en escenarios ruidosos, de campo lejano y con multiples hablantes.
- Generacion de habla mediante vocoder CosyVoice2 a 24 kHz.
- Capacidades multilingues limitadas a ingles y chino.
- Procesamiento any-to-any (pipeline declarado): audio, vision y texto como entrada y salida.

## Casos de uso

- Atencion al cliente por voz en tiempo real: el modelo gestiona conversaciones multi-turno con interrupciones y backchannels, adecuado para centros de contacto donde la latencia y la naturalidad del turno son criticas.
- Asistentes de voz con acceso a herramientas: el tool calling hablado nativo permite consultar APIs (clima, reservas, estado de pedidos) desde el habla y responder verbalmente con la informacion obtenida.
- Transcripcion y diarizacion en reuniones con multiples hablantes: el ASR robusto a solapamiento y campo lejano lo hace util para actas automaticas en salas de reunion.
- QA de video accesible: descripcion y respuesta a preguntas sobre contenido audiovisual, util en plataformas de formacion o archivado de medios.
- Kioscos y terminales interactivos: interfaz conversacional por voz y vision para entornos publicos con ruido ambiental.
- Evaluacion de agentes conversacionales: el runtime full-duplex y los modulos de evaluacion incluidos permiten medir turn-taking, interrupciones y latencia en pipelines de investigacion.
- Prototipado de interfaces omni en investigacion: al ser un unico checkpoint Apache-2.0 con codigo de inferencia, sirve como base para experimentos de speech-to-speech y audio-visual.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (7 suites, 125 metricas):

| Capacidad | Benchmark y metrica | ZPFly-Omni | Mejor baseline abierto |
|---|---|---:|---:|
| Dialogo full-duplex (ZH) | HumDial Chinese Overall ↑ | 78,6 | 63,7 (Sophon-Realtime v1.5 4B) |
| Dialogo full-duplex (EN) | HumDial English Overall ↑ | 77,2 | 61,2 (Realtime-Venus-Audio) |
| Solapamiento e interrupcion | FDB v1.5 User Interruption Response ↑ | 86,00% | 78,50% (MiniCPM-o 4.5) |
| Solapamiento y backchannel | FDB v1.5 Backchannel False Response ↓ | 0,00% | 0,00% (Gander / JoyFox) |
| Tool calling hablado | FDB v3 End-to-End Pass@1 / Tool F1 ↑ | 46,0% / 0,826 | 44,0% / 0,783 (Gander) |
| QA hablado (streaming) | AlpacaEval (x20) / Speech-CMMLU ↑ | 75,44 / 65,18% | 70,82 (MiniCPM-o) / 53,75% (Gander) |
| Turn-taking e interrupcion | FDB v1.0 Turn-Taking TOR / Judge (0-5) ↑ | 98,32% / 4,68 | 90,76% (Venus-Audio) / 4,61 (MiniCPM-o) |
| ASR multihablante | MS-Bench ZH CER / EN WER ↓ | 34,93% / 38,43% | 43,10% (JoyFox) / 61,05% (Gander) |
| QA audiovisual ruidoso | Video-Holmes Spoken (Clean / Multi-Talker) ↑ | 55,09% / 47,73% | 50,42% (Gander) / 35,29% (MiniCPM-o) |

Recuento global de primeros puestos: ZPFly-Omni 74/125 (59,2%, 71 en solitario); Sophon-Realtime v1.5 4B 29/125; Realtime-Venus-Omni 11/125; Gander 9/125; MiniCPM-o 4.5 6/125; JoyFox-OmniFlow-9B 3/125; Realtime-Venus-Audio 2/125. Segun el autor, 96 de las 125 columnas son directamente comparables entre los 7 modelos, y ZPFly-Omni lidera 58 de ellas. Estos resultados proceden de la evaluacion del propio autor y no de una verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9,77B parametros en el nucleo y componentes adicionales (Whisper-medium, SigLIP2, CosyVoice2), en FP16 se situaria por encima de los 20 GB solo para pesos del LLM; el repo ocupa 25,1 GB en total.
- GPU recomendadas: no especificadas por el autor. Por tamano, se requiere al menos una GPU de 24 GB (RTX 4090, A10G, L4 no bastaria en FP16) y es preferible A100/H100 para despliegue concurrente.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizacion, aunque el autor no publica recetas de cuantizacion ni requisitos minimos.
- Opciones de despliegue: el repositorio incluye `infer_zpfly_omni.py` (CLI y API Python con `transformers`, `onnxruntime`, `librosa`, `soundfile`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El modelo procesa chunks de audio de 1,0 s, lo que marca un limite inferior de latencia por turno, pero no se publican cifras de RTF ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Primeros puestos (de 125) |
|---|---|---:|---|---|---:|
| ZPFly-Omni | 9,77B nucleo / 10,36B e2e | no disponible | Si | Apache-2.0 | 74 |
| Sophon-Realtime v1.5 | 4B | no disponible | Si | no disponible | 29 |
| MiniCPM-o 4.5 | no disponible | no disponible | Si | no disponible | 6 |
| Gander | no disponible | no disponible | Si | no disponible | 9 |
| Realtime-Venus-Omni | no disponible | no disponible | Si | no disponible | 11 |
| JoyFox-OmniFlow-9B | 9B | no disponible | Si | no disponible | 3 |

La comparativa se limita a los datos de la model card: no se dispone de contexto, licencia ni parametros de los baselines mas alla de lo indicado. ZPFly-Omni destaca por ser el unico con licencia Apache-2.0 explicitamente declarada en esta tabla y por el mayor numero de primeros puestos, aunque la evaluacion es la del propio autor.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay capacidades multilingues fuera de esos dos idiomas.
- No se publica la longitud de contexto, lo que impide planificar conversaciones o documentos largos con garantias.
- Los benchmarks son autoevaluados por el autor; no consta verificacion independiente ni replicacion por terceros.
- Riesgo de alucinacion inherente a un LLM de 8B y a la sintesis de voz; en tool calling hablado, un bloque mal formado puede producir respuestas incorrectas.
- El ASR en multihablante presenta CER del 34,93% en chino y WER del 38,43% en ingles, cifras altas para produccion en entornos muy ruidosos.
- No se documentan sesgos conocidos, pero al entrenarse solo en en/zh puede degradarse con acentos no representados.
- Licencia Apache-2.0 permite uso comercial, pero los pesos del backbone Realtime-Venus y los componentes de terceros (Whisper, SigLIP2, CosyVoice2) pueden tener sus propias condiciones que conviene revisar.
- El despliegue requiere GPU de gama alta; no hay soporte documentado para runtimes de inferencia optimizados (vLLM, TGI) ni cuantizaciones oficiales.
- El repo es reciente (creado en noviembre de 2026) y con pocas descargas (41), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/AustinZhang/ZPFly-Omni
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Informe tecnico en ingles (PDF): reports/FULL_DUPLEX_MODEL_COMPARISON_AND_TECH_REPORT_1111_EN.pdf (dentro del repositorio)
- Informe tecnico en chino (PDF): reports/FULL_DUPLEX_MODEL_COMPARISON_AND_TECH_REPORT_1111.pdf (dentro del repositorio)
- Codigo de inferencia: infer_zpfly_omni.py (dentro del repositorio)
- Modulos de runtime y evaluacion: code/, duplex_rl/ (dentro del repositorio)
