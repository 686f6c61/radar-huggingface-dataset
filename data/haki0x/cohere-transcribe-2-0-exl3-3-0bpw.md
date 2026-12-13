# Haki0x/cohere-transcribe-2.0-EXL3-3.0bpw

## Resumen

Cohere Transcribe 2.0 EXL3 3.0 bpw es una cuantizacion de precision mixta del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicado por el usuario Haki0x. El modelo original, desarrollado por Cohere Labs, es un sistema ASR de 2.150 millones de parametros que soporta 14 idiomas y se distribuye bajo licencia Apache 2.0. Esta version comprime los pesos BF16 originales (4,01 GiB) hasta 988,6 MiB, una reduccion de 4,15 veces, manteniendo la tasa de error de palabra (WER) dentro de +0,12 a +0,24 puntos porcentuales respecto al modelo completo.

La cuantizacion emplea el formato EXL3 de ExLlamaV3, que combina una malla trellis QTIP con transformadas de Walsh-Hadamard de 128 elementos y calibracion mediante Hessianas de activacion calculadas sobre clips de voz reales. El resultado es un artefacto orientado a inferencia en GPU con los kernels CUDA `LinearEXL3`, pensado para despliegues donde el ahorro de VRAM y el rendimiento por vatio son criticos.

Es relevante ahora porque demuestra que es posible reducir un modelo ASR multilingue de 2,15B a menos de 1 GiB con una degradacion de precision marginal, habilitando su ejecucion en GPUs de gama alta de consumo y en entornos con restricciones severas de memoria, sin renunciar a las marcas de tiempo a nivel de palabra que el modelo original proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 48 capas) + Transformer decoder (8 capas) con atencion cruzada |
| Parametros totales | 2.150 millones (2,15B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw (precision mixta: 3.0 bpw en la mayoria de capas, 4.0 bpw en `down_proj` del encoder y en el decoder) |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (safetensors compatible con ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con arquitectura Conformer: un encoder de 48 capas con dimensiones ocultas de 1280, 2560 y 3840, seguido de un decoder Transformer de 8 capas con atencion cruzada y dimensiones de 512, 1024, 1280 y 3072. Incluye un subsampler Conv2d de 8 capas, convoluciones depthwise Conv1d de kernel 9 en el Conformer y dos cabezas de alineamiento (`alignment_head.*`) que permiten generar marcas de tiempo a nivel de palabra con resolucion de 10 ms.

La cuantizacion EXL3 se aplico a 665 capas (2.101,6 millones de parametros) con un codebook `mul1` y un error proxy medio de 0,002413. La calibracion utilizo 156 clips de voz multilingues reales (conjunto oficial de 14 idiomas, LibriSpeech y FLEURS en italiano) con los tokens de transcripcion forzados por el profesor, de modo que tanto el encoder Conformer como el decoder de atencion cruzada acumulasen Hessianas de activacion exactas (H = X^T X). Se mantuvieron sin cuantizar el subsampler Conv2d, las Conv1d depthwise, las RMSNorm, los embeddings atados y las cabezas de alineamiento, preservando asi la precision de las marcas de tiempo. Las dimensiones de todas las capas lineales y convoluciones puntuales (k=1) son multiplos exactos del bloque Walsh-Hadamard de 128 elementos y de la malla trellis de 16x16 que exige EXL3.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms gracias a las cabezas de alineamiento duales, que se conservan sin cuantizar.
- Transcripcion de audio con manejo de scripts CJK no segmentados (chino, japones, coreano) en el conjunto de evaluacion oficial.
- Capacidad multilingue en una sola pasada, sin necesidad de indicar el idioma de forma explicita en todos los casos (el loader acepta un codigo de idioma como parametro, por ejemplo `en`).
- Inferencia en GPU mediante kernels CUDA `LinearEXL3` de ExLlamaV3.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo genera marcas de tiempo a nivel de palabra cada 10 ms, lo que permite alinear la transcripcion con el audio y construir actas navegables o subtitulos sincronizados en entornos multilingues.
- Subtitulado automatico de video: la resolucion temporal de 10 ms y el soporte de 14 idiomas lo hacen adecuado para generar ficheros SRT o VTT con sincronizacion fina, incluso en contenido con cambios rapidos de hablante.
- Atencion al cliente por voz: al ocupar 988,6 MiB de pesos y unos 1.148 MiB de VRAM en inferencia, puede desplegarse en la misma GPU que otros servicios, permitiendo transcribir llamadas en tiempo real sin desplazar el modelo de lenguaje que gestiona la conversacion.
- Investigacion en linguistica computacional: la combinacion de bajo coste de memoria y precision cercana a BF16 facilita ejecutar barridos de evaluacion sobre corpus grandes (LibriSpeech, FLEURS) en una sola GPU de consumo.
- Despliegue en el borde o en estaciones de trabajo: con menos de 1 GiB de pesos, cabe en GPUs de gama alta de consumo y en entornos con VRAM limitada, habilitando transcripcion local sin dependencia de la nube.
- Generacion de corpus etiquetados: la transcripcion multilingue con timestamps permite producir datos de entrenamiento alineados para otros modelos de voz o de traduccion automatica.
- Accesibilidad: transcripcion en vivo de contenido audiovisual para personas con discapacidad auditiva, con soporte de varios idiomas en una sola instancia.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en una NVIDIA RTX PRO 6000 Blackwell (`sm_120`) con kernels CUDA `LinearEXL3` en vivo y comparados con BF16 y NVFP4 sobre los mismos clips (WER normalizado en espacios):

| Variante (2,15B) | Tamano de pesos | Compresion | VRAM en vivo | Oficial 14 idiomas (28 clips) | LibriSpeech test-other (100) | FLEURS italiano (100) | Tiempo de evaluacion monohilo |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0-BF16 (referencia) | 4.106 MiB (4,01 GiB) | 1,00x | ~4.200 MiB | 18,68% (156/835) | 4,64% (73/1574) | 1,79% (45/2513) | 10,6 s / 14,5 s / 26,5 s |
| ModelOpt NVFP4 (`down_proj` BF16) | 2.262 MiB (2,21 GiB) | 1,82x | no disponible | 18,80% (+0,12 pp) | 4,70% (+0,06 pp) | 1,95% (+0,16 pp) | no disponible (fake-quant) |
| EXL3 3.0 bpw (este repo) | 988,6 MiB (0,965 GiB) | 4,15x | 1.148 MiB | 18,92% (+0,24 pp) | 4,76% (+0,12 pp) | 1,95% (+0,16 pp) | 11,5 s / 15,7 s / 30,4 s (29-50x tiempo real) |

El autor indica que las diferencias en WER equivalen a +2 palabras en el conjunto oficial de 14 idiomas, +2 palabras en LibriSpeech test-other y +4 palabras en FLEURS italiano respecto a BF16. El rendimiento medido se situa entre 29 y 50 veces el tiempo real en evaluacion monohilo sobre la RTX PRO 6000 Blackwell.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.148 MiB medidos en vivo con los kernels `LinearEXL3` (frente a ~4.200 MiB del BF16).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (`sm_120`) es la plataforma de referencia donde se construyo y midio; se requieren GPUs NVIDIA con soporte CUDA para los kernels `LinearEXL3` de ExLlamaV3.
- GPU de consumo: con menos de 1,2 GiB de VRAM en inferencia, cabe holgadamente en GPUs de consumo con suficiente soporte CUDA (por ejemplo, RTX 4090 o superiores); el autor no detalla una lista minima de modelos.
- Opciones de despliegue: ExLlamaV3 con el loader incluido `load_exl3.py` (requiere CUDA, `exllamav3` y `transformers` desde `main`). Para otros entornos existen variantes del mismo modelo base: GGUF para `transcribe.cpp` (CUDA, Metal, CPU) y NVFP4 para vLLM.
- Latencia y throughput: 11,5 s / 15,7 s / 30,4 s para los tres conjuntos de evaluacion en monohilo sobre RTX PRO 6000 Blackwell, equivalente a 29-50x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test-other) | Licencia | Formato / despliegue |
|---|---|---:|---:|---|---|
| Cohere Transcribe 2.0 EXL3 3.0 bpw (este repo) | 2,15B | no disponible | 4,76% | Apache 2.0 | EXL3 / ExLlamaV3 |
| Cohere Transcribe 2.0 BF16 (base) | 2,15B | no disponible | 4,64% | Apache 2.0 | BF16 / transformers, vLLM |
| Cohere Transcribe 2.0 NVFP4 | 2,15B | no disponible | 4,70% | Apache 2.0 | NVFP4 / vLLM |
| Cohere Transcribe 2.0 GGUF | 2,15B | no disponible | no disponible | Apache 2.0 | GGUF / transcribe.cpp |

Las tres variantes cuantizadas del mismo modelo base ofrecen un WER muy proximo al BF16, con diferencias de decimas de punto porcentual. La variante EXL3 destaca por el menor tamano de pesos (988,6 MiB) y por mantener las marcas de tiempo a nivel de palabra sin cuantizar. No se dispone de comparacion con modelos ASR de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible aunque pequena: +0,12 a +0,24 pp de WER respecto a BF16, con mayor impacto relativo en el conjunto oficial de 14 idiomas (18,92% frente a 18,68%).
- El WER absoluto en el conjunto oficial de 14 idiomas es elevado (18,68% en BF16, 18,92% en EXL3), en parte por incluir scripts CJK no segmentados; no debe interpretarse como un modelo de precision perfecta en todos los idiomas.
- Requiere ExLlamaV3 con kernels CUDA `LinearEXL3`; no es un formato portable a CPU ni a Metal de forma nativa. Para esos entornos el autor remite a la variante GGUF.
- El loader incluido exige `transformers` desde `main` y `exllamav3` compilado sin aislamiento de build, lo que puede complicar la reproducibilidad en produccion.
- Solo se ha validado en una NVIDIA RTX PRO 6000 Blackwell (`sm_120`); el comportamiento en otras arquitecturas CUDA no esta documentado.
- Riesgo de alucinacion y de errores en audio con ruido, acentos no representados en calibracion o solapamiento de hablantes, inherente a los sistemas ASR; la calibracion uso 156 clips, un conjunto relativamente pequeno.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y citar adecuadamente.
- No se documentan sesgos especificos ni evaluaciones de robustez por idioma mas alla de los tres conjuntos reportados.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Haki0x/cohere-transcribe-2.0-EXL3-3.0bpw
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante BF16 para vLLM: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-vllm
- Variante NVFP4 para vLLM: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-NVFP4
- Variante GGUF para transcribe.cpp: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-GGUF
- Receta DGX Spark / OpenWhispr: https://github.com/devopsfortunato/Cohere-Transcribe-2-OpenWhispr-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Referencia `transcribe.cpp#323` (picos de activacion en `down_proj`): https://github.com/turboderp-org/exllamav3 (mencionada en la model card; URL exacta no disponible)
