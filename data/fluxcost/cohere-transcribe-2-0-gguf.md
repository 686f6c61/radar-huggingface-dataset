# fluxcost/cohere-transcribe-2.0-gguf

## Resumen

`fluxcost/cohere-transcribe-2.0-gguf` es una publicacion de un unico archivo GGUF extraido del repositorio `handy-computer/cohere-transcribe-2.0-gguf` (revision `c5ee570b152bafdede71a08da15a10526d889209`), que a su vez es una conversion a GGUF del modelo `CohereLabs/cohere-transcribe-2.0` de Cohere Labs. No se trata, por tanto, de un modelo entrenado por el autor del repositorio, sino de una redistribucion de pesos cuantizados en formato Q4_K_M destinada a la aplicacion de dictado por voz Fluxvoice.

El modelo subyacente es un sistema de reconocimiento automatico del habla (ASR, pipeline `automatic-speech-recognition`) con aproximadamente 2.147.302.279 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de unos 2.100 millones de parametros. Su relevancia practica reside en que permite ejecutar transcripcion multilingue en 14 idiomas en hardware local gracias a la cuantizacion de 4 bits, con un archivo de 1.404.711.296 bytes (aproximadamente 1,4 GB de repositorio).

La ficha se limita a lo que consta en la informacion disponible: la model card no documenta arquitectura detallada, datos de entrenamiento, resultados de benchmarks ni requisitos de hardware, por lo que esos apartados se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Cohere Labs; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repositorio) |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-Q4_K_M.gguf`, 1.404.711.296 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `CohereLabs/cohere-transcribe-2.0` en los datos proporcionados: no se especifica si emplea un encoder de audio tipo Whisper-style, Conformer, o un encoder-decoder con componentes Transformer, ni si hay mecanismos de atencion lineal o de otro tipo. Tampoco se indica la longitud de contexto en segundos de audio o en tokens.

En cuanto al entrenamiento, la informacion disponible no documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Lo unico verificable es el proceso de publicacion: el repositorio contiene una copia sin modificaciones de un archivo GGUF generado por `handy-computer` a partir del modelo de Cohere Labs, con cuantizacion Q4_K_M y hash SHA-256 `27ce7f9d9a69bf00353e8d69a17a4a79f070fad993a3e836ab76514589da8890`. La licencia Apache-2.0 se acompaña de los ficheros `LICENSE` y `NOTICE`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) segun el pipeline declarado `automatic-speech-recognition`.
- Cobertura multilingue en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Ejecucion local mediante el formato GGUF, orientada a aplicaciones de dictado (el autor indica que se proporciona para la app Fluxvoice).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de ASR, no de proposito general).
- Modo thinking: no disponible.
- Capacidades de vision o audio generativo: no disponible; la entrada es audio y la salida es texto transcrito.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: es el caso de uso explicito del repositorio, que se publica para la app Fluxvoice; el archivo Q4_K_M de 1,4 GB puede cargarse en equipos de consumo para transcribir dictado sin conexion.
- Transcripcion de reuniones y notas de voz multilingues: los 14 idiomas soportados permiten procesar grabaciones en espanol, ingles, frances, aleman, etc. con un unico modelo local, evitando enviar audio a servicios en la nube.
- Subtitulado de contenido audiovisual: integracion en un pipeline que extraiga la pista de audio con ffmpeg y pase segmentos al modelo para generar subtitulos en el idioma detectado.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al ser GGUF, puede ejecutarse con llama.cpp en CPU, lo que resulta adecuado para transcripciones diferidas de bajo coste.
- Accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas en entornos locales, con la latencia dependiente del hardware y no documentada en la informacion disponible.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones historicas para indexarlas y permitir busqueda textual sobre el contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio ni los metadatos del Hub incluyen cifras de WER (word error rate), MMLU, HumanEval u otras metricas, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1.404.711.296 bytes (aproximadamente 1,31 GiB); con la sobrecarga de contexto y buffers de llama.cpp, se puede estimar un consumo en torno a 1,5-2 GB, aunque la cifra exacta no esta documentada en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion; por tamano, cualquier GPU con 2 GB o mas de VRAM deberia poder alojar el modelo, pero no hay datos oficiales.
- Encaje en GPU de consumo: si, el tamano del archivo es compatible con GPU de consumo de gama media y entrada; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); otras herramientas compatibles con GGUF (Ollama, servidores basados en llama.cpp) son tecnicamente viables pero no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fluxcost/cohere-transcribe-2.0-gguf | 2.147.302.279 | no disponible | no disponible | Apache-2.0 | GGUF Q4_K_M en el Hub |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base en el Hub |
| handy-computer/cohere-transcribe-2.0-gguf | no disponible | no disponible | no disponible | no disponible en la informacion | Origen de la conversion GGUF |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria (modelos ASR de tamano similar). La informacion disponible solo permite comparar el linaje de publicaciones (modelo base, conversion GGUF y copia de esta).

## Limitaciones y advertencias

- Es una copia sin modificaciones de un archivo ajeno: el autor del repositorio `fluxcost` no es el responsable del entrenamiento ni de la cuantizacion; cualquier problema del modelo base o de la conversion proviene de los repositorios de origen.
- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos por idioma, acento, genero o dialecto.
- Riesgo de alucinacion en ASR: no se documenta el comportamiento del modelo ante audio ruidoso, silencios o segmentos no verbales; en modelos de transcripcion este riesgo se manifiesta como texto inventado y conviene validarlo antes de usarlo en produccion.
- Limitaciones de contexto: se desconoce la duracion maxima de audio por inferencia y el comportamiento con ventanas largas.
- Cobertura de idiomas: solo 14 idiomas; no se indica el nivel de calidad por idioma ni si el espanol incluye variantes latinoamericanas o solo peninsulares.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de los ficheros `LICENSE` y `NOTICE`; no se debe omitir esa documentacion al redistribuir.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en los metadatos proporcionados, y fue creado y actualizado el mismo dia (2026-12-30), por lo que no existe validacion comunitaria ni historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fluxcost/cohere-transcribe-2.0-gguf
- Repositorio de origen de la conversion GGUF: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
