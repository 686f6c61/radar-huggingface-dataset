# bnosac/audio.tstt

## Resumen

`bnosac/audio.tstt` es un repositorio de modelos de reconocimiento automatico del habla (ASR) empaquetados en el formato `.tstt` del motor en C99 [tstt](https://github.com/spelabs-ai/tstt), con pesos cuantizados a int8. Lo mantiene el autor `bnosac` como dependencia del paquete de R [audio.tstt](https://github.com/bnosac/audio.tstt), de modo que los usuarios de R puedan transcribir audio sin depender de Python ni de los frameworks originales.

El repositorio no contiene un modelo unico, sino una coleccion de conversiones de 18 modelos base de tres familias: NVIDIA NeMo (Conformer CTC y Parakeet TDT), Cohere Transcribe 2.0 nano y la familia completa de OpenAI Whisper (de tiny a large-v3-turbo, en variantes multilingues y solo ingles). Los ficheros se organizan por version (`0.4.0` y `0.5.0`), y la version 0.5.0 es necesaria para los modelos Parakeet TDT 0.6B.

Su relevancia practica es de empaquetado y despliegue: cada modelo pesa entre 14 MB y 1,6 GB en int8, se carga con un motor sin dependencias pesadas y cubre desde transcripcion en tiempo real en dispositivos modestos hasta transcripcion multilingue de alta precision en servidor. El repositorio ocupa 9,6 GB en total y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos ASR: Conformer CTC y FastConformer TDT (NeMo), encoder-decoder de tipo Transformer (Whisper) y Cohere Transcribe 2.0 nano (arquitectura no detallada) |
| Parametros totales | Variable por fichero: desde ~39 M (whisper-tiny) hasta ~1550 M (whisper-large-v3); 110 M (parakeet-tdt_ctc-110m) y 0,6 B (parakeet-tdt-0.6b-v2/v3); valor exacto de Cohere nano no disponible |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible como ventana de tokens; ventana de audio de 30 s por segmento en Whisper; no disponible para el resto |
| Tipos de cuantizacion | Solo int8 (sufijo `.q8.tstt`) |
| Idiomas soportados | Ingles (Conformer CTC small), 25 lenguas europeas (Parakeet TDT 0.6B v3), 14 idiomas (Cohere Transcribe 2.0 nano), 99 idiomas (Whisper tiny/base/small/medium/large v1 y v2) y 100 idiomas (Whisper large-v3 y large-v3-turbo); variantes `.en` solo ingles |
| Licencia | Compuesta: CC-BY-4.0 (NeMo), Apache-2.0 (Cohere y Whisper salvo turbo), MIT (whisper-large-v3-turbo); empaquetado bajo `other` con nombre `cc-by-4.0-and-apache-2.0-and-mit` |
| Formato de pesos | `.tstt` (formato propio del motor tstt, pesos int8) |
| Libreria | nemo (tag de Hugging Face) / motor tstt |
| Tamano del repositorio | 9,6 GB |
| Pipeline | automatic-speech-recognition |

### Ficheros disponibles (version 0.5.0)

| Fichero | Modelo original | Idiomas | Tamano | Licencia |
|---|---|---|---:|---|
| `nemo/tiny.q8.tstt` | nvidia/stt_en_conformer_ctc_small | Ingles | 14 MB | CC-BY-4.0 |
| `nemo/accurate.q8.tstt` | nvidia/parakeet-tdt_ctc-110m | Ingles | 117 MB | CC-BY-4.0 |
| `nemo/parakeet-tdt-0.6b-v2.q8.tstt` | nvidia/parakeet-tdt-0.6b-v2 | Ingles | 623 MB | CC-BY-4.0 |
| `nemo/parakeet-tdt-0.6b-v3.q8.tstt` | nvidia/parakeet-tdt-0.6b-v3 | 25 europeas | 646 MB | CC-BY-4.0 |
| `cohere/cohere_nano.q8.tstt` | CohereLabs/cohere-transcribe-2.0-nano | 14 | 446 MB | Apache-2.0 |
| `whisper/whisper-tiny.q8.tstt` | openai/whisper-tiny | 99 | 41 MB | Apache-2.0 |
| `whisper/whisper-tiny.en.q8.tstt` | openai/whisper-tiny.en | Ingles | 41 MB | Apache-2.0 |
| `whisper/whisper-base.q8.tstt` | openai/whisper-base | 99 | 77 MB | Apache-2.0 |
| `whisper/whisper-base.en.q8.tstt` | openai/whisper-base.en | Ingles | 77 MB | Apache-2.0 |
| `whisper/whisper-small.q8.tstt` | openai/whisper-small | 99 | 250 MB | Apache-2.0 |
| `whisper/whisper-small.en.q8.tstt` | openai/whisper-small.en | Ingles | 250 MB | Apache-2.0 |
| `whisper/whisper-medium.q8.tstt` | openai/whisper-medium | 99 | 777 MB | Apache-2.0 |
| `whisper/whisper-medium.en.q8.tstt` | openai/whisper-medium.en | Ingles | 777 MB | Apache-2.0 |
| `whisper/whisper-large-v1.q8.tstt` | openai/whisper-large | 99 | 1,6 GB | Apache-2.0 |
| `whisper/whisper-large-v2.q8.tstt` | openai/whisper-large-v2 | 99 | 1,6 GB | Apache-2.0 |
| `whisper/whisper-large-v3.q8.tstt` | openai/whisper-large-v3 | 100 | 1,6 GB | Apache-2.0 |
| `whisper/whisper-large-v3-turbo.q8.tstt` | openai/whisper-large-v3-turbo | 100 | 823 MB | MIT |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte a formato `.tstt` e int8 checkpoints ya publicados. Las arquitecturas subyacentes son tres:

- **NeMo Conformer CTC** (`stt_en_conformer_ctc_small`): red Conformer con cabeza CTC, salida directa de transcripcion sin decodificador autoregresivo.
- **NVIDIA Parakeet TDT**: variantes FastConformer con decodificacion Token-and-Duration Transducer (TDT), que predice de forma conjunta el token y su duracion; la version v2 esta entrenada en ingles y la v3 en 25 lenguas europeas. Los modelos de 0,6 B requieren tstt v0.5.0.
- **Whisper**: encoder-decoder Transformer con espectrograma log-Mel como entrada, entrenado por OpenAI sobre 680 000 horas de audio supervisado debilmente (dato de la publicacion original de Whisper, no incluido en esta model card). Las variantes `.en` se afinan solo en ingles; large-v3 y large-v3-turbo amplian a 100 idiomas.
- **Cohere Transcribe 2.0 nano**: modelo ASR de Cohere Labs para 14 idiomas; la model card del repositorio no describe su arquitectura ni sus datos de entrenamiento.

No hay informacion en la model card sobre regimenes de RLHF, DPO, numero de tokens de entrenamiento, composicion del dataset ni innovaciones tecnicas adicionales. En el proceso de conversion, el unico detalle documentado es la cuantizacion uniforme a 8 bits y la fijacion de revisiones concretas de cada checkpoint base (por ejemplo, `c00e3877` para parakeet-tdt-0.6b-v2, `06f233fe` para whisper-large-v3), lo que permite reproducibilidad del empaquetado.

## Capacidades

- Transcripcion de audio a texto en modo offline, sin dependencia de Python ni de PyTorch en tiempo de ejecucion.
- Reconocimiento con marcas de tiempo y segmentacion por segmentos de 30 s en la familia Whisper.
- Deteccion de idioma en las variantes multilingues de Whisper (99 o 100 idiomas).
- Traduccion de voz a ingles en los modelos Whisper multilingues; **no** disponible en variantes `.en` ni en `whisper-large-v3-turbo` (no se entreno para traduccion).
- Transcripcion en 25 lenguas europeas con Parakeet TDT 0.6B v3.
- Transcripcion en 14 idiomas con Cohere Transcribe 2.0 nano.
- Salida CTC y decodificacion TDT (con duraciones) en los modelos NeMo, adecuadas para streaming con marcas temporales precisas.
- No soporta tool calling, generacion de codigo ni razonamiento multi-step: no es un modelo generativo de proposito general.
- No hay soporte de vision ni de audio como entrada distinta de la transcripcion.

## Casos de uso

- **Integracion nativa en flujos de trabajo de R**: analistas y estadisticos que trabajan con `{stats}` o `{quanteda}` pueden transcribir entrevistas, encuestas grabadas o podcasts directamente desde R con el paquete `audio.tstt`, sin instalar entornos Python.
- **Transcripcion de voz en tiempo real en aplicaciones de escritorio**: `nemo/tiny.q8.tstt` (14 MB) o `whisper-tiny.q8.tstt` (41 MB) caben en CPU y se cargan en milisegundos; la arquitectura CTC de Conformer permite emitir tokens parciales conforme llega el audio, adecuado para dictado y subtitulado en directo.
- **Actas y transcripciones largas multilingues**: `whisper-large-v3.q8.tstt` (1,6 GB, 100 idiomas) procesa reuniones mixtas en castellano, ingles o portugues en una sola pasada, con segmentacion por bloques de 30 s.
- **Procesamiento masivo en servidor con coste contenido**: `nemo/accurate.q8.tstt` (117 MB) o `parakeet-tdt-0.6b-v2.q8.tstt` (623 MB) ofrecen la ruta de mayor velocidad por hora de audio en ingles; al ser int8 y de tamano reducido, permiten decenas de hilos concurrentes en una sola GPU o incluso en CPU.
- **Transcripcion en lenguas europeas de segundo nivel**: `parakeet-tdt-0.6b-v3.q8.tstt` cubre 25 idiomas con un unico artefacto de 646 MB, util para plataformas de soporte en Espana que reciben llamadas en castellano, catalan, euskera, gallego, frances o portugues.
- **Transcripcion en dispositivo o en borde**: los ficheros de 14 a 77 MB se pueden distribuir dentro de binarios o aplicaciones moviles/embebidas con el motor C99, sin GPU y con un footprint de RAM inferior a 200 MB en los modelos mas pequenos.
- **Pipelines de subtitulado y traduccion posterior**: Whisper multilingue genera transcripcion en idioma original; si se requiere traduccion, se hace en un paso externo (el turbo no traduce).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye errores de palabra (WER), latencias ni comparaciones numericas con los modelos originales antes/despues de la cuantizacion int8.

## Requisitos de hardware

- **VRAM estimada**: proporcional al tamano del fichero mas margen para buffers de audio y activaciones. En la practica, los modelos son directamente ejecutables en CPU con tstt y el motor esta compilado en C99.
  - `tiny` / `whisper-tiny` (14-41 MB): < 1 GB de RAM, sin GPU.
  - `accurate` / `whisper-base` (77-117 MB): < 1 GB.
  - `whisper-small` (250 MB), `cohere_nano` (446 MB): ~1 GB.
  - `parakeet-tdt-0.6b-*` (623-646 MB), `whisper-medium` (777 MB): 1-2 GB.
  - `whisper-large-v3-turbo` (823 MB): 2 GB.
  - `whisper-large-*` (1,6 GB): 2-4 GB.
- **GPU recomendadas**: dado que el motor tstt es CPU-first en este empaquetado, no se documentan GPU especificas. Para despliegues con los modelos originales en su framework nativo (NeMo, Transformers, faster-whisper) se usan A100/H100 para lotes grandes y RTX 4090/3090 en estaciones de trabajo; para int8 `.tstt` basta una CPU moderna.
- **Compatibilidad con GPU de consumo**: todos los modelos de esta coleccion, incluidos large-v3, caben en cualquier GPU de consumo de 4 GB o mas (RTX 3050, 4060, 4090), aunque la ejecucion int8 del motor de referencia es CPU.
- **Opciones de despliegue**: motor `tstt` (C99, via paquete de R `audio.tstt` o su API C); los checkpoints originales siguen disponibles en sus frameworks habituales (NeMo, Hugging Face Transformers, faster-whisper, vLLM con backend de audio en evolucion).
- **Latencia y throughput**: no disponible en la documentacion. Como referencia de tamano, un modelo de 14 MB int8 tipo Conformer CTC procesa en tiempo real fracciones de RTF muy bajas en CPU; no se dispone de cifras oficiales para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bnosac/audio.tstt` (empaquetado int8) | 39 M - 1,55 B segun fichero | 1 a 100 segun fichero | Segmentos de 30 s (Whisper) | CC-BY-4.0 / Apache-2.0 / MIT | Hugging Face, motores C99 y R |
| OpenAI Whisper original (float16) | 39 M - 1,55 B | Hasta 100 | Segmentos de 30 s | Apache-2.0 (salvo turbo, MIT) | Hugging Face, Python/Transformers |
| NVIDIA Parakeet TDT 0.6B (original) | 0,6 B | Ingles (v2) / 25 europeas (v3) | Streaming con TDT | CC-BY-4.0 | NeMo, Hugging Face |
| Cohere Transcribe 2.0 nano (original) | No disponible | 14 | No disponible | Apache-2.0 | Hugging Face |
| faster-whisper (CTranslate2) | 39 M - 1,55 B | Hasta 100 | Segmentos de 30 s | Apache-2.0 / MIT segun variante | Python, int8/float16 |

La diferencia de esta coleccion frente a los originales es el formato: un unico formato `.tstt` int8 consumido por un motor C99 sin dependencias, con soporte nativo en R. Frente a faster-whisper, esta coleccion no aporta un runtime Python, sino C y R, y cubre ademas tres familias ASR (Whisper, NeMo, Cohere) en el mismo formato.

## Limitaciones y advertencias

- **Cuantizacion int8 sin evaluacion publicada**: la perdida de precision frente a los checkpoints float16 no esta documentada con WER; en produccion conviene validar sobre audio propio antes de sustituir modelos originales.
- **Licencia compuesta**: el repositorio se declara `other` con nombre `cc-by-4.0-and-apache-2.0-and-mit`; cada fichero hereda la licencia de su modelo base. Es imprescindible revisar la licencia del fichero concreto que se use. CC-BY-4.0 exige atribucion en los modelos NeMo.
- **Restricciones de traduccion**: las variantes `.en` no traducen, y `whisper-large-v3-turbo` no se entreno para traduccion de voz a ingles; no usarlo en pipelines de traduccion.
- **Sesgos y alucinacion**: heredados de los modelos base. Whisper es conocido por alucinar texto especialmente en silencio, musica o ruido; Parakeet y Conformer CTC no generan texto inventado pero degradan su WER con acentos no presentes en entrenamiento.
- **Idiomas**: la model card no aporta la lista detallada de los 14 idiomas de Cohere ni de los 25 europeos de Parakeet v3; en caso de uso multilingue hay que verificar si el idioma target esta soportado consultando la ficha del modelo base.
- **Sin garantias de versionado**: tstt v0.4.0 no soporta Parakeet TDT 0.6B; los usuarios deben fijar tstt v0.5.0 y, si usan el paquete de R, la version congruente de `audio.tstt`.
- **PyTorch y frameworks de GPU no soportados directamente**: la inferencia requiere el motor tstt. No se puede cargar con `AutoModel.from_pretrained` ni servir en vLLM sin convertir de vuelta.
- **Repositorio sin traccion**: 0 descargas y 0 likes en la fecha de consulta; el proyecto depende de un autor unico y puede no tener mantenimiento continuado.
- **No generativo**: no resuelve tareas de razonamiento, codigo, agentes ni vision. Solo ASR y, en Whisper multilingue, traduccion a ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bnosac/audio.tstt
- Paquete de R `audio.tstt`: https://github.com/bnosac/audio.tstt
- Motor tstt (C99): https://github.com/spelabs-ai/tstt
- Modelos base:
  - https://huggingface.co/nvidia/stt_en_conformer_ctc_small
  - https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
  - https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
  - https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
  - https://huggingface.co/openai/whisper-tiny
  - https://huggingface.co/openai/whisper-base
  - https://huggingface.co/openai/whisper-small
  - https://huggingface.co/openai/whisper-medium
  - https://huggingface.co/openai/whisper-large
  - https://huggingface.co/openai/whisper-large-v2
  - https://huggingface.co/openai/whisper-large-v3
  - https://huggingface.co/openai/whisper-large-v3-turbo
- Ficheros (ejemplos):
  - https://huggingface.co/bnosac/audio.tstt/resolve/main/0.5.0/nemo/tiny.q8.tstt
  - https://huggingface.co/bnosac/audio.tstt/resolve/main/0.5.0/nemo/accurate.q8.tstt
  - https://huggingface.co/bnosac/audio.tstt/resolve/main/0.5.0/whisper/whisper-large-v3.q8.tstt
  - https://huggingface.co/bnosac/audio.tstt/resolve/main/0.5.0/cohere/cohere_nano.q8.tstt
