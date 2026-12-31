# cohearo/cohere-transcribe-2-2b-onnx

## Resumen

`cohearo/cohere-transcribe-2-2b-onnx` es un espejo sin modificaciones de los ficheros ONNX en cuantizacion q4 y q4f16 que la aplicacion Cohearo descarga para ejecutar el modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 (2B) de Cohere Labs. El repositorio no introduce ningun cambio tecnico: su unico proposito es garantizar que los ficheros fijados por la aplicacion sigan disponibles en el tiempo.

El modelo subyacente es Cohere Transcribe 2.0, un sistema de transcripcion automatica de audio a texto de 2.000 millones de parametros publicado por Cohere Labs bajo licencia Apache 2.0. La conversion a ONNX procede del repositorio `onnx-community/cohere-transcribe-2.0-ONNX` y el tokenizador y las tablas de alineacion de `istupakov/cohere-transcribe-2.0-nano-onnx`, ambos tambien Apache 2.0.

Su relevancia practica radica en que ofrece una ruta de inferencia agnostica del runtime (ONNX Runtime, con variantes q4 y q4f16 de 4 bits) para un modelo ASR de tamano 2B, lo que permite desplegarlo en CPU, GPU de consumo o dispositivos de borde sin depender de un framework especifico. El repositorio pesa 3,9 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (ficheros `encoder_model` y `decoder_model_merged` en ONNX) |
| Parametros totales | 2B (segun denominacion del modelo base y del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4 (entero de 4 bits) y q4f16 (4 bits con activaciones FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros externos `.onnx_data`), tokenizador `vocab.txt`, `config.json`, `alignment.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder exportado a ONNX: el repositorio contiene `encoder_model_q4.onnx` y `encoder_model_q4f16.onnx` junto con sus ficheros de pesos externos (`.onnx_data` y `.onnx_data_1`), y un decoder combinado `decoder_model_merged_q4.onnx` / `decoder_model_merged_q4f16.onnx`, patron habitual en exportaciones ONNX de modelos seq2seq que fusionan las pasadas con y sin cache KV. Se trata, por tanto, de una arquitectura transformer de tipo encoder-decoder orientada a transcripcion de voz, con 2.000 millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion o si se aplicaron tecnicas de RLHF o DPO: la model card de este repositorio es unicamente una nota de espejo y remite al modelo original. El fichero `alignment.json` sugiere soporte de marcas temporales o alineacion a nivel de token/palabra, pero su funcionamiento concreto no se detalla en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (audio a texto), segun el pipeline declarado `automatic-speech-recognition`.
- Ejecucion mediante ONNX Runtime, con variantes cuantizadas q4 y q4f16 para reducir huella de memoria.
- Posible soporte de alineacion temporal o marcas de tiempo, a partir de la presencia de `alignment.json` (no confirmado en la documentacion).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio generativo o modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en una aplicacion de escritorio o movil: el modelo se integra como motor ASR embebido mediante ONNX Runtime, lo que permite transcribir audio localmente sin enviar datos a la nube; la variante q4 reduce el peso a un rango manejable para portatiles.
- Subtitulado de video y generacion de transcripciones con marcas temporales: si `alignment.json` habilita alineacion, el modelo puede producir segmentos sincronizados para pipelines de postproduccion.
- Procesamiento por lotes de archivos de audio en servidor: con ONNX Runtime sobre GPU o CPU multinucleo se pueden transcribir horas de grabaciones archivadas (entrevistas, audiencias, podcasts) de forma desatendida.
- Dictado y notas de voz en aplicaciones de productividad: el encoder-decoder de 2B ofrece una calidad superior a modelos ASR ligeros, y la cuantizacion q4 hace viable su ejecucion en equipos sin GPU dedicada.
- Analisis de llamadas de atencion al cliente: transcripcion masiva de grabaciones para su posterior indexacion y busqueda semantica, con despliegue on-premise para cumplir requisitos de privacidad.
- Accesibilidad para contenido audiovisual: generacion de transcripciones para personas con discapacidad auditiva en plataformas educativas o corporativas, ejecutando el modelo en el propio dispositivo del usuario con ONNX Runtime.
- Integracion en aplicaciones de terceros con ficheros fijados por hash: el repositorio sirve como fuente estable y verificable (SHA-256 publicados) para builds reproducibles que necesitan los mismos artefactos ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye cifras de WER, MMLU ni de ningun otro conjunto de evaluacion, y no se ha proporcionado informacion del modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 2B en q4 ocupa del orden de 1-1,5 GB de pesos, y la variante q4f16 anade memoria para activaciones en FP16; el repo completo pesa 3,9 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser ONNX, es compatible con GPU NVIDIA/AMD via ONNX Runtime (incluido DirectML/ROCm segun build) y con CPU.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 4 GB o mas de VRAM para q4, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JS/WASM), integrable en aplicaciones de escritorio y moviles; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| cohearo/cohere-transcribe-2-2b-onnx (este repo) | 2B | No disponible | Apache 2.0 | ONNX q4 / q4f16 | No disponible |
| CohereLabs/cohere-transcribe-2.0 | 2B | No disponible | Apache 2.0 | Pesos originales (formato no disponible) | No disponible |
| onnx-community/cohere-transcribe-2.0-ONNX | 2B | No disponible | Apache 2.0 | ONNX (mas variantes que q4 y q4f16) | No disponible |
| istupakov/cohere-transcribe-2.0-nano-onnx | No disponible | No disponible | Apache 2.0 | ONNX | No disponible |

Las tres alternativas listadas son el modelo original y los repositorios de los que este espejo copia los ficheros, por lo que no constituyen modelos independientes con los que comparar rendimiento. No se dispone de datos de benchmarks ni de especificaciones detalladas de otros sistemas ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo sin modificaciones: no anade mejoras ni correcciones sobre el modelo original; cualquier problema del modelo base se hereda tal cual.
- Solo contiene las variantes q4 y q4f16; el resto de precisiones de la conversion ONNX completa no estan aqui.
- No hay informacion sobre sesgos, idiomas soportados, calidad por dominio ni tasas de alucinacion del modelo base.
- Riesgo de alucinacion propio de los sistemas ASR en audio ruidoso, con acentos marcados o musica de fondo: no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad y la atribucion corresponden a los autores originales (Cohere Labs, onnx-community e istupakov), no al autor del espejo.
- Al ser un repositorio de terceros con 0 descargas y 0 likes, su permanencia a largo plazo no esta garantizada; conviene conservar copias locales verificadas por SHA-256 si se usa en produccion.
- No se documenta el preprocesado de audio (frecuencia de muestreo, normalizacion) ni el formato esperado de entrada; habra que consultar el modelo original o la aplicacion Cohearo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cohearo/cohere-transcribe-2-2b-onnx
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion ONNX de onnx-community: https://huggingface.co/onnx-community/cohere-transcribe-2.0-ONNX (revision `03597dd031704c6ca168d70cfe7026176dd952b5`)
- Tokenizador y tablas de alineacion de istupakov: https://huggingface.co/istupakov/cohere-transcribe-2.0-nano-onnx (revisiones `f9ea5867af8688f80787dc1eac46125de7d4d30b` y `973ca64d832712b3f731cf6c3aa6e36235400fe4`)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
