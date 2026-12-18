# gegegi/cohere-transcribe-2.0-p150

## Resumen

Cohere Transcribe 2.0 para Tenstorrent P150 es un port independiente del checkpoint CohereLabs/cohere-transcribe-2.0, publicado por el usuario gegegi, que permite ejecutar reconocimiento automático de voz (ASR) en local sobre una tarjeta Tenstorrent Blackhole P150 mediante el stack TT-Metal y TT-NN. El paquete incluye el runtime en version 0.3.0, los kernels compilados para la P150 y el checkpoint original sin modificar (pesos y tokenizador), con un total de 2.147.302.279 parametros y un fichero `model.safetensors` de 4.294.823.566 bytes.

El modelo resuelve tres tareas sobre audio: transcripcion literal o "clean", marcas de tiempo a nivel de palabra y alineamiento forzado de una transcripcion existente contra una grabacion. Soporta 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) con seleccion automatica de idioma y decodificacion greedy. Su relevancia actual radica en que ofrece una via offline y dedicada de ASR sobre hardware no-GPU, con un rendimiento medido de aproximadamente 27 ms por peticion en un clip de 10,02 segundos en coreano una vez compilados los kernels.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el modelo se distribuye en formato safetensors compatible con la libreria transformers, aunque la ejecucion optimizada requiere el runtime especifico `cohere-transcribe-p150`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ASR basado en encoder-decoder; la ruta de alineamiento usa los primeros 25 bloques del encoder) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 4.294.823.566 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 mas alla de que se trata de un modelo de reconocimiento automatico de voz con encoder y decoder: la ruta de alineamiento forzado ejecuta unicamente los primeros 25 bloques del encoder y omite la generacion de habla, lo que confirma una estructura encoder-decoder con un encoder profundo. El checkpoint y el tokenizador del port son identicos a los del modelo base; el trabajo del autor se centra en el runtime para Tenstorrent P150, no en un reentrenamiento.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La decodificacion es greedy y el runtime permite dos modos de transcripcion: `verbatim` (por defecto) y `clean`. El port incluye optimizaciones especificas para TT-NN, como la compilacion previa de programas por tamano de clip (`--prewarm`) y el uso de espera pasiva de OpenMP (`OMP_WAIT_POLICY=PASSIVE`), que en 1.728 grabaciones de desarrollo redujo el tiempo medio de CPU por peticion de 71,36 ms a 38,53 ms manteniendo transcripciones identicas.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas, con seleccion automatica de idioma o forzado mediante codigo (`--language`).
- Modos de transcripcion `verbatim` y `clean`.
- Marcas de tiempo a nivel de segmento y de palabra (`--timestamps`), con campo `alignment_error` para detectar fallos de temporizacion.
- Alineamiento forzado de una transcripcion existente contra una grabacion (`--align`), devolviendo una lista de palabras con tiempos.
- Procesamiento por lotes de varios ficheros (`--batch-size 4`) con salida JSON por fichero en orden de entrada.
- Interfaz de proceso persistente por stdin/stdout (`--stdin`) para atender peticiones repetidas sin recargar el modelo.
- Ejecucion completamente offline sobre una Tenstorrent P150, sin dependencia de GPU.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Transcripcion de entrevistas y reuniones: el modelo procesa grabaciones locales en formato wav o flac y devuelve texto con marcas de tiempo por palabra, lo que permite generar subtitulos o actas indexadas sin enviar audio a servicios externos.
- Subtitulado y sincronizacion: con `--timestamps` se obtienen tiempos de inicio y fin por palabra medidos desde el inicio del fichero, adecuados para generar ficheros SRT o VTT.
- Alineamiento de transcripciones editoriales: `--align` toma un texto UTF-8 y una grabacion y devuelve la lista de palabras con tiempos, util para sincronizar guiones ya revisados con el audio original.
- Procesamiento por lotes en servidor local: `--batch-size` y `--json` permiten transcribir varios ficheros en una sola invocacion con salida estructurada, integrable en pipelines de ingestion documental.
- Servicio de transcripcion de baja latencia en hardware dedicado: con `--stdin --prewarm` el proceso mantiene el modelo cargado y responde en torno a 27 ms por peticion en clips de 10 segundos, adecuado para entornos donde no hay GPU disponible.
- Analisis multilingue de contenido audiovisual: la seleccion automatica de idioma y el soporte de 14 lenguas permiten transcribir material en arabe, coreano, japones, griego, polaco, vietnamita, etc., sin configuracion por fichero.
- Transcripcion en entornos con requisitos de privacidad: al ejecutarse offline sobre una P150 dedicada, el audio no sale de la maquina, lo que encaja en sectores con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de WER, MMLU ni similares). Los unicos datos de rendimiento proporcionados son de latencia y throughput del runtime en el host de pruebas:

| Metrica | Valor |
|---|---|
| Primera invocacion de un fichero con marcas de tiempo, cache de kernels vacia | ~29 s |
| Arranque en frio con `--stdin --prewarm --timestamps` hasta el primer JSON | ~164 s |
| Reinicio con kernels ya compilados | ~5,4 s |
| Peticiones posteriores en clip coreano de 10,02 s | ~27 ms cada una |
| Throughput con espera pasiva de OpenMP | 344,12x |
| Throughput sin `OMP_WAIT_POLICY` (media de dos ejecuciones) | 343,44x |
| Tiempo medio de CPU por peticion solo texto (8 hilos, 1.728 grabaciones) | 38,53 ms (con espera pasiva) frente a 71,36 ms (sin ella) |

## Requisitos de hardware

- Tarjeta Tenstorrent Blackhole P150 dedicada, con driver de Tenstorrent, hugepages y TT-Metal/TT-NN instalados; se requiere la rejilla completa de workers 11 x 10 y un compilador de kernels operativo para la ruta optimizada.
- Entorno Linux con `import ttnn` funcional y la build de PyTorch correspondiente a ese entorno TT-NN.
- El fichero de pesos ocupa 4.294.823.566 bytes (aproximadamente 4,3 GB), por lo que el snapshot completo del repositorio es de 4,3 GB.
- No se especifica VRAM porque la ejecucion no usa GPU; la memoria reside en la P150.
- No hay datos sobre ejecucion en GPU consumer (RTX 4090, etc.) ni en CPU; el port esta orientado exclusivamente a la P150.
- Opciones de despliegue: paquete Python `cohere-transcribe-p150` (instalable con `pip install`), CLI `cohere-transcribe-p150` y punto de entrada `python -m cohere_transcribe_p150`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de la seccion anterior; el rendimiento depende del host y de si los kernels estan compilados en cache.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre modelos de ASR alternativos (por ejemplo Whisper u otros) en parametros, contexto, WER o licencia. La unica comparacion posible es con el modelo base del que deriva:

| Modelo | Parametros | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|
| gegegi/cohere-transcribe-2.0-p150 | 2.147.302.279 | 14 | Apache 2.0 | Tenstorrent P150 (TT-NN) |
| CohereLabs/cohere-transcribe-2.0 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- El port esta atado a una revision concreta de TT-Metal (la indicada en la documentacion) y a la version 0.3.0 del runtime; revisiones anteriores del repositorio tienen runtimes y tiempos distintos.
- La ruta optimizada exige la rejilla completa 11 x 10 de workers, cabeceras de TT-Metal y compilador de kernels; no funciona en configuraciones parciales.
- La tarjeta debe dedicarse al proceso: hay que evitar otras asignaciones de dispositivo mientras el modelo esta abierto.
- La compilacion de kernels en cache vacia es lenta (del orden de decenas o cientos de segundos segun el caso); para uso interactivo conviene `--prewarm`.
- El modelo procesa una grabacion cada vez por defecto; el lote se gestiona con `--batch-size` pero no se documenta concurrencia real.
- La decodificacion es greedy, sin busqueda ni muestreo configurable.
- No hay datos publicados de WER ni de sesgos por idioma; el rendimiento en los 14 idiomas puede variar y no se cuantifica.
- El riesgo de alucinacion en ASR se manifiesta como transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados; no se documentan mitigaciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado en cuanto a sus propios terminos.
- La informacion sobre arquitectura, contexto y cuantizacion no esta disponible, lo que limita la evaluacion tecnica detallada.

## Enlaces

- Hugging Face: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision concreta del checkpoint base citada en la model card: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Instrucciones de instalacion de TT-Metal y TT-NN: https://github.com/tenstorrent/tt-metal/blob/4d0ca398f8bc6b2822cc58cf40656505e992cd4b/INSTALLING.md
