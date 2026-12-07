# mlx-community/cohere-transcribe-2.0-8bit

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) de 2.150 millones de parametros desarrollado por Cohere y Cohere Labs. Combina un encoder Conformer con un decoder Transformer y resuelve la transcripcion multilingue de audio en 14 idiomas, incluyendo deteccion automatica del idioma, dos modos de transcripcion (literal con muletillas y repeticiones, o limpia) y marcas temporales a nivel de palabra mediante dos cabezas auxiliares sobre el encoder.

La version aqui descrita es una conversion comunitaria a formato MLX realizada por mlx-community, pensada para ejecutarse en hardware Apple Silicon a traves de la libreria mlx-audio. Los pesos del encoder y del decoder estan cuantizados en 8 bits con cuantizacion afin de grupo 64, mientras que las dos cabezas de temporizacion de palabras se mantienen en float32 para preservar la precision de los tiempos.

Su relevancia practica radica en que ofrece transcripcion con marcas temporales de palabra en un paquete de 2,57 GB que cabe en memoria unificada de un Mac y corre a velocidades muy superiores al tiempo real (51x en un M4 Pro), con una fidelidad respecto a la referencia en transformers del 91 % de transcripciones identicas y un error medio de caracteres del 0,39 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer, con dos cabezas de temporizacion de palabras |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el audio se segmenta en fragmentos de 35 s en puntos de silencio) |
| Tipos de cuantizacion | 8 bits afin, group size 64 (encoder y decoder); cabezas de timing en float32 |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano en disco 2,57 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 (revision 48365bd) |
| Libreria de inferencia | mlx-audio |
| Memoria pico | 2,7 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema clasico de ASR neuronal: un encoder Conformer procesa el audio y un decoder Transformer autorregresivo genera el texto. Sobre el encoder se anaden dos cabezas pequenas que predicen el inicio y el fin de cada palabra, lo que permite obtener marcas temporales sin un modelo de alineamiento forzado independiente. Esta es la innovacion tecnica mas destacable del diseno: la temporizacion a nivel de palabra es nativa y no requiere un postprocesado separado.

La informacion disponible no detalla el volumen de datos de entrenamiento, su composicion ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la ficha del modelo original para esos datos. La conversion a MLX se realizo con `mlx_audio.convert` a partir de la revision 48365bd del checkpoint original, usando bfloat16 como base y cuantizacion de 8 bits. Se excluyo el fichero `fp8_scales.safetensors` del repositorio fuente, que contiene datos de calibracion para vLLM y otras runtimes GPU y que mlx-audio no utiliza. El port emplea decodificacion voraz secuencial, sin batching ni busqueda por haces.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma mediante `language="auto"` (aunque no informa de cual ha detectado).
- Dos modos de salida: `verbatim` (conserva muletillas y repeticiones) y `clean` (transcripcion limpia).
- Marcas temporales a nivel de palabra con inicio y fin por palabra, relativas a la grabacion completa.
- Segmentacion automatica de audio de mas de 35 segundos en puntos de baja energia, manteniendo la coherencia temporal global.
- Salida estructurada por segmentos con lista de palabras temporizadas, exportable a JSON mediante la CLI.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de API de alineamiento forzado independiente ni de busqueda por haces.

## Casos de uso

- Subtitulado automatico de video: el modelo genera transcripciones con marcas temporales por palabra, lo que permite construir ficheros de subtitulos (SRT, VTT) directamente sin un alineador externo, gracias a las dos cabezas de timing del encoder.
- Actas y notas de reunion: con contexto de audio segmentado en fragmentos de 35 s y modo `clean`, se obtienen transcripciones legibles de conversaciones multi-participante en cualquiera de los 14 idiomas, adecuadas para resumen posterior.
- Transcripcion de entrevistas y periodismo: el modo `verbatim` conserva muletillas y repeticiones, lo que resulta util cuando se necesita fidelidad literal de las declaraciones, mientras que el modo `clean` sirve para publicacion.
- Procesamiento por lotes en local sobre Mac: con 2,7 GB de memoria pico y 51x tiempo real en un M4 Pro, un portatil Apple Silicon puede transcribir horas de audio sin conexion ni GPU dedicada, util para archivistas y equipos con requisitos de privacidad.
- Analisis de centros de llamadas: la deteccion automatica de idioma y las marcas temporales permiten enrutar y etiquetar llamadas multilingues, midiendo ademas duraciones por palabra para analitica de locucion.
- Accesibilidad y documentacion hablada: conversion de clases, charlas o audiolibros a texto buscable con tiempos por palabra para saltar a fragmentos concretos.
- Investigacion en linguistica y ASR: banco de pruebas reproducible en MLX para comparar modos de transcripcion y calidad de temporizacion frente a la referencia en transformers.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (WER en FLEURS, Common Voice, etc.); remite al modelo original para ellos. Si se documenta una comprobacion de fidelidad frente a la referencia en transformers sobre 28 clips FLEURS (2 por idioma, 56 transcripciones con marcas temporales):

| Metrica | Este modelo (8-bit) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones identicas a la referencia de transformers | 51/56 | 51/56 |
| Error medio de caracteres frente a la referencia | 0,39 % | 0,27 % |
| Diferencia media de tiempo por palabra (palabras coincidentes) | 0,5 ms | 1,2 ms |
| Transcripciones identicas frente al bf16 en mlx-audio | 54/56 | referencia |
| Diferencia media de tiempo por palabra frente al bf16 en mlx-audio | 0,7 ms | referencia |

La referencia se genero en float32; el mismo checkpoint en float32 dentro de mlx-audio coincide en 54/56, por lo que la mayor parte de las diferencias restantes procede de la precision bf16 y no del port. Las discrepancias son sobre todo de puntuacion y algunas palabras cambiadas.

Rendimiento de inferencia declarado: 51x tiempo real en un Apple M4 Pro con marcas temporales activadas, con 2,7 GB de memoria pico.

## Requisitos de hardware

- Memoria: 2,7 GB de pico en la configuracion de 8 bits; 2,57 GB en disco.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPUs NVIDIA ni CUDA.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior; no requiere GPU dedicada.
- Despliegue: libreria mlx-audio (instalacion desde GitHub, ya que el soporte no esta en una release de PyPI en el momento de la publicacion) y CLI `python -m mlx_audio.stt.generate`.
- Throughput de referencia: 51x tiempo real en M4 Pro; no se dispone de datos para otros chips.
- No soporta vLLM, llama.cpp, Ollama ni TGI; esos entornos requeririan el checkpoint original en formato transformers o los pesos fp8 del repositorio fuente.
- Limitacion de rendimiento del port: decodificacion voraz secuencial, sin batching ni beam search, lo que limita el paralelismo en cargas por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas temporales | Licencia | Runtime |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este, 8-bit MLX) | 2,15B | 14 | Si, a nivel de palabra | Apache 2.0 | mlx-audio (Apple Silicon) |
| Cohere Transcribe 2.0 (original bf16/fp8) | 2,15B | 14 | Si, a nivel de palabra | Apache 2.0 | transformers, vLLM |
| Whisper large-v3 (referencia de la categoria) | 1,55B | ~99 | A nivel de segmento (palabra via alineador externo) | MIT | multiples (whisper.cpp, faster-whisper, etc.) |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para situar este modelo frente a Whisper u otras alternativas en WER; la model card remite al modelo original. La comparativa se limita por tanto a parametros, cobertura idiomatica, capacidades de temporizacion y licencia.

## Limitaciones y advertencias

- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin reconvertir el checkpoint original.
- El port no soporta batching, beam search ni API de alineamiento forzado independiente, lo que reduce el throughput en cargas masivas frente a una implementacion GPU.
- `language="auto"` detecta el idioma pero no lo reporta en la salida, lo que complica la trazabilidad en pipelines multilingues.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explicitamente; de lo contrario la deteccion puede ser poco fiable.
- El audio de mas de 35 segundos se corta en puntos de silencio, lo que puede fragmentar palabras en grabaciones con ruido continuo o sin pausas claras.
- La cuantizacion a 8 bits introduce pequenas diferencias frente a la referencia (0,39 % CER medio, principalmente puntuacion), aceptables para la mayoria de usos pero no ideales para transcripcion forense o literal exacta.
- No se han publicado en la informacion disponible datos sobre sesgos por dialecto, acento o dominio; al cubrir 14 idiomas, es previsible un rendimiento desigual entre ellos.
- Riesgo de alucinacion en audio con silencio prolongado, musica o ruido de fondo, comun en modelos ASR autorregresivos; conviene validar en el dominio objetivo.
- Licencia Apache 2.0, que permite uso comercial y modificacion con atribucion; no obstante, el modelo base y esta conversion deben citarse conforme a la licencia.
- El soporte en mlx-audio no esta en una release de PyPI: la instalacion requiere la rama de GitHub, lo que introduce riesgo de cambios en la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/cohere-transcribe-2.0-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Pull request de soporte a Cohere Transcribe 2: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversion: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
