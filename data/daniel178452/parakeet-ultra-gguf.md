# Daniel178452/parakeet-ultra-gguf

## Resumen

Parakeet Ultra en GGUF es una conversión al formato GGUF del modelo Parakeet Ultra de Moondream, que a su vez es un ajuste fino (post-entrenamiento) del Parakeet TDT 0.6B v3 de NVIDIA. El modelo realiza reconocimiento automático del habla (ASR) sobre 25 idiomas europeos, incluyendo el portugués, el español, el inglés, el alemán, el francés y la mayoría de lenguas eslavas, bálticas y nórdicas. La conversión a GGUF la llevó a cabo handy-computer para ejecutarse con el motor transcribe.cpp, y este repositorio de Daniel178452 es una copia fiel sin modificaciones (mismo SHA-256) que sirve como espejo de respaldo.

La relevancia del modelo radica en su eficiencia: con 627 millones de parámetros y una única cuantización Q8_0 de 740 MB, transcribe 10 segundos de audio en 0,66 segundos solo con CPU y en 0,13 segundos con una RTX 3060. Según la model card, obtiene el menor error en portugués de Brasil de su catálogo (12,95% de WER medio en tres conjuntos), por delante de Whisper Large v3 (13,00%) y Whisper Turbo (13,51%), y supera al Parakeet v3 original en todos los grupos medidos por Moondream (3,96% frente a 4,65% en FLEURS en portugués).

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), una combinación habitual en la familia Parakeet de NVIDIA para ASR de alto rendimiento y baja latencia. El modelo está pensado para transcripción local sin conexión, con una pequeña cabeza de detección de voz que segmenta grabaciones largas en fragmentos de hasta 30 segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627.265.543 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 30 s) |
| Tipos de cuantización | Q8_0 (única disponible en el repo) |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es el Parakeet TDT 0.6B v3 de NVIDIA, un modelo ASR de la familia Parakeet construido sobre FastConformer (una variante eficiente de Conformer con atención submuestreada) y un decodificador de tipo Transducer TDT, que predice conjuntamente tokens y duraciones para reducir la latencia de decodificación y mejorar la alineación temporal. Moondream realizó un post-entrenamiento sobre este modelo para obtener Parakeet Ultra, mejorando los resultados respecto al original en todos los grupos evaluados.

La conversión a GGUF la realizó handy-computer para el motor transcribe.cpp, que lee audio WAV de 16 kHz mono y ejecuta la inferencia con soporte opcional de Vulkan para GPU. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla. La innovación destacable es la cabeza de detección de voz que permite procesar grabaciones largas cortándolas en las pausas en segmentos de hasta 30 segundos, lo que habilita la transcripción de audio de duración arbitraria sin intervención manual.

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos, con portugués de Brasil entre ellos.
- Detección de actividad de voz integrada para segmentar audio largo en pausas.
- Procesamiento de audio de hasta 30 segundos por segmento, con encadenamiento para grabaciones más largas.
- Ejecución local sin conexión a internet, con el audio sin salir del equipo.
- Inferencia en CPU con rendimiento usable (0,66 s por cada 10 s de audio) y aceleración por GPU (Vulkan) cuando está disponible.
- Salida en formatos de subtítulos como SRT mediante la CLI de surr.
- No se ha documentado soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio de duración arbitraria segmentando en pausas y genera subtítulos SRT, sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Dictado por voz en el escritorio: la integración con surr permite mantener una tecla, hablar y soltar para pegar el texto en el cursor, con latencia de 0,66 s por 10 s de audio solo en CPU.
- Subtitulado de vídeo en varios idiomas europeos: al cubrir 25 idiomas, un mismo pipeline puede generar subtítulos para contenido en inglés, alemán, francés, español, italiano, portugués, lenguas eslavas, bálticas y nórdicas.
- Transcripción de archivos de audio o vídeo por lotes desde la CLI: `surr --transcribe archivo.mp3 --provider local --model parakeet-ultra-q8_0 --language pt --output archivo.srt` permite automatizar la conversión en scripts.
- Despliegue en equipos sin GPU: al caber en 740 MB y ejecutarse en CPU, es adecuado para portátiles modestos, mini-PC o servidores sin acelerador, con un rendimiento 15 veces superior al Whisper Turbo según la model card.
- Investigación en ASR multilingüe: el modelo sirve como línea base reproducible en formato GGUF para comparar WER entre idiomas europeos con un motor ligero como transcribe.cpp.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones presenciales en el propio dispositivo, sin dependencia de servicios externos.

## Benchmarks y rendimiento

Datos publicados en la model card (WER, menor es mejor):

| Modelo | WER medio en pt-BR (3 conjuntos) |
|---|---|
| Parakeet Ultra (Q8_0) | 12,95% |
| Whisper Large v3 | 13,00% |
| Whisper Turbo | 13,51% |

| Modelo | WER en FLEURS pt |
|---|---|
| Parakeet Ultra | 3,96% |
| Parakeet v3 original | 4,65% |

Rendimiento de inferencia declarado:

| Escenario | Tiempo para 10 s de audio |
|---|---|
| Solo CPU | 0,66 s |
| RTX 3060 | 0,13 s |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al tratarse de un modelo exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo Q8_0 ocupa 740 MB, por lo que la huella en memoria es del orden de 1 GB o inferior.
- GPU recomendadas: RTX 3060 (0,13 s por 10 s de audio según la model card); cualquier GPU compatible con Vulkan puede acelerar la inferencia mediante `-DTRANSCRIBE_VULKAN=ON`.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de memoria libre; también funciona solo en CPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), surr (aplicación de escritorio con catálogo de modelos locales), y descarga directa mediante `huggingface_hub` o `curl`.
- Latencia y throughput: 0,66 s por 10 s de audio en CPU y 0,13 s en RTX 3060; el motor requiere audio WAV de 16 kHz mono, por lo que la conversión previa con ffmpeg añade coste.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | WER pt-BR (medio) |
|---|---|---|---|---|---|
| Parakeet Ultra GGUF (este) | 627 M | 25 europeos | GGUF (transcribe.cpp) | CC-BY 4.0 | 12,95% |
| Whisper Large v3 | no disponible en la información | multilingüe amplio | varios | MIT (habitual) | 13,00% |
| Whisper Turbo | no disponible en la información | multilingüe amplio | varios | MIT (habitual) | 13,51% |
| Parakeet TDT 0.6B v3 (original) | ~600 M | multilingüe | NeMo | no disponible en la información | 4,65% en FLEURS pt |

La comparativa se limita a los datos aportados por la model card; no se dispone de cifras de parámetros ni licencias de los modelos Whisper en la información proporcionada.

## Limitaciones y advertencias

- Solo realiza ASR: no genera texto libre, no razona, no escribe código ni procesa imágenes.
- La cobertura lingüística se limita a 25 idiomas europeos; no incluye lenguas asiáticas, africanas ni americanas distintas del portugués de Brasil.
- Los segmentos de audio se limitan a 30 segundos; grabaciones más largas dependen de la segmentación por detección de voz, que puede fallar en audio con ruido o sin pausas claras.
- El motor transcribe.cpp solo lee WAV de 16 kHz mono, lo que exige conversión previa de otros formatos.
- No se dispone de información sobre sesgos, tasas de alucinación ni robustez ante acentos no representados en el entrenamiento.
- La licencia CC-BY 4.0 permite uso comercial con atribución; es necesario citar a los autores originales (NVIDIA, Moondream, handy-computer) y conservar el aviso de licencia.
- Este repositorio es una copia espejo; la versión canónica y sus actualizaciones están en handy-computer/parakeet-ultra-gguf, por lo que conviene verificar el SHA-256 antes de usar el archivo.
- El rendimiento medido en la model card corresponde a una RTX 3060 y a conjuntos concretos de pt-BR; los resultados en otros idiomas o dominios pueden diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/parakeet-ultra-gguf
- Modelo original de Moondream: https://huggingface.co/moondream/parakeet-ultra
- Conversión original de handy-computer: https://huggingface.co/handy-computer/parakeet-ultra-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Proyecto surr: https://github.com/DanielFreitasDev/surr
- Paper de FastConformer: https://arxiv.org/abs/2305.05084
- Paper de Parakeet/ASR relacionado: https://arxiv.org/abs/2304.06795
- Paper adicional citado en los tags: https://arxiv.org/abs/2509.14128
- Licencia CC-BY 4.0: https://huggingface.co/Daniel178452/parakeet-ultra-gguf/blob/main/LICENSE
