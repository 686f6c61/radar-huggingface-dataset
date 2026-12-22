# kelexine/moonshine-streaming-tiny-q8

## Resumen

`kelexine/moonshine-streaming-tiny-q8` es un empaquetado en formato GGUF v3 con cuantización Q8_0 del modelo `moonshine-ai/moonshine-streaming-tiny`, un sistema de reconocimiento automático de voz (ASR) en inglés orientado a streaming y a inferencia en dispositivo. El modelo original lo desarrollan Moonshine AI / Useful Sensors y esta conversión la publica el usuario `kelexine` para su uso con `phonon-tts`, un toolkit de voz en Rust puro.

El modelo cuenta con 44.054.721 parámetros y una ventana de contexto de audio de tipo streaming (no se especifica en tokens). Su relevancia radica en que reduce el peso de los ficheros de 169 MB (F32 safetensors) a 83,61 MB (Q8_0 GGUF) manteniendo una tasa de error de palabra comparable (8,5 % en F32 frente a 7,6 % en Q8_0 sobre un clip de 101 s) y reduciendo el pico de memoria de 569 MB a 172 MB en CPU x86_64 Linux.

Es una pieza especialmente útil para pipelines de voz locales, asistentes en tiempo real y despliegues en entornos sin GPU, donde el coste de memoria y el tamaño del binario son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine Streaming (encoder/decoder para ASR en streaming, layout de tensores `moonshine_streaming`, no es un LLM decoder-only de `llama.cpp`) |
| Parametros totales | 44.054.721 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming; no se indica ventana en tokens) |
| Tipos de cuantizacion | Q8_0 (bloque de 32) sobre pesos 2D `Linear`; resto en F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`moonshine-streaming-tiny-Q8_0.gguf`) |
| Tamano del fichero | 83,61 MB (frente a 169 MB en F32 safetensors) |
| Tensores cuantizados | 97 de 161 |
| Modelo base | `moonshine-ai/moonshine-streaming-tiny` |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático de voz diseñado específicamente para transcripción en streaming. La conversión a GGUF v3 utiliza el layout de tensores `moonshine_streaming` y cuantiza a Q8_0 (bloque de 32) todos los pesos 2D `Linear` cuya dimensión de entrada es divisible por 32: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `fc1`, `fc2` y `proj_out`.

Se mantienen en F32 por precisión y compatibilidad: `embed_tokens`, `pos_emb`, `embedder.linear` (`[320, 80]`), `conv1`, `conv2`, los pesos y gammas de LayerNorm, los sesgos y `comp.log_k` (promovido de `[]` a `[1]` para compatibilidad GGUF v3). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés con salida de texto.
- Transcripción en modo streaming, apta para audio en tiempo real.
- Transcripción de ficheros de audio en formatos WAV, MP3, FLAC, OGG y M4A mediante `phonon-tts`.
- Transcripción de micrófono en directo con VAD adaptativo de ruido de fondo (según la documentación de `phonon-tts`).
- Ejecución en CPU sin GPU, con huella de memoria reducida (172 MB de pico medidos).
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- Capacidades multilingües: no; solo inglés.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo procesa audio en streaming con 172 MB de pico de memoria, lo que permite ejecutarlo en portátiles y equipos sin GPU manteniendo la privacidad de las grabaciones.
- Asistentes de voz en tiempo real: combinado con `phonon-tts` (que aporta TTS y bucle de voz full-duplex), el modelo actúa como front-end de reconocimiento para un asistente conversacional local con VAD adaptativo.
- Subtitulado y transcripción de contenido multimedia: la conversión acepta WAV, MP3, FLAC, OGG y M4A, lo que facilita generar transcripciones de podcasts o vídeos en pipelines por lotes.
- Integración en aplicaciones de escritorio o embebidas: el fichero GGUF de 83,61 MB cabe en binarios de aplicaciones locales y puede cargarse desde el runtime Rust `xn` sin dependencias de Python.
- Servidor HTTP/WebSocket compatible con OpenAI: `phonon-tts` expone un servidor que puede recibir audio y devolver transcripciones, útil para prototipos de APIs de voz internas.
- Evaluación y benchmarking de cuantización: el repositorio incluye métricas reproducibles (WER, memoria, tiempo de pared) que permiten comparar Q8_0 frente a F32 en hardware concreto.
- Dictado por voz en herramientas de productividad: la transcripción en streaming con VAD permite insertar texto dictado en editores o terminales sin enviar audio a la nube.

## Benchmarks y rendimiento

El autor publica métricas de paridad de cuantización medidas con `phonon-tts transcribe` sobre un clip de voz sintetizada de 101 s en Linux x86_64:

| Metrica | Upstream F32 | Q8_0 GGUF |
|---|---:|---:|
| Word error vs texto fuente | 8,5 % | 7,6 % |
| Pico de memoria | 569 MB | 172 MB |
| Tiempo de pared | 6,73 s | 6,75 s |
| Diferencia entre transcripciones Q8 y F32 | — | 1,2 % de palabras |

No se han publicado resultados de benchmarks estándar (LibriSpeech WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo está pensado para CPU; en GPU el peso es de 83,61 MB en Q8_0, por lo que cabría en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: no se especifican; el caso de uso declarado es inferencia local en CPU.
- Cabe en GPU consumer: sí, con margen amplio (el fichero ocupa 83,61 MB).
- Opciones de despliegue: `phonon-tts` (CLI y servidor HTTP/WebSocket compatible con OpenAI) sobre el runtime Rust `xn`. No es compatible con `llama.cpp` / `llama-cli` porque el layout de tensores es `moonshine_streaming`, no un decoder-only de LLM.
- Latencia y throughput: 6,75 s de tiempo de pared para 101 s de audio en CPU x86_64 Linux (aproximadamente 15× tiempo real), con 172 MB de pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `kelexine/moonshine-streaming-tiny-q8` | 44,05 M | No disponible (streaming) | GGUF v3 Q8_0 | MIT | 83,61 MB, ASR inglés, CPU |
| `moonshine-ai/moonshine-streaming-tiny` (upstream) | 44,05 M | No disponible (streaming) | Safetensors F32 | MIT | 169 MB, referencia F32 |
| `gradium/phonon-4.5m-en-9voices` | 4,5 M | No disponible | No disponible | No disponible | TTS, no ASR; se combina con este modelo en `phonon-tts` |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (Whisper, wav2vec, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Es un modelo ASR puro: no genera texto libre, no razona, no soporta tool calling ni agentes.
- El formato GGUF emplea el layout `moonshine_streaming`, por lo que no puede cargarse con `llama.cpp` ni con herramientas estándar de LLM; requiere `phonon-tts` o el runtime `xn`.
- La cuantización Q8_0 deja 64 de 161 tensores en F32 (embeddings, convoluciones, LayerNorm, sesgos), lo que limita el ahorro adicional de tamaño.
- Riesgo de alucinación en transcripción: como todo ASR, puede producir palabras inexistentes en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan sesgos específicos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `moonshine-ai/moonshine-streaming-tiny` (también MIT según la model card).
- El repositorio tiene muy poca tracción (309 descargas, 1 like) y fue creado en diciembre de 2026; la madurez del ecosistema `phonon-tts` / `xn` es limitada.
- No se documentan métricas de WER sobre datasets estándar, solo sobre un clip sintetizado de 101 s.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kelexine/moonshine-streaming-tiny-q8
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny
- Toolkit `phonon-tts`: https://github.com/kelexine/phonon-tts
- Runtime `xn`: https://crates.io/crates/xn
- Modelo TTS complementario: https://huggingface.co/gradium/phonon-4.5m-en-9voices
