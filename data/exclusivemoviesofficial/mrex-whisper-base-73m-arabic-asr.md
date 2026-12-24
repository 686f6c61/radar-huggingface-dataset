# ExclusiveMoviesOfficial/mrex-whisper-base-73m-arabic-asr

## Resumen

mrex-whisper-base-73m-arabic-asr es un ajuste fino de `openai/whisper-base` para reconocimiento automatico del habla (ASR) en arabe, publicado por ExclusiveMoviesOfficial bajo la marca "mrex". El modelo toma audio mono de 16 kHz procesado en ventanas de 30 segundos y devuelve texto en arabe; no realiza traduccion, diarizacion ni marcas de tiempo a nivel de palabra. Su relevancia es limitada pero concreta: demuestra que un ajuste fino sobre un corpus pequeno (MASC, 12.000 enunciados, unas 16,67 horas) reduce el WER de 0,6285 a 0,4661 sobre 300 enunciados del split de test, es decir, una reduccion relativa del 25,8 %.

El peso del modelo es de 72,59 millones de parametros, todos entrenados, con arquitectura Transformer encoder-decoder propia de Whisper y contexto de audio fijo de 30 segundos. El repositorio ocupa aproximadamente 0,3 GB e incluye pesos en `safetensors`, configuracion, tokenizer, `metrics.json`, la copia de la licencia Apache-2.0 del modelo base y el script de entrenamiento.

La licencia es el punto mas delicado: los pesos derivados se etiquetan como "Proprietary, EXCLUSIVE MOVIES LTD", pero al derivar de `openai/whisper-base` (Apache-2.0) siguen sujetos a las obligaciones de esa licencia. Ademas, el autor documenta que el modelo se hizo publico despues de que Hugging Face rechazara la subida privada por limite de almacenamiento de la organizacion; se trata de un experimento de investigacion, no de un servicio ASR de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 72.593.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30 segundos (1549 posiciones en el encoder de Whisper-base) |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en `safetensors` en fp16) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Propietaria "EXCLUSIVE MOVIES LTD" sobre el ajuste fino; modelo base Apache-2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

Arquitectura Whisper-base de OpenAI: un encoder que consume espectrogramas mel de audio de 30 segundos y un decoder autorregresivo que produce tokens de texto, con 72.593.920 parametros en total. El ajuste fino se realizo con 12.543 pasos, batch de 16, tasa de aprendizaje 1e-05, precision fp16 y 17 epocas sobre 12.000 enunciados (200.688 pasadas de enunciados), en una GPU Kaggle Tesla T4 durante 8.427,7 segundos. La perdida final de entrenamiento (EMA) fue de 0,0064. No se indica en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion.

Los datos de entrenamiento provienen de MASC (Massive Arabic Speech Corpus) de la Universidad de Jordania, licenciado bajo Creative Commons Attribution y accesible en IEEE DataPort (DOI 10.21227/e1qb-jv46). Se leyo a traves del espejo de Hugging Face `MohamedRashad/MASC-Arabic` (cc-by-4.0; train 875.873 / validacion 19.521 / test 18.006 filas), filtrando enunciados entre 1 y 30 segundos. El corpus es multidialectal, pero MASC no incluye etiquetas de dialecto por enunciado, por lo que no se reporta desglose por dialecto. El audio original no se redistribuye en el repositorio.

## Capacidades

- Transcripcion de voz a texto en arabe a partir de audio mono de 16 kHz, en ventanas de 30 segundos.
- Procesamiento por lotes de clips cortos mediante la API de `transformers` (`WhisperForConditionalGeneration` y `WhisperProcessor`).
- Seleccion de idioma y tarea mediante `generate(..., language="ar", task="transcribe")`.
- No soporta traduccion, identificacion de hablantes, diarizacion ni marcas de tiempo a nivel de palabra.
- No soporta audio de mas de 30 segundos en una sola pasada.
- No se documenta soporte de tool calling, agentes, capacidades multimodales ni modo de razonamiento.

## Casos de uso

- Transcripcion de clips cortos en arabe (notas de voz, fragmentos de entrevistas de menos de 30 segundos) en un pipeline de investigacion: el modelo carga con la libreria `transformers` y procesa el audio en una sola pasada sin infraestructura adicional.
- Creacion de subtitulos aproximados para videos de YouTube de produccion propia: aunque no genera timestamps a nivel de palabra, la salida de texto por clip de 30 segundos sirve para subtitulos por segmento.
- Evaluacion comparativa de ASR arabe en entornos academicos: al estar disponible el script de entrenamiento (`train_whisper_masc.py`) y `metrics.json`, sirve como referencia reproducible frente a otros ajustes de Whisper-base.
- Deteccion de voz en arabe en conjuntos de datos de investigacion: transcripcion masiva de fragmentos ya segmentados para anotacion semiautomatica o busqueda de texto.
- Prototipado de asistentes por voz para dialectos arabes en fase exploratoria, siempre que se acepte el WER medido de 0,4661 y se anada revision humana.
- Pruebas de ajuste fino con hardware modesto: con 72,6 millones de parametros cabe en una T4, lo que permite reproducir el entrenamiento en entornos como Kaggle o Google Colab.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre los primeros 300 enunciados del split de test de MASC (no vistos durante el entrenamiento), con texto arabe normalizado (sin diacriticos, tatweel ni puntuacion; variantes de alef, ya y ta-marbuta unificadas):

| Modelo | WER | CER | Enunciados |
|---|---|---|---|
| `openai/whisper-base` sin ajustar | 0,6285 | 0,2622 | 300 |
| mrex-whisper-base-73m-arabic-asr | 0,4661 | 0,167 | 300 |

Reduccion relativa del WER: 25,8 %. No hay desglose por dialecto ni resultados fuera de dominio; la evaluacion planificada sobre FLEURS `ar_eg` fallo por una ruta incorrecta dentro del dataset y el campo correspondiente queda nulo en `metrics.json`.

## Requisitos de hardware

- Inferencia en fp16: en torno a 0,15 GB de pesos (72,6 millones de parametros a 2 bytes), por lo que la VRAM necesaria es inferior a 1 GB incluyendo buffers de activacion.
- Cabe en cualquier GPU consumer, incluso integradas o de gama baja; el entrenamiento registrado se hizo en una NVIDIA Tesla T4.
- Opciones de despliegue: `transformers` con PyTorch (ruta documentada por el autor), servidor de inferencia compatible con el pipeline `automatic-speech-recognition` de Transformers, y conversion a otros formatos mediante las herramientas estandar de Whisper si se requiere.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-whisper-base-73m-arabic-asr | 72,59 M | 30 s | 0,4661 (MASC test, 300 enunciados) | Propietaria sobre el ajuste + Apache-2.0 del base | Hugging Face, publico |
| `openai/whisper-base` | 74 M | 30 s | 0,6285 (misma evaluacion) | Apache-2.0 | Hugging Face, publico |
| `openai/whisper-small` | 244 M aprox. | 30 s | no disponible | Apache-2.0 | Hugging Face, publico |
| Otros ajustes de Whisper para arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparativas frente a otros modelos ASR arabes (por ejemplo, ajustes de Whisper-small o modelos dedicados a dialectos arabes).

## Limitaciones y advertencias

- Entrenado solo con 16,67 horas de audio; la model card lo describe explicitamente como un ajuste de investigacion y no como un servicio ASR de produccion.
- WER de 0,4661 sobre texto normalizado: el rendimiento real con ortografia cruda es peor, y no se publican cifras de ese escenario.
- Sin desglose por dialecto ni evaluacion fuera de dominio (FLEURS `ar_eg` pendiente), lo que impide estimar el rendimiento en audio no visto de otros dominios o acentos.
- Solo procesa arabe; no traduce, no diariza y no genera marcas de tiempo a nivel de palabra.
- No admite audio de mas de 30 segundos en una pasada; requiere segmentacion previa.
- Licencias mezcladas: los pesos derivados se etiquetan como propietarios, pero deben cumplirse las condiciones Apache-2.0 del modelo base (aviso, declaracion de cambios y copia de la licencia, presentes en `NOTICE` y `LICENSE-APACHE-2.0.txt`). El uso comercial del ajuste fino debe revisarse con el titular de la licencia "EXCLUSIVE MOVIES LTD".
- El corpus de entrenamiento es CC-BY (MASC), por lo que la atribucion a sus autores debe mantenerse en cualquier redistribucion derivada.
- Riesgo de alucinacion tipico en Whisper sobre audio ruidoso o silencioso; no se han publicado advertencias especificas ni evaluaciones de robustez.
- Solo 156 descargas y 0 likes en el momento de la consulta; el mantenimiento del repositorio no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-whisper-base-73m-arabic-asr
- Corpus MASC en IEEE DataPort: https://ieee-dataport.org/open-access/masc-massive-arabic-speech-corpus
- DOI de MASC: 10.21227/e1qb-jv46
- Espejo de MASC en Hugging Face: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- Modelo base: https://huggingface.co/openai/whisper-base
