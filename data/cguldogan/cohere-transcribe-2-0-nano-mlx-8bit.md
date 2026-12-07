# cguldogan/cohere-transcribe-2.0-nano-MLX-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 0,45 mil millones de parametros desarrollado por Cohere y Cohere Labs. Combina un encoder Conformer con un decoder Transformer y esta disenado para transcripcion multilingue con marcas de tiempo a nivel de palabra. Esta ficha cubre la conversion a formato MLX con cuantizacion de 8 bits realizada por el usuario cguldogan, pensada para ejecucion eficiente en hardware Apple Silicon mediante la libreria mlx-audio.

El modelo base resuelve la transcripcion en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino), con deteccion automatica de idioma, dos modos de transcripcion (literal con muletillas y repeticiones, o limpia) y alineacion temporal de cada palabra. Esta version cuantizada reduce el peso en disco a 0,56 GB y el pico de memoria a 0,7 GB, manteniendo una precision practicamente identica al checkpoint original en bfloat16.

La relevancia de esta conversion radica en que permite ejecutar un modelo ASR multilingue de calidad en portatiles y equipos de sobremesa con chip Apple, sin GPU dedicada, con un rendimiento de 113 veces el tiempo real en un M4 Pro. El soporte para este modelo se integro en mlx-audio en diciembre de 2026, por lo que requiere instalacion desde el repositorio Git y no esta disponible aun en una release de PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer |
| Parametros totales | 455.985.527 (0,45B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentacion de audio en tramos de 35 s) |
| Tipos de cuantizacion | 8 bits afina (affine), group size 64; cabezas de timing en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura clasica de ASR neuronal: un encoder Conformer que procesa el audio y un decoder Transformer autorregresivo que genera el texto. Sobre el encoder se apoyan dos cabezas pequenas dedicadas a la prediccion de tiempos de palabra, que en esta conversion se mantienen en float32 para no degradar la precision temporal. La cuantizacion de 8 bits con group size 64 se aplica unicamente a las capas del encoder y del decoder.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original referencia benchmarks y detalles adicionales, pero no se incluyen cifras en esta ficha. La conversion se realizo con mlx-audio en el commit `41fef3e` a partir del checkpoint `CohereLabs/cohere-transcribe-2.0-nano` en la revision `5c711e6`, omitiendo el archivo `fp8_scales.safetensors` (calibracion para vLLM y otros runtimes de GPU) porque mlx-audio no lo utiliza.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con deteccion automatica del idioma de entrada.
- Dos modos de transcripcion: literal (conserva muletillas y repeticiones) y limpia.
- Marcas de tiempo a nivel de palabra mediante dos cabezas dedicadas sobre el encoder.
- Segmentacion automatica de audio largo: los clips de mas de 35 segundos se dividen en puntos de silencio, con tiempos relativos a la grabacion completa.
- Ejecucion eficiente en Apple Silicon mediante MLX, con pico de memoria de 0,7 GB.
- Interfaz programatica en Python (`mlx_audio.stt.load`) y linea de comandos (`python -m mlx_audio.stt.generate`).
- Salida en formato JSON con estructura de segmentos y palabras.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo genera transcripciones con marcas de tiempo por palabra y puede segmentar grabaciones largas automaticamente, lo que facilita la generacion de actas y la busqueda dentro del audio.
- Subtitulado de video: las marcas de tiempo a nivel de palabra permiten alinear subtitulos con precision; el modo literal conserva repeticiones utiles para transcripciones forenses o de investigacion.
- Notas de voz en aplicaciones moviles o de escritorio: con 0,7 GB de pico de memoria y 113x tiempo real en M4 Pro, puede ejecutarse localmente en un portatil Apple sin conexion a la nube.
- Atencion al cliente y analisis de llamadas: la transcripcion multilingue con deteccion automatica de idioma permite procesar grabaciones de soporte en varios idiomas dentro de un mismo flujo.
- Accesibilidad: generacion de subtitulos en tiempo real o diferido para contenido audiovisual en 14 idiomas, ejecutable en hardware de consumo.
- Investigacion linguistica y creacion de corpus: el modo literal y las marcas temporales facilitan el analisis de pausas, repeticiones y patrones del habla.
- Pipeline de transcripcion por lotes en local: la interfaz de linea de comandos permite procesar directorios de audio y exportar JSON para su posterior analisis.

## Benchmarks y rendimiento

La model card de esta conversion incluye una comprobacion de precision sobre 28 clips FLEURS (2 por idioma) con la salida de referencia de transformers, en modo greedy, con idioma fijado y marcas de tiempo activadas:

| Metrica | Este modelo (8 bits MLX) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones identicas a la referencia de transformers | 54/56 | 54/56 |
| Tasa media de error de caracteres frente a la referencia | 0,03% | 0,03% |
| Diferencia media de tiempos de palabra (palabras coincidentes) | 2,6 ms | 0,7 ms |

Frente al checkpoint bf16 sin convertir ejecutado en mlx-audio, 54 de 56 transcripciones son identicas y los tiempos de palabra difieren 2,9 ms de media. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- Pico de memoria en inferencia: 0,7 GB (segun la model card, con marcas de tiempo activadas).
- Tamano en disco: 0,56 GB.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- Velocidad medida: 113x tiempo real en un M4 Pro con marcas de tiempo activadas.
- No esta pensado para GPU NVIDIA ni CUDA; para esos entornos debe usarse el checkpoint original de CohereLabs.
- Despliegue: libreria mlx-audio (instalacion desde Git, ya que el soporte no esta en PyPI), con API Python y CLI.
- Limitaciones del runtime: decodificacion greedy secuencial, sin batching, sin beam search y sin API independiente de alineacion forzada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano MLX 8 bits (esta ficha) | 0,45B | 14 | Si, por palabra | Apache 2.0 | safetensors MLX, mlx-audio |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | 14 | Si, por palabra | Apache 2.0 | safetensors, transformers / vLLM |
| Whisper large-v3 | no disponible en la informacion | no disponible | Si, por segmento | no disponible en la informacion | no disponible en la informacion |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento (WER, velocidad) frente a otros modelos ASR, por lo que la comparativa se limita a parametros, idiomas, licencia y formato de despliegue.

## Limitaciones y advertencias

- La deteccion automatica de idioma (`language="auto"`) no informa de que idioma se ha detectado, lo que complica la trazabilidad en produccion.
- Para clips de menos de 4 segundos se recomienda fijar el idioma manualmente; la deteccion automatica puede ser poco fiable en audios muy cortos.
- El runtime mlx-audio usa decodificacion greedy secuencial: no hay batching, beam search ni API de alineacion forzada independiente, lo que limita el throughput en escenarios de alto volumen.
- El audio de mas de 35 segundos se divide en puntos de silencio; una segmentacion incorrecta puede afectar a la coherencia de la transcripcion en grabaciones con ruido de fondo continuo.
- No se dispone de informacion sobre sesgos por idioma o acento, ni sobre tasas de alucinacion en condiciones adversas.
- La cuantizacion de 8 bits introduce diferencias medias de 2,6 ms en los tiempos de palabra frente a la referencia de transformers (0,7 ms en bf16), relevantes si se necesita precision temporal estricta.
- El soporte en mlx-audio no esta en una release de PyPI; la instalacion desde Git puede implicar inestabilidad o cambios de API.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a las condiciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/cohere-transcribe-2.0-nano-MLX-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Pull request de soporte del modelo: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversion: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
