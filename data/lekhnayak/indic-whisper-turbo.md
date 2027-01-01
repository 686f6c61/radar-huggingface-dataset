# LekhNayak/indic-whisper-turbo

## Resumen

indic-whisper-turbo es un ajuste fino (fine-tuning) de openai/whisper-large-v3-turbo orientado exclusivamente a transcripcion automatica del habla (ASR) en hindi, marati y guyarati. Lo desarrolla LekhNayak y se publica en Hugging Face con licencia MIT.

El modelo parte de los pesos de Whisper large-v3-turbo (808,8 millones de parametros, arquitectura encoder-decoder de tipo transformer) y se reentrena sobre corpus indios (FLEURS, IndicVoices y Kathbath). El problema que aborda es claro: Whisper large-v3-turbo tiene un rendimiento pobre en estas tres lenguas; el autor reporta una tasa de error por palabra (WER) media del 63,6 % antes del ajuste y del 22,1 % despues, sobre 3.333 clips no vistos de FLEURS e IndicVoices. Es relevante ahora porque demuestra que un ajuste fino acotado sobre un modelo de ~809 M de parametros puede reducir casi tres veces la tasa de error en lenguas con pocos recursos, con un coste de computo modico y resultado desplegable en GPUs de consumo.

Es un proyecto muy reciente (creado el 28 de diciembre de 2026, actualizado el 29 de diciembre de 2026) y con muy poca traccion en el Hub: 48 descargas y 2 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, ajuste fino) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s; el autor recomienda chunks de 12 s para guyarati) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi (hindi), mr (marati), gu (guyarati) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,2 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3-turbo |
| Datasets de entrenamiento | google/fleurs, ai4bharat/IndicVoices, ai4bharat/Kathbath (todos CC BY 4.0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un encoder-decoder de tipo transformer que procesa espectrogramas Mel de audio y genera tokens de texto, con el conjunto de pesos destilado/reducido que OpenAI publico en la variante "turbo" de large-v3. El entrenamiento consiste en un fine-tuning completo de los 808,8 millones de parametros sobre datos de voz en hindi, marati y guyarati extraidos de FLEURS, IndicVoices y Kathbath, todos bajo licencia CC BY 4.0.

No se detallan en la informacion disponible hiperparametros, numero de tokens de audio procesados, composicion exacta por lengua ni si hubo etapas de RLHF o DPO (en ASR supervisado normalmente no aplican). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio fine-tuning sobre los pesos de Whisper turbo. La evaluacion publicada por el autor consiste en una comparacion de WER entre el modelo base y el ajustado sobre 3.333 clips no vistos de FLEURS e IndicVoices.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) en hindi, marati y guyarati.
- Salida en escritura devanagari, incluida la transcripcion de habla en ingles, que el autor advierte que se emite en dicha escritura.
- Procesado de audio por chunks (pipeline de `transformers` con `chunk_length_s=30`, o 12 segundos recomendados para guyarati).
- Modo de tarea "transcribe" seleccionable mediante `generate_kwargs` junto con el codigo de idioma.
- No se documentan capacidades de vision, audio-a-texto con traduccion, diarizacion de hablantes, tool calling ni agentes.

## Casos de uso

- Transcripcion de grabaciones en hindi para medios y ONG: el modelo permite convertir entrevistas o boletines en texto con un WER medio del 22,1 % en los datos de evaluacion, suficiente para posterior revision humana y edicion.
- Subtitulado de video en marati y guyarati: usando el pipeline de `transformers` con `chunk_length_s=30` (o 12 s en guyarati) se generan transcripciones segmentadas que se pueden alinear temporalmente en un flujo de postproduccion.
- Digitalizacion de archivos de voz de centros de atencion al ciudadano: gobierno y administraciones que operan en hindi pueden convertir llamadas a texto para busqueda, cumplimiento y analitica basica.
- Dataset de entrenamiento ampliado para modelos de lenguaje en estas lenguas: el sistema sirve para transcribir horas de audio y producir corpus adicionales en devanagari, dado el cuantioso ahorro de coste frente a una transcripcion manual.
- Investigacion en ASR de bajos recursos: con licencia MIT y pesos safetensors de 3,2 GB, es una linea base reproducible para comparar tecnicas de adaptacion de Whisper en hindi, marati y guyarati.
- Integracion en un asistente de voz domestico o IVR para usuarios de hindi: un despliegue con vLLM no aplica (es modelo de audio), pero si llama.cpp/whisper.cpp o un pipeline de `transformers` en servidor, dado el tamano de 809 M de parametros.
- Traduccion asistida revisada: transcribir audio en marati o guyarati y pasar la salida a un traductor automatico, mitigando que el modelo no traduce por si mismo.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 3.333 clips no vistos (FLEURS e IndicVoices):

| Metricas | Whisper large-v3-turbo (base) | indic-whisper-turbo |
|---|---|---|
| WER medio (3.333 clips no vistos) | 63,6 % | 22,1 % |

No se han publicado resultados de benchmarks adicionales (desglose por idioma, WER por conjunto, otros modelos comparados) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: del orden de 2-3 GB para los pesos del modelo (809 M de parametros) mas el overhead de atencion y activaciones, tipicamente entre 4 y 6 GB para audio de hasta 30 s.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor con throughput alto; RTX 4090 o RTX 3090 validas para inferencia en produccion con batching moderado.
- GPUs de consumo: cabe con holgura en cualquier GPU con 8 GB o mas (RTX 3060, RTX 4070, RTX 4080, RTX 4090); en peldaños de 6 GB deberia operar en FP16 con batches pequenos.
- Opciones de despliegue: pipeline de `transformers` (documentado por el autor), `whisper.cpp`/GGUF para CPU, o servidores compatibles con modelos Whisper de Hugging Face. No se mencionan despliegues con vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| indic-whisper-turbo | 808,9 M | no disponible (ventana de audio 30 s) | hi, mr, gu | MIT | WER medio 22,1 % |
| openai/whisper-large-v3-turbo (base) | 808,9 M | no disponible (ventana de audio 30 s) | multilingue | MIT | WER medio 63,6 % (en los mismos clips, hindi/marati/guyarati) |
| openai/whisper-large-v3 | no disponible | no disponible (ventana de audio 30 s) | multilingue | MIT | no disponible |
| ai4bharat/IndicWav2Vec y similares de ASR indico | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar contra el modelo base del que procede; no hay datos de WER de otros sistemas para los mismos conjuntos.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para hindi, marati y guyarati; el autor advierte que otros idiomas no estan probados y que el habla en ingles se transcribe en escritura devanagari.
- Ante silencio o ruido, el modelo puede inventar unas pocas palabras (alucinacion de tokens), un comportamiento heredado de Whisper.
- El rendimiento del 22,1 % de WER es un promedio global; no se proporciona desglose por idioma, y guyarati requiere chunks mas cortos (12 s frente a 30 s), lo que sugiere un comportamiento peor o mas fragil.
- Licencia MIT en los pesos publicados, pero los datos de entrenamiento son CC BY 4.0 (FLEURS, IndicVoices, Kathbath): se deben revisar las obligaciones de atribucion si el corpus derivado se redistribuye.
- Modelo de reciente publicacion (28-29 de diciembre de 2026) y con muy poca adopcion (48 descargas, 2 likes): sin validacion externa independiente ni mantenimiento contrastado.
- No hay informacion sobre sesgos por variedad dialectal, genero, ruido de fondo o calidad de microfono, ni sobre evaluacion en audio de dominio real (llamadas telefonicas, audio comprimido).
- El rendimiento en produccion puede degradarse fuera del dominio de FLEURS e IndicVoices.

## Enlaces

- Hugging Face: https://huggingface.co/LekhNayak/indic-whisper-turbo
- Codigo, resultados completos y limites: https://github.com/LekhNayak/indic-whisper
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
