# debdut/cohere-transcribe-2.0-mixed_2_4

## Resumen

`debdut/cohere-transcribe-2.0-mixed_2_4` es una conversión cuantizada en formato MLX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0` (en `bfloat16`), publicada por el usuario `debdut` en Hugging Face. El modelo original pertenece a la familia Cohere ASR (arquitectura `cohere_asr_v2`) y está orientado a transcripción multilingüe en entornos Apple Silicon, aprovechando el framework MLX para ejecución local.

La conversión cuantizada `mixed_2_4` reduce el peso en disco a 808,8 MB con 244.488.704 parámetros, y según la model card alcanza un RTFx de 23,5x con un pico de memoria Metal de 1332,4 MB y un tiempo de carga de 0,10 s. Es relevante porque permite ejecutar un sistema ASR de 14 idiomas en hardware de consumo con memoria unificada, sin depender de GPU dedicada ni de servicios en la nube.

El modelo soporta modos de transcripción `verbatim` y `clean`, streaming de tokens, troceado de audio de 35 s con 5 s de solapamiento, condicionamiento mediante prompt de contexto y detección automática de idioma. La información pública disponible es limitada: la licencia, el pipeline y los idiomas declarados en los metadatos del Hub figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo ASR de la familia Cohere Transcribe) |
| Parametros totales | 244.488.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; troceado de audio de 35 s con 5 s de solapamiento |
| Tipos de cuantizacion | `mixed_2_4` (conversion MLX cuantizada del original en `bfloat16`) |
| Idiomas soportados | 14 + auto: `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`, mas `unklang` (deteccion automatica) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (MLX), 808,8 MB en disco |
| Tamano del repo | 0,8 GB |
| Framework de ejecucion | MLX (Apple Silicon) |
| Modos de transcripcion | `verbatim` (por defecto) y `clean` |
| Streaming | si, streaming de tokens (`--stream`) |
| Prompt de contexto | si, opcional (`--context`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `cohere_asr_v2`, un modelo de reconocimiento automático del habla de la familia Cohere Transcribe 2.0. No se dispone de detalles públicos en la informacion proporcionada sobre el tipo exacto de encoder/decoder, el numero de capas, la dimension del modelo, la composicion del dataset de entrenamiento ni el numero de tokens o horas de audio utilizados. Tampoco se indica si hubo etapas de ajuste fino supervisado, RLHF o DPO.

La innovacion destacable de esta publicacion concreta es la conversion a MLX con cuantizacion `mixed_2_4`, que reduce el peso a 808,8 MB y permite ejecucion local en Apple Silicon con un pico de memoria Metal de 1332,4 MB y un tiempo de carga de 0,10 s. El pipeline de inferencia incluye troceado de audio en ventanas de 35 s con 5 s de solapamiento para manejar grabaciones largas, streaming de tokens para salida incremental y condicionamiento opcional mediante prompt de contexto, lo que permite sesgar la transcripcion hacia vocabulario o dominio especifico.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`) mas deteccion automatica de idioma (`unklang`).
- Dos modos de salida: `verbatim`, que conserva muletillas y disfluencias, y `clean`, que las elimina.
- Streaming de tokens para transcripcion incremental en tiempo real.
- Procesamiento de audio largo mediante troceado de 35 s con 5 s de solapamiento.
- Condicionamiento mediante prompt de contexto (`--context`) para adaptar el reconocimiento a dominio o vocabulario.
- Seleccion explicita de idioma (`--lang <code>`) o deteccion automatica.
- Ejecucion local en Apple Silicon mediante MLX, con API de Python (`CohereAsrV2MLX`) y CLI (`infer_mlx.py`).
- No se indica soporte de tool calling, function calling, agentes, vision ni audio generativo; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en Apple Silicon: el modelo procesa audio largo mediante troceado de 35 s con 5 s de solapamiento y streaming de tokens, lo que permite generar actas incrementales en un Mac con memoria unificada sin enviar audio a la nube.
- Subtitulado y transcripcion de contenido audiovisual multilingue: con 14 idiomas y deteccion automatica, se puede transcribir un video en `es`, `en`, `fr` o `de` seleccionando el idioma o dejando que el modelo lo detecte.
- Notas clinicas o legales con modo `verbatim`: el modo por defecto conserva muletillas y disfluencias, util cuando se necesita una transcripcion fiel de la intervencion original.
- Limpieza de transcripciones para publicacion: el modo `clean` elimina disfluencias, adecuado para generar texto legible a partir de grabaciones de entrevistas o podcasts.
- Asistentes de voz locales en macOS/iOS: el bajo pico de memoria Metal (1332,4 MB) y el RTFx de 23,5x permiten integrar ASR en tiempo real en aplicaciones de escritorio o moviles con chip Apple.
- Adaptacion a dominio con prompt de contexto: en transcripcion de terminologia tecnica, nombres propios o jerga sectorial, el flag `--context` sesga el reconocimiento hacia el vocabulario relevante.
- Pipelines de analitica de audio offline: la API de Python permite procesar lotes de grabaciones en un servidor Mac o en un portatil para generar indices de busqueda o resumenes posteriores.

## Benchmarks y rendimiento

Datos publicados en la model card sobre una evaluacion de 36 muestras en 14 idiomas:

| Metrica | Valor |
|---|---|
| WER global | 4,84 % |
| CER global | 1,56 % |
| RTFx | 23,5x |
| Pico de memoria Metal | 1332,4 MB |
| Tiempo de carga | 0,10 s |
| Tamano en disco (`model.safetensors`) | 808,8 MB |

WER % / CER % por idioma:

| `ar` | `de` | `el` | `en` | `es` | `fr` | `it` | `ja` | `ko` | `nl` | `pl` | `pt` | `vi` | `zh` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3,6 / 1,3 | 10,6 / 1,5 | 2,5 / 0,6 | 4,1 / 1,4 | 0,0 / 0,0 | 5,9 / 2,4 | 3,1 / 0,5 | 42,9 / 4,6 | 0,0 / 0,0 | 3,5 / 0,5 | 6,2 / 0,9 | 0,0 / 0,0 | 8,8 / 5,1 | 71,4 / 19,1 |

Nota: la evaluacion es de solo 36 muestras en total para 14 idiomas, por lo que los valores por idioma tienen una base muy pequena (del orden de 2-3 muestras por idioma) y deben interpretarse con cautela. Los resultados en `ja` (42,9 % WER) y `zh` (71,4 % WER, 19,1 % CER) son notablemente peores que en el resto.

## Requisitos de hardware

- VRAM / memoria: pico de memoria Metal de 1332,4 MB durante la inferencia segun la model card; el peso en disco es de 808,8 MB.
- GPU recomendadas: hardware Apple Silicon con soporte Metal y MLX. No se indican requisitos para GPU NVIDIA o AMD, ya que la publicacion es una conversion MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada (Mac, iPad con chip M-series) gracias al pico de ~1,3 GB.
- Opciones de despliegue: MLX mediante la libreria `cohere_mlx_infer` y el script `infer_mlx.py`; descarga con `hf download` contra un endpoint local (`HF_ENDPOINT`).
- Latencia y throughput: RTFx de 23,5x y tiempo de carga de 0,10 s segun la model card; no se detallan latencias absolutas por muestra ni throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este modelo con alternativas de la misma categoria (por ejemplo, Whisper, Canary o Parakeet) en parametros, contexto, rendimiento, licencia y disponibilidad. La model card solo reporta metricas internas de la conversion MLX y no incluye comparaciones con otros sistemas ASR.

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `debdut/cohere-transcribe-2.0-mixed_2_4` | 244.488.704 | troceado 35 s + 5 s solape | WER 4,84 % global (36 muestras) | no disponible | Hugging Face, MLX |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluacion publicada se basa en solo 36 muestras para 14 idiomas, por lo que las metricas por idioma tienen una base estadistica muy pequena y no son concluyentes.
- Rendimiento degradado en japones (42,9 % WER) y chino (71,4 % WER, 19,1 % CER) respecto al resto de idiomas; no es recomendable para produccion en esos idiomas sin validacion adicional.
- La licencia del modelo no esta declarada en los metadatos del Hub ni en la model card, por lo que no se puede confirmar si el uso comercial esta permitido; es necesario consultar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0`.
- La publicacion es una conversion de terceros (`debdut`) y no una version oficial de Cohere; no se garantiza paridad exacta con el modelo original en `bfloat16`.
- La ejecucion esta orientada a MLX (Apple Silicon); no se proporcionan pesos GGUF, ONNX ni safetensors estandar para vLLM, llama.cpp o TGI.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos del modelo.
- El condicionamiento por prompt de contexto (`--context`) puede introducir sesgo hacia el vocabulario del prompt y degradar la transcripcion si el contexto no es relevante.
- El troceado de audio en ventanas de 35 s con 5 s de solapamiento puede duplicar o cortar palabras en las fronteras si no se aplica una fusion posterior adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-mixed_2_4
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
