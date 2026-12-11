# ironpark/cohere-transcribe-2.0-nano-gptq-4bit

## Resumen

Cohere Transcribe 2.0 Nano GPTQ 4-bit es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario ironpark. Se trata de un checkpoint de 442,57 millones de parametros que reduce el peso del modelo original de aproximadamente 0,9 GB a unos 251 MB mediante cuantizacion GPTQ de 4 bits, manteniendo la calidad de transcripcion del modelo en bf16 segun las mediciones del autor.

El modelo resuelve la transcripcion de audio a texto en nueve idiomas (ingles, coreano, japones, chino, espanol, aleman, frances, portugues e italiano) y esta empaquetado en formato MLX, lo que lo orienta a inferencia en hardware Apple Silicon a traves del ecosistema MLX y del port GoMLX. La relevancia actual reside en que permite ejecutar un sistema ASR multilingue de calidad cercana a bf16 en dispositivos con recursos limitados, con latencias del orden de decenas de milisegundos para fragmentos de audio cortos en GPU Apple.

Es importante senalar que este repositorio no contiene un modelo nuevo ni entrenado desde cero, sino una modificacion del modelo base de Cohere Labs en la que unicamente se han cuantizado los pesos; la arquitectura, el tokenizador y la configuracion permanecen inalterados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR de Cohere Labs, arquitectura encoder-decoder segun estructura de capas descrita) |
| Parametros totales | 442.570.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit con group size 128 en capas lineales de encoder (288) y decoder (44); embedding del tokenizador del decoder en 8-bit con group size 64; normas y sesgos en bf16 |
| Idiomas soportados | en, ko, ja, zh, es, de, fr, pt, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion afin de MLX (weight uint32 empaquetado, scales y biases en bf16) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion GPTQ del modelo base CohereLabs/cohere-transcribe-2.0-nano. La model card describe una estructura encoder-decoder: 288 capas lineales y convolucionales en el encoder y 44 capas lineales en el decoder, mas un embedding de tokens del decoder. No se proporciona informacion sobre el numero de capas transformer, la dimension oculta ni el mecanismo de atencion exacto del modelo base.

El proceso de cuantizacion empleo GPTQ con ordenacion por activaciones, calibrado sobre el split `dev` de FLEURS (12 clips por cada uno de los 9 idiomas). Las capas lineales del encoder y del decoder se cuantizaron a 4 bits con group size 128, el embedding del decoder a 8 bits con group size 64, y el resto de tensores (normas, sesgos) se mantuvieron en bf16. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en nueve idiomas: ingles, coreano, japones, chino, espanol, aleman, frances, portugues e italiano.
- Transcripcion de audio de al menos 10 segundos con latencias bajas en hardware Apple (unos 60 ms en backend MLX sobre Apple M5 Ultra).
- Inferencia en CPU pura mediante el backend Go de GoMLX (aproximadamente 0,75 s para 10 s de audio).
- Compatibilidad con implementaciones MLX de la arquitectura Cohere Transcribe 2 mediante `mx.load`, `mx.dequantize` y `mx.quantized_matmul`.
- No se documentan capacidades de tool calling, agentes, vision, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en dispositivos Apple: el modelo puede procesar audio en local con MLX a unos 60 ms por cada 10 segundos de audio, lo que permite transcripcion casi en tiempo real sin enviar datos a la nube.
- Subtitulado de contenido multilingue: al cubrir nueve idiomas, resulta adecuado para generar subtitulos en plataformas que publican video en espanol, ingles, frances, aleman, portugues, italiano, japones, coreano o chino.
- Asistentes de voz en aplicaciones de escritorio macOS: la integracion via MLX o el backend Go de GoMLX permite incorporar dictado por voz en herramientas nativas sin dependencias de servicios externos.
- Procesamiento por lotes en servidores con CPU: el backend `go` de GoMLX mantiene los pesos en 4 bits y permite desplegar transcripcion masiva en cualquier sistema operativo sin GPU, con un rendimiento de aproximadamente 0,75 s por cada 10 s de audio.
- Prototipado e investigacion en ASR: el reducido tamano (251 MB) y la licencia Apache 2.0 facilitan experimentos de evaluacion, comparacion de cuantizaciones y ajuste de pipelines ASR en entornos academicos.
- Aplicaciones de accesibilidad: transcripcion local de conversaciones para personas con dificultades auditivas en dispositivos de gama consumer con Apple Silicon, donde el modelo cabe holgadamente en memoria unificada.
- Preprocesado de datos de audio para pipelines de NLP: conversion de corpus de audio a texto en varios idiomas antes de tareas posteriores de analisis, indexacion o busqueda.

## Benchmarks y rendimiento

La model card proporciona tasas de error de caracteres (CER) sobre FLEURS `test` con 20 enunciados por idioma (180 en total) y decodificacion greedy:

| Idioma | bf16 original | GPTQ 4-bit |
|---|---|---|
| en | 2,65% | 2,70% |
| ko | 2,02% | 1,80% |
| ja | 3,32% | 3,32% |
| zh | 7,95% | 7,35% |
| es | 0,87% | 0,52% |
| de | 1,03% | 1,03% |
| fr | 2,78% | 2,68% |
| pt | 1,15% | 1,38% |
| it | 0,95% | 0,80% |
| todos | 1,93% | 1,85% |

Ademas, 150 de las 180 transcripciones son identicas a las del modelo bf16, la divergencia KL a nivel de token del decoder respecto a bf16 es de 0,0021 y la coincidencia top-1 es del 99,56%. El propio autor advierte que la muestra es pequena y que las diferencias deben interpretarse como ausencia de perdida medible, no como una mejora.

Rendimiento de inferencia declarado (10 s de audio en ingles, Apple M5 Ultra):

| Backend | Pesos 4-bit | Latencia |
|---|---|---|
| mlx (GPU Apple) | mantenidos en 4-bit | ~60 ms |
| mps (GPU Apple) | dequantizados a bf16 al cargar | ~110 ms |
| go (CPU pura, cualquier SO) | mantenidos en 4-bit | ~0,75 s |

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa unos 251 MB en disco; en memoria, el backend MLX mantiene los pesos en 4 bits, mientras que el backend MPS los dequantiza a bf16 (aproximadamente 0,9 GB).
- GPU recomendadas: GPU Apple Silicon (series M1 a M5) mediante MLX o MPS; no se documenta soporte para GPU NVIDIA o AMD en esta ficha.
- Cabe en cualquier GPU consumer con al menos 1 GB de memoria libre, y tambien en CPU sin GPU mediante el backend Go de GoMLX.
- Opciones de despliegue: MLX (`mlx-lm`/`mlx` con `mx.load` y `mx.quantized_matmul`), el port GoMLX de Cohere Transcribe 2, o cualquier implementacion MLX de la arquitectura. Hugging Face `transformers` no puede leer el formato empaquetado directamente; es necesario dequantizar a bf16 primero.
- Latencia y throughput: aproximadamente 60 ms por 10 s de audio en MLX sobre Apple M5 Ultra y 0,75 s en CPU pura con GoMLX; no se proporcionan cifras de throughput para lotes grandes ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ironpark/cohere-transcribe-2.0-nano-gptq-4bit | 442,57 M | no disponible | 9 | Apache 2.0 | safetensors MLX 4-bit |
| CohereLabs/cohere-transcribe-2.0-nano (bf16) | ~450 M | no disponible | 9 | Apache 2.0 | safetensors bf16 |
| Whisper (variantes de OpenAI) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base bf16, del que se diferencia por el tamano (251 MB frente a ~0,9 GB) y por una calidad medida practicamente identica en FLEURS. No se dispone de datos de benchmarks frente a otras familias ASR como Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de calidad se realizo sobre un conjunto muy pequeno (20 enunciados por idioma, 180 en total); las diferencias observadas no deben interpretarse como mejoras reales.
- El formato empaquetado de MLX no es legible directamente por Hugging Face `transformers`; requiere dequantizacion a bf16 o el uso de herramientas MLX/GoMLX.
- Solo se documenta soporte para hardware Apple Silicon (MLX, MPS) y CPU pura via GoMLX; no hay evidencia de funcionamiento en GPU NVIDIA con este checkpoint.
- No se dispone de informacion sobre sesgos del modelo base, riesgo de alucinacion en ASR ni comportamiento en audio con ruido, acentos no estandar o solapamiento de hablantes.
- El chino presenta la peor tasa de error del conjunto (7,35% CER), muy por encima del resto de idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor recuerda que el modelo base es propiedad de Cohere Labs y que este repositorio es una modificacion no oficial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ironpark/cohere-transcribe-2.0-nano-gptq-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio GoMLX: https://github.com/gomlx/gomlx
