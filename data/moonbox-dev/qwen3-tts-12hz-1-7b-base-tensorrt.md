# moonbox-dev/Qwen3-TTS-12Hz-1.7B-Base-TensorRT

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-TensorRT es una compilación de motores TensorRT del modelo de síntesis de voz Qwen3-TTS 1.7B, publicada por el usuario moonbox-dev. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetización del modelo base de Qwen (Qwen/Qwen3-TTS-12Hz-1.7B-Base) en formato TensorRT para GPUs NVIDIA. El objetivo es acelerar la inferencia de texto a voz (TTS) en hardware de consumo, eliminando la dependencia de PyTorch en tiempo de ejecución.

El repositorio incluye motores compilados en precisión fp16 para cada componente del pipeline: codificador de texto, predictor de códigos acústicos, códec (encoder, decoder y embedding), codificador de hablante y decodificadores divididos en seis segmentos. Los motores se han construido con compatibilidad de hardware (Ampere y posteriores: RTX 30, 40 y 50) y de versión (TensorRT 10.x desde 10.13), de modo que no requieren recompilación por GPU concreta.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de TTS de 1.700 millones de parámetros con clonación de voz y soporte multilingüe sobre GPUs de consumo, con un tiempo real factor (RTF) de 0,86 en fp16, frente a 1,57-1,63 de la build ONNX equivalente. El repositorio ocupa 5,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS basado en transformer (modelo base Qwen3-TTS 12Hz), compilado a motores TensorRT; incluye codificador de texto, predictor de codigos, codec neural y codificador de hablante |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (unica precision publicada) |
| Idiomas soportados | no disponible (la model card etiqueta "multilingual" sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (.engine) + config.json, tokenizer.json y scripts Python auxiliares |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-Base es un sistema de texto a voz de Qwen que opera con una representacion acustica a 12 Hz (12 frames por segundo de audio). La arquitectura completa del pipeline incluye un codificador de texto, un predictor de codigos acusticos (code_predictor), un codec neural con encoder, decoder y embedding, y un codificador de hablante para clonacion de voz. Esta compilacion TensorRT reproduce ese pipeline en motores separados: text_embed.engine, cp_embed.engine, code_predictor.engine, codec_embed.engine, codec_encoder.engine, codec_decoder.engine, speaker_encoder.engine y seis decodificadores (decoder_0 a decoder_5) que reparten la carga del decodificador principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es la compilacion hardware-compatible y version-compatible: los motores funcionan en cualquier GPU Ampere o superior con TensorRT 10.13 o posterior mediante el runtime lean, sin recompilacion por dispositivo, a costa de una ligera perdida de velocidad frente a un motor optimizado para una GPU concreta. El runner trt_runner.py usa NumPy y Polygraphy, sin PyTorch.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada.
- Clonacion de voz mediante codificador de hablante (speaker_encoder.engine) y base mel de hablante.
- Soporte multilingue segun la etiqueta de la model card (idiomas concretos no disponibles).
- Inferencia acelerada en GPUs NVIDIA Ampere y posteriores (RTX 30, 40 y 50) con TensorRT 10.13+.
- Ejecucion sin PyTorch en tiempo de inferencia (solo TensorRT, Polygraphy y NumPy).
- Pipeline dividido en etapas (codificador de texto, predictor de codigos, codec, decodificadores) que permite ejecucion encadenada en dispositivo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz en produccion sobre GPUs de consumo: el motor fp16 alcanza un RTF de 0,86, lo que permite generar audio mas rapido que tiempo real en tarjetas RTX 30/40/50, adecuado para servicios de locucion automatizada.
- Clonacion de voz para asistentes personalizados: el codificador de hablante incluido permite generar voces a partir de muestras de referencia, util en aplicaciones de accesibilidad y avatares.
- Generacion de audiolibros y contenido largo: el pipeline por etapas y el codec a 12 Hz facilitan la sintesis de pasajes extensos con una latencia controlada.
- Integracion en pipelines sin PyTorch: al ejecutarse con TensorRT y Polygraphy, encaja en entornos de inferencia ligeros donde no se desea desplegar el stack completo de PyTorch.
- Doblaje y localizacion multilingue: la etiqueta multilingue del modelo base permite generar voces en varios idiomas, aunque los idiomas concretos no estan detallados.
- Prototipado rapido en investigacion de TTS: los motores precompilados y los scripts incluidos (pipeline.py, pipeline_trt.py, device_chain.py) permiten evaluar el modelo sin compilar manualmente.
- Generacion de voz para videojuegos y narracion interactiva: el RTF inferior a 1 y la compatibilidad con GPUs de consumo lo hacen viable en estaciones de trabajo modestas.

## Benchmarks y rendimiento

Los datos de benchmark publicados en la model card comparan la build TensorRT fp16 con la build ONNX fp16 del mismo modelo base:

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER | 0,0 % | 0,6 % |
| CER | 0,0 % | 0,0 % |
| Similitud (voz) | 0,952 / 0,942 | 0,961 / 0,951 |
| DNSMOS | 3,03 / 2,82 | 3,12 / 2,98 |
| RTF | 0,86 | 1,57-1,63 |
| Tamano en disco | 5,1 GB | 4,4 GB |

La build TensorRT mejora el RTF (0,86 frente a 1,57-1,63) y reduce el WER, a costa de una ligera bajada en similitud de voz y DNSMOS y de un mayor tamano en disco. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 5,1 GB en disco y los motores fp16 suman aproximadamente 5 GB, por lo que se estima un consumo de VRAM en el rango de 5-7 GB segun el tamano de lote y la longitud del audio.
- GPU recomendadas: NVIDIA Ampere o posterior, es decir, RTX 30, 40 y 50 series; tambien A100 y H100 por cumplir el requisito de arquitectura.
- Cabe en GPU de consumo: si, en tarjetas RTX 30/40/50 con al menos 8 GB de VRAM.
- Opciones de despliegue: TensorRT 10.13+ con runtime lean (`tensorrt-cu12`, `tensorrt-lean-cu12`), Polygraphy y NumPy; los scripts incluidos (trt_runner.py, pipeline_trt.py) gestionan la ejecucion.
- Latencia y throughput: RTF de 0,86 en la build fp16, lo que implica generar audio un 14 % mas rapido que tiempo real en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-TensorRT (este) | 1,7 B | no disponible | 0,86 | Apache 2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base (ONNX fp16) | 1,7 B | no disponible | 1,57-1,63 | Apache 2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base (original) | 1,7 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se publica la precision fp16; no hay versiones int8 ni fp32 en el repositorio.
- Los motores estan compilados para GPUs Ampere y posteriores; no funcionan en arquitecturas anteriores (Turing, Pascal).
- Requiere TensorRT 10.13 o superior; versiones anteriores no son compatibles.
- La similitud de voz y el DNSMOS son ligeramente inferiores a la build ONNX (0,952/0,942 frente a 0,961/0,951 y 3,03/2,82 frente a 3,12/2,98).
- El repositorio ocupa 5,1 GB, mas que la build ONNX (4,4 GB).
- No se detallan los idiomas soportados ni la longitud de contexto.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un modelo TTS, el riesgo se traslada a la fidelidad de la sintesis y a posibles sesgos en las voces clonadas.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen3-TTS.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Qwen3-TTS-12Hz-1.7B-Base-TensorRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Paper de referencia (arxiv:2601.15621): https://arxiv.org/abs/2601.15621
