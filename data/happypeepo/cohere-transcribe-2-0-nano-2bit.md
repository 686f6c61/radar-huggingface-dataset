# happypeepo/cohere-transcribe-2.0-nano-2bit

## Resumen

Cohere Transcribe 2.0 Nano 2-bit es una cuantización mixta de precisión reducida del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario happypeepo. El resultado es un checkpoint MLX de apenas 191,4 MB en disco que mantiene el soporte para 14 idiomas y está pensado como motor de baja memoria opcional (`nano-q2`) dentro de la aplicación Cadence. Su relevancia radica en que permite ejecutar ASR multilingüe en hardware Apple Silicon con un consumo de memoria en reposo de 250,4 MB y latencias de 100-164 ms por clip en inglés, es decir, entre 92 y 116 veces más rápido que tiempo real en un M4 de 24 GB.

El modelo base es un sistema ASR de CohereLabs con 442.536.960 parámetros totales (dato real de safetensors), del que esta variante conserva la arquitectura `cohere_asr_v2`. La cuantización reduce el peso a 2,917 bits por peso de código (3,399 bits por peso incluyendo escalas y sesgos afines), aplicando precisión mixta: 2 bits en las capas feed-forward tempranas y medias del encoder, 3 bits en las capas tardías del encoder, atención y convoluciones pointwise, 4 bits en el decoder y 5 bits en los embeddings atados.

La ficha se centra en esta variante cuantizada, no en el modelo original. La licencia Apache-2.0 se hereda del modelo base y permite uso comercial. No hay pipeline declarado en Hugging Face ni resultados de benchmarks del modelo original en la información disponible; todos los datos de rendimiento proceden de la model card del autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (encoder-decoder para ASR, según tag del modelo base) |
| Parametros totales | 442.536.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit mixta (2/3/4/5 bits según capa), grupo de 64, block error compensation |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Bits por peso | 2,917 bits/peso de código; 3,399 bits/peso con escalas y sesgos |
| Tamano en disco | 191,4 MB |
| Memoria en reposo (M4 24 GB) | 250,4 MB RSS |
| Memoria pico (M4 24 GB) | 270,4 MB RSS |
| Cabezas eliminadas | `word_timestamp_head`, `word_boundary_head` |
| Limite de cache recomendado | 8 MB (MLX allocator) |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-2.0-nano` es un sistema ASR etiquetado como `cohere_asr_v2`, con 442,5 millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens de audio ni si hubo etapas de RLHF o ajuste fino supervisado. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de inferencia.

La contribución técnica de esta variante es la receta de cuantización mixta: se asignan 2 bits a las capas feed-forward tempranas y medias del encoder (`encoder.layers.1-9`) con compensación de error por bloques y `group_size=64`; 3 bits a las capas tardías del encoder, la atención y las convoluciones pointwise; 4 bits al decoder; y 5 bits a los embeddings atados (`embed_tokens`). Además se eliminan las cabezas `word_timestamp_head` y `word_boundary_head`, lo que reduce el peso y el consumo, pero elimina la funcionalidad de marcas temporales a nivel de palabra. El resultado es un checkpoint MLX optimizado para Apple Silicon.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción multilingüe con tasas de error por idioma que van del 3,58% (coreano, CER) al 12,59% (polaco, WER) según la evaluación FLEURS del autor.
- Inferencia de baja latencia en Apple Silicon (92-116× tiempo real en inglés sobre M4).
- Ejecución con huella de memoria muy reducida (250,4 MB en reposo, 270,4 MB en pico).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.
- No se documenta modo thinking ni capacidades especiales adicionales.
- Limitación funcional: al eliminar `word_timestamp_head` y `word_boundary_head`, no se dispone de marcas temporales a nivel de palabra.

## Casos de uso

- Transcripción en tiempo real en portátiles Apple Silicon: el modelo procesa audio a 92-116× tiempo real con 250 MB de memoria, por lo que puede ejecutarse en segundo plano mientras el usuario trabaja en un MacBook sin comprometer el resto de aplicaciones.
- Subtitulado y actas de reuniones: con una WER del 7,48% en AMI Meetings según el autor, es adecuado para generar transcripciones de reuniones en inglés y otros idiomas, aceptando la ausencia de timestamps por palabra.
- Aplicaciones de dictado offline: al ser un checkpoint MLX de 191 MB y licencia Apache-2.0, puede integrarse en apps de escritorio o móviles con Apple Silicon que requieran privacidad total sin enviar audio a la nube.
- Procesamiento por lotes de audio multilingüe: los 14 idiomas soportados permiten transcribir corpus de investigación en varios idiomas con un único modelo y un coste de memoria mínimo.
- Transcripción de podcasts y contenido largo: la velocidad de 92-116× tiempo real permite procesar horas de audio en minutos en un solo equipo de consumo.
- Sistemas embebidos o con restricciones de memoria: los 191 MB en disco y 270 MB en pico lo hacen viable en entornos donde un modelo ASR convencional no cabría.
- Herramientas de accesibilidad: transcripción local de voz a texto para personas con discapacidad auditiva, sin dependencia de servicios externos.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización sobre Apple M4 (24 GB) con 700 clips FLEURS para la comparativa de tiers y 100 clips por split para el holdout en inglés.

Comparativa de tiers (700 clips FLEURS):

| Tier | Disco (MB) | RSS reposo (MB) | RSS pico (MB) | p50 (ms) | p95 (ms) | Error 14 idiomas (%) | Δ vs Q4 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q4 baseline | 367,1 | 371,3 | 673,5 | 130,5 | 212,1 | 6,42% | — |
| Q3 default | 219,5 | 277,3 | 297,1 | 136,2 | 220,3 | 6,57% | +0,15 |
| Q2 (este modelo) | 191,4 | 250,4 | 270,4 | 143,1 | 229,9 | 7,02% | +0,60 |

Holdout público en inglés (n=100 clips/split, normalizador Whisper):

| Dataset | WER Q2 (%) | p50 Q2 | RTFx Q2 | WER Q3 (%) | WER Q4 (%) |
|---|---:|---:|---:|---:|---:|
| FLEURS English | 6,66% | 99,8 ms | 92,2× | 6,32% | 6,18% |
| LibriSpeech Clean | 1,14% | 164,1 ms | 99,8× | 1,11% | 1,14% |
| LibriSpeech Other | 3,35% | 157,2 ms | 98,2× | 2,90% | 2,67% |
| Common Voice En | 8,93% | 99,7 ms | 116,2× | 8,62% | 7,43% |
| AMI Meetings | 7,48% | 113,4 ms | 98,2× | 7,76% | 7,37% |
| Earnings 22 | 8,93% | 163,8 ms | 99,8× | 8,49% | 8,52% |

Desglose FLEURS por idioma (50 clips/idioma; CER para ja, ko, zh; WER para el resto):

| Idioma | Código | Tasa de error | Idioma | Código | Tasa de error |
|---|---|---:|---|---|---:|
| Inglés | en | 5,79% | Neerlandés | nl | 7,03% |
| Francés | fr | 6,86% | Polaco | pl | 12,59% |
| Alemán | de | 4,19% | Chino* | zh | 7,90% |
| Italiano | it | 5,22% | Japonés* | ja | 5,51% |
| Español | es | 4,37% | Coreano* | ko | 3,58% |
| Portugués | pt | 7,65% | Vietnamita | vi | 8,52% |
| Griego | el | 11,12% | Árabe | ar | 7,99% |

Las mayores regresiones frente a Q4 son polaco (+3,00 pp), griego (+1,79 pp) y vietnamita (+1,44 pp); el coreano (3,58%) mejora a Q3 (4,81%).

## Requisitos de hardware

- VRAM/RAM estimada: 250,4 MB en reposo y 270,4 MB en pico sobre Apple M4 de 24 GB (memoria unificada). No se dispone de medidas para otras plataformas.
- GPU recomendadas: Apple Silicon (M-series) con MLX; el autor reporta medidas en M4. No hay datos para NVIDIA, AMD ni otras GPU.
- GPU de consumo: cabe holgadamente en cualquier Mac con Apple Silicon; no se documenta compatibilidad con GPU de consumo NVIDIA o AMD.
- Despliegue: librería MLX y la aplicación Cadence (motor `nano-q2`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 99,7-164,1 ms por clip en inglés y RTFx de 92,2-116,2× en M4. p95 de 229,9 ms en la comparativa de 700 clips FLEURS.
- Configuración recomendada: límite de cache del allocator MLX de 8 MB (`cadence_recipe.cache_limit_mb = 8`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano 2-bit (este) | 442,5 M | no disponible | 14 | Apache-2.0 | safetensors MLX | 191,4 MB, 250,4 MB RSS, 7,02% error 14 idiomas |
| Cohere Transcribe 2.0 Nano Q3 | 442,5 M | no disponible | 14 | Apache-2.0 | safetensors MLX | 219,5 MB, 277,3 MB RSS, 6,57% error |
| Cohere Transcribe 2.0 Nano Q4 | 442,5 M | no disponible | 14 | Apache-2.0 | safetensors MLX | 367,1 MB, 371,3 MB RSS, 6,42% error |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 442,5 M | no disponible | 14 | Apache-2.0 | no disponible | Modelo original sin cuantizar |

Las tres variantes comparten arquitectura y parámetros; las diferencias están en tamaño, memoria y precisión. No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce una degradación medible: +0,60 pp de error en la media de 14 idiomas frente a Q4, con regresiones notables en polaco (+3,00 pp), griego (+1,79 pp) y vietnamita (+1,44 pp).
- Las cabezas `word_timestamp_head` y `word_boundary_head` están eliminadas, por lo que no hay marcas temporales a nivel de palabra; esto limita el subtitulado preciso y la alineación forzada.
- El modelo está empaquetado para MLX y Apple Silicon; no hay evidencia de funcionamiento en otras plataformas o runtimes.
- No se documentan sesgos específicos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación en ASR: no se documenta, pero es inherente a los sistemas de transcripción, especialmente con audio ruidoso o acentos no representados.
- El rendimiento por idioma es desigual: polaco (12,59%) y griego (11,12%) presentan tasas de error muy superiores al inglés (5,79%) o al español (4,37%).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- No hay pipeline declarado en Hugging Face ni descargas ni likes, lo que indica un modelo recién publicado y sin validación comunitaria.
- Las métricas provienen únicamente del autor de la cuantización; no hay evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happypeepo/cohere-transcribe-2.0-nano-2bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio Cadence: https://github.com/happypeepo/Cadence
