# minpeter/koasr-pico-300m

## Resumen

KoASR-Pico-300M es un modelo de reconocimiento automático del habla (ASR) ultraligero de 308 millones de parámetros desarrollado por el usuario minpeter, especializado en dictado en coreano y en escenarios bilingües coreano-inglés con cambio de código (code-switching). Está construido como un transformer encoder-decoder de 14 capas en el encoder y 4 en el decoder, destilado directamente del modelo mayor KoASR-Nano-450M. Su propuesta central es ofrecer precisión competitiva en un tamaño que cabe en dispositivos móviles y edge, con licencia Apache-2.0 y un corpus declarado como 100% comercialmente seguro (sin datos de AI Hub, CC-BY-NC ni filtraciones de Google SVQ).

El modelo se posiciona como el ancla de la "frontera de Pareto" de los 300M en diez benchmarks comerciales, superando según el autor a modelos de 2 a 5 veces su tamaño como Qwen3-ASR-0.6B, Whisper-v3-turbo, Whisper-large-v3 o Qwen3-ASR-1.7B en un compuesto de siete benchmarks del mundo real (84,16%). Destaca especialmente por su seguridad frente a alucinaciones en silencio (0 de 290 clips) y por capacidades nativas de hotword biasing (sesgo hacia vocabulario personalizado) y alineación forzada a 10 ms.

Es relevante ahora porque cubre un nicho poco atendido: ASR coreano comercialmente seguro, ejecutable en CPU y dispositivos de bajos recursos, con pesos GGUF de 263,6 MiB (Q5_K_M) y 352,9 MiB (Q8_0) y un rendimiento de 4,45 veces tiempo real en 4 hilos de CPU. Está pensado para dictado por voz, subtitulado y asistentes embebidos donde no es viable desplegar modelos grandes ni depender de APIs cerradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (14 capas encoder / 4 capas decoder) |
| Parámetros totales | 308.251.127 (308M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0, Q5_K_M (GGUF); bfloat16/float32 en transformers |
| Idiomas soportados | Coreano (ko), inglés (en), japonés (ja), alemán (de), francés (fr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (Q8_0, Q5_K_M, BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con 14 capas en el encoder y 4 en el decoder, con 308M de parámetros totales. Se obtiene por destilación directa desde KoASR-Nano-450M (V5.1.3), el modelo insignia de 456M de la misma familia, sobre un corpus declarado como puramente Apache-2.0 más 7.937 clips abiertos de code-switching coreano-inglés. La model card enfatiza que el entrenamiento no emplea datos de AI Hub, material CC-BY-NC, filtraciones de Google SVQ ni APIs cerradas de terceros, lo que sostiene la garantía de uso comercial.

Entre las innovaciones técnicas destacables figuran el soporte nativo de hotword biasing (sesgo hacia un vocabulario personalizado, con mejora de 75,0% a 95,0% en Q8_0 en el benchmark de 60 clips de la CLI C++), la alineación forzada a 10 ms con 33 tensores de marcas de tiempo de palabra preservados en FP32 (ts_layer=5, wb_layer=10), y la eliminación de disfluencias (transcript_mode="clean"). También incluye un modo de supresión de alucinaciones en silencio que logra 0 de 290 falsos positivos en el conjunto Silence-290. Los pesos GGUF están optimizados para inferencia en CPU mediante transcribe.cpp (CLI C++ para edge y móvil).

## Capacidades

- Reconocimiento automático del habla en coreano con alta precisión (KoCER de 6,21% en 16k y 7,29% en 8k en TeamUNIVA, sin caracteres CJK espurios).
- Code-switching coreano-inglés nativo (CER de 24,70% en HiKE 1.121, el mejor de su categoría según el autor).
- Soporte multilingüe declarado para coreano, inglés, japonés, alemán, francés y chino.
- Hotword biasing: sesgo hacia vocabulario personalizado definido por el usuario (nombres propios, términos técnicos).
- Alineación forzada a nivel de palabra con resolución de 10 ms (marcas de tiempo por palabra).
- Eliminación de disfluencias mediante el modo de transcripción "clean".
- Modo de supresión de alucinaciones en silencio (0 de 290 clips en Silence-290).
- Inferencia en CPU y edge mediante GGUF y transcribe.cpp, además de transformers con PyTorch.
- No se documenta soporte de tool calling, function calling ni capacidades de agente (es un modelo ASR, no un LLM conversacional).

## Casos de uso

- Dictado por voz en aplicaciones móviles: el modelo cabe en 263,6 MiB (Q5_K_M) y corre a 4,45 veces tiempo real en 4 hilos de CPU, lo que permite transcripción local en el dispositivo sin conexión ni envío de audio a la nube.
- Subtitulado automático de vídeo en coreano: la alineación forzada a 10 ms y las marcas de tiempo por palabra permiten generar subtítulos sincronizados con precisión de centésimas de segundo.
- Asistentes de voz embebidos en coreano: el bajo consumo de memoria (RSS pico de 341,3 MiB en Q5_K_M) y la licencia Apache-2.0 facilitan su integración en firmware y dispositivos de consumo.
- Transcripción de reuniones bilingües coreano-inglés: el soporte nativo de code-switching (CER de 24,70% en HiKE) evita los errores típicos de modelos monolingües al alternar idiomas en una misma frase.
- Personalización con vocabulario de dominio: el hotword biasing eleva la precisión en nombres propios y términos técnicos del 75,0% al 95,0% (Q8_0) en el benchmark de la CLI, útil en entornos médicos, legales o de atención al cliente con jerga específica.
- Limpieza de transcripciones para análisis: el modo "clean" elimina disfluencias (77,06% de acierto en Gate 6B), lo que produce texto más legible para motores de búsqueda, resúmenes o indexación.
- Procesamiento por lotes en servidores sin GPU: con 4,45 veces tiempo real en CPU, es viable transcribir grandes volúmenes de audio en infraestructura sin aceleradores, reduciendo costes frente a APIs cerradas.

## Benchmarks y rendimiento

| Métrica | KoASR-Pico-300M (308M) | KoASR-Nano-450M (456M) | SenseVoiceSmall (234M) | Qwen3-ASR-0.6B (600M) | Kanana-2-o-1.3b (1,53B) |
|---|---|---|---|---|---|
| Compuesto de 7 benchmarks ↑ | 84,16% | 89,11% | 65,51% | 79,22% | 68,72% |
| Alucinaciones Silence-290 ↓ | 0 / 290 | 0 / 290 | 288 / 290 | 87 / 290 | 290 / 290 |
| TeamUNIVA 16k / 8k KoCER ↓ | 6,21% / 7,29% | 3,33% / 3,70% | 4,89% / 5,48% | 4,88% / 5,43% | 2,93% / 3,61% |
| HiKE 1.121 KO-EN CS CER ↓ | 24,70% | 16,26% | 34,29% | 27,82% | 32,80% |
| AirPods-53 CER con micrófono real ↓ | 19,13% (Q8_0) | 11,20% (Q8_0) | 20,13% | 17,69% | 14,51% |
| X1C integrado KO / EN ↓ | 12,00% / 25,93% | 8,25% / 13,58% | 15,05% / 27,16% | 12,41% / 13,58% | 9,71% / 27,16% |
| Gate 5B 240 nombres no vistos ↑ | 65,42% → 86,25% (CLI --vocab 60: 95,0%) | 69,17% → 90,00% | 43,75% | 53,33% | 53,33% → 87,92% |
| Gate 6B eliminación de disfluencias ↑ | 77,06% | 74,21% | 61,9% | — | — |
| Disco GGUF / RSS pico / RTF núcleo | Q8_0: 352,9 MiB / 429,3 MiB / 0,820; Q5_K_M: 263,6 MiB / 341,3 MiB / 1,178 | Q8_0: 503,4 MiB / 579,9 MiB / 1,337 | — | — | — |

Datos tomados de la model card del autor (V5.1.3). No se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es de 308M parámetros; en BF16 ocupa aproximadamente 616 MiB de pesos, y en Q8_0 unos 353 MiB. Con overhead de activaciones, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch, con AutoModelForSpeechSeq2Seq y AutoProcessor), transcribe.cpp con CLI C++ para edge y móvil, y pesos GGUF (Q8_0, Q5_K_M, BF16) para llama.cpp-compatibles. No se documenta soporte explícito de vLLM ni TGI.
- Latencia y throughput: en CPU con 4 hilos, 4,45 veces tiempo real (RTF núcleo de 0,820 en Q8_0 y 1,178 en Q5_K_M). En GPU se espera latencia muy inferior, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compuesto 7 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoASR-Pico-300M | 308M | No disponible | 84,16% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| KoASR-Nano-450M | 456M | No disponible | 89,11% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-ASR-0.6B | 600M | No disponible | 79,22% | No disponible en la información | Hugging Face |
| Whisper-v3-turbo | No disponible | No disponible | 73,03% | No disponible en la información | Hugging Face |
| SenseVoiceSmall | 234M | No disponible | 65,51% | No disponible en la información | Hugging Face |

El modelo se sitúa como el más pequeño de la comparativa con el mejor compuesto de siete benchmarks (84,16%), por delante de alternativas de mayor tamaño como Qwen3-ASR-0.6B y Whisper-v3-turbo. Su principal ventaja diferencial es la combinación de tamaño reducido, licencia Apache-2.0 y garantía de corpus comercialmente seguro, junto con 0 alucinaciones en silencio frente a los 288 de SenseVoiceSmall o los 290 de Kanana-2-o-1.3b.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor y no se han verificado de forma independiente; deben tratarse con cautela.
- El modelo está optimizado para coreano y code-switching coreano-inglés; el rendimiento en japonés, alemán, francés y chino no se documenta con métricas, por lo que su calidad en esos idiomas es incierta.
- La longitud de contexto de audio no se especifica; no se conocen los límites máximos de duración de audio por inferencia.
- El CER en entornos ruidosos o con micrófonos de baja calidad aumenta notablemente (19,13% en AirPods-53 frente a 6,21% en condiciones controladas).
- La eliminación de disfluencias alcanza el 77,06%, con un 17,33% de acierto si se excluyen dos bucles detectados, lo que indica casos de fallo en producciones repetitivas.
- Riesgo de alucinación bajo en silencio (0 de 290), pero no se documenta su comportamiento ante ruido de fondo no verbal.
- Aunque la licencia es Apache-2.0 y el corpus se declara comercialmente seguro, conviene revisar las condiciones de los clips abiertos de code-switching empleados en el entrenamiento.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo ASR.
- El modelo se publicó en diciembre de 2026 y cuenta con 0 descargas y 0 likes, por lo que su adopción y validación por la comunidad son aún inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-pico-300m
- Pesos GGUF: https://huggingface.co/minpeter/koasr-pico-300m-gguf
- Modelo insignia KoASR-Nano-450M: https://huggingface.co/minpeter/koasr-nano-450m
- Pesos GGUF de KoASR-Nano-450M: https://huggingface.co/minpeter/koasr-nano-450m-gguf
- Colección KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
