# FunAudioLLM/Fun-ASR-Nano-2512-hf

## Resumen

Fun-ASR-Nano-2512-hf es la version compatible con Hugging Face Transformers del modelo de reconocimiento automatico del habla (ASR) Fun-ASR-Nano-2512, desarrollado por FunAudioLLM. Se trata de un modelo end-to-end de tipo secuencia-a-secuencia con 829.791.840 parametros (aproximadamente 830 millones) que transcribe audio a texto sin necesidad de modulos externos de alineamiento o puntuacion.

El modelo cubre chino, ingles y japones, con una cobertura del chino que incluye 7 grupos de dialectos y 26 acentos regionales, y ha sido entrenado con decenas de millones de horas de habla real. Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) de tamano contenido —ejecutable en CPU y en GPU de consumo— con soporte nativo en Transformers, sin `trust_remote_code`, y con funcionalidades de adaptacion al dominio mediante prompt y hotwords.

Esta version `-hf` fija pesos, tokenizador y plantilla de chat en una revision concreta y elimina la dependencia de codigo remoto, lo que simplifica su integracion en pipelines de produccion basados en la libreria estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Secuencia-a-secuencia end-to-end para ASR (`AutoModelForSpeechSeq2Seq`), no disponible el detalle interno (transformer/encoder-decoder) mas alla de la clase de Transformers |
| Parametros totales | 829.791.840 (aprox. 830 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la generacion se acota con `max_new_tokens` (el ejemplo oficial usa 128 para un audio corto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; existen checkpoints en otros formatos (toolkit, vLLM, GGUF) fuera de este repo |
| Idiomas soportados | Chino (7 grupos de dialectos, 26 acentos regionales), ingles, japones y cantonés (tag `yue`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Fun-ASR-Nano es un modelo de reconocimiento del habla end-to-end que se carga en Transformers mediante `AutoModelForSpeechSeq2Seq` y un `AutoProcessor`. El procesador construye una peticion de transcripcion estructurada (`apply_transcription_request`) con audio, idioma, `prompt` y `keywords`, y la plantilla de chat del checkpoint ensambla la instruccion completa. El extractor de caracteristicas utiliza `torchaudio.compliance.kaldi.fbank`, con una tasa de muestreo de entrada de 16 kHz.

El entrenamiento se realizo sobre decenas de millones de horas de habla real, segun la model card. No se detallan en la informacion disponible la composicion exacta del dataset, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe la innovacion arquitectonica concreta mas alla de la formulacion end-to-end. El modelo forma parte de la familia Fun-ASR de FunAudioLLM, asociada al paper arXiv:2509.12508, y existe un checkpoint hermano, Fun-ASR-MLT-Nano-2512, orientado a reconocimiento en 31 idiomas.

## Capacidades

- Transcripcion de voz a texto end-to-end en chino, ingles, japones y cantonés.
- Cobertura amplia de variantes del chino: 7 grupos de dialectos y 26 acentos regionales.
- Seleccion de idioma mediante codigo ISO, nombre completo en ingles o nombre en chino (`中文`, `英文`, `日文`).
- Adaptacion al dominio mediante `prompt` (informacion contextual) y `keywords` (hotwords), integrados en la plantilla de chat del checkpoint.
- Procesamiento por lotes con entradas de distinta longitud (via `text_kwargs.padding`), manteniendo el orden de entrada y salida.
- Carga de audio desde URL (con remuestreo automatico a 16 kHz) o desde arrays locales.
- Decodificacion determinista (`do_sample=False`) en el ejemplo oficial.
- Ejecucion en CPU y en GPU mediante PyTorch/TorchAudio.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision o audio-a-audio en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en chino: el modelo maneja los 7 grupos de dialectos y 26 acentos regionales documentados, lo que lo hace adecuado para entornos corporativos con hablantes de distintas regiones.
- Subtitulado de contenido audiovisual en japones e ingles: la generacion secuencia-a-secuencia devuelve texto con puntuacion sin modulos externos, lo que simplifica pipelines de postproduccion.
- Dictado por voz en aplicaciones de escritorio: con 830 M de parametros y ejecucion verificada en CPU (Linux x86-64 con `torch` y `torchaudio`), es viable en equipos sin GPU.
- Asistencia a la transcripcion de dominios especializados: el uso de `prompt` y `keywords` permite aportar contexto (jerga, nombres propios, terminologia) por peticion; la model card advierte que las hotwords son sugerencias, no un vocabulario impuesto.
- Procesamiento por lotes de archivos de audio en servidores: el soporte de batch con `padding` y la carga desde URL o arrays permiten integrar la transcripcion en colas de trabajo.
- Investigacion en ASR multilingue: al ser un checkpoint abierto Apache 2.0 con integracion nativa en Transformers 5.17+, sirve como base reproducible para experimentos y fine-tuning.
- Transcripcion de audio en cantonés: el tag `yue` indica soporte de esta variante, poco cubierta por modelos ASR genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 829.791.840 parametros, en `float32` (como en el ejemplo oficial) los pesos ocupan aproximadamente 3,3 GB; en `float16` o `bfloat16` se reduciria a unos 1,7 GB, aunque estas cifras son estimaciones a partir del numero de parametros y no datos publicados.
- Ejecucion en CPU verificada: el ejemplo oficial se ha probado en CPU con Transformers 5.17.0 y 5.27.1, PyTorch y TorchAudio en Linux x86-64.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; por tamano (aproximadamente 830 M de parametros) cabria en GPU de consumo, pero no hay datos publicados al respecto.
- Opciones de despliegue: Transformers (`AutoModelForSpeechSeq2Seq` + `AutoProcessor`); la model card menciona formatos alternativos del toolkit, vLLM y GGUF para checkpoints distintos.
- Latencia y throughput: no disponibles.
- Nota de integracion: el snippet generico de `automatic-speech-recognition` puede fallar en la transcripcion; se recomienda el ejemplo `any-to-any` con mensajes estructurados de audio e idioma, o la API del procesador.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-hf | 829.791.840 | zh, en, ja, yue | Apache 2.0 | Hugging Face, Transformers nativo | Version `-hf` sin `trust_remote_code` |
| Fun-ASR-Nano-2512 | No disponible | zh, en, ja, yue | Apache 2.0 | Hugging Face | Checkpoint original, usado por la demo Space |
| Fun-ASR-MLT-Nano-2512 | No disponible | 31 idiomas | No disponible | Hugging Face | Checkpoint hermano para multilingue amplio |

No se dispone de datos de benchmarks ni de especificaciones de terceros (por ejemplo Whisper) en la informacion proporcionada para comparar rendimiento con modelos equivalentes.

## Limitaciones y advertencias

- Las hotwords (`keywords`) son sugerencias y no fuerzan la ortografia deseada; la model card documenta un caso en chino donde la keyword candidata no aparecio en la salida. Hay que evaluar nombres y terminos de dominio sobre grabaciones representativas.
- El snippet generico de `automatic-speech-recognition` puede fallar durante la transcripcion; usar el ejemplo `any-to-any` o la API del procesador.
- El limite `max_new_tokens` (128 en el ejemplo oficial) puede truncar salidas largas.
- Para arrays de audio locales hay que remuestrear explicitamente a 16 kHz y aplicar una politica de canal mono antes de etiquetar la tasa de muestreo.
- Se observo un `IndexError` en versiones historicas con lotes vacios (`audio=[]`); hay que rechazarlos antes de llamar al procesador.
- La revision del ejemplo fija pesos, tokenizador y plantilla de chat; conviene fijar la revision en produccion para reproducibilidad.
- No hay datos publicados de sesgos, tasa de alucinacion ni rendimiento en idiomas fuera de los cuatro soportados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estandar de atribucion y aviso.
- El repositorio pesa 10,6 GB, muy superior al tamano de los pesos, posiblemente por artefactos adicionales; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Checkpoint original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint multilingue (31 idiomas): https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Demo Space: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Repositorio GitHub: https://github.com/QwenAudio/Fun-ASR
- Guia para CPU (ingles): https://www.funasr.com/en/docs/native-transformers.html
- Guia en chino: https://www.funasr.com/docs/native-transformers.html
- Ejemplos de Transformers: https://github.com/QwenAudio/Fun-ASR/tree/927dfe04b2afe1f8ae22a966e4d94cbeb645395f/examples/transformers#use-the-transformers-pipeline-api
- Paper: https://arxiv.org/abs/2509.12508
