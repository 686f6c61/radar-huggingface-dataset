# devopsfortunato/cohere-transcribe-2.0-EXL3-3.0bpw

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs, con 2.150 millones de parametros y soporte para 14 idiomas. La ficha que nos ocupa no es el modelo original, sino una cuantizacion EXL3 (ExLlamaV3) realizada por el usuario devopsfortunato, que comprime los pesos BF16 originales desde 4,01 GiB hasta 988,6 MiB (factor de compresion 4,15x) manteniendo la tasa de error de palabra (WER) dentro de +0,12 a +0,24 puntos porcentuales respecto a la referencia en BF16.

La relevancia de esta version radica en que permite ejecutar un sistema ASR multilingue de calidad casi identica al original en hardware con apenas ~1,1 GiB de VRAM en inferencia, lo que abre la puerta a despliegues en GPUs de consumo y entornos con recursos limitados. La cuantizacion emplea la tecnica QTIP trellis combinada con transformada de Walsh-Hadamard y calibracion mediante Hessianos de activacion sobre 156 clips de audio reales multilingues.

El modelo base combina un encoder Conformer de 48 capas con un decoder Transformer de 8 capas con atencion cruzada, e incluye cabeceras de alineamiento duales que preservan marcas de tiempo de palabras a resolucion de 10 ms. La licencia del modelo original y de esta cuantizacion es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (48 capas) + decoder Transformer (8 capas) con atencion cruzada |
| Parametros totales | 2.150 millones (2,15B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw mixta (3.0 bpw en la mayoria de capas, 4.0 bpw en `down_proj` del encoder y en el decoder) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, requiere exllamav3 para cargar) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder. El encoder es un Conformer de 48 capas con dimensiones internas de 1280, 2560 y 3840, que incluye atencion propia, convoluciones pointwise (k=1) y convoluciones depthwise (k=9), ademas de un subsampler con 8 capas `Conv2d`. El decoder es un Transformer de 8 capas con dimensiones de 512, 1024, 1280 y 3072, que emplea atencion cruzada sobre la salida del encoder. El modelo incorpora cabeceras de alineamiento duales (`alignment_head.*`) que permiten obtener marcas de tiempo de palabras a 10 ms.

Esta version concreta es una cuantizacion post-entrenamiento. La receta EXL3 usa bloques Walsh-Hadamard de 128 elementos y baldosas trellis de 16x16, y se calibro con 156 clips de audio reales multilingues (conjunto oficial de 14 idiomas, LibriSpeech y FLEURS italiano) con los tokens de transcripcion forzados por teacher forcing, de modo que tanto el encoder como el decoder acumulasen Hessianos de activacion exactos (H = X^T X). Se cuantizaron 665 capas (2.101,6 millones de parametros) con un codebook `mul1` y un error proxy medio de 0,002413. Se mantuvieron sin cuantizar el subsampler `Conv2d`, las `Conv1d` depthwise k=9, las RMSNorm, los embeddings atados (`embed_tokens` / `proj_out`) y las cabeceras de alineamiento. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms gracias a las cabeceras de alineamiento duales.
- Procesamiento de audio multilingue en una sola pasada por clip.
- Soporte de scripts CJK no segmentados (el conjunto de evaluacion oficial de 14 idiomas incluye texto chino, japones y coreano sin segmentacion).
- No se ha documentado soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking mode); es un modelo puramente ASR.
- No se ha documentado soporte de vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar audio de reuniones multilingues y generar transcripciones con marcas de tiempo por palabra, utiles para alinear notas y busquedas dentro del texto.
- Subtitulado automatico: las marcas de tiempo a 10 ms permiten generar subtitulos SRT/VTT con sincronizacion precisa, adecuado para pipelines de video.
- Atencion al cliente con analitica de voz: transcripcion de llamadas en varios idiomas para alimentar sistemas de analisis de sentimiento, cumplimiento normativo o resumen automatico.
- Indexacion y busqueda de archivos de audio: convertir grandes volumenes de audio (podcasts, archivos historicos, grabaciones) a texto indexable, aprovechando que el modelo cuantizado ocupa menos de 1 GiB en disco y ~1,1 GiB de VRAM.
- Despliegue en el borde (edge) o en GPUs de consumo: al caber en tarjetas con poca memoria, es viable ejecutarlo en estaciones de trabajo modestas, portatiles con GPU dedicada o entornos de un solo usuario.
- Transcripcion en tiempo casi real en servidores modestos: con tiempos de evaluacion de 11,5 s a 30,4 s por clip en una RTX PRO 6000 Blackwell (29-50x tiempo real), puede usarse para procesamiento por lotes de alta concurrencia en hardware de gama media.
- Investigacion en ASR multilingue: sirve como referencia cuantizada para comparar tecnicas de compresion (EXL3 frente a NVFP4 o GGUF) manteniendo el WER controlado.

## Benchmarks y rendimiento

Resultados de WER (normalizados en espacios) reportados por el autor, comparando variantes del mismo modelo sobre los mismos clips:

| Variante (2,15B) | Tamano de pesos | Compresion | VRAM en inferencia | 14 idiomas oficial (28 clips) | LibriSpeech `test-other` (100) | FLEURS italiano (100) | Tiempo de evaluacion monoflujo |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 4.106 MiB (4,01 GiB) | 1,00x | ~4.200 MiB | 18,68% | 4,64% | 1,79% | 10,6 s / 14,5 s / 26,5 s |
| ModelOpt NVFP4 (`down_proj` en BF16) | 2.262 MiB (2,21 GiB) | 1,82x | no disponible | 18,80% (+0,12 pp) | 4,70% (+0,06 pp) | 1,95% (+0,16 pp) | no disponible (fake-quant) |
| EXL3 3.0 bpw (esta version) | 988,6 MiB (0,965 GiB) | 4,15x | 1.148 MiB | 18,92% (+0,24 pp) | 4,76% (+0,12 pp) | 1,95% (+0,16 pp) | 11,5 s / 15,7 s / 30,4 s (29-50x RT) |

Las diferencias en WER respecto a BF16 son de +2 palabras en el conjunto de 14 idiomas, +2 palabras en LibriSpeech `test-other` y +4 palabras en FLEURS italiano. Los benchmarks se ejecutaron en una NVIDIA RTX PRO 6000 Blackwell (`sm_120`) con los kernels CUDA `LinearEXL3` de ExLlamaV3, en PyTorch, contra la version BF16 de `CohereLabs/cohere-transcribe-2.0-vllm`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.148 MiB (1,12 GiB) segun la medicion en vivo del autor para esta cuantizacion EXL3 3.0 bpw.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para los benchmarks, `sm_120`); cualquier GPU NVIDIA con soporte CUDA y suficiente memoria para los kernels de ExLlamaV3.
- GPU de consumo: al requerir ~1,1 GiB de VRAM, cabe en practicamente cualquier GPU NVIDIA dedicada moderna (por ejemplo, series RTX 30/40/50 con 8 GB o mas); el limite real es la compatibilidad de los kernels EXL3, no la memoria.
- Opciones de despliegue: ExLlamaV3 con el loader incluido `load_exl3.py` (requiere CUDA, `exllamav3` y `transformers` desde `main`). Para otras plataformas, el autor ofrece una version GGUF compatible con `transcribe.cpp` (CUDA, Metal, CPU) y una version NVFP4 para vLLM.
- Latencia y throughput: tiempos de evaluacion monoflujo de 11,5 s, 15,7 s y 30,4 s por clip en la RTX PRO 6000 Blackwell, lo que corresponde a 29-50x tiempo real segun el conjunto de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad | Notas |
|---|---|---:|---|---|---|---|
| Cohere Transcribe 2.0 EXL3 3.0 bpw (esta ficha) | 2,15B | no disponible | 14 | Apache-2.0 | EXL3 (exllamav3) | 988,6 MiB, WER +0,12 a +0,24 pp vs BF16 |
| Cohere Transcribe 2.0 NVFP4 (mismo autor) | 2,15B | no disponible | 14 | Apache-2.0 | NVFP4 (vLLM) | 2.262 MiB, 1,82x de compresion, WER +0,06 a +0,16 pp |
| Cohere Transcribe 2.0 BF16 (original) | 2,15B | no disponible | 14 | Apache-2.0 | safetensors BF16 | 4.106 MiB, referencia de calidad |
| Cohere Transcribe 2.0 GGUF (mismo autor) | 2,15B | no disponible | 14 | Apache-2.0 | GGUF (`transcribe.cpp`) | Compatible con CUDA, Metal y CPU; recomendado por el autor como opcion diaria |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (usuario devopsfortunato), no una version oficial de CohereLabs; la calidad y el soporte dependen del autor de la cuantizacion.
- La cuantizacion introduce una degradacion medible del WER: +0,12 a +0,24 puntos porcentuales respecto a BF16, con mayor impacto relativo en conjuntos pequenos (por ejemplo, +4 palabras en FLEURS italiano).
- Requiere ExLlamaV3 y `transformers` desde `main`, lo que implica dependencias en evolucion y posibles roturas de compatibilidad; no es un formato portable a otros runtimes sin conversion.
- Los kernels EXL3 estan orientados a CUDA; para CPU o Metal hay que usar la variante GGUF.
- El modelo base puede presentar sesgos derivados de sus datos de entrenamiento (no documentados en la informacion disponible) y riesgo de alucinacion en pasajes de audio con ruido, acentos no representados o solapamiento de hablantes.
- La cobertura linguistica se limita a los 14 idiomas declarados; el rendimiento fuera de ellos no esta garantizado.
- No se han documentado limitaciones de contexto de audio ni restricciones de licencia adicionales; la licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de calibracion empleados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados reportados.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-EXL3-3.0bpw
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Version NVFP4 del mismo autor: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-NVFP4
- Version GGUF del mismo autor: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-GGUF
- Receta DGX Spark / OpenWhispr: https://github.com/devopsfortunato/Cohere-Transcribe-2-OpenWhispr-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Referencia `transcribe.cpp#323` (picos de activacion en `down_proj`): https://github.com/devopsfortunato/cohere-transcribe-2.0-GGUF (repositorio de la variante GGUF; el enlace exacto al issue no esta disponible)
