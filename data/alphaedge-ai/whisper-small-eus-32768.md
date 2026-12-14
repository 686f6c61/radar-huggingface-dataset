# alphaedge-ai/whisper-small-eus-32768

## Resumen

`whisper-small-eus-32768` es una version podada (trimmed) de `openai/whisper-small` optimizada para el idioma vasco (codigo `eu`). El modelo lo publica la organizacion `alphaedge-ai` y reduce el vocabulario original de 51.865 tokens a 32.768 tokens, lo que se traduce en una reduccion del 36,82 % en el tamano del vocabulario y del 6,07 % en el numero total de parametros (de 241.734.912 a 227.068.416). El resultado es un checkpoint de reconocimiento automatico del habla (ASR) con menor huella de memoria y, segun la model card, un rendimiento esperado equivalente al del modelo original para el idioma vasco.

La tecnica de trimming consiste en eliminar del vocabulario aquellos tokens que no son frecuentes en el idioma o idiomas objetivo, determinados mediante mineria sobre un corpus de texto. En este caso se han utilizado 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del vasco. El modelo conserva la arquitectura encoder-decoder de Whisper y se distribuye en formato `safetensors` bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de `transformers`.

Su relevancia radica en que ofrece una alternativa mas ligera para ASR en vasco, un idioma de bajos recursos, sin necesidad de reentrenar el modelo desde cero. Al mantener la compatibilidad con la libreria `transformers` y con el pipeline `automatic-speech-recognition`, puede desplegarse en entornos con restricciones de memoria o en el borde (edge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq para ASR) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | eu (vasco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`, un transformer encoder-decoder disenado para reconocimiento automatico del habla con ventanas de audio de 30 segundos y un vocabulario de tokens BPE. El proceso de trimming reduce el vocabulario de 51.865 a 32.768 tokens, eliminando aquellos que no aparecen de forma frecuente en el corpus de mineria del idioma vasco. Segun la model card, la mineria se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo reentrenamiento adicional tras el podado ni si se aplicaron tecnicas de ajuste fino o RLHF.

La innovacion principal es el propio metodo de trimming: al reducir el vocabulario se disminuye el tamano de la matriz de embeddings y de la capa de salida, lo que reduce el numero de parametros y la huella de memoria sin alterar el resto de la arquitectura. La model card advierte que este proceso puede degradar el rendimiento en otros idiomas distintos del vasco, ya que se han eliminado tokens poco frecuentes en el idioma objetivo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en vasco.
- Generacion de texto a partir de audio mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con la libreria `transformers` y con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Soporte de la tarea de transcripcion configurable mediante `generate_kwargs` (`language: basque`, `task: transcribe`).
- Entrada de audio a 16 kHz, frecuencia de muestreo requerida por Whisper.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion estandar de Whisper.

## Casos de uso

- Transcripcion de audio en vasco para medios de comunicacion: el modelo puede convertir grabaciones de entrevistas, ruedas de prensa o programas de radio en texto, aprovechando que el vocabulario podado esta optimizado para el lexico vasco y reduce el consumo de memoria frente al modelo original.
- Subtitulado automatico de video en euskera: integrado en un pipeline de `transformers`, permite generar subtitulos a partir de la pista de audio de videos en vasco, con un checkpoint mas ligero que el original de Whisper small.
- Sistemas de atencion ciudadana en euskera: transcripcion de llamadas o mensajes de voz en administraciones publicas del Pais Vasco, donde el modelo puede desplegarse en infraestructura con recursos limitados gracias a su menor huella.
- Archivado y busqueda de contenido oral: conversion de archivos de audio historicos o grabaciones de reuniones en vasco a texto indexable, facilitando la busqueda posterior sobre el corpus transcrito.
- Herramientas de accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde se habla vasco, con un modelo que cabe en memoria de GPU consumer.
- Investigacion en ASR para lenguas de bajos recursos: como punto de partida para experimentos de ajuste fino o comparacion de tecnicas de podado de vocabulario en vasco, dado que el checkpoint es ligero y de licencia permisiva.
- Integracion en aplicaciones de notas de voz: transcripcion de grabaciones cortas en vasco dentro de aplicaciones moviles o de escritorio, donde el ahorro de memoria del modelo podado es relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" para el idioma vasco, sin aportar cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,5 GB en safetensors, por lo que en precision completa (fp32) el modelo ronda los 0,9 GB de pesos y en fp16 aproximadamente 0,45 GB, a lo que hay que sumar el overhead de activaciones y del procesador de audio.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como para GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: si, dado su tamano de 227 millones de parametros y un repo de 0,5 GB.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card), y por compatibilidad con Whisper, herramientas como `faster-whisper`, `whisper.cpp` o servidores de inferencia que soporten el formato safetensors/transformers; no se documentan configuraciones especificas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-eus-32768 | 227.068.416 | 32.768 tokens | 30 s (Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 tokens | 30 s (Whisper) | apache-2.0 | Hugging Face |
| openai/whisper-small (variantes multilingues) | 241.734.912 | 51.865 tokens | 30 s (Whisper) | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a sus variantes, ya que no se dispone de datos de otros modelos podados para vasco en la informacion proporcionada. Frente a `openai/whisper-small`, el modelo podado reduce el vocabulario un 36,82 % y los parametros un 6,07 %, manteniendo la misma arquitectura y licencia.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para vasco; la model card advierte que puede rendir mal en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- No se han publicado metricas de WER ni benchmarks que confirmen el rendimiento real frente al modelo original; la afirmacion de rendimiento similar es una expectativa del autor, no un dato verificado.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- La ventana de audio de Whisper es de 30 segundos; no se documenta soporte para contextos de audio mas largos sin segmentacion previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base `openai/whisper-small`.
- El modelo tiene muy pocas descargas (33) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se documentan procesos de ajuste fino posteriores al podado ni evaluaciones de sesgo; el comportamiento en dominios especializados (medico, legal, tecnico) no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-eus-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
