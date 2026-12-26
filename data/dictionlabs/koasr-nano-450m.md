# DictionLabs/koasr-nano-450m

## Resumen

KoASR-Nano-450M (V5.1.3) es un modelo de reconocimiento automático de voz (ASR) de 456 millones de parámetros, especializado en coreano y con soporte para otros cinco idiomas (inglés, japonés, alemán, francés y chino). Lo desarrolla DictionLabs como fine-tuning de `CohereLabs/cohere-transcribe-2.0-nano`, y está pensado para dictado por voz y transcripción en producción con requisitos de licencia permisiva.

Su propuesta de valor es una frontera de Pareto en la relación tamaño/precisión dentro del espacio comercialmente seguro (`Apache-2.0`, sin datos de AI Hub ni de Google SVQ): con 456M de parámetros alcanza un compuesto de 89,11% en siete benchmarks reales, superando a modelos abiertos de 600M–1,7B y quedando a 0,46 puntos de `Cohere-Transcribe-2.0` (2.0B). Es relevante ahora porque añade en la propia arquitectura sesgo de vocabulario (*hotword biasing*), cambio de código coreano–inglés, eliminación de disfluencias y endurecimiento frente a alucinaciones en silencio, con pesos GGUF para ejecución en dispositivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `cohere_asr_v2` (codificador–decodificador de ASR), configuración 24L/4L |
| Parametros totales | 455.985.527 (~456M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, GGUF Q8_0 (503,4 MiB) y GGUF Q5_K_M en el modelo companion |
| Idiomas soportados | ko, en, ja, de, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `cohere_asr_v2` de `CohereLabs/cohere-transcribe-2.0-nano` (24 capas de codificador y 4 de decodificador, 456M de parámetros) y se afina sobre el teacher `Cohere-Transcribe-2.0` de 2.0B. El ajuste incorpora un corpus sintetizado de 7.937 clips (13,32 horas) totalmente `Apache-2.0` de cambio de código coreano–inglés, generado con tres motores abiertos `Qwen3-TTS-1.7B` y 80 voces, y una *model soup* seleccionada en desarrollo (`J_dev = 4,2073%`) libre de fugas.

Las innovaciones técnicas destacables son el uso nativo de la etiqueta de contexto para sesgo de vocabulario (recuperación de nombres personales coreanos no vistos del 69,17% al 90,00% con un 1,0% de falsos disparos), el endurecimiento contra bucles y alucinaciones con `suppress_tokens = null` (0 de 290 alucinaciones en silencio, 0 de 481 bucles), y la eliminación de disfluencias en dictado espontáneo (74,21% de muletillas eliminadas, 98,17% de limpieza LCS). El entrenamiento no emplea datos de AI Hub ni de Google SVQ, y `Gate 6B` se evalúa en régimen estrictamente zero-shot.

## Capacidades

- Reconocimiento automático de voz en coreano, inglés, japonés, alemán, francés y chino.
- Cambio de código coreano–inglés dentro de una misma locución (CER de 16,26% en HiKE 1.121, sin fugas CJK).
- Sesgo de vocabulario y de nombres propios en inferencia mediante la etiqueta de contexto.
- Eliminación de disfluencias y muletillas en dictado espontáneo.
- Robustez frente a alucinaciones y bucles en silencio y en audio sin habla.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`) desde la librería `transformers`.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo de ASR, no un LLM conversacional.
- No se documentan capacidades de visión ni de audio-evento.

## Casos de uso

- Dictado por voz en coreano: el modelo está endurecido contra bucles y alucinaciones (0/290 en silencio) y elimina muletillas, lo que lo hace adecuado para transcripción de notas habladas en tiempo real.
- Transcripción de conversaciones coreano–inglés en entornos bilingües (soporte, telemedicina, atención al cliente): su CER de 16,26% en HiKE 1.121 lo sitúa por delante de modelos 4 veces mayores en cambio de código.
- Sesgo de vocabulario para nombres propios en dictado empresarial: introduciendo una lista de nombres y términos por la etiqueta de contexto, la recuperación de nombres no vistos sube del 69,17% al 90,00%.
- Transcripción multilingüe en seis idiomas para subtitulado y actas: FLEURS medio de 5,77% (ko 4,33%, en 4,64%, ja 4,69%, de 5,07%, fr 5,42%, zh 10,49%).
- Despliegue en dispositivo y en borde: con 456M parámetros y pesos GGUF Q8_0 de 503,4 MiB puede ejecutarse en C++/`transcribe.cpp` sin GPU dedicada.
- Transcripción de audio con ruido de auriculares o micrófonos de consumo: CER de 11,20% en AirPods-53 (Q8_0) y 8,25%/13,58% en X1C para coreano/inglés.
- Sustitución de APIs cerradas de ASR en productos comerciales: la licencia Apache-2.0 y la ausencia de datos restringidos (0% AI Hub, 0% CC-BY-NC, 0% Google SVQ) permiten uso comercial sin ataduras.

## Benchmarks y rendimiento

| Modelo | Licencia | Params | Compuesto 7-bench ↑ | TeamUNIVA 16k / 8k ↓ | HiKE CS CER ↓ | AirPods-53 CER ↓ | X1C ko / en ↓ | Nombres no vistos (0 → sesgo) ↑ | Silencio-290 aluc. ↓ | FLEURS 6 idiomas medio ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| KoASR-Nano-450M (V5.1.3) | Apache-2.0 | 456M | 89,11% | 3,33% / 3,70% | 16,26% | 11,20% (Q8_0) | 8,25% / 13,58% | 69,17% → 90,00% | 0/290 | 5,77% |
| KoASR-Pico-300M (V5.1.3) | Apache-2.0 | 308M | 84,16% | 6,21% / 7,29% | 24,70% | 19,13% (Q8_0) | 12,00% / 25,93% | 65,42% → 86,25% | 0/290 | 19,90% |
| Cohere-Transcribe-2.0-Nano (base) | Apache-2.0 | 456M | 86,69% | 3,33% / 3,66% | 18,51% | 10,94% (BF16) | 6,94% / 14,82% | 54,17% (sin HW) | 0/290 | 5,20% |
| Cohere-Transcribe-2.0 (teacher 2.0B) | Apache-2.0 | 2.0B | 89,57% | 2,29% / 2,41% | 17,61% | 7,15% (BF16) | 5,48% / 4,94% | 61,67% (sin HW) | 0/290 | 3,95% |
| Qwen3-ASR-0.6B | Apache-2.0 | 600M | 79,22% | 4,88% / 5,43% | 27,82% | 17,69% | 12,41% / 13,58% | 53,33% | 87/290 | no disponible |
| whisper-large-v3-turbo | MIT | 809M | 73,03% | 3,49% / 3,80% | 33,79% | 14,86% | 10,89% / 18,52% | 60,83% | 229/290 | no disponible |
| kanana-2-o-1.3b | Kanana | 1,53B | 68,72% | 2,93% / 3,61% | 32,80% | 14,51% | 9,71% / 27,16% | 53,33% → 87,92% | 290/290 | ko+en |
| whisper-large-v3 | MIT | 1,55B | 69,44% | 3,19% / 3,47% | 55,73% | 15,34% | 9,85% / 11,11% | 62,92% | 257/290 | 5,26% |
| Qwen3-ASR-1.7B | Apache-2.0 | 1,7B | 81,80% | 3,35% / 3,66% | 28,59% | 12,85% | 8,53% / 12,35% | 62,50% | 90/290 | no disponible |
| qwen3_asr_1.7b_ko (TeamUNIVA) | Apache-2.0 | 1,7B | 79,05% | 2,86% / (truncado) | 24,05% | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: todos los modelos se evaluaron con el mismo pipeline de preprocesamiento y puntuación, con `suppress_tokens = null`. El resultado de `qwen3_asr_1.7b_ko` está parcialmente truncado en la información proporcionada.

## Requisitos de hardware

- Inferencia en BF16: ~0,9 GB de pesos (tamaño del repo 0,9 GB); VRAM estimada en torno a 1,5–2 GB contando activaciones y buffer de audio.
- Inferencia en GGUF Q8_0: 503,4 MiB de pesos; BF16 GGUF: 898,3 MiB.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, incluso integradas) y en CPU mediante `transcribe.cpp` o C++.
- GPU de datacenter recomendadas para alto rendimiento: A100, H100, L4 o T4; no se han publicado cifras específicas de throughput en esta información.
- Opciones de despliegue: `transformers` con `endpoints_compatible`, `transcribe.cpp`/`hex` para los GGUF, y despliegue en dispositivo en C++.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | KoASR-Nano-450M | Cohere-Transcribe-2.0 (2.0B) | Qwen3-ASR-0.6B | whisper-large-v3-turbo |
|---|---|---|---|---|
| Parámetros | 456M | 2,0B | 600M | 809M |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | MIT |
| Idiomas | 6 (ko, en, ja, de, fr, zh) | 6 | no disponible | multilingüe |
| Compuesto 7-bench | 89,11% | 89,57% | 79,22% | 73,03% |
| HiKE CS CER | 16,26% | 17,61% | 27,82% | 33,79% |
| Alucinaciones en silencio | 0/290 | 0/290 | 87/290 | 229/290 |
| Sesgo de vocabulario | Sí (etiqueta de contexto) | No disponible | No disponible | No disponible |

KoASR-Nano-450M se sitúa a 0,46 puntos del teacher 2.0B con un 77% menos de parámetros, y lo supera en cambio de código coreano–inglés y en nombres propios no vistos con sesgo. Frente a Qwen3-ASR-0.6B y whisper-large-v3-turbo gana en compuesto y robustez, aunque pierde ligeramente frente a whisper en X1C inglés (13,58% vs 11,11%) y en TeamUNIVA 16k (3,33% vs 3,49%).

## Limitaciones y advertencias

- El modelo está optimizado para coreano; el chino tiene un CER de 10,49% en FLEURS, notablemente peor que los otros idiomas (4–5%).
- `Cohere-Transcribe-2.0-Nano` base obtiene mejores cifras en algún benchmark aislado (X1C coreano 6,94% vs 8,25%, FLEURS medio 5,20% vs 5,77%); el fine-tuning mejora el compuesto global pero no todos los ejes.
- El sesgo de vocabulario introducido por etiqueta de contexto tiene un 1,0% de falsos disparos en negativos duros, lo que puede insertar términos no pronunciados en entornos ruidosos.
- Riesgo de alucinación no nulo fuera de las condiciones evaluadas: los 0/290 son en un conjunto específico de silencio; no hay garantía en audio arbitrario.
- No se han publicado datos de contexto máximo ni de latencia/throughput; la evaluación de producción requiere medición propia.
- Licencia Apache-2.0 permite uso comercial, pero el repo se publica a nombre de DictionLabs y la model card referencia repos bajo `minpeter`; conviene verificar la cadena de autoría antes de integrar en producto.
- Es un modelo de ASR: no de razonamiento conversacional ni de tool calling; no debe confiarse como generador de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/koasr-nano-450m
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Pesos GGUF: https://huggingface.co/minpeter/koasr-nano-450m-gguf
- Companion 308M: https://huggingface.co/minpeter/koasr-pico-300m
- Companion GGUF: https://huggingface.co/minpeter/koasr-pico-300m-gguf
- Colección KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
