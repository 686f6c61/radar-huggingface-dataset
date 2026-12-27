# enGulans/whisper-large-v3-turbo-gl-v1.0

## Resumen

Whisper Large-v3-Turbo (Galician Fine-Tuned) es un ajuste fino de `openai/whisper-large-v3-turbo` para reconocimiento automatico del habla (ASR) en gallego, publicado bajo el identificador `enGulans/whisper-large-v3-turbo-gl-v1.0`. El modelo deriva del checkpoint turbo de OpenAI (arquitectura encoder-decoder de tipo transformer, unos 809 millones de parametros) y ha sido especializado en transcripcion de gallego mediante entrenamiento supervisado sobre corpus publicos y curados. El trabajo se enmarca en el Proxecto Nos y en el proyecto de Desarrollo de Modelos ALIA, financiado por el Ministerio para la Transformacion Digital y de la Funcion Publica con fondos NextGenerationEU.

El problema que resuelve es la baja calidad de transcripcion en gallego de los modelos Whisper genericos: al ser una lengua de bajos recursos, el modelo base comete errores frecuentes en vocabulario, acentos y morfologia. Tras el ajuste fino, el modelo alcanza un WER combinado del 9,62 % sin normalizacion de texto (7,95 % con normalizacion) sobre un conjunto de test de 21.543 enunciados, con resultados especialmente buenos en dominios cercanos como FalAI (0,97 % de WER).

Es relevante ahora porque combina una licencia permisiva (Apache 2.0), un tamano moderado (~809 M de parametros) que permite inferencia en GPU de consumo, y un conjunto de evaluacion amplio y reproducible por corpus. Su alcance es deliberadamente acotado: solo gallego y solo ASR, sin traduccion ni capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite las cuantizaciones habituales de Whisper/GGUF, pero no se documentan en la ficha) |
| Idiomas soportados | Gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder disenado para ASR que procesa audio de 30 segundos y genera texto token a token. El ajuste fino se realizo con `Seq2SeqTrainer` de Transformers, con lote efectivo de 16, tasa de aprendizaje 1e-5, 800 pasos de warmup, hasta 53.630 pasos de entrenamiento y precision FP16. La extraccion de caracteristicas uso `WhisperFeatureExtractor` y la tokenizacion `WhisperTokenizer` configurado para transcripcion en gallego. La seleccion de checkpoint se baso en WER de validacion.

El corpus de entrenamiento combino varios conjuntos publicos y curados: Common Voice v23 (gallego), el lado gallego de OpenSLR Speech Translation GL-EN, FLEURS GL-EN (gallego), el 20 % del split validado de FalAI y Transcrispeech (gallego). Todo el audio se normalizo a 16 kHz y se unifico en formato (`audio`, `text`). Las cifras reportadas son 171.619 enunciados de entrenamiento, 22.209 de validacion y 21.542 de test (21.543 en el total combinado). No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado con metrica WER. No se mencionan innovaciones tecnicas adicionales mas alla del propio ajuste fino.

## Capacidades

- Transcripcion automatica de voz en gallego (ASR) con salida de texto.
- Reconocimiento sobre voz leida, semi-espontanea y condiciones acusticas mas exigentes segun la composicion del dataset.
- Generacion de transcripciones con puntuacion y mayusculas propias del tokenizer de Whisper (no se aplica normalizacion en inferencia por defecto).
- Procesamiento de audio en ventanas de 30 segundos segun el diseno de Whisper (no documentado explicitamente en la ficha).
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin capacidades multilingues: el modelo esta especializado en gallego y no esta destinado a traduccion de voz.
- Sin capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de archivos y grabaciones en gallego: uso directo de ASR para convertir audio en texto con la ventaja de un WER del 9,62 % combinado y del 6,88 % en Common Voice, muy superior al modelo base en lengua gallega.
- Subtitulado y archivado de material audiovisual en gallego: el modelo genera transcripciones que pueden alinearse temporalmente con segmentos de audio para producir subtitulos.
- Investigacion linguistica y corpus en gallego: permite transcribir entrevistas, grabaciones de campo o material oral para construir y anotar corpus de habla.
- Atencion al cliente en gallego: transcripcion de llamadas o mensajes de voz para su posterior analisis, con un tamano de ~809 M que facilita despliegue en infraestructura propia.
- Accesibilidad: generacion de texto a partir de audio para personas con discapacidad auditiva en contenidos en gallego.
- Pipelines de datos para modelos de voz: uso como etiquetador de audio masivo (por ejemplo, transcripcion de horas de grabacion) antes de entrenar otros sistemas.
- Integracion en aplicaciones de dictado o notas de voz en gallego: adecuado por su licencia Apache 2.0 y su tamano moderado, que permite ejecucion local con cuantizacion.

## Benchmarks y rendimiento

Resultados del modelo ajustado sobre el test combinado (sin normalizacion de texto):

| Conjunto | N | WER | CER |
|---|---|---|---|
| FalAI | 4.776 | 0,0097 | 0,0034 |
| CommonVoice | 14.563 | 0,0688 | 0,0153 |
| OpenSLR | 282 | 0,0808 | 0,0378 |
| FLEURS | 212 | 0,1980 | 0,0730 |
| Transcrispeech | 1.710 | 0,2097 | 0,0770 |
| TOTAL combinado | 21.543 | 0,0962 | 0,0296 |

Con normalizacion de texto (puntuacion, mayusculas y espacios):

| Conjunto | N | WER | CER |
|---|---|---|---|
| FalAI | 4.776 | 0,0093 | 0,0033 |
| OpenSLR | 282 | 0,0648 | 0,0341 |
| FLEURS | 212 | 0,1709 | 0,0661 |
| Transcrispeech | 1.710 | 0,1836 | 0,0697 |
| TOTAL combinado | 21.543 | 0,0795 | 0,0256 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por parametros (~809 M en FP16), el peso del modelo ronda los 1,6 GB, de modo que con cuantizaciones de 8 bits o 4 bits cabria holgadamente en GPU de consumo, aunque estos valores no estan confirmados en la ficha.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, una GPU consumer de gama media con 6-8 GB de VRAM deberia ser suficiente en precision reducida, pero es una estimacion no validada.
- Cabe en GPU consumer: probablemente si en GPUs con 6 GB o mas, segun la estimacion de parametros; no confirmado por el autor.
- Opciones de despliegue: no se documentan en la ficha; el modelo es compatible con el ecosistema Transformers y, al ser un Whisper estandar, suele poder desplegarse con vLLM, TGI o llama.cpp/Ollama mediante conversion, pero sin verificacion en esta informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3-turbo (GL fine-tuned) | ~809 M | 30 s (ventana Whisper) | Gallego | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s | Multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s | Multilingue | Apache 2.0 | Hugging Face |

Datos comparativos de WER frente a otros modelos especializados en gallego: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre corpus de voz leida y semi-espontanea, puede degradarse en acentos, dialectos o registros poco representados.
- Riesgo de alucinacion: la ficha advierte de posibles alucinaciones en segmentos de audio con baja senal, comportamiento comun en modelos Whisper.
- Limitaciones de idioma: el modelo esta especializado en gallego y no debe usarse para uso multilingue ni para traduccion de voz.
- Rendimiento inferior en FLEURS (WER 19,80 % sin normalizacion) y Transcrispeech (20,97 %), lo que indica mayor dificultad en esos dominios.
- No se documenta soporte de tool calling, agentes ni otras capacidades mas alla de ASR.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y cumplimiento de la licencia; el modelo cordialmente se enmarca en el proyecto ALIA con financiacion publica, pero no se imponen restricciones adicionales en la informacion disponible.
- Caveat de produccion: no hay resultados de latencia ni requisitos de hardware documentados; antes de desplegar conviene medir throughput y validar WER en el dominio concreto de uso.

## Enlaces

- Hugging Face: https://huggingface.co/enGulans/whisper-large-v3-turbo-gl-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Datasets referenciados:
  - https://huggingface.co/datasets/GTM-UVigo/FalAI
  - https://huggingface.co/datasets/juanjucm/FLEURS-SpeechT-GL-EN
  - https://huggingface.co/datasets/juanjucm/OpenHQ-SpeechT-GL-EN
  - https://huggingface.co/datasets/proxectonos/Nos_Transcrispeech-GL
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto indicado en la ficha: proxecto.nos@usc.gal
- Ficha del proyecto Proxecto Nos (referenciada en la citacion): https://huggingface.co/proxectonos/whisper-large-v3-turbo-gl-v1.0/
