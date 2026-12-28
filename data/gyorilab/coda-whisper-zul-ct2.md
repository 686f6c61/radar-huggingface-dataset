# gyorilab/coda-whisper-zul-ct2

## Resumen

`gyorilab/coda-whisper-zul-ct2` es la versión en CTranslate2 con cuantización int8 de `dsfsi-anv/whisper-large-v3-turbo-anv-zul`, un modelo de reconocimiento automático del habla (ASR) para zulú desarrollado por el proyecto CODA (Northeastern University). Deriva de Whisper large-v3-turbo de OpenAI, afinado por el grupo Data Science for Social Impact de la Universidad de Pretoria sobre el corpus African Next Voices (Swivuriso) y, en esta versión, adaptado específicamente a grabaciones de sala con eco, ruido de fondo y voces superpuestas mediante salas y ruido simulados.

El problema que resuelve es el reconocimiento de zulú en condiciones acústicas realistas: sobre clips retenidos de African Next Voices reduce la tasa de error de palabras (WER) de 0,014 a 0,009 en audio limpio y de 0,113 a 0,038 en sala ruidosa (criterio de evaluación permisivo con palabras unidas y una letra de diferencia en cinco admitida como correcta, dado que la ortografía varía entre anotadores). Su relevancia radica en la disponibilidad de un modelo compacto (repo de 0,8 GB) listo para inferencia en CPU o GPU con CTranslate2, para un idioma minoritario escasamente cubierto por los modelos ASR comerciales.

Conviene señalar que Whisper no dispone de token de zulú, por lo que la model card indica decodificar forzando el token de inglés (`en`) y con `condition_on_previous_text=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), base large-v3-turbo, convertido a CTranslate2 |
| Parametros totales | No disponible (large-v3-turbo de OpenAI: 809 M; dato no confirmado en la informacion proporcionada) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (por ser un modelo Whisper se asume ventana de audio de 30 s, dato no explicito en la informacion proporcionada) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Zulú (`zu`), con decodificacion via token de ingles (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 |
| Libreria | ctranslate2 |
| Tamano del repo | 0,8 GB |
| Modelo base | dsfsi-anv/whisper-large-v3-turbo-anv-zul |
| Fecha de creacion | 2026-12-26 |

## Arquitectura y entrenamiento

Sigue la arquitectura encoder-decoder de Whisper large-v3-turbo de OpenAI (MIT), con unas 809 M de parametros según los datos públicos de la familia large-v3-turbo (no detallados en la información proporcionada). El punto de partida es el afinado `dsfsi-anv/whisper-large-v3-turbo-anv-zul` del grupo Data Science for Social Impact (Universidad de Pretoria), entrenado sobre el corpus de voz African Next Voices (Swivuriso, CC BY 4.0), descrito en el artículo arXiv:2512.02201.

Sobre esa base, CODA aplica un ajuste adicional con salas y ruido simulados: utiliza la base de datos Room Impulse Response and Noise Database (OpenSLR 28, Apache 2.0) para generar respuestas de impulso de sala y ruido, modelando eco, ruido de fondo y otras voces. No se indica en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. Por último, el modelo se exporta a CTranslate2 con cuantización int8, lo que reduce el peso del repo a 0,8 GB para facilitar el despliegue en inferencia.

## Capacidades

- Reconocimiento automático del habla en zulú, orientado a grabaciones de sala con eco, ruido de fondo y voces de terceros.
- Mejora sustancial en condiciones ruidosas: WER de 0,038 frente a 0,113 del modelo fuente en clips retenidos de African Next Voices.
- Inferencia optimizada mediante CTranslate2 (int8), apta para ejecución en CPU y GPU.
- Manejo de la variabilidad ortográfica del zulú según la métrica permisiva del autor (palabras unidas y una letra de diferencia en cinco consideradas correctas).
- Decodificación controlada mediante token `en` y `condition_on_previous_text=False`.
- No dispone de reconocimiento de idioma nativo para zulú (Whisper carece de token `zu`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y clases en zulú: el modelo está entrenado con salas simuladas y ruido, por lo que puede transcribir audio captado en una sala con eco y varias voces.
- Subtitulado y actas para medios locales: con 0,8 GB en CTranslate2 int8, puede desplegarse en servidores modestos para transcripción por lotes de archivos en zulú.
- Investigación lingüística: la tolerancia a variación ortográfica permite generar transcripciones utilizables para análisis morfológico y léxico del zulú.
- Accesibilidad en servicios públicos: enriquecimiento de llamadas grabadas o atención ciudadana en zulú, procesando audio con ruido de fondo típico de llamadas telefónicas o salas de atención.
- Documentación oral de campo: transcripción de entrevistas y grabaciones etnográficas en zulú en dispositivos con GPU consumer o CPU.
- Asistencia sanitaria: captura de notas habladas en zulú en consultas donde la calidad del audio es limitada (ruido ambiente, voces cruzadas), aprovechando la ganancia de WER en condiciones ruidosas.

## Benchmarks y rendimiento

Word error rate sobre clips retenidos de African Next Voices (audio limpio / sala ruidosa), según la métrica del autor (palabras unidas y hasta una letra de diferencia en cinco cuentan como correctas):

| Modelo | Limpio | Ruidoso |
|---|---|---|
| Modelo fuente (`dsfsi-anv/whisper-large-v3-turbo-anv-zul`) | 0,014 | 0,113 |
| Este modelo (`coda-whisper-zul-ct2`) | 0,009 | 0,038 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros estándares, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,8 GB en int8; en GPU se requieren aproximadamente 1–2 GB de VRAM adicionales para buffers de activación e inferencia, siendo ejecutable en CPU.
- GPU recomendadas: cualquier GPU NVIDIA con compute capability compatible con CTranslate2 (por ejemplo, RTX 3050/4060 en adelante para gamas consumer, A100/H100 para despliegue a gran escala).
- Cabe en GPU consumer de gama media y baja gracias a la cuantización int8.
- Opciones de despliegue: CTranslate2 (librería nativa, transliterate o wrapper sobre faster-whisper en caso de añadirse), servidor de inferencia propio o despliegue en CPU en servidores sin GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER ruidoso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coda-whisper-zul-ct2 (este) | No disponible (base large-v3-turbo) | No disponible | 0,038 | CC BY 4.0 | Hugging Face, libreria ctranslate2 |
| dsfsi-anv/whisper-large-v3-turbo-anv-zul | No disponible (base large-v3-turbo) | No disponible | 0,113 | MIT | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | 809 M (dato publico de la familia) | No disponible | No disponible en la informacion | MIT | Hugging Face |

Nota: el rendimiento de Whisper large-v3-turbo original en zulú no se reporta en la información disponible; la comparativa se limita a los datos de la model card.

## Limitaciones y advertencias

- Whisper carece de token de zulú: es obligatorio forzar el token de decodificación `en` y usar `condition_on_previous_text=False`; de lo contrario, la salida puede degradarse.
- Las métricas del autor aplican un criterio permisivo (palabras unidas y una letra de diferencia en cinco aceptadas como correctas), por lo que los WER no son directamente comparables con evaluaciones estándar.
- El modelo se ha afinado específicamente para grabaciones de sala con eco, ruido y voces superpuestas; su rendimiento en otras condiciones (audio limpio de estudio, voces muy distantes) puede diferir.
- Sesgos: no se documentan sesgos específicos en la información proporcionada, aunque el entrenamiento con datos de African Next Voices puede reflejar la distribución de hablantes de ese corpus.
- Riesgo de alucinación textual: no se reporta; no obstante, los modelos Whisper son propensos a generar transcripciones espurias ante silencios o ruido, y la información disponible no documenta mitigaciones concretas.
- Restricción de licencia importante: los términos del corpus African Next Voices prohíben el uso del modelo para text-to-speech, clonación de voz o síntesis de voz. No utilizar para esas finalidades.
- Atribución requerida: CC BY 4.0 exige reconocimiento del proyecto CODA (Northeastern University) y de los modelos y datos de origen.
- Número de descargas y likes en Hugging Face: 0 en el momento de la consulta (2026-12-28), lo que indica un modelo muy reciente y sin validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyorilab/coda-whisper-zul-ct2
- Modelo base: https://huggingface.co/dsfsi-anv/whisper-large-v3-turbo-anv-zul
- Repositorio CODA: https://github.com/codaproject/coda
- Whisper large-v3-turbo (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Corpus African Next Voices (Swivuriso): https://doi.org/10.5281/zenodo.17776289
- Paper: https://arxiv.org/abs/2512.02201
- Room Impulse Response and Noise Database: https://www.openslr.org/28/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
