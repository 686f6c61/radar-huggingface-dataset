# ConwayResearch/Underdog-Bark-3.0-Clean

## Resumen

Underdog Bark 3.0 Clean es un modelo de reconocimiento automatico del habla (ASR) en ingles de 0,6 mil millones de parametros, desarrollado por ConwayResearch (Loyal AI) como un ajuste fino (finetune) de NVIDIA Parakeet TDT 0.6B v3. Su rasgo diferencial es que incorpora eliminacion de disfluencias de forma nativa: descarta muletillas ("um", "uh"), frases de relleno ("you know", "I mean"), falsos arranques y palabras repetidas, de modo que la salida es texto limpio listo para usar sin necesidad de un segundo modelo de postprocesado.

El modelo se distribuye en un paquete de 180 MB (aproximadamente 1,25 GB en memoria una vez descomprimido), lo que lo situa en la categoria de modelos ejecutables en dispositivo (on-device), incluido iPhone. La ficha tecnica del autor lo enmarca en la familia Bark junto a las variantes Plus (transcripcion verbatim) y Pro.

Su relevancia actual radica en la combinacion de tamano reducido y precision competitiva: en las siete tareas en ingles del Open ASR Leaderboard, la variante Plus obtiene un 4,76 % de WER medio, por delante de Parakeet TDT 0.6B v3 (4,94 %), Qwen3-ASR-0.6B (5,16 %) y Whisper large-v3 (6,04 %). La version Clean, orientada a dictado, obtiene un 4,08 % de WER frente a transcripciones limpias de DisfluencySpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Parakeet TDT 0.6B v3; el autor no detalla la arquitectura interna) |
| Parametros totales | 0,6 mil millones (0,6B) |
| Parametros activos | No aplica (no es una arquitectura MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Low-bit (tag declarado); el autor indica formato de 4 bits en Bark 2.0, pero para Clean no se especifican variantes de cuantizacion adicionales |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | No disponible (repo en libreria transformers; tamano del repo 0,2 GB / 180 MB de descarga) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de NVIDIA Parakeet TDT 0.6B v3, un modelo ASR de 0,6B parametros. El autor no proporciona detalles sobre la arquitectura interna especifica (tipo de encoder/decoder, mecanismo de atencion ni longitud de contexto), por lo que estos datos deben considerarse no disponibles. Adicionalmente, la model card lo vincula al articulo arXiv:2406.08820 sobre DisfluencySpeech, que describe el conjunto de datos de conversacion no guionizada empleado para evaluar y, presumiblemente, entrenar la capacidad de limpieza de disfluencias.

El entrenamiento se ha realizado como finetune del modelo base para especializarlo en dictado y transcripciones legibles, en lugar de preservar verbatim cada vacilacion del hablante. El modelo se distribuye en regimen de baja precision (low-bit) con un paquete de 180 MB y soporte declarado para MLX y Apple Silicon, lo que sugiere una orientacion a inferencia en dispositivo. No se han publicado detalles sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de tecnicas como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con salida de texto.
- Eliminacion nativa de disfluencias: muletillas ("um", "uh"), frases de relleno ("you know", "I mean"), falsos arranques y palabras repetidas.
- Transcripcion orientada a dictado y notas de reunion, con salida directamente utilizable.
- Ejecucion on-device con soporte para Apple Silicon via MLX.
- Compatibilidad con la libreria transformers y endpoints compatibles.
- Capacidad de transcripcion verbatim heredada (comparativamente menor en la variante Clean frente a la verbatim Bark 3.0, segun los benchmarks del autor).
- No consta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Dictado en aplicaciones de productividad: el modelo convierte voz en texto directamente utilizable gracias a la eliminacion integrada de muletillas, sin necesidad de un segundo modelo de limpieza en el pipeline.
- Notas de reunion en dispositivo: con despliegue on-device (1,25 GB en memoria) permite transcribir conversaciones en un Mac o iPhone sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistentes de voz en movil: el paquete de 180 MB y el soporte MLX/Apple Silicon facilitan la integracion en aplicaciones iOS con inferencia local.
- Procesamiento de audio de reuniones y llamadas: la variante Clean reduce el ruido textual (vacilaciones y repeticiones) que degradan la legibilidad de transcripciones destinadas a busqueda o indexacion.
- Transcripcion de material oral para documentacion tecnica: en grabaciones de notas de ingenieria o clases, el modelo entrega texto limpio con WER de 1,71 % en LibriSpeech clean y 3,78 % en LibriSpeech other.
- Pipelines de subtitulado o contenido editorial: al eliminar falsos arranques y repeticiones, reduce la post-edicion manual necesaria antes de publicar transcripciones.
- Evaluacion e investigacion en ASR: al proceder de Parakeet TDT 0.6B v3 y publicar resultados sobre el Open ASR Leaderboard, sirve como punto de referencia para experimentos de limpieza de disfluencias.

## Benchmarks y rendimiento

Resultados publicados por el autor. WER (%) — menor es mejor.

### Limpieza de disfluencias (DisfluencySpeech, 250 clips)

| Modelo | Descarga | Frente a transcripciones limpias | Frente a transcripciones verbatim |
|---|--:|--:|--:|
| Bark 3.0 Clean | 180 MB | 4,08 | 13,85 |
| Bark 2.0 | 472 MB | 3,83 | 13,01 |
| Bark 3.0 (verbatim) | 163 MB | 16,53 | 3,15 |

### Habla ordinaria (Open ASR Leaderboard, siete conjuntos en ingles)

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Bark 3.0 Clean | 180 MB | 1,71 | 3,78 | 12,12 | 8,55 | 9,76 | 2,66 | 2,23 | 5,83 |
| Bark 2.0 | 472 MB | 2,94 | 5,21 | 16,16 | 11,08 | 10,56 | 3,47 | 2,90 | 7,48 |

### Referencia: reconocimiento verbatim de la familia y modelos externos

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Bark 3.0 Pro | 1.254 MB | 1,38 | 3,11 | 7,16 | 5,65 | 7,46 | 3,54 | 1,70 | 4,29 |
| Bark 3.0 Plus | 180 MB | 1,71 | 3,82 | 7,76 | 6,70 | 7,77 | 3,64 | 1,92 | 4,76 |
| Bark 3.0 | 163 MB | 1,89 | 4,08 | 7,82 | 7,05 | 7,95 | 3,72 | 2,05 | 4,94 |
| Phonon-2 | 164 MB | 1,73 | 3,92 | 9,32 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Parakeet TDT 0.6B v3 | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,05 | 4,94 |
| Qwen3-ASR-0.6B | 1.876 MB | 1,70 | 4,01 | 9,33 | 7,83 | 7,62 | 2,74 | 2,90 | 5,16 |
| Whisper large-v3 | 9.261 MB | 1,56 | 3,52 | 13,63 | 7,99 | 8,35 | 2,71 | 4,53 | 6,04 |
| Whisper large-v3-turbo | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |

Nota: las referencias del Open ASR Leaderboard son verbatim, por lo que cada muletilla o repeticion que Bark 3.0 Clean elimina de forma deliberada penaliza su WER en AMI, GigaSpeech y Earnings-22.

## Requisitos de hardware

- Memoria en inferencia: aproximadamente 1,25 GB una vez descomprimido, segun el autor.
- Descarga: 180 MB (repo de 0,2 GB).
- GPU recomendadas: no se especifican modelos concretos; el paquete declara soporte MLX y Apple Silicon para ejecucion en chips Apple.
- Compatibilidad con GPU de consumo: si, el tamano reducido (0,6B parametros, ~1,25 GB en memoria) permite su ejecucion en hardware de consumo segun la informacion disponible.
- Opciones de despliegue: libreria transformers, endpoints compatibles y MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | WER medio (7 sets) | Licencia | Idiomas |
|---|---|---|--:|---|---|
| Bark 3.0 Clean | 0,6B | 180 MB | 5,83 (con limpieza de disfluencias) | CC-BY-NC-4.0 | Ingles |
| Bark 3.0 Plus | 0,6B | 180 MB | 4,76 (verbatim) | No disponible | Ingles |
| Parakeet TDT 0.6B v3 | 0,6B | 2.508 MB | 4,94 (verbatim) | No disponible en la informacion | No disponible |
| Qwen3-ASR-0.6B | 0,6B | 1.876 MB | 5,16 (verbatim) | No disponible en la informacion | No disponible |
| Whisper large-v3 | No disponible | 9.261 MB | 6,04 (verbatim) | No disponible en la informacion | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin licencia adicional; es una restriccion critica para cualquier despliegue en producto.
- Solo soporta ingles; no esta entrenado para otros idiomas segun la informacion disponible.
- La eliminacion de disfluencias es deliberada y cambia el estilo de salida: si se necesita transcripcion verbatim (por ejemplo, en analisis linguistico o forense), esta variante no es adecuada y debe usarse Bark 3.0 o Bark 3.0 Plus.
- El WER en conjuntos con referencias verbatim (AMI 12,12 %, Earnings-22 8,55 %, GigaSpeech 9,76 %) empeora por el propio diseño de limpieza, no necesariamente por errores de reconocimiento.
- No se han documentado sesgos, tasas de alucinacion ni comportamiento en audio con ruido intenso, acentos no nativos o solapamiento de hablantes.
- No se especifican la longitud de contexto ni el formato exacto de pesos, lo que complica la planificacion de despliegues en produccion.
- El autor no detalla el dataset de entrenamiento ni si hubo tecnicas de alineacion; la reproducibilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Clean
- Variante verbatim Bark 3.0 Plus: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Plus
- Variante Bark 3.0 Pro: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Pro
- Version anterior Bark 2.0: https://huggingface.co/ConwayResearch/bark-0.6B-4bit-v2.0
- Modelo base NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Pagina del modelo de Loyal AI: https://loyal.ai/bark
- Web del autor: https://loyal.ai/
- DisfluencySpeech (arXiv:2406.08820): https://arxiv.org/abs/2406.08820
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
