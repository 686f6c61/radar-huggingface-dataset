# damgoe/cohere-transcribe-2.0-nano-onnx-int8

## Resumen

Cohere Transcribe 2.0 Nano, ONNX int8 es una conversión no oficial del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario damgoe en Hugging Face. El modelo original lo desarrolla Cohere y Cohere Labs, y esta versión lo redistribuye en formato ONNX con pesos cuantizados a int8, sin reentrenamiento, manteniendo la licencia Apache 2.0 del modelo fuente.

El repositorio ocupa 0,6 GB y contiene un encoder y un decoder separados en ONNX, además de archivos opcionales para la alineación temporal por palabra. El modelo base parte de un checkpoint safetensors de 912.147.414 bytes y cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). La conversión reduce el tamaño de 519 MB en los tres archivos imprescindibles para transcribir texto.

Es relevante para desarrolladores que quieran ejecutar ASR en local sin depender de Python, directamente con ONNX Runtime y parakeet-rs, manteniendo una calidad casi idéntica al modelo oficial: en 156 clips sintéticos con voz, esta versión comete 19 errores de palabra con idioma dado y 24 con detección automática, frente a 19 y 25 del modelo oficial con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (arquitectura del modelo base Cohere Transcribe 2.0 Nano; tipo exacto no detallado en la información disponible) |
| Parametros totales | No disponible en la información proporcionada; el checkpoint safetensors de origen ocupa 912.147.414 bytes |
| Parametros activos | No aplica (no indicado como MoE) |
| Longitud de contexto | No disponible; la medición se hizo en clips de audio, incluida una prueba con 199 clips de 2.053 segundos en total |
| Tipos de cuantizacion | int8 con una escala por bloque de 32 pesos en las matrices del encoder, decoder y tabla de tokens del decoder; convoluciones distintas de las de anchura 1 en float32; cabecera de alineación en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX: encoder_model_quantized.onnx (405.891.903 bytes), decoder_model_merged_quantized.onnx (111.336.489 bytes), tokenizer.json (1.816.684 bytes), alignment_head.onnx (53.804.294 bytes, opcional), alignment_tokenizer.json (1.639.617 bytes, opcional) |

## Arquitectura y entrenamiento

Se trata de una conversión de formato, no de un entrenamiento. El modelo parte de CohereLabs/cohere-transcribe-2.0-nano (revisión `d99838e261282b5198596c33d7a106ca66230ff0`) y se convierte a ONNX en tres partes: encoder, decoder y cabecera de alineación de tiempos por palabra. Para poder reducir las convoluciones de anchura 1 del encoder, estas se escriben como productos matriciales, de modo que también puedan cuantizarse.

La cuantización aplica int8 a los productos matriciales del encoder y del decoder con una escala por cada bloque de 32 pesos, y reduce a int8 la tabla de tokens del decoder tanto en la entrada como en la salida. Las demás convoluciones permanecen en float32, igual que la cabecera de alineación. Los scripts de conversión y reducción están en `scripts/` (comentados en francés) y la receta se ejecutó en macOS Apple silicon con Python 3.12, zsh y uv, con unos 8 GB de disco libre y 6 GB de memoria. No constan datos del entrenamiento original como número de tokens, composición del dataset ni RLHF.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Modos de transcripción `Verbatim` y `Clean` (el segundo no fue probado por el autor de la conversión).
- Detección automática de idioma si no se indica el idioma (no devuelve cuál ha elegido).
- Tiempos por palabra mediante la cabecera opcional `alignment_head.onnx`, activable con `TimestampMode::Words` en parakeet-rs.
- Entrada de audio de 16 kHz mono en muestras float32.
- Integración nativa en parakeet-rs 0.5.0 (feature `cohere`) sobre ONNX Runtime 1.24.4; no requiere Python ni Transformers.
- No constan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción en aplicaciones de escritorio o CLI en Rust: usando parakeet-rs y los tres ONNX obligatorios (519 MB), se puede transcribir audio local sin intérprete de Python, lo que reduce el tamaño y las dependencias del binario.
- Subtitulado con tiempos por palabra: añadiendo la cabecera de alineación se obtienen marcas temporales por palabra, útiles para generar subtítulos SRT o VTT; en los 28 clips oficiales, 1.892 de 1.906 fronteras de palabra caen a menos de 10 ms de las publicadas por Cohere.
- Procesamiento de audio en dispositivos con recursos limitados: el formato int8 y el tamaño de 519 MB permiten ejecutar el modelo donde no cabría la versión en punto flotante, por ejemplo en portátiles o servidores pequeños con ONNX Runtime.
- Transcripción multilingüe de contenido audiovisual: con 14 idiomas, sirve para archivar entrevistas, pódcastes o vídeos en varios idiomas pasando el código de idioma correcto en el parámetro de transcripción.
- Pipelines por lotes en servidores sin GPU: ONNX Runtime con int8 permite procesar colecciones de grabaciones en CPU, integrando la transcripción en un flujo de datos existente.
- Prototipado e integración en Rust/Go/C++: al no depender de un stack Python, ofrece una ruta de despliegue embebible en servicios escritos en sistemas compilados mediante bibliotecas ONNX Runtime.

## Benchmarks y rendimiento

Mediciones del autor de la conversión: una ejecución por modo sobre 199 clips (2.053 segundos) en modo verbatim, en un Mac con Apple silicon; 171 clips son voces sintéticas o con ruido, en su mayoría francés, y 28 son los clips de test del repositorio oficial. Los errores de palabra se cuentan sobre 156 clips sintéticos con voz (3.409 palabras).

| Versión | Palabras erróneas, idioma fijado | Palabras erróneas, idioma automático |
|---|---|---|
| Pesos oficiales, Transformers | 19 | 25 |
| ONNX, precisión completa | 19 | 25 |
| ONNX int8 (este repositorio) | 19 | 24 |

En los 28 clips oficiales y con el idioma fijado, esta versión escribe el mismo texto que la publicada por Cohere. No se han medido sobre esta versión los benchmarks de la model card oficial.

## Requisitos de hardware

- VRAM/espacio: los archivos imprescindibles son 519 MB en disco; añadiendo la cabecera de alineación se llega a unos 574 MB. El consumo de memoria en ejecución no está documentado.
- GPU: no se indican GPU probadas. La medición se hizo en un Mac Apple silicon (CPU).
- GPU de consumo: no consta; por tamaño, cabe en cualquier GPU de gama media si se usa ONNX Runtime con proveedor CUDA, pero no hay cifras verificadas.
- Despliegue: ONNX Runtime 1.24.4 y parakeet-rs 0.5.0 (feature `cohere`) son lo verificado por el autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica el total de 2.053 segundos de audio procesados en un equipo Apple silicon, sin tiempo de pared.
- Reproducción de la conversión: requiere unos 8 GB de disco libre y 6 GB de memoria.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| CohereLabs/cohere-transcribe-2.0-nano (original) | Safetensors (912 MB) | Mismos 14 | Apache 2.0 | Requiere Transformers; referencia de calidad oficial |
| damgoe/cohere-transcribe-2.0-nano-onnx-int8 (este) | ONNX int8 (519 MB sin alineación) | Mismos 14 | Apache 2.0 | Ejecutable con ONNX Runtime y parakeet-rs; calidad medida equivalente al original |
| Otros modelos ASR open source (p. ej. Whisper, Parakeet) | No comparados en la información disponible | No disponible | No disponible | Este repositorio no publica comparativas frente a ellos |

## Limitaciones y advertencias

- Conversión no oficial: Cohere no ha revisado ni respalda esta versión; el nombre Cohere solo indica el origen del modelo.
- Las mediciones se hicieron casi todas con voces sintéticas (171 de 199 clips) y el conjunto de test es pequeño (156 clips con voz, 3.409 palabras), por lo que la calidad en habla real no está validada.
- Con clips muy cortos (menos de 4 segundos) la detección automática de idioma falla: de 65 clips, 3 se transcribieron en otro idioma (dos "no" en francés e inglés salieron como "Não." y un "Merci." en texto chino). Fijando el idioma no ocurrió.
- Los tiempos por palabra pueden desviarse varios segundos tras silencios largos; el autor no lo probó y remite a las discusiones del repositorio oficial.
- En 15 clips sin habla, el modelo generó texto en 1 caso, igual que la versión oficial.
- Solo 14 idiomas: no incluye ruso ni ucraniano. Árabe, griego, japonés, coreano, vietnamita y chino se probaron con dos clips cada uno.
- El modo `clean` no fue probado por el autor.
- Si el idioma no se indica, el modelo no informa cuál ha detectado, lo que dificulta diagnósticos en producción.
- La cabecera de alineación permanece en float32, por lo que ocupa 54 MB extra si se necesita.
- Licencia Apache 2.0, la misma que el modelo fuente, sin cláusulas adicionales conocidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/damgoe/cohere-transcribe-2.0-nano-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- parakeet-rs (crates.io): https://crates.io/crates/parakeet-rs
- parakeet-rs (GitHub): https://github.com/altunenes/parakeet-rs
- uv: https://github.com/astral-sh/uv
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
