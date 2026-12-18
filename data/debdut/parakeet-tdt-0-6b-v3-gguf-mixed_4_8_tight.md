# debdut/parakeet-tdt-0.6b-v3-gguf-mixed_4_8_tight

## Resumen

Parakeet-TDT-0.6B-v3 GGUF (mixed_4_8_tight) es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por el usuario debdut para su uso con el runtime `transcribe.cpp`. El modelo base es un FastConformer con decodificador TDT (Token-and-Duration Transducer) de NVIDIA, con 627.052.166 parámetros y entrenado para transcripción multilingüe en 25 idiomas europeos.

La versión GGUF emplea una cuantización mixta denominada `mixed_4_8_tight`, que reduce el tamaño en disco a 497,3 MB manteniendo el pipeline completo: puntuación, mayúsculas, marcas de tiempo y evaluación por lotes mediante manifiestos. Es relevante porque permite ejecutar ASR de calidad de producción en hardware modesto y en entornos sin GPU, con una velocidad de 17x en tiempo real (RTFx) y un WER global del 5,14 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer), decodificador con `durations=[0,1,2,3,4]` |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `mixed_4_8_tight` (cuantización mixta 4/8 bits) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | no disponible |
| Formato de pesos | GGUF (`transcribe.cpp`, arquitectura `parakeet` TDT) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v3` es un FastConformer-TDT: un encoder Conformer de muestreo reducido (FastConformer) acoplado a un decodificador Transducer que predice simultáneamente tokens y duraciones (`durations=[0,1,2,3,4]`). Esta combinación permite emitir varias palabras por paso de decodificación, lo que se traduce en una alta velocidad de inferencia (RTFx de 17,0 en la versión cuantizada).

La versión publicada por debdut no modifica la arquitectura, sino que aplica cuantización mixta `mixed_4_8_tight` sobre los pesos del modelo base para el runtime `transcribe.cpp`. Se preservan las capacidades del modelo original: puntuación, capitalización, marcas de tiempo (`--timestamps`) y evaluación por lotes mediante manifiestos (`--manifest`). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de ajuste fino con RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluido español, inglés, alemán, francés, italiano, portugués y ruso.
- Puntuación y capitalización automáticas en la transcripción.
- Generación de marcas de tiempo por segmento mediante la opción `--timestamps`.
- Evaluación por lotes y por manifiestos (`--manifest`), pensada para procesar corpus completos.
- Decodificación TDT con duraciones discretas (0 a 4), que reduce el número de pasos de decodificación.
- Ejecución mediante `transcribe.cpp` sobre GGUF, sin dependencia de framework de deep learning completo.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente de transcripción de audio a texto.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio en 25 idiomas con puntuación y marcas de tiempo, lo que permite generar actas con segmentos temporizados a 17x en tiempo real.
- Subtitulado automático de vídeo: la salida con `--timestamps` se puede convertir directamente en ficheros SRT o VTT para plataformas de vídeo.
- Procesamiento por lotes de corpus de audio: la opción `--manifest` permite transcribir grandes colecciones de ficheros de forma desatendida, adecuada para investigación lingüística o archivística.
- Atención al cliente con grabaciones: transcripción de llamadas en español, inglés, alemán o francés para su posterior análisis de calidad o búsqueda de texto completo.
- Sistemas de dictado y accesibilidad: integración en aplicaciones de escritorio o móviles que requieran transcripción local sin enviar audio a la nube, gracias a los 497 MB del fichero GGUF.
- Pipelines de búsqueda sobre audio: indexación de contenido hablado en 25 idiomas europeos para motores de búsqueda internos o sistemas de gestión documental.
- Transcripción en entornos con recursos limitados: al ejecutarse con `transcribe.cpp` sobre GGUF, es viable en CPU y en dispositivos sin GPU dedicada, con un tiempo de carga de 0,25 s.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Tamano en disco (MB) | 497,3 |
| Tiempo de carga (s) | 0,25 |
| RTFx | 17,0 |
| WER global (%) | 5,14 |
| CER global (%) | 1,42 |

Resultados por idioma (WER / CER):

| Idioma | WER % | CER % |
|---|---:|---:|
| de | 4,3 | 0,8 |
| en | 5,1 | 1,3 |
| es | 4,3 | 0,9 |
| fr | 9,0 | 1,9 |
| it | 0,0 | 0,0 |
| pt | 7,6 | 3,7 |

No se han publicado en la información disponible resultados de benchmarks frente a modelos comparables (por ejemplo, Whisper); los datos anteriores corresponden únicamente a la evaluación reportada por el autor de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGUF ocupa 497,3 MB en disco, por lo que la huella en memoria es del orden de 0,5-1 GB según el runtime y el búfer de audio.
- GPU recomendadas: no se especifican en la información proporcionada; al ser un modelo de 0,6B en GGUF, es compatible con GPUs consumer como RTX 3060, RTX 4090 o superiores, aunque no hay datos de rendimiento por GPU.
- Cabe en GPU consumer: sí, por tamaño (497,3 MB), aunque no se detallan modelos concretos.
- Opciones de despliegue: `transcribe.cpp` (runtime indicado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 17,0 y tiempo de carga de 0,25 s según la benchmark del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3 GGUF (mixed_4_8_tight) | 627.052.166 | no disponible | WER 5,14 % global; RTFx 17,0 | no disponible | GGUF vía `transcribe.cpp` |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 0,6B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (referenciado como base) |
| Whisper (comparativa no disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas como Whisper o Wav2Vec2.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de un uso comercial es necesario verificar la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3` y la de la cuantización.
- El modelo está limitado a 25 idiomas europeos; no cubre otros idiomas ni variantes regionales no incluidas.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes.
- El WER varía notablemente por idioma (0,0 % en italiano frente a 9,0 % en francés y 7,6 % en portugués); el rendimiento en producción dependerá del idioma y de la calidad del audio.
- La cuantización mixta 4/8 bits puede introducir degradación adicional frente al modelo base en condiciones de audio ruidoso; no se reportan métricas comparativas con el modelo sin cuantizar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha; se trata de una publicación reciente sin validación comunitaria.
- No se especifican requisitos de memoria ni rendimiento por GPU; las cifras de RTFx corresponden a un entorno de benchmark no detallado.
- Riesgo de alucinación en segmentos de silencio o audio no verbal: no se documenta el comportamiento del modelo en esas condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/parakeet-tdt-0.6b-v3-gguf-mixed_4_8_tight
- Modelo base referenciado: `nvidia/parakeet-tdt-0.6b-v3` (no se proporciona URL directa en la información disponible)
