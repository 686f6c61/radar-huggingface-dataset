# harshav/LFM3-Omni-2B-CoreAI

## Resumen

LFM3-Omni-2B-CoreAI es una conversión del modelo multimodal any-to-any LiquidAI/LFM3-Omni-2B al formato nativo Apple Core AI (`.aimodel`), empaquetada para su ejecución en macOS 27 o superior sobre Apple Silicon. El autor de la conversión es harshav, mientras que el modelo original procede de LiquidAI. El paquete incluye cinco torres (decoder, visión, encoder de audio, depthformer MaskGIT y decoder LiquidCodec) y un runtime en Swift 6.2 sin dependencias de Python, lo que permite desplegar inferencia multimodal (texto, imagen, audio y voz) directamente sobre Metal y Accelerate.

El modelo base es un any-to-any de aproximadamente 2 000 millones de parámetros con arquitectura híbrida LFM3 (capas convolucionales cortas combinadas con atención), capaz de procesar y generar texto, imágenes, audio y habla de forma intercalada. Esta conversión se centra en la eficiencia en hardware Apple: el decoder se ofrece en dos variantes cuantizadas (int8 block-32 e int4 block-32 parcial) con decodificación especulativa depth-3 sobre GPU, alcanzando 155-168 tok/s en un M4 Max.

La relevancia actual reside en que demuestra que un modelo omni de 2B puede ejecutarse íntegramente en un Mac con GPU integrada, con latencias de 58,9 ms por imagen 384×384, 5,8 ms para 2 s de audio y síntesis de voz a 24 kHz a 246× tiempo real, manteniendo una paridad numérica muy alta (coseno ≥ 0,9998) frente al oráculo PyTorch en float32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida LFM3 (convoluciones cortas + atención) con torres multimodales: vision encoder, audio encoder LFM2 de 17 capas, MaskGIT Depthformer de 12 codebooks y decoder LiquidCodec de 8 capas |
| Parámetros totales | ~2B (modelo base LFM3-Omni-2B); tamaño del repo 5,4 GB |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible explícitamente; el decoder soporta prefill de 1024 tokens y estado conv de 320 KB para rewind de prefijo multi-turno |
| Tipos de cuantización | int8 block-32 (variante `gpu-int8-all`, decoder 2 253 MB); int4 block-32 en MLP w1/w3 + int8 en w2/conv/attn/head (variante `gpu-int4-w13`, decoder 1 893 MB); codebook_embed en f16 |
| Idiomas soportados | no disponible (la model card no detalla lista; el tokenizer pasa pruebas multilingües) |
| Licencia | LFM Open License v1.0 (etiquetada como `other`, `license_name: lfm1.0`) |
| Formato de pesos | `.aimodel` (Apple Core AI), assets compartidos en `shared/`; codebook_embed.f16 |
| Pipeline | any-to-any |
| Librería | coreai (runtime Swift 6.2, CoreAI.framework + Metal + Accelerate) |
| Plataforma | macOS 27+ sobre Apple Silicon |
| Revisión base | LiquidAI/LFM3-Omni-2B @ c01718a568e53ae936e6b5e1ff5ab2de7df7388b |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B emplea una arquitectura híbrida LFM3 que combina convoluciones cortas con capas de atención, y se extiende a modalidades mediante torres especializadas. La conversión a Core AI mantiene cinco torres: un decoder stateful de cuatro entradas (`input_ids`, `position_ids`, `mm_embeds`, `mm_mask`) que comparte el 100 % de los pesos entre los modos `main` (S=1) y `prefill` (S=64 con `--pad-tail`); un encoder de visión `Lfm3VlVisionModel` con proyector; un encoder de audio de 17 capas LFM2 con Conv2d stride-2; un MaskGIT Depthformer de 3 pasadas `[4, 4, 4]` con 12 codebooks; y un decoder LiquidCodec de 8 capas con ISTFT en fp32 sobre Accelerate.

La conversión utiliza `coreai-torch 0.4.4`, `coreai-opt 0.5.0` y `coreai-core 1.0.0`, con strippping de información de depuración y verificación mediante `coreai doctor` (0 incidencias en las 5 torres). Entre las optimizaciones destacan la fusión de la convolución corta S=1 (sustituye 13 lanzamientos `conv2d(groups=2048)` por un multiply-reduce elementwise sobre el kernel de 7 taps), el pipeline depth-3 con `ComputeStream` + `MTLBuffer` propios (sin copias COW de `NDArray`) y un shader Metal de argmax de 64 threadgroups en dos etapas. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada y salida intercaladas (any-to-any).
- Comprensión de imágenes mediante el vision encoder (procesamiento RGB crudo exacto, 384×384, múltiples aspect ratios).
- Comprensión de audio y habla: frontend log-mel Slaney a 16 kHz y encoder de audio LFM2.
- Síntesis de voz a 24 kHz mediante LiquidCodec con solapamiento-adición ISTFT.
- Conversión voz a texto (ASR) en el mismo runtime: ronda TTS → WAV 24 kHz → ASR 16 kHz con 0,0 % WER en la verificación documentada.
- Salida intercalada texto + audio en una sola respuesta (`mode: .interleaved`).
- Tokenizer compatible con ChatML, tokens especiales y pruebas multilingües (8/8 coincidencias exactas de token-ID).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-step: no disponible explícitamente; el estado conv de 320 KB permite rewind de prefijo multi-turno.
- Modo thinking: no disponible en la información.

## Casos de uso

- Asistentes de voz locales en macOS: el runtime permite entrada de micrófono a 16 kHz, encoder de audio a 5,8 ms por 2 s de habla (345× tiempo real) y respuesta hablada a 24 kHz, todo sin salir del Mac y sin dependencias de Python.
- Descripción de imágenes accesible sin conexión: el vision encoder procesa 384×384 en 58,9 ms en M4 Max, adecuado para lectores de pantalla o etiquetado automático en aplicaciones de escritorio.
- Transcripción y resumen de reuniones en local: la cadena ASR + decoder permite transcribir audio y generar resúmenes con el mismo modelo, evitando enviar datos a la nube.
- Síntesis de voz para audiolibros o notificaciones: LiquidCodec genera 0,96 s de audio 24 kHz en 3,9 ms (246× tiempo real), lo que permite pre-generar locuciones largas casi instantáneamente.
- Prototipado de interfaces conversacionales multimodales en Swift: el paquete expone `LFM3OmniSession` con `respond(parts:mode:onText:)`, lo que facilita integrar texto, imagen y voz en apps nativas de macOS 27.
- Evaluación de modelos omni en hardware de consumo: con 2 879-3 239 MB totales para las cinco torres, cabe en Macs con 8-16 GB de memoria unificada, útil para investigación y benchmarks sin GPU dedicada.
- Automatización de accesibilidad y descripción de contenido: combinación de visión y TTS para narrar imágenes o documentos en tiempo real dentro de aplicaciones de escritorio.

## Benchmarks y rendimiento

Rendimiento medido en M4 Max con macOS 27.3 Beta 2 frente al oráculo PyTorch float32 CPU de LiquidAI/LFM3-Omni-2B @ c01718a568e5:

| Variante | Precisión decoder | Tamaño decoder | Total (5 torres) | Carga en caliente | Prefill (1024) | Decode (depth-3 GPU) | Top-1 decoder | Cos logits | Cos hidden |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `gpu-int8-all` | int8 block-32 (gate_proj y q/k_norm fp32) | 2 253 MB | 3 239 MB | 1,18 s | 1 817 tok/s | 155,1 tok/s (6,45 ms/tok) | 4/4 (100 %) | 0,999976 | 0,999789 |
| `gpu-int4-w13` | int4 block-32 en MLP w1/w3; int8 en w2/conv/attn/head | 1 893 MB | 2 879 MB | 0,90 s | 1 924 tok/s | 167,8 tok/s (5,96 ms/tok) | 4/4 (100 %) | 0,996696 | 0,973931 |

Rendimiento de torres compartidas:

| Torre | Activo | Tamaño | Latencia (M4 Max GPU) | Paridad con oráculo |
|---|---|---:|---:|---|
| Vision encoder + proyector | `shared/vision.aimodel` | 397,3 MB | 58,9 ms (384×384) | min_cos 0,999987 (4 aspect ratios) |
| Audio encoder (17 capas LFM2 + Conv2d stride-2) | `shared/audio-enc.aimodel` | 243,6 MB | 5,8 ms (2,0 s habla, 345× RT) | min_cos 0,999879; mel max_abs 7,57e-5 |
| MaskGIT Depthformer (3 pasadas [4,4,4], 12 codebooks) | `shared/depth.aimodel` | 175,3 MB | 2,46 ms/pasada (7,4 ms/frame) | min_cos 1,000000 |
| LiquidCodec decoder (8 capas LFM3 + ISTFT fp32) | `shared/codec.aimodel` | 74,8 MB | 3,9 ms (0,96 s audio 24 kHz, 246× RT) | SNR 56,1 dB |

Puertas de verificación end-to-end (`gpu-int8-all`): tokenizer 8/8 coincidencias exactas; frontend de audio 3/3 (peor max_abs 7,57e-5); ronda TTS→WAV 24 kHz→ASR 16 kHz con 84 frames de habla (6,72 s, ttft 0,138 s) y 0,0 % WER (15/15 palabras literales); concurrencia 100/100 bit-exactas; `coreai doctor` 5/5 sin incidencias. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 2 879 MB (variante int4) o 3 239 MB (variante int8) para las cinco torres; el decoder solo ocupa 1 893-2 253 MB.
- Plataforma obligatoria: macOS 27 o superior sobre Apple Silicon (M1/M2/M3/M4 o posteriores); no funciona en Intel ni en Linux/Windows.
- GPU recomendada: Apple M4 Max es la referencia medida; cualquier Apple Silicon con suficiente memoria unificada (≥ 8 GB recomendable) puede ejecutar las variantes.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 8-16 GB; no aplica a GPUs NVIDIA/AMD por la dependencia de CoreAI.framework y Metal.
- Opciones de despliegue: runtime Swift 6.2 (`LFM3Core` + `LFM3Omni`) con CLI `lfm3-omni` (subcomandos `tokcheck`, `audiocheck`, `stress`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.aimodel` es específico de Core AI.
- Latencia y throughput: prefill 1 817-1 924 tok/s, decode 155,1-167,8 tok/s (6,45-5,96 ms/token), carga en caliente 0,90-1,18 s; ttft de 0,138 s en la prueba TTS.
- Almacenamiento: 5,4 GB de repo, con torres compartidas descargadas una sola vez y reutilizadas entre variantes del decoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Plataforma / formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-CoreAI (esta ficha) | ~2B | no disponible (prefill 1024) | Texto, imagen, audio, voz | LFM Open License v1.0 | macOS 27+ Apple Silicon, `.aimodel` |
| LiquidAI/LFM3-Omni-2B (base) | ~2B | no disponible | Texto, imagen, audio, voz | LFM Open License v1.0 | PyTorch, multiplataforma |
| Modelos omni de ~2B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y plataforma. Las alternativas de formato (PyTorch del modelo base) no ofrecen las optimizaciones Metal ni el pipeline depth-3 descritos.

## Limitaciones y advertencias

- Dependencia de plataforma: solo funciona en macOS 27+ sobre Apple Silicon; no hay soporte para Linux, Windows, CUDA ni GPUs dedicadas.
- Licencia LFM Open License v1.0: es necesario revisar los términos antes de uso comercial; la model card la etiqueta como `other` y remite al archivo `LICENSE`.
- Idiomas soportados no documentados: aunque el tokenizer supera pruebas multilingües, no se especifica la lista de idiomas ni la calidad por idioma.
- Longitud de contexto no documentada: el prefill verificado es de 1024 tokens y el estado conv de 320 KB está pensado para rewind de prefijo multi-turno, pero no se indica la ventana máxima.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de sesgos en la información disponible.
- Paridad numérica no exacta en la variante int4: el coseno de logits baja a 0,996696 y el de hidden a 0,973931, frente a 0,999976/0,999789 en int8; para producción sensible a precisión conviene usar `gpu-int8-all`.
- Madurez del ecosistema: la librería `coreai` y el runtime Swift son específicos y con pocas descargas (12) en el momento de la ficha; la API puede cambiar.
- Ausencia de soporte documentado para tool calling, agentes o modo thinking: no se debe asumir su disponibilidad sin verificación adicional.
- Reproducibilidad: el rendimiento se midió en macOS 27.3 Beta 2, por lo que los números pueden variar en versiones estables o en hardware distinto al M4 Max.

## Enlaces

- Hugging Face: https://huggingface.co/harshav/LFM3-Omni-2B-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio del runtime Swift/CLI: https://github.com/harshav167/lfm3-coreai
- Revisión base fijada: c01718a568e53ae936e6b5e1ff5ab2de7df7388b
- Licencia LFM Open License v1.0: archivo `LICENSE` dentro del repositorio de Hugging Face
