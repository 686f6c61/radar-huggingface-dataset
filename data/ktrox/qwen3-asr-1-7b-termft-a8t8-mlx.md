# KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx

## Resumen

Qwen3-ASR-1.7B-TermFT-a8t8-mlx es un checkpoint de reconocimiento automatico del habla (ASR) en streaming para Apple Silicon, distribuido en formato MLX con cuantizacion mixta de 8 bits tanto en el codificador de audio como en el decodificador de texto. Lo publica el usuario KTrox y deriva de `MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit`, que a su vez es un ajuste fino del modelo original `Qwen/Qwen3-ASR-1.7B` de Alibaba. La aportacion concreta de esta variante es cuantizar a 8 bits las capas lineales del `audio_tower` (que en las conversiones estandar de MLX se mantienen en BF16), reduciendo el uso de memoria sin degradar la precision.

El modelo resuelve el dictado y la transcripcion multilingue en tiempo real sobre hardware de Apple, con soporte de hotwords personalizadas y decodificacion especulativa DFlash. Cubre 16 idiomas (chino, ingles, japones, coreano, espanol, frances, aleman, portugues, ruso, italiano, arabe, hindi, vietnamita, tailandes, indonesio y turco) con una tasa de error media del 5,42% en FLEURS-50.

Es relevante porque demuestra que es posible cuantizar el codificador de audio en MLX sin perdida de precision medible (0,00% de degradacion en 16 idiomas), algo que las conversiones convencionales evitan por riesgo de degradacion. Con 2.038 millones de parametros y 2,17 GB en disco, se posiciona como una opcion de referencia para aplicaciones de dictado tecnico en Macs con 16 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (audio_tower + decodificador de texto), formato MLX |
| Parametros totales | 2.038.052.480 (2,04 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina (group_size=64) en audio_tower y decodificador de texto; compatible con drafter DFlash 8-bit |
| Idiomas soportados | zh, en, ja, ko, es, fr, de, pt, ru, it, ar, hi, vi, th, id, tr (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un ASR de arquitectura encoder-decoder: un `audio_tower` que procesa la entrada de audio y un decodificador de texto que genera la transcripcion. Esta variante aplica cuantizacion afina de 8 bits con `group_size=64` a las capas lineales del `audio_tower` cuya dimension es divisible por 64, manteniendo el decodificador de texto tambien en 8 bits. Segun la model card, esto reduce la memoria pico de inferencia en 1,28 GB (-28,2%) y el tamano en disco en 293 MB (-11,9%) respecto al checkpoint upstream con audio en BF16, sin perdida de precision medible.

El ajuste fino de terminologia (TermFT) proviene del modelo upstream de MoYoYoTech, orientado a mejorar el reconocimiento de jerga tecnica, identificadores de codigo y nombres de frameworks. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es la cuantizacion del codificador de audio, que las conversiones estandar de MLX omiten, y la compatibilidad con decodificacion especulativa DFlash de 8 bits (drafter de 368 MiB), que alcanza una aceleracion de 3,69x con una tasa de aceptacion del 88,4%.

## Capacidades

- Transcripcion de voz a texto en 16 idiomas con deteccion automatica de idioma (parametro `language=None`).
- ASR en streaming en tiempo real, con latencia mediana de 163 ms entre fin de habla y resultado final en Swift.
- Soporte de hotwords y terminologia personalizada: tasa de acierto de terminologia del 76,9% en pruebas de dictado real.
- Dictado tecnico con cambio de codigo chino-ingles (code-switching) y reconocimiento de identificadores de codigo y jerga de desarrollo.
- Decodificacion especulativa DFlash de 8 bits para acelerar la inferencia.
- Supresion de alucinacion en silencio: 0,0% de falsos disparos en audio puramente silencioso.
- Integracion via `mlx_audio.stt` en Python y via cargadores MLX en Swift.

## Casos de uso

- Dictado tecnico para desarrolladores: el ajuste fino de terminologia y el soporte de hotwords permiten transcribir nombres de frameworks, identificadores y jerga de codigo con una tasa de acierto del 76,9%, adecuado para escribir codigo o documentacion por voz en un Mac.
- Transcripcion de reuniones multilingues: con 16 idiomas y deteccion automatica, puede procesar conversaciones con participantes de distintos paises; se recomienda fijar el idioma explicitamente cuando se conozca para evitar el caso limite de autodeteccion.
- Subtitulado en streaming: la latencia de 163 ms entre fin de habla y resultado final y el modo streaming lo hacen apto para subtitulos en directo en aplicaciones nativas de macOS.
- Asistentes de voz locales: al ejecutarse integramente en Apple Silicon con 3,5-3,8 GB de memoria pico, permite construir asistentes de voz sin enviar audio a la nube, relevante por privacidad.
- Notas de voz y actas automaticas: transcripcion por lotes de grabaciones con FLEURS-50 mostrando 5,42% de error medio en 16 idiomas, util para pipelines de post-procesado de audio.
- Aplicaciones de accesibilidad: dictado en tiempo real con supresion de alucinacion en silencio (0,0% de falsos disparos), lo que evita inserciones espurias cuando el usuario hace pausas.
- Investigacion en ASR multilingue: como checkpoint MLX cuantizado sirve de base para experimentos de cuantizacion y decodificacion especulativa en hardware Apple.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple M5 Max (128 GB, macOS 27.2.1) con FLEURS-50 (800 enunciados) y replay de streaming nativo en Swift Release:

| Metrica | Upstream TermFT-MLX-8bit (audio BF16) | Baseline Qwen3-1.7B-4bit (audio BF16) | Este modelo (TermFT-a8t8) |
|---|---:|---:|---:|
| Tamano en disco | 2,46 GB | 1,60 GB | 2,17 GB |
| Memoria pico FLEURS-50 | 4.539 MB | 3.656 MB | 3.258 MB |
| Memoria mediana FLEURS-50 | 4.008 MB | 3.141 MB | 2.911 MB |
| Error medio 16 idiomas FLEURS-50 | 5,42% | 6,65% | 5,42% |
| FLEURS-50 ZH / EN | 6,48% / 3,65% | 7,14% / 3,92% | 6,43% / 3,65% |
| Precision streaming Swift (con hotwords) | no disponible | 76,7% | 84,6% |
| Acierto de terminologia en streaming | no disponible | 65,4% | 76,9% |
| Latencia mediana stop-to-final (con DFlash) | no disponible | 188 ms | 163 ms |

Datos adicionales citados: 5,52% CER en FLEURS chino completo, 3,00% WER en FLEURS ingles completo, 110/110 en pruebas de autodeteccion de idioma en FLEURS, y 3,69x de aceleracion con el drafter DFlash (88,4% de tasa de aceptacion en audio de 41 s).

## Requisitos de hardware

- Memoria pico de inferencia: 3.258 MB en FLEURS-50 y aproximadamente 3,5-3,8 GB de proceso nativo total incluyendo buffer de streaming y drafter DFlash.
- Hardware objetivo: Macs Apple Silicon con 16 GB o mas de memoria unificada; recomendados M1/M2/M3 Pro, M4 y M5 con ancho de banda de 100 GB/s o superior.
- No recomendado para Macs de 8 GB con multitarea intensa; en ese caso la model card sugiere alternativas mas ligeras (Qwen3-ASR-0.6B-a8t4-mlx de 1,5 GB, Rumble-2-Flash-a8t8-mlx de 1,4 GB o Qwen3-ASR-1.7B-audio8-text4-mlx de 2,6 GB).
- Despliegue: `mlx_audio` (Python) o cargadores MLX en Swift; requiere versiones recientes que respeten las entradas de cuantizacion por capa. No compatible con cargadores antiguos que omiten la cuantizacion de `audio_tower`.
- Latencia: 163 ms medianos stop-to-final en streaming Swift con DFlash; aceleracion de 3,69x con decodificacion especulativa.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Error medio FLEURS-50 | Memoria pico | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx | 2,04 B | 16 | 5,42% | 3.258 MB | Apache 2.0 | MLX safetensors 8-bit |
| MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit | 2,04 B | 16 | 5,42% | 4.539 MB | Apache 2.0 | MLX safetensors (audio BF16) |
| mlx-community/Qwen3-ASR-1.7B-4bit | 2,04 B | 16 | 6,65% | 3.656 MB | Apache 2.0 | MLX safetensors 4-bit |
| Qwen/Qwen3-ASR-1.7B | 2,04 B | 16 | no disponible | no disponible | Apache 2.0 | safetensors |

La ventaja de esta variante frente al upstream es la reduccion de memoria (-28,2%) sin perdida de precision; frente al baseline de 4 bits, mejora la precision (5,42% frente a 6,65%) y el acierto de terminologia en streaming (+11,5 pp).

## Limitaciones y advertencias

- Caso limite de autodeteccion de idioma: aunque supero 110/110 pruebas en FLEURS, mostro un fallo de deteccion con bucle en una muestra de audiolibro en ingles de 23,3 s; se recomienda especificar el idioma explicitamente y mantener guardas de truncado por repeticion.
- Requisito de compatibilidad: los cargadores MLX antiguos que omiten la cuantizacion de `audio_tower` no pueden cargar los pesos de audio de 8 bits.
- Cobertura de benchmarks limitada: todas las mediciones se hicieron en un M5 Max de 128 GB; no se probo la latencia de swap bajo presion severa de memoria en Macs de 8 GB.
- Uso en Macs de 8 GB no recomendado con multitarea intensa, dado el pico de 3,5-3,8 GB del proceso.
- Riesgo de alucinacion en audio silencioso reducido a 0,0% segun la model card, pero no se documentan tasas de alucinacion en audio ruidoso o con solapamiento de hablantes.
- No se detallan sesgos de genero, dialecto o acento en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base encadenados (Qwen y el ajuste de MoYoYoTech).
- Solo funciona en Apple Silicon via MLX; no hay soporte para CUDA ni otros backends en esta distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Modelo base intermedio: https://huggingface.co/MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Baseline de 4 bits: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-4bit
- Alternativa ligera (0.6B): https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Alternativa Rumble-2-Flash: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Alternativa audio8/text4: https://huggingface.co/Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx
