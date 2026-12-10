# ExclusiveMoviesOfficial/whisper-base

## Resumen

Whisper base es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado originalmente por OpenAI, publicado en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Se trata de un transformer encoder-decoder de tipo sequence-to-sequence entrenado sobre 680.000 horas de audio etiquetado mediante supervision debil a gran escala, lo que le permite generalizar a multiples dominios y datasets sin necesidad de fine-tuning adicional.

Esta ficha concreta corresponde a la republicacion del checkpoint oficial `openai/whisper-base` realizada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD). Segun la propia model card, los pesos son byte-identicos al repositorio original en la revision `e37978b90ca9030d5170a5c07aadb050351a65bb`: no se ha entrenado, ajustado, evaluado ni modificado nada. Es, por tanto, el mismo modelo que el original, con 72,6 millones de parametros reales (safetensors) y una ventana de contexto de audio de 30 segundos por segmento.

Su relevancia practica reside en el equilibrio entre tamano reducido (apto para CPU y GPUs de consumo), soporte multilingue amplio (cerca de 100 idiomas) y calidad de transcripcion razonable para tareas de dictado, subtitulado y preprocesado de audio, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 72.593.920 (72,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana fija de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporta conversion a GGUF/ONNX mediante herramientas externas) |
| Idiomas soportados | 99 idiomas, entre ellos en, es, zh, de, ru, ko, fr, ja, pt, tr, ca, nl, ar, hi, it, sv, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

Whisper base es un transformer encoder-decoder con atencion completa, disenado para mapear espectrogramas Mel de audio (ventanas de 30 segundos, 80 canales Mel) a secuencias de tokens de texto. El encoder procesa el espectrograma y el decoder genera la transcripcion de forma autorregresiva, condicionada por tokens especiales de tarea (idioma, transcripcion o traduccion, marcas de tiempo). El modelo base emplea 6 capas en encoder y 6 en decoder, con una dimension oculta de 512 y 8 cabezas de atencion.

El entrenamiento se realizo sobre 680.000 horas de audio etiquetado recopilado de internet y anotado mediante supervision debil, combinando datos en ingles y multilingues. Los modelos multilingues (como este) se entrenaron simultaneamente en reconocimiento del habla (transcribir en el mismo idioma) y traduccion del habla (transcribir a otro idioma). No se aplico RLHF ni DPO: es un modelo supervisado clasico. La innovacion principal del trabajo original es el enfoque de escala masiva con datos ruidosos, que produce una robustez notable a dominios y acentos sin fine-tuning.

## Capacidades

- Reconocimiento automatico del habla (ASR) en unos 99 idiomas, con salida de texto y marcas de tiempo.
- Traduccion del habla al ingles desde cualquiera de los idiomas soportados (tarea `translate`).
- Deteccion automatica del idioma del audio (language identification).
- Prediccion de marcas de tiempo a nivel de segmento para alineacion y subtitulado.
- Robustez a ruido de fondo, acentos y condiciones de grabacion variables, gracias al entrenamiento con supervision debil a gran escala.
- Manejo de audio de hasta 30 segundos por inferencia; audios mas largos requieren segmentacion o chunking.
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente un modelo de audio a texto.
- Capacidades multilingues amplias, aunque con calidad desigual (mejor en ingles y lenguas europeas mayoritarias; degradada en idiomas de bajos recursos como el hindi, segun los benchmarks declarados).

## Casos de uso

- Subtitulado automatico de video: el modelo puede transcribir pistas de audio y generar marcas de tiempo por segmento, utiles para producir ficheros SRT. Su tamano reducido permite procesar lotes grandes en CPU o GPUs modestas.
- Dictado y transcripcion de reuniones: con segmentacion previa del audio en bloques de 30 segundos, se puede transcribir conversaciones multi-participante en tiempo casi real en hardware de consumo.
- Preprocesado de datasets de audio para ML: transcripcion masiva de corpus de voz para generar etiquetas o filtrar datos antes de entrenar otros modelos, aprovechando su velocidad de inferencia.
- Traduccion de voz a texto en ingles: para contenidos en otros idiomas que necesiten un primer borrador en ingles (tarea `translate`), util en localizacion de medios.
- Atencion al cliente con voz: transcripcion de llamadas o mensajes de voz entrantes para su posterior analisis de sentimiento o enrutamiento, integrado en pipelines de backend.
- Accesibilidad: generacion de transcripciones en vivo o diferidas para personas con discapacidad auditiva en aplicaciones web o moviles, desplegable con `transformers` o `faster-whisper`.
- Investigacion linguistica: analisis de corpus orales multilingues, donde el soporte de casi 100 idiomas y la licencia permisiva facilitan estudios comparativos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) en el model-index de la model card:

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | WER | 5,01 % |
| LibriSpeech (other), test | en | WER | 12,85 % |
| Common Voice 11.0, test | hi | WER | 131 % |

El WER de 131 % en hindi refleja un rendimiento muy degradado en ese idioma concreto, coherente con la menor representacion de idiomas de bajos recursos en el entrenamiento original. No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos mas overhead de activaciones; en la practica, menos de 1 GB.
- En fp16: alrededor de 150 MB de pesos, con picos de memoria de 1-2 GB segun longitud de audio y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). En la practica, el modelo funciona bien incluso en CPU.
- Cabe holgadamente en cualquier GPU de consumo, incluida una Raspberry Pi 4/5 con llama.cpp o whisper.cpp.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `faster-whisper` (CTranslate2, recomendado por velocidad), `whisper.cpp` (GGUF), `whisper` original de OpenAI, ONNX Runtime, vLLM no aplica (no es un LLM de texto), TGI no aplica.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, `faster-whisper` en una RTX 4090 procesa audio varias veces mas rapido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | WER LibriSpeech clean | Licencia |
|---|---|---|---|---|---|
| Whisper base (este) | 72,6 M | 30 s | ~99 | 5,01 % | Apache 2.0 |
| Whisper tiny | 39 M | 30 s | ~99 | mayor que base (no disponible en esta ficha) | Apache 2.0 |
| Whisper small | 244 M | 30 s | ~99 | menor que base (no disponible en esta ficha) | Apache 2.0 |
| Whisper medium | 769 M | 30 s | ~99 | menor que small (no disponible en esta ficha) | Apache 2.0 |

La comparativa detallada de WER entre tamanos no se ha publicado en la informacion disponible; los valores de tiny, small y medium deben consultarse en sus respectivas model cards oficiales. La eleccion entre ellos es un compromiso entre precision y recursos: base es el punto de entrada mas ligero con calidad aceptable en ingles.

## Limitaciones y advertencias

- Modelo republicado por un tercero: aunque los pesos son byte-identicos al original, la responsabilidad de la publicacion recae en ExclusiveMoviesOfficial, no en OpenAI.
- Riesgo de alucinacion: Whisper puede generar texto plausible en silencios o segmentos ruidosos, y en ocasiones inventa frases completas cuando el audio es ininteligible.
- Rendimiento muy desigual entre idiomas: el WER en hindi (131 %) evidencia que los idiomas de bajos recursos pueden ser practicamente inutilizables sin fine-tuning.
- Ventana fija de 30 segundos: audios mas largos requieren segmentacion manual o mediante herramientas externas; la segmentacion incorrecta degrada la calidad.
- Sin marcas de tiempo a nivel de palabra por defecto (solo a nivel de segmento), lo que limita el subtitulado fino.
- No apto para tareas de texto, razonamiento, codigo o agentes: es exclusivamente un modelo de audio.
- Sesgos: al entrenarse con datos de internet, puede heredar sesgos de acentos, generos y variedades dialectales; el rendimiento en ingles estadounidense suele superar al de otras variedades.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero conviene conservar la atribucion a OpenAI y al paper original.
- Para produccion, verificar la calidad en el idioma y dominio concretos antes de desplegar, y considerar `faster-whisper` o `whisper.cpp` para reducir latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base
- Modelo original: https://huggingface.co/openai/whisper-base
- Paper: https://arxiv.org/abs/2212.04356
- Repositorio de codigo original: https://github.com/openai/whisper
- Documentacion de Whisper en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper
- Fichero de procedencia del republicador: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Resto de checkpoints Whisper en el Hub: https://huggingface.co/models?search=openai/whisper
