# ArthurYeghinyan/fastconformer-armenian

## Resumen

FastConformer armenio es un modelo de reconocimiento automatico del habla (ASR) para el idioma armenio, distribuido por el usuario ArthurYeghinyan en Hugging Face. Se trata de un ajuste fino del modelo FastConformer de NVIDIA NeMo con cabeza hibrida CTC, adaptado especificamente al armenio (codigo de idioma `hy`). El autor lo publica como parte de un ecosistema mas amplio de recursos para el armenio, que incluye datasets de audio etiquetado y sin etiquetar, modelos Whisper ajustados y modelos de sintesis de voz.

El modelo resuelve la escasez de sistemas ASR de calidad para armenio, un idioma con pocos recursos en comparacion con lenguas como el ingles o el espanol. El autor indica que ha construido aproximadamente 7.500 horas de audio sin etiquetar y 695 horas de audio transcrito para el ajuste, lo que supone una base de datos considerable para un idioma de este tipo. Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva (CC BY 4.0) para aplicaciones de transcripcion en armenio, con soporte nativo en la libreria NeMo.

El repositorio ocupa 1,6 GB e incluye tres checkpoints: `armenian_fastconformer_clean_finetuned.nemo` (recomendado), `armenian_fastconformer_finetuned.nemo` (ajuste anterior) y `armenian_fastconformer_stable.nemo` (linea base estable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrida con CTC (NVIDIA NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio; entrada de 16 kHz segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (`hy`) |
| Licencia | CC BY 4.0 (atribucion obligatoria) |
| Formato de pesos | `.nemo` (checkpoint NeMo) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, una variante de Conformer optimizada para ASR que reduce el coste computacional mediante decodificacion por capas y muestreo de atencion. La model card indica que es una arquitectura hibrida con CTC, es decir, combina atencion y convolucion con una cabeza de clasificacion Connectionist Temporal Classification. No se detallan el numero de capas ni la dimension de los estados ocultos.

El entrenamiento parte de un checkpoint FastConformer de NVIDIA para armenio y se ajusta con datos propios del autor. Se mencionan 695 horas de audio transcrito con particiones de entrenamiento, validacion y prueba, procedentes de fuentes como noticias, television y comedia, ademas de 7.500 horas de audio sin etiquetar segmentadas con VAD a 16 kHz. No se especifica si hubo tecnicas de preentrenamiento auto-supervisado, RLHF ni los detalles exactos del regimen de ajuste.

## Capacidades

- Reconocimiento automatico del habla en armenio a partir de audio de 16 kHz.
- Decodificacion hibrida CTC, adecuada para transcripcion offline y por lotes.
- Integracion nativa con `nemo.collections.asr` y la funcion `transcribe`.
- Uso via `huggingface_hub` para descarga y restauracion de checkpoints.
- Capacidad multilingue: no, el modelo esta entrenado unicamente para armenio.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de noticias y television: el modelo se ha ajustado con subconjuntos especificos de noticias (`armenian-asr-news`) y television (`armenian-asr-tv`), por lo que es adecuado para archivar y transcribir contenido audiovisual en armenio a gran escala.
- Subtitulado automatico de video: el checkpoint recomendado permite generar subtitulos para plataformas de video en armenio sin depender de servicios en la nube.
- Analisis de llamadas y atencion al cliente: con audio de 16 kHz y decodificacion por lotes, se pueden transcribir conversaciones para extraer temas, quejas o metricas de calidad.
- Archivado de contenido legal o administrativo: el ecosistema incluye un corpus legal en armenio; el ASR puede transcribir grabaciones de audiencias o sesiones para su indexacion.
- Investigacion en procesamiento del habla de bajos recursos: sirve como punto de partida para comparar FastConformer frente a Whisper o Wav2Vec2-BERT en armenio, ya que el autor publica tambien variantes de esos modelos.
- Prototipos y demos interactivas: el modelo alimenta la demo AybVoice en Hugging Face Spaces, lo que demuestra su viabilidad para aplicaciones web de transcripcion en tiempo casi real.
- Integracion en pipelines de datos: combinado con los datasets del autor, permite generar transcripciones masivas para entrenar modelos de lenguaje o sistemas de recuperacion de informacion en armenio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como WER, CER ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,6 GB e incluye tres checkpoints; un checkpoint individual de FastConformer de tamano medio suele requerir entre 2 y 4 GB en precision FP16, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Al ser un modelo NeMo, es compatible con GPU NVIDIA con CUDA; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 4-8 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: NeMo (`nemo.collections.asr`), descarga via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR NeMo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastConformer armenio (este) | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face, NeMo |
| whisper-medium-armenian (mismo autor) | ~769 M (Whisper medium) | 30 s de audio | no disponible | no disponible en la informacion | Hugging Face |
| whisper-small-armenian (mismo autor) | ~244 M (Whisper small) | 30 s de audio | no disponible | no disponible en la informacion | Hugging Face |
| w2v-bert-2.0-armenian (mismo autor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas numericas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con fuentes como noticias, television y comedia, puede haber sesgo hacia el registro formal y hacia voces de esos medios.
- Riesgo de alucinacion: los modelos ASR pueden generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados; no se documenta mitigacion.
- Limitaciones de idioma: solo armenio; no soporta otros idiomas ni cambio de codigo de forma fiable.
- Restricciones de licencia: CC BY 4.0 exige atribucion; el autor ofrece soporte comercial y licencias de datos a traves de contacto (evanroubert@gmail.com), lo que sugiere que el uso comercial puede requerir condiciones adicionales.
- Caveats para produccion: no se publican metricas de WER ni latencia, por lo que es necesario evaluar el modelo con datos propios antes de desplegarlo. El autor recomienda el checkpoint `clean_finetuned`, pero no detalla diferencias de rendimiento entre los tres.
- El repositorio tiene pocas descargas (28) y ningun "like", lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurYeghinyan/fastconformer-armenian
- Perfil del autor: https://huggingface.co/ArthurYeghinyan
- Demo AybVoice: https://huggingface.co/spaces/ArthurYeghinyan/aybvoice-armenian-asr
- Dataset de audio sin etiquetar: https://huggingface.co/datasets/ArthurYeghinyan/armenian-speech-unlabeled
- Dataset de audio transcrito: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-transcribed
- Subconjunto de noticias: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-news
- Subconjunto de television: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-tv
- Subconjunto de comedia: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-comedy
- Corpus legal armenio: https://huggingface.co/datasets/ArthurYeghinyan/armenian-legal-corpus
- Whisper medium armenio: https://huggingface.co/ArthurYeghinyan/whisper-medium-armenian
- Whisper small armenio: https://huggingface.co/ArthurYeghinyan/whisper-small-armenian
- W2V-BERT 2.0 armenio: https://huggingface.co/ArthurYeghinyan/w2v-bert-2.0-armenian
- SpeechT5 TTS armenio: https://huggingface.co/ArthurYeghinyan/speecht5-tts-armenian
- F5-TTS armenio (preview): https://huggingface.co/ArthurYeghinyan/f5-tts-armenian-preview
