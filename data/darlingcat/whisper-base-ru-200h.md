# DarlingCat/whisper-base-ru-200h

## Resumen

`DarlingCat/whisper-base-ru-200h` es un ajuste fino de `openai/whisper-base` (72.593.920 parametros) especializado en reconocimiento automatico del habla (ASR) en ruso. Lo publica el usuario DarlingCat en Hugging Face y esta pensado para transcribir audio en ruso con una precisión muy superior a la del modelo base de OpenAI, que rinde de forma pobre en ese idioma.

El problema que resuelve es concreto: el Whisper base original obtiene un WER micro agregado del 41,23 % sobre el conjunto de evaluacion ruso, mientras que esta version lo reduce hasta el 18,88 % (-54,2 % de error relativo) usando unos 200 horas de audio en ruso, principalmente Common Voice 27.0, SOVA RuDevices y Sber Golos.

Es relevante porque demuestra que un modelo de solo 74 M de parametros, muy ligero y desplegable en CPU o GPU consumer, puede alcanzar cifras de ASR razonables en ruso si se ajusta con datos especificos y se mantiene la licencia Apache 2.0. La ventana de contexto es la estandar de Whisper (30 s por ventana, extensible con chunking).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, seq2seq de audio a texto) |
| Parametros totales | 72.593.920 (~74 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 s de audio por ventana (chunking para audios mas largos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite conversiones habituales a bf16/fp16/fp32) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo ~0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer de la familia Whisper, identico en arquitectura a `openai/whisper-base` (74 M de parametros). Recibe espectrogramas log-mel de 80 bins a 16 kHz mono y genera texto token a token. No es MoE, no usa SSM ni atencion lineal: es la arquitectura Whisper estandar sin modificaciones estructurales, unicamente con pesos reajustados.

El ajuste fino se hizo sobre unos 166.000 clips (~200,3 horas de audio en ruso): 76.448 clips (109 h) de Mozilla Common Voice 27.0 con particion speaker-disjoint, 81.607 clips (~82,4 h) de SOVA RuDevices (habla conversacional) y 7.993 clips (~8,95 h) de Sber Golos 10h crowd. Preprocesado: 16 kHz mono, filtro de duracion entre 0,5 s y 30 s. Hiperparametros: AdamW con weight decay 0,01, learning rate 3e-5 con warmup lineal 0,1 y decay lineal, batch efectivo de 64, precision mixta bf16 y 3 epocas (7.785 pasos de optimizacion). El checkpoint final se selecciono por el menor WER macro en validacion sobre los tres benchmarks. No se indica en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ruso, con audio de entrada a 16 kHz mono.
- Transcripcion de audios cortos (hasta 30 s por ventana) y audios largos mediante chunking con solapamiento (`chunk_length_s=30`, `stride_length_s=5`).
- Generacion de marcas de tiempo opcionales mediante el parametro estandar de Whisper (la model card usa `return_timestamps=False` en los ejemplos).
- Ejecucion en CPU y GPU mediante la libreria `transformers` (torch_dtype bf16 en GPU, fp32 en CPU).
- No consta soporte de traduccion, tool calling, agentes, vision, audio de salida ni otras idiomas distintos del ruso.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Transcripcion masiva de grabaciones de atencion al cliente en ruso: el modelo procesa lotes de clips de hasta 30 s con chunking y reduce coste frente a modelos grandes, ya que con 74 M de parametros puede ejecutarse en CPU.
- Generacion de subtitulos en ruso para videos cortos: el bajo coste de computo permite correr el pipeline en servidores modestos (`transformers` pipeline) sin GPU dedicada.
- Preprocesado de datos para entrenar otros modelos: transcribir corpus de audio ruso a texto para construir datasets de NLP con un modelo ligero y con licencia permisiva.
- Dictado en aplicaciones de escritorio o moviles en ruso: el tamano de 74 M y la compatibilidad con precisiones reducidas lo hacen viable en dispositivos locales sin conexion.
- Analisis de llamadas y conversaciones grabadas en SOVA RuDevices y contextos similares: el entrenamiento incluye ~82,4 h de habla conversacional, lo que reduce errores en audio espontaneo frente al Whisper base.
- Validacion automatica de audio en pipelines de QA: verificar que clip contiene el contenido esperado en pruebas de integracion, con umbral de WER aceptable usando el propio modelo como referencia.
- Sistemas de busqueda sobre archivos de audio: indexar la transcripcion de audio ruso para recuperacion por texto mediante un pipeline de ASR + motor de busqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) con decodificacion greedy (`num_beams=1`) y normalizacion cirilica estandar (minusculas, `ё` sustituido por `е`, sin puntuacion, espacios colapsados).

| Conjunto de test | Muestras | WER base | WER ajustado | Reduccion relativa | CER base | CER ajustado |
|---|---:|---:|---:|---:|---:|---:|
| Common Voice 27.0 (ru) | 1.000 | 29,81 % | 12,89 % | -56,8 % | 8,64 % | 3,55 % |
| Sber Golos | 1.000 | 59,39 % | 21,66 % | -63,5 % | 29,80 % | 6,55 % |
| SOVA RuDevices | 1.000 | 42,26 % | 23,77 % | -43,8 % | 23,90 % | 9,42 % |
| Overall (macro) | 3.000 | 43,82 % | 19,44 % | -55,6 % | no disponible | no disponible |
| Overall (micro) | 3.000 | 41,23 % | 18,88 % | -54,2 % | 18,51 % | 6,11 % |

En validacion (1.300 clips: 500 Common Voice, 500 SOVA RuDevices, 300 Sber Golos) el autor reporta WER micro del 19,16 %, WER macro del 20,08 % y CER del 6,38 %; por conjuntos: Common Voice 12,83 %, Sber Golos 23,20 % y SOVA RuDevices 24,23 %. No hay comparativa con otros modelos rusos publicada en la informacion disponible.

## Requisitos de hardware

- 74 M de parametros: ~0,15 GB en fp32, ~0,08 GB en bf16/fp16. Con sobrecoste de activaciones y audio, cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX serie 16) e incluso en CPU.
- Recomendado GPU para produccion de alto throughput: A100, H100 o L4 si se procesan muchas horas simultaneamente; no es necesario para uso individual.
- Opciones de despliegue: `transformers` pipeline (recomendado por el autor), `AutoModelForSpeechSeq2Seq`, y compatibilidad previsible con Whisper-based servers (faster-whisper, vLLM con backend Whisper, TGI) aunque no figuran como probados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano del modelo se espera << 1 s por clip de 30 s en GPU consumer.
- Cabe en CPU sin GPU para transcripciones por lotes pequeños; el autor muestra codigo con `device="cpu"` y `torch.float32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER ruso reportado | Licencia | Notas |
|---|---|---|---|---|---|
| DarlingCat/whisper-base-ru-200h | 74 M | 30 s/ventana | 18,88 % micro en el benchmark del autor | Apache 2.0 | Ajuste fino ruso sobre Whisper base |
| openai/whisper-base | 74 M | 30 s/ventana | 41,23 % micro en el mismo benchmark | Apache 2.0 | Modelo base multilingue, debil en ruso |
| openai/whisper-small | 244 M | 30 s/ventana | no disponible | Apache 2.0 | Alternativa con mas capacidad y 3x parametros |
| openai/whisper-large-v2 | 1.550 M | 30 s/ventana | no disponible | Apache 2.0 | Mejor calidad general pero 20x mas pesado |

No se dispone de datos comparativos publicados con otros modelos rusos (Vosk, GigaAM, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks estan declaradas por el autor en el model-index y marcadas como no verificadas; conviene reproducirlas antes de tomar decisiones de produccion.
- Sesgos: al entrenarse principalmente con Common Voice, SOVA RuDevices y Sber Golos, el dominio cubre discurso crowdsourced y conversacional de terceros; puede degradarse con acentos no representados, jerga especializada o habla muy ruidosa.
- Riesgo de alucinacion propios de Whisper en extremos: silencios largos, musica o audio no inteligible pueden producir texto inventado; el modelo no incorpora control adicional.
- El modelo solo esta entrenado para ruso; usarlo con otros idiomas (o sin especificar `language="ru"`) dara resultados pobres.
- Audio fuera del rango 0,5-30 s o con tasas de muestreo distintas de 16 kHz requiere preprocesado obligatorio (resampleo y conversion a mono).
- No se han publicado datos de cuantizacion GGUF/ONNX propios; para despliegue ligero en CPU con llama.cpp u ONNX, hay que convertir y validar manualmente.
- Sin datos de latencia ni throughput medidos en la model card.
- Licencia Apache 2.0 permite uso comercial y redistribucion sin restricciones adicionales, atribuyendo correctamente.
- Modelo pequeno (74 M) con WER del 12-24 % segun dominio: util para transcripcion asistida, indexacion y preprocesado, no recomendado como unica fuente para transcripcion legal o medica sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarlingCat/whisper-base-ru-200h
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset Common Voice: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset SOVA RuDevices: https://huggingface.co/datasets/bond005/sova_rudevices
- Dataset Sber Golos: https://huggingface.co/datasets/bond005/sberdevices_golos_10h_crowd
