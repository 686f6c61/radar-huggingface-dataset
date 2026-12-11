# ConwayResearch/Underdog-Bark-3.0-Clean

## Resumen

Underdog Bark 3.0 Clean es un modelo de reconocimiento automatico del habla (ASR) en ingles de 0,6 mil millones de parametros, desarrollado por ConwayResearch, que incorpora limpieza de disfluencias integrada. Partiendo del modelo verbatim Bark 3.0 Plus (a su vez un fine-tune de nvidia/parakeet-tdt-0.6b-v3), Clean elimina muletillas ("um", "uh"), frases de relleno ("you know", "I mean"), arranques falsos y palabras repetidas, convirtiendo el habla espontanea en texto listo para usar sin necesidad de un segundo modelo de postprocesado.

Su relevancia radica en la relacion precision/tamano: la familia Bark 3.0 Plus alcanza un 4,76 % de WER medio en los siete conjuntos ingleses del Open ASR Leaderboard, superando a Parakeet TDT 0.6B v3 (4,94 %), Qwen3-ASR-0.6B (5,16 %) y Whisper large-v3 (6,04 %), con una descarga de 180 MB frente a los 2,5 GB o 9,3 GB de sus competidores. Clean mantiene esa base y anade la funcion de limpieza, con un 4,08 % de WER frente a transcripciones ya limpias del corpus DisfluencySpeech.

El modelo esta disenado para dictado y notas de reunion en dispositivo, y es el motor de voz de la aplicacion Underdog en Mac e iPhone, donde el audio no abandona el dispositivo. La version Clean obtiene 5,83 % de WER medio en los siete conjuntos del leaderboard cuando se evalua contra referencias verbatim (las disfluencias eliminadas cuentan como error), lo que refleja su orientacion a transcripcion legible y no literal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de nvidia/parakeet-tdt-0.6b-v3; tag "parakeet") |
| Parametros totales | 0,6 mil millones (0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en formato de bajo bit; el repo ocupa 0,2 GB y la descarga indicada es de 180 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC 4.0 (cc-by-nc-4.0) |
| Formato de pesos | no disponible (libreria transformers; el repo no detalla safetensors/GGUF; se menciona soporte MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de nvidia/parakeet-tdt-0.6b-v3, un modelo ASR de 0,6B parametros basado en la arquitectura Parakeet con decodificacion TDT (Token-and-Duration Transducer). La model card no detalla la composicion del dataset de entrenamiento ni el numero de horas o tokens utilizados en el fine-tune; unicamente indica la relacion base_model_relation: finetune respecto a Parakeet TDT 0.6B v3 y que el modelo se distribuye en formato de bajo bit para inferencia en dispositivo.

La innovacion principal es la limpieza de disfluencias integrada en el propio decoder: en lugar de transcribir literalmente y delegar la limpieza a un segundo modelo, Clean genera directamente texto sin muletillas, repeticiones ni arranques falsos. La familia Bark 3.0 se presenta en tres variantes (Pro de 1.254 MB, Plus de 180 MB y estandar de 163 MB) y Clean se construye sobre Plus. No se especifican en la informacion disponible detalles sobre RLHF, DPO ni sobre tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en ingles (speech-to-text) con salida de texto listo para dictado.
- Eliminacion integrada de disfluencias: muletillas ("um", "uh"), frases de relleno ("you know", "I mean"), arranques falsos y palabras repetidas.
- Transcripcion de habla espontanea y conversacional (evaluado en DisfluencySpeech, AMI, Earnings-22).
- Transcripcion de habla leida y formal (LibriSpeech clean/other, VoxPopuli, SPGISpeech, GigaSpeech).
- Inferencia en dispositivo (on-device) con 180 MB de descarga y 1,25 GB en memoria una vez descomprimido.
- Soporte para Apple Silicon mediante MLX (tags "mlx", "apple-silicon").
- Compatibilidad con endpoints (tag "endpoints_compatible") y libreria transformers.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Dictado en movil y escritorio: el modelo convierte el habla en texto limpio directamente, sin que el usuario tenga que editar muletillas, gracias a su limpieza integrada y a su tamano de 180 MB que permite ejecucion local en iPhone y Mac.
- Notas de reunion automaticas: con 12,12 % de WER en AMI (reuniones) y capacidad de eliminar repeticiones y arranques falsos, genera actas legibles a partir de audio conversacional sin postprocesado adicional.
- Subtitulado de contenido informal: entrevistas, podcasts y videos donde el habla espontanea produce transcripciones llenas de relleno; Clean entrega subtitulos directamente utilizables.
- Asistentes de voz y comandos por voz en dispositivo: la inferencia local (1,25 GB en memoria) y el soporte MLX permiten integrar el modelo en aplicaciones de escritorio y moviles sin enviar audio a la nube, con implicaciones de privacidad.
- Transcripcion de audio parlamentario y formal: 2,23 % de WER en VoxPopuli y 2,66 % en SPGISpeech lo hacen adecuado para actas y transcripciones de dominio formal.
- Accesibilidad y entrada por voz: usuarios que dictan texto largo se benefician de una salida limpia y legible que reduce la correccion manual posterior.
- Pipeline de transcripcion masiva de bajo coste: al requerir solo 180 MB de descarga y ejecutarse en dispositivo, permite desplegar ASR en flotas de equipos sin GPU dedicada.

## Benchmarks y rendimiento

Limpieza (DisfluencySpeech, 250 clips de conversacion no guionizada, WER %, menor es mejor; las muletillas cuentan como error):

| Modelo | Descarga | Frente a transcripciones limpias | Frente a transcripciones verbatim |
|---|--:|--:|--:|
| Bark 3.0 Clean | 180 MB | 4,08 | 13,85 |
| Bark 2.0 | 472 MB | 3,83 | 13,01 |
| Bark 3.0 (verbatim) | 163 MB | 16,53 | 3,15 |

Habla ordinaria (WER % en los siete conjuntos ingleses del Open ASR Leaderboard):

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Bark 3.0 Clean | 180 MB | 1,71 | 3,78 | 12,12 | 8,55 | 9,76 | 2,66 | 2,23 | 5,83 |
| Bark 2.0 | 472 MB | 2,94 | 5,21 | 16,16 | 11,08 | 10,56 | 3,47 | 2,90 | 7,48 |

Base verbatim de la familia Bark 3.0 y referencias (WER %, menor es mejor):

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

Nota: las referencias de los siete conjuntos son verbatim, por lo que cada muletilla o repeticion que Clean elimina de forma deliberada cuenta como error en AMI, GigaSpeech y Earnings-22. Para transcripcion literal deben usarse Bark 3.0 (4,94 %) o Bark 3.0 Plus (4,76 %).

## Requisitos de hardware

- VRAM/memoria: 1,25 GB en memoria una vez descomprimido el modelo; descarga de 180 MB.
- Cabe en dispositivos consumer: disenado explicitamente para ejecucion en dispositivo, incluido iPhone y Mac (soporte MLX para Apple Silicon).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano (0,6B) es viable en GPUs consumer de gama media y en CPU.
- Opciones de despliegue: libreria transformers; MLX para Apple Silicon; compatible con endpoints (tag "endpoints_compatible"). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | WER medio (7 sets) | Licencia | Notas |
|---|---|--:|--:|---|---|
| Underdog Bark 3.0 Clean | 0,6B | 180 MB | 5,83 (con limpieza) | CC BY-NC 4.0 | Limpieza integrada; solo ingles |
| Bark 3.0 Plus | 0,6B | 180 MB | 4,76 (verbatim) | no disponible en la informacion | Base de Clean; transcripcion literal |
| Parakeet TDT 0.6B v3 | 0,6B | 2.508 MB | 4,94 | no disponible en la informacion | Modelo base original de Nvidia |
| Qwen3-ASR-0.6B | 0,6B | 1.876 MB | 5,16 | no disponible en la informacion | Alternativa multilingue de Qwen |
| Whisper large-v3 | 1,55B | 9.261 MB | 6,04 | no disponible en la informacion | Referencia de OpenAI, multilingue |

Clean no es directamente comparable en WER bruto con los modelos verbatim porque su salida elimina disfluencias a proposito; la comparacion justa es frente a transcripciones limpias, donde obtiene 4,08 % en DisfluencySpeech.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- La limpieza de disfluencias es deliberada: en evaluaciones con referencias verbatim (AMI, GigaSpeech, Earnings-22) penaliza en WER porque elimina contenido que la referencia conserva. No es adecuado para transcripcion legal o literal.
- Riesgo de alucinacion y de eliminacion excesiva: puede descartar palabras que el hablante queria conservar o introducir texto no pronunciado, especialmente con audio ruidoso.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia adicional. Verificar terminos antes de desplegar en produccion.
- Sesgos no documentados en la informacion disponible; al entrenarse sobre corpus ingleses (LibriSpeech, AMI, VoxPopuli, etc.) puede rendir peor en acentos no representados.
- Longitud de contexto y comportamiento con audios largos no especificados.
- Modelo con 0 descargas y 74 likes en Hugging Face; ecosistema y validacion externa limitados.
- No se detallan los formatos de pesos ni las herramientas de despliegue soportadas mas alla de transformers y MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Clean
- Bark 3.0 Plus (modelo base): https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Plus
- Bark 3.0 Pro: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Pro
- Bark 2.0: https://huggingface.co/ConwayResearch/bark-0.6B-4bit-v2.0
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Paper DisfluencySpeech: https://arxiv.org/abs/2406.08820
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Aplicacion Underdog: https://underdog.ai
