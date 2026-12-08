# aman4014/whisper-large-v3-turbo-german-allrounder-v3

## Resumen

Whisper Large v3 Turbo (German) All-Rounder v3 es un ajuste fino del modelo `openai/whisper-large-v3-turbo` publicado por el usuario aman4014 en Hugging Face. Se trata de un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz que cubre las cuatro direcciones del par aleman-ingles: transcripcion DE, transcripcion EN, traduccion DE→EN y traduccion EN→DE. Su interes radica en que unifica en un unico checkpoint de 808,9 millones de parametros tareas que habitualmente requieren modelos separados, mediante un esquema de prompts multitarea y un token personalizado (`<|en_to_de|>`, id 51866) que no existe en el Whisper original.

El modelo parte de la arquitectura Whisper large-v3-turbo (32 capas de encoder, 4 de decoder, `d_model=1280`) y se entrena en dos fases sobre una version corregida del dataset `aman4014/translated-german-english-asr`, en la que el 20,6 % de las traducciones generadas con Opus-MT fueron sustituidas tras reverificacion de audio y texto. Es relevante para desarrolladores que necesitan un unico modelo compacto (3,2 GB en float32) capaz de transcribir y traducir en ambos sentidos dentro de pipelines de voz en produccion, con licencia MIT y pesos en safetensors compatibles con Transformers.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los resultados de benchmarks son los declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), large-v3-turbo: 32 capas de encoder, 4 de decoder, `d_model=1280` |
| Parametros totales | 808.879.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de hasta 30 s por llamada; `max_length=448` tokens de decodificacion |
| Tipos de cuantizacion | float32 en safetensors (3.235,6 MB); existe contrapartida CTranslate2 (`-ct2`) para cuantizacion int8/int16 segun el runtime |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers); variante CTranslate2 en repo separado |
| Vocabulario | 51.867 tokens; token personalizado `<|en_to_de|>` con id 51866 |
| Modelo base | openai/whisper-large-v3-turbo |
| Dataset de entrenamiento | aman4014/translated-german-english-asr (version corregida con Voxtral) |
| Tamano del repo | 3,2 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura estandar de Whisper large-v3-turbo: un encoder transformer de 32 capas que procesa espectrogramas Mel de 30 segundos y un decoder de solo 4 capas que genera texto autorregresivamente. La reduccion del decoder frente a large-v3 es precisamente lo que rebaja el coste de inferencia y explica el tamaNo de 808,9 millones de parametros. Sobre esta base, el autor introduce un token de tarea adicional (`<|en_to_de|>`, id 51866) que permite solicitar traduccion EN→DE con el mismo mecanismo de prompt que Whisper usa para `<|translate|>`.

El entrenamiento sigue un esquema de dos fases: una primera de 15.000 pasos con el encoder congelado y tasa de aprendizaje 5e-5, y una segunda de 80.000 pasos con tasa 1e-5 (mejor checkpoint en el paso 80.000). Se uso batch efectivo de 32 (4 GPU A30, acumulacion 4×2), AdamW con `weight_decay=0.01`, `label_smoothing=0.1`, SpecAugment activado y precision bf16. La mezcla de tareas fue 40 % DE→EN, 40 % EN→DE, 10 % ASR DE y 10 % ASR EN, con `concat_audio_ratio=0.0` y `context_prefix_ratio=0.0`. El dataset de partida se corrigio sustituyendo el 20,6 % de las traducciones de Opus-MT tras reverificar audio y texto.

## Capacidades

- Transcripcion de voz en aleman (ASR DE→DE) con prompt `<|startoftranscript|><|de|><|transcribe|><|notimestamps|>`.
- Transcripcion de voz en ingles (ASR EN→EN) con prompt `<|startoftranscript|><|en|><|transcribe|><|notimestamps|>`.
- Traduccion de voz aleman→ingles (DE→EN) reutilizando el token `<|translate|>` de Whisper.
- Traduccion de voz ingles→aleman (EN→DE) mediante el token personalizado `<|en_to_de|>` (id 51866).
- Generacion con busqueda por haces (`num_beams=5`) y decodificacion sin marcas de tiempo (`<|notimestamps|>`).
- Procesamiento de audio de hasta 30 segundos por llamada; audios mas largos requieren troceado previo.
- Control explicito de la tarea mediante `decoder_input_ids`; los argumentos `language=`/`task=` de Hugging Face no mapean de forma nativa al token personalizado.
- No soporta tool calling, agentes, vision ni audio multimodal: es un modelo puramente ASR/traduccion de voz.

## Casos de uso

- Subtitulado y transcripcion de reuniones en aleman: el modelo transcribe audio de hasta 30 s por segmento con un WER declarado del 7,12 % en FLEURS DE, adecuado para generar actas o subtitulos en entornos corporativos germanoparlantes.
- Traduccion de voz en tiempo casi real en atencion al cliente: un pipeline que trocea la llamada en ventanas de 30 s puede enviar el audio aleman con el prompt DE→EN y obtener texto ingles para agentes o sistemas downstream.
- Localizacion de contenido audiovisual EN→DE: el token `<|en_to_de|>` permite doblar o subtitular material en ingles a aleman con un unico modelo, con BLEU 26,50 y COMET 78,02 declarados en FLEURS.
- Generacion de transcripciones bilingues para documentacion tecnica: alternando los prompts de ASR DE y EN se obtiene texto en el idioma original de cada intervencion, util en equipos mixtos.
- Preprocesado para pipelines de NLP: convertir audio a texto en aleman o ingles antes de tareas de resumen, busqueda o clasificacion, con un modelo de 3,2 GB que cabe en una sola GPU de gama media.
- Investigacion en traduccion de voz: al ser un fine-tune abierto con licencia MIT y dataset publicado, sirve como linea base reproducible para comparar estrategias de traduccion directa frente a cascada ASR+MT.
- Despliegue en entornos con requisitos de latencia: la variante CTranslate2 (`-ct2`) permite cuantizacion y ejecucion en CPU o GPU con menor huella de memoria para servicios de transcripcion a gran escala.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `google/fleurs` test (`de_de` y `en_us`, 347 frases compartidas, 3.006 decodificaciones, `beam_size=5`, `max_length=448`, sin timestamps). WER/CER con `BasicTextNormalizer` y `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0-100. Ningun resultado esta verificado de forma independiente.

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR aleman (de→de) | 862 | 7,12 % | 3,72 % | — | — | — |
| ASR ingles (en→en) | 641 | 9,33 % | 5,87 % | — | — | — |
| Traduccion DE→EN | 862 | — | — | 31,39 | 60,48 | 83,95 |
| Traduccion EN→DE | 641 | — | — | 26,50 | 57,69 | 78,02 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de texto, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 3,2 GB solo para pesos, mas activaciones y cache del decoder; en la practica unos 4-6 GB con audio de 30 s y `num_beams=5`.
- VRAM estimada en float16: alrededor de 1,6-2 GB de pesos, con picos de 3-4 GB durante la generacion.
- GPU recomendadas: A30 (usadas en el entrenamiento), A100, H100 para alto throughput; RTX 4090, RTX 3090, RTX 4080 y RTX 3080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en float16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 2070 8 GB en adelante).
- Opciones de despliegue: Transformers con `WhisperForConditionalGeneration`, CTranslate2 mediante el repo `-ct2`, y servidores compatibles con Whisper (por ejemplo faster-whisper o servidores TGI con soporte ASR) segun el formato elegido.
- Latencia y throughput: no disponibles en la informacion proporcionada. La reduccion a 4 capas de decoder del turbo reduce el coste de decodificacion frente a large-v3, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-german-allrounder-v3 | 808,9 M | 30 s por llamada | de, en | MIT | Fine-tune multitarea con token `<|en_to_de|>`; ASR y traduccion bidireccional DE/EN |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | 30 s por llamada | multilingue (99 idiomas) | MIT | Modelo base; no incluye token de traduccion EN→DE ni ajuste especifico DE/EN |
| openai/whisper-large-v3 | 1.550 M (aprox.) | 30 s por llamada | multilingue | MIT | Mayor calidad general pero mayor coste; sin ajuste especifico para el par DE/EN |
| Variante CTranslate2 `-ct2` del mismo autor | 808,9 M | 30 s por llamada | de, en | MIT | Mismo modelo optimizado para CTranslate2; menor huella y latencia en produccion |

No se dispone de comparativas numericas verificadas frente a estos modelos en la informacion proporcionada; los datos de la tabla de benchmarks corresponden solo a este modelo.

## Limitaciones y advertencias

- Resultados no verificados: todos los benchmarks proceden del `model-index` del autor y estan marcados como `verified: false`; deben tomarse como indicativos hasta una evaluacion independiente.
- Cobertura linguistica limitada: solo aleman e ingles; no se ha validado su comportamiento en otros idiomas ni en variedades dialectales del aleman.
- Ventana de audio fija de 30 s: audios mas largos exigen troceado y pueden degradar la coherencia en los limites de segmento.
- Token personalizado fuera del vocabulario estandar: `<|en_to_de|>` (id 51866) no se activa con los argumentos `language=`/`task=` de Hugging Face; es obligatorio pasar `decoder_input_ids` explicitos y `<|notimestamps|>`.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto plausible en segmentos con ruido, silencio o audio ininteligible.
- Sesgos: no se documentan analisis de sesgo por acento, genero o edad; el dataset de entrenamiento deriva de traducciones automaticas corregidas, lo que puede arrastrar sesgos de Opus-MT.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del modelo base y del dataset de origen.
- Entrenamiento con recursos modestos (4 GPU A30): el ajuste es acotado y puede no igualar el rendimiento de modelos ASR comerciales en dominios especializados (medico, legal, jerga tecnica).
- Sin soporte de marcas de tiempo en la configuracion evaluada (`without_timestamps=True`), lo que limita su uso en subtitulado con alineacion temporal precisa sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3
- Variante CTranslate2: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/aman4014/translated-german-english-asr
- Dataset de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
- Repositorio Whisper de OpenAI: https://github.com/openai/whisper
