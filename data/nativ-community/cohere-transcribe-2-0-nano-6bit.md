# nativ-community/cohere-transcribe-2.0-nano-6bit

## Resumen

Cohere Transcribe 2.0 Nano en su variante 6-bit para MLX es una conversion cuantizada del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por la comunidad nativ-community y mantenida por Neywa Labs Inc. dentro del proyecto MLX Audio. El modelo original lo desarrolla Cohere Labs y esta disenado para transcripcion de audio multilingue con marcas de tiempo a nivel de palabra y seleccion automatica de idioma. Esta version concreta permite ejecutar la inferencia de forma local en ordenadores Apple Silicon mediante el framework MLX.

El modelo cuenta con aproximadamente 456 millones de parametros (0,45B) y un peso total de unos 0,465 GB en su formato cuantizado. Cubre 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) y ofrece dos modos de transcripcion: verbatim (texto literal) y clean (texto editado que elimina muletillas y repeticiones). Su relevancia actual radica en que lleva un modelo ASR de calidad a hardware de consumo Apple sin necesidad de GPU dedicada.

La licencia Apache 2.0 del modelo original se mantiene en este port, lo que facilita su uso comercial. La cuantizacion 6-bit affine con grupo de tamano 64 se aplica solo a pesos lineales y de embedding elegibles; los pesos principales restantes permanecen en BF16 y las dos cabezas de alineamiento se conservan en FP32 fuera de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer de reconocimiento del habla), conversion MLX |
| Parametros totales | 455.985.527 (0,45B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 35 segundos) |
| Tipos de cuantizacion | 6-bit affine con group size 64; pesos principales restantes en BF16; cabezas de alineamiento en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Cohere ASR v2, la implementacion de referencia disponible en la libreria Transformers de Hugging Face. El modelo es un sistema de reconocimiento automatico del habla que procesa audio muestreado a 16 kHz (los archivos se remuestrean automaticamente) y produce transcripciones con marcas de tiempo a nivel de palabra. Incluye dos cabezas de alineamiento que se mantienen en FP32 y se excluyen de la cuantizacion para preservar la precision de las marcas temporales.

Esta publicacion es una conversion cuantizada, no un reentrenamiento: los datos de entrenamiento, el numero de tokens y la composicion del dataset corresponden al modelo original CohereLabs/cohere-transcribe-2.0-nano y no se detallan en la informacion disponible. La innovacion tecnica de este port es la cuantizacion 6-bit affine con group size 64 aplicada a pesos lineales y de embedding, que reduce el tamano del repositorio a 0,465 GB manteniendo los pesos criticos en mayor precision. La inferencia es greedy y secuencial; el audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con seleccion automatica de idioma (parametro `language="auto"`).
- Dos modos de transcripcion: verbatim (texto literal) y clean (elimina muletillas y repeticiones).
- Marcas de tiempo a nivel de palabra en segundos relativas a la grabacion original.
- Procesamiento de audio de entrada a 16 kHz con remuestreo automatico de archivos.
- Manejo de audio largo mediante segmentacion en ventanas de 35 segundos cerca de puntos de silencio.
- Uso local en Apple Silicon sin GPU dedicada, gracias al backend MLX.
- Interfaz de linea de comandos (`python -m mlx_audio.stt.generate`) con salida en JSON.
- No implementa decodificacion por lotes, beam search ni una API independiente de alineamiento forzado.

## Casos de uso

- Transcripcion de reuniones y entrevistas en local: el modelo procesa audio largo dividiendolo en ventanas de 35 segundos y devuelve marcas de tiempo por palabra, lo que permite generar actas con referencias temporales sin enviar datos a la nube.
- Subtitulado de video: las marcas de tiempo a nivel de palabra y el modo verbatim facilitan la generacion de subtitulos sincronizados para contenido en cualquiera de los 14 idiomas soportados.
- Notas de voz a texto en aplicaciones macOS: al ejecutarse sobre MLX en Apple Silicon, puede integrarse en apps de escritorio que transcriben dictados o notas de voz de forma privada.
- Analisis de llamadas de atencion al cliente: el modo clean elimina muletillas y repeticiones, produciendo transcripciones mas legibles para su posterior analisis de sentimiento o extraccion de entidades.
- Investigacion en linguistica y corpus: la seleccion automatica de idioma y el soporte de 14 lenguas permiten construir corpus transcritos multilingues de forma reproducible y local.
- Prototipado rapido de pipelines ASR: la instalacion via pip con mlx-audio y la CLI permiten validar flujos de transcripcion en un portatil Apple antes de escalar a infraestructura mayor.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde no se permite el procesamiento en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son pruebas funcionales de humo (recarga con `strict=True`, transcripcion verbatim y clean en ingles, una muestra larga en ingles y seleccion automatica de espanol, todas con marcas de tiempo), no un benchmark completo de precision ni una garantia de que las salidas cuantizadas igualen al original.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el archivo de pesos ocupa 0,465 GB, pero la model card advierte que el tamano del archivo no es una estimacion de memoria pico; se debe prever memoria adicional para activaciones y el audio en proceso.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- No esta pensado para GPU NVIDIA/AMD: el formato es MLX, no GGUF ni safetensors estandar de PyTorch.
- Cabe holgadamente en cualquier Mac con Apple Silicon; el cuello de botella sera la memoria unificada disponible para el proceso.
- Despliegue: `mlx-audio` (revision validada indicada en la model card) con `mlx==0.32.4`; interfaz Python (`mlx_audio.stt.load`) y CLI (`python -m mlx_audio.stt.generate`).
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia es greedy y secuencial, sin decodificacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-6bit (este) | 0,45B | ventanas de 35 s | 14 | Apache 2.0 | MLX safetensors 6-bit |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | ventanas de 35 s | 14 | Apache 2.0 | safetensors (Transformers) |
| Otras variantes de la coleccion Cohere Transcribe 2 | no disponible | no disponible | no disponible | Apache 2.0 | MLX (distintas precisiones) |

La comparacion con modelos ASR de otros fabricantes (Whisper, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las pruebas realizadas por el autor son funcionales y no constituyen una evaluacion de precision; no se garantiza que las salidas cuantizadas igualen al modelo original.
- La seleccion automatica de idioma no devuelve una etiqueta del idioma detectado.
- No implementa decodificacion por lotes, beam search ni una API independiente de alineamiento forzado, lo que limita su uso en produccion de alto throughput.
- La inferencia es greedy y secuencial; el audio largo se corta en ventanas de 35 segundos cerca de puntos de silencio, lo que puede afectar a la coherencia en grabaciones con ruido continuo.
- Solo funciona en Apple Silicon con MLX; no es portable a GPU NVIDIA ni a entornos CUDA sin conversion adicional.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido, acentos marcados o idiomas con menos datos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se remite a la model card del modelo original para usos previstos y limitaciones.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion al modelo original y al port segun los terminos de la licencia.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-nano-6bit
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Coleccion de variantes Cohere Transcribe 2: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio (repositorio): https://github.com/Neywa-Labs/mlx-audio
- MLX Audio PR #1281 (soporte Cohere ASR v2): https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementacion de referencia Cohere ASR v2 en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
