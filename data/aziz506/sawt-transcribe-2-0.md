# aziz506/sawt-transcribe-2.0

## Resumen

Sawt Transcribe 2.0 (2B) es una distribucion empaquetada del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0`, publicada por el usuario aziz506 como parte del proyecto Sawt Studio. El modelo base lo desarrolla Cohere y Cohere Labs, y esta orientado a transcripcion de audio con enfasis en arabe y dialecto saudita, aunque cubre 14 idiomas y escenarios de cambio de codigo (code-switching). La ficha del Hub reporta 2.147.302.279 parametros de pesos completos y una arquitectura `cohere_asr_v2` bajo la libreria `transformers`.

La relevancia de este repositorio es de empaquetado y operativa mas que de investigacion: ofrece los pesos en `safetensors` (unos 4,30 GB) listos para `transformers >= 5.27.0`, junto con dos cuantizaciones GGUF en la carpeta `gguf/` (Q4_K_M de unos 1,40 GB y Q8_0 de unos 2,35 GB) generadas con `handy-computer/transcribe.cpp`. Ademas incluye deteccion automatica de idioma (`language=None`), modos de transcripcion `clean` y `verbatim`, marcas de tiempo por palabra con precision de 10 ms y exportacion a SRT/VTT. Todo ello bajo licencia Apache 2.0.

El repositorio se publico el 24 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes, por lo que no existe aun validacion comunitaria ni benchmarks propios publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo de secuencia a secuencia para ASR, familia Cohere Transcribe) |
| Parametros totales | 2.147.302.279 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (depende del chunking de audio del procesador) |
| Tipos de cuantizacion | safetensors en precision completa (~4,30 GB); GGUF Q4_K_M (~1,40 GB); GGUF Q8_0 (~2,35 GB) |
| Idiomas soportados | ar, en, fr, de, es, it, pt, nl, pl, el, zh, ja, ko, vi (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales del Hub: tamano total del repositorio 8,1 GB, pipeline `automatic-speech-recognition`, libreria `transformers`, modelo base `CohereLabs/cohere-transcribe-2.0`, etiquetas `endpoints_compatible` y `region: us`.

## Arquitectura y entrenamiento

La arquitectura declarada es `cohere_asr_v2`, dentro de la familia de modelos de transcripcion de Cohere Labs, con interfaz de secuencia a secuencia expuesta en `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`. El procesador admite la llamada `apply_transcription_request("audio.wav", language=None)` para transcripcion con deteccion automatica de idioma, y la decodificacion usa `audio_chunk_index` para reconstruir la salida a partir de fragmentos de audio. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, tipo de encoder de audio o longitud maxima de audio procesable por fragmento.

En cuanto a entrenamiento, la informacion proporcionada no detalla el volumen de horas de audio, la composicion del dataset, ni si hubo etapas de ajuste por refuerzo o preferencias. Lo unico documentado en este repositorio es el empaquetado: los archivos GGUF provienen del proyecto `handy-computer/transcribe.cpp` y conservan las marcas de tiempo de 10 ms del modelo original. Las innovaciones tecnicas destacables que si se documentan son el soporte de marcas de tiempo a nivel de palabra con precision de 10 ms, los modos `clean` y `verbatim`, la deteccion automatica entre los 14 idiomas y el manejo de cambio de codigo arabe-ingles con enfasis en dialecto saudita.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas: arabe, ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, griego, chino, japones, coreano y vietnamita.
- Enfasis especifico en arabe y dialecto saudita, con soporte de cambio de codigo entre arabe e ingles dentro de una misma locucion.
- Deteccion automatica de idioma mediante `language=None`, o fijado explicito del idioma.
- Marcas de tiempo por palabra con precision de 10 ms, lo que permite generar subtitulos sincronizados.
- Exportacion a formatos de subtitulado SRT y VTT a traves del ecosistema Sawt Studio.
- Dos modos de transcripcion: `clean` (texto limpio y legible) y `verbatim` (transcripcion literal, incluyendo muletillas y disfluencias).
- Inferencia en CPU y GPU, con variantes GGUF compatibles con `llama.cpp` y una ruta de servidor compatible con la API de OpenAI Whisper.
- Compatibilidad con `transformers >= 5.27.0` y con el repositorio `sawt-studio`, que aporta interfaz grafica y CLI.
- No se documentan capacidades de vision, audio generativo, razonamiento multimodal ni tool calling; el modelo es exclusivamente de transcripcion.

## Casos de uso

- Subtitulado y localizacion de video: el modelo genera marcas de tiempo por palabra con precision de 10 ms y exporta a SRT/VTT, por lo que encaja en pipelines de creacion de subtitulos en 14 idiomas sin postprocesado manual de sincronizacion.
- Transcripcion de contenido en arabe y dialecto saudita: es uno de los pocos modelos de la familia con enfasis declarado en dialecto saudita y cambio de codigo arabe-ingles, adecuado para podcasts, entrevistas y medios regionales.
- Actas y notas de reuniones: con los modos `clean` (texto limpio para lectura) y `verbatim` (literal para documentacion legal o de compliance), permite alimentar sistemas de resumenes posteriores con una transcripcion fiel o limpia segun el caso.
- Atencion al cliente con grabaciones: la variante Q8_0 o los pesos `safetensors` pueden desplegarse tras un endpoint compatible con la API de OpenAI Whisper para transcribir llamadas y alimentar analitica de calidad.
- Transcripcion en equipos sin GPU: la cuantizacion Q4_K_M (~1,40 GB) permite ejecutar la transcripcion en portatiles de gama media y CPU, lo que facilita herramientras de escritorio sin conexion (por ejemplo, una aplicacion local de dictado).
- Generacion de corpus para investigacion en ASR: la salida con marcas de tiempo de 10 ms y modo `verbatim` sirve para construir datasets etiquetados palabra a palabra en los 14 idiomas soportados.
- Indexacion de archivos de audio y busqueda: transcribir lotes de audio en servidor con `llama serve -hf ggml-org/cohere-transcribe-2.0-GGUF` permite alimentar un indice textual sobre el contenido hablado.
- Transcripcion multilingue en entornos de medios: la deteccion automatica de idioma evita clasificar previamente cada fichero, util en catalogos con mezcla de frances, aleman, espanol o arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas con WER, MMLU u otras metricas, ni comparativas numericas frente a otros sistemas de reconocimiento del habla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia practica por tamano de fichero, los pesos `safetensors` (~4,30 GB) requieren aproximadamente 5-6 GB de VRAM en precision de 32 bits, la variante Q8_0 (~2,35 GB) en torno a 3-4 GB y la Q4_K_M (~1,40 GB) aproximadamente 2 GB, con margen adicional para activaciones y audio de entrada.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano del modelo, cabe en GPU de consumo tipo RTX 3060/4060 de 8 GB o superiores con la cuantizacion Q8_0, y en GPU de 8 GB en adelante con los pesos `safetensors`. Para lotes concurrentes en produccion se asume el uso de GPU profesionales (A100, H100 y similares), aunque no hay datos publicados que lo respalden.
- Cabe en consumer GPU: si, al menos con las variantes GGUF; la Q4_K_M tambien esta pensada para CPU en equipos de gama media, segun la model card.
- Opciones de despliegue: `transformers >= 5.27.0` con `AutoModelForSpeechSeq2Seq`; `llama.cpp` con los GGUF (incluido `llama serve`); interfaz grafica y CLI de Sawt Studio en Windows, macOS y Linux; endpoint compatible con la API de OpenAI Whisper segun la descripcion del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sawt Transcribe 2.0 (este) | 2.147.302.279 | no disponible (marcas de tiempo de 10 ms) | 14 | Apache 2.0 | Hugging Face + GGUF + Sawt Studio |
| CohereLabs/cohere-transcribe-2.0 | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| Whisper (referencia citada como "whisper-alternative") | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa con Whisper se menciona de forma cualitativa en las etiquetas del repositorio (`whisper-alternative`), pero no se han proporcionado datos de tamano, idiomas, licencia ni rendimiento para esas alternativas. No hay comparativa numerica disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede evaluar la calidad relativa frente a Whisper u otros sistemas de ASR con datos numericos.
- Repositorio sin traccion comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de terceros.
- Sesgos potenciales no documentados: la model card no describe sesgos conocidos, y no hay informacion sobre la composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion en ASR: los modelos de transcripcion pueden generar texto plausible en segmentos con ruido, silencio o musica; no se documenta ningun mecanismo de mitigacion ni umbral de confianza.
- Limitaciones de idioma: el enfasis esta en arabe y dialecto saudita, pero no se cuantifica el rendimiento por idioma y no hay garantia de calidad homogenea en los 12 idiomas restantes.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial; deben conservarse las atribuciones a Cohere y Cohere Labs por los pesos originales, y a `handy-computer/transcribe.cpp` por las conversiones GGUF.
- Dependencias de version: el codigo de ejemplo exige `transformers >= 5.27.0` con extra de audio y torch; versiones anteriores no son compatibles.
- Requisito de version de la arquitectura: el modelo requiere la implementacion `cohere_asr_v2`, por lo que su ejecucion depende de que la libreria y las herramientas de conversion mantengan soporte para esa arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aziz506/sawt-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio Sawt Studio: https://github.com/aziz-506/sawt-studio
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/aziz506/sawt-studio
- Conversor GGUF de referencia: https://github.com/handy-computer/transcribe.cpp
- GGUF alternativos para `llama.cpp`: `ggml-org/cohere-transcribe-2.0-GGUF`
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
