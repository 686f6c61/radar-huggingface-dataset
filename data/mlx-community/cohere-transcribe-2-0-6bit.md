# mlx-community/cohere-transcribe-2.0-6bit

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere y Cohere Labs, publicado originalmente como `CohereLabs/cohere-transcribe-2.0`. Esta ficha describe la conversion cuantizada a 6 bits realizada por la comunidad `mlx-community` para su uso con la libreria `mlx-audio` sobre hardware Apple Silicon. El modelo combina un codificador Conformer con un decodificador Transformer y cuenta con 2.147.268.983 parametros totales (aproximadamente 2,15 mil millones).

El modelo resuelve la transcripcion de audio a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino), con deteccion automatica del idioma, dos modos de transcripcion (literal con muletillas y repeticiones, o limpia) y marcas temporales a nivel de palabra mediante dos cabezas ligeras sobre el codificador.

La relevancia de esta variante concreta reside en su eficiencia: el checkpoint cuantizado ocupa 2,10 GB en disco, alcanza 52x tiempo real en un Apple M4 Pro con marcas temporales activadas y tiene un pico de memoria de 2,3 GB, lo que lo hace viable en equipos de consumo con Apple Silicon. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer + decodificador Transformer |
| Parametros totales | 2.147.268.983 (~2,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de hasta 35 s) |
| Tipos de cuantizacion | 6 bits afin (group size 64) en codificador y decodificador; cabezas de temporizacion en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder: un codificador Conformer procesa la señal acustica y un decodificador Transformer genera la transcripcion. Sobre el codificador se apoyan dos cabezas pequenas dedicadas a la temporizacion de palabras, que en esta conversion se mantienen en float32 para preservar la precision de las marcas temporales. La cuantizacion 6-bit afin con group size 64 se aplica solo a las capas del codificador y del decodificador.

Esta variante es una conversion del checkpoint original `CohereLabs/cohere-transcribe-2.0` (revision `48365bd`) realizada con `mlx_audio.convert` en el commit `41fef3e` de mlx-audio, usando `--dtype bfloat16 --quantize --q-bits 6`. Se excluye el fichero `fp8_scales.safetensors` del repositorio fuente, que contiene datos de calibracion para vLLM y otros runtimes de GPU y no se utiliza en mlx-audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con salida de texto plano.
- Deteccion automatica del idioma de entrada mediante `language="auto"`.
- Dos modos de transcripcion: `verbatim` (conserva muletillas y repeticiones) y `clean` (transcripcion limpia).
- Marcas temporales a nivel de palabra (inicio y fin de cada palabra) mediante dos cabezas dedicadas.
- Segmentacion automatica de audio largo: los audios de mas de 35 segundos se dividen en puntos de silencio, manteniendo las marcas temporales relativas a la grabacion completa.
- Procesamiento por lotes no disponible: la implementacion en mlx-audio usa decodificacion voraz y secuencial, sin beam search.
- Sin API independiente de alineacion forzada.
- `language="auto"` no informa del idioma detectado.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo genera marcas temporales por palabra y permite elegir entre transcripcion literal o limpia, lo que facilita la revision posterior y la sincronizacion con notas o actas.
- Subtitulado automatico: las marcas temporales a nivel de palabra permiten generar subtitulos sincronizados en 14 idiomas, procesando audios largos mediante la division automatica en fragmentos de 35 segundos.
- Analisis de contenido audiovisual en local: con 2,3 GB de pico de memoria y 52x tiempo real en M4 Pro, se puede transcribir un catalogo de videos en un portatil Apple Silicon sin conexion a servicios en la nube.
- Investigacion en linguistica y ciencias sociales: el modo verbatim conserva muletillas y repeticiones, lo que resulta util para analisis del habla natural y estudios de corpus orales.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio o moviles con Apple Silicon.
- Documentacion clinica o legal dictada: la transcripcion limpia y multilingue permite convertir notas de voz en texto estructurado, con marcas temporales para auditoria.
- Preprocesamiento de pipelines de NLP: la salida con timestamps alimenta sistemas de diarizacion, busqueda semantica sobre audio o resumen automatico.

## Benchmarks y rendimiento

La model card incluye una comprobacion de precision frente a la salida de referencia de transformers sobre 28 clips de FLEURS (2 por idioma, 56 transcripciones con marcas temporales), con idioma fijado, decodificacion voraz y marcas temporales activadas:

| Metrica | Este modelo (6-bit) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones identicas a la referencia de transformers | 48/56 | 51/56 |
| CER medio frente a la referencia | 0,28% | 0,27% |
| Diferencia media de tiempos por palabra (palabras coincidentes) | 1,2 ms | 1,2 ms |

La referencia se genero en float32; el mismo checkpoint en float32 dentro de mlx-audio coincide en 54/56, por lo que la mayor parte de las diferencias restantes proviene de la precision bf16 y no del port. Frente al checkpoint bf16 sin convertir en mlx-audio, 52/56 transcripciones son identicas y los tiempos difieren 0,3 ms de media. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER por idioma) para este modelo.

## Requisitos de hardware

- VRAM/pico de memoria: 2,3 GB en inferencia con marcas temporales activadas (medido en M4 Pro).
- Tamano en disco: 2,10 GB.
- Hardware objetivo: Apple Silicon (MLX). Velocidad medida de 52x tiempo real en un M4 Pro con marcas temporales activadas.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por esta conversion MLX; para esas plataformas debe usarse el checkpoint original o el formato fp8 con vLLM.
- Cabe en equipos de consumo con Apple Silicon; no se dispone de datos para GPUs de consumo NVIDIA en esta variante.
- Despliegue: libreria `mlx-audio` (instalacion desde GitHub, soporte fusionado en el PR #1281 del 7 de diciembre de 2026; aun no en release de PyPI). Tambien disponible la CLI `python -m mlx_audio.stt.generate`.
- Latencia y throughput: 52x tiempo real en M4 Pro; sin datos de latencia absoluta ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 6-bit (esta ficha) | ~2,15B | fragmentos de 35 s | 14 | Apache 2.0 | safetensors MLX |
| CohereLabs/cohere-transcribe-2.0 (original) | ~2,15B | no disponible | 14 | Apache 2.0 | safetensors (transformers, fp8 para vLLM) |
| Whisper large-v3 (referencia de la categoria) | ~1,55B | 30 s | ~99 | MIT | safetensors, GGUF, MLX |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos de WER entre estos modelos; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La implementacion en mlx-audio usa decodificacion voraz y secuencial: no hay batching, beam search ni API independiente de alineacion forzada.
- `language="auto"` detecta el idioma pero no lo reporta en la salida.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explicitamente.
- El audio de mas de 35 segundos se divide en puntos de silencio; la calidad de las marcas temporales depende de esa segmentacion.
- La cuantizacion 6-bit introduce pequenas diferencias frente al checkpoint bf16 (48/56 frente a 51/56 transcripciones identicas a la referencia), principalmente en puntuacion y algunas palabras.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni rendimiento por idioma en la informacion proporcionada; se recomienda validacion propia antes de produccion.
- Requiere hardware Apple Silicon; no es desplegable en GPUs NVIDIA mediante esta variante.
- El soporte de mlx-audio no esta en una release de PyPI: hay que instalar desde el repositorio Git, lo que implica riesgo de cambios en la API.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/cohere-transcribe-2.0-6bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Pull request de soporte: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversion: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
