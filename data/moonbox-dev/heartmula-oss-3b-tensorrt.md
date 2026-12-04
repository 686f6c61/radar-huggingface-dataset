# moonbox-dev/HeartMuLa-oss-3B-TensorRT

## Resumen

HeartMuLa-oss-3B-TensorRT es una compilación de motores TensorRT del modelo HeartMuLa-oss-3B, un sistema de generación de música y canciones a partir de texto desarrollado por Moonbox y publicado en abierto bajo licencia Apache 2.0. Esta variante no es un modelo nuevo, sino una versión optimizada del modelo base para GPUs NVIDIA de la familia RTX, empaquetada con precisión fp16 y pensada para inferencia de baja latencia sin necesidad de PyTorch en tiempo de ejecución.

El paquete incluye los motores compilados de las distintas etapas de la pipeline (estimadores, decodificadores, códec y cabecera), junto con un runner ligero basado en numpy, TensorRT y Polygraphy. Los motores se compilan como *hardware compatible* (Ampere y posteriores: RTX 30, 40 y 50) y *version compatible* (cualquier TensorRT 10.x desde 10.13), lo que evita recompilar para cada GPU concreta a cambio de una pequeña penalización de velocidad.

Es relevante ahora porque permite ejecutar un generador de canciones de 3B parámetros en GPUs de consumo con un rendimiento medido de aproximadamente 54 segundos para generar 30 segundos de audio, frente a los 60-63 segundos de la build ONNX fp16, y con un pico de memoria de 15,3 GB frente a 11,4 GB de la variante ONNX. La calidad se mantiene muy próxima al modelo de referencia (KL de 0,00014 nats y acuerdo top-1 del 98,7 % frente a la build ONNX fp16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de generacion de audio/musica basada en HeartMuLa-oss-3B (modelo base de 3B parametros); empaquetada como motores TensorRT por etapas (estimadores, decodificadores, codec, cabecera) |
| Parametros totales | 3B (heredados del modelo base HeartMuLa-oss-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (unica precision publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (`.engine`) mas artefactos auxiliares `.npy` y `.json`; runner en Python (`trt_runner.py`, `device_chain.py`) |

## Arquitectura y entrenamiento

Esta ficha describe una compilación de inferencia, no un entrenamiento nuevo. El modelo subyacente, HeartMuLa-oss-3B, es un sistema de generación de música condicionada por texto que produce audio a través de un códec (HeartCodec) y una cadena de etapas de modelado acústico. La pipeline empaquetada en TensorRT se descompone en varios motores: un conjunto de estimadores (5 ficheros `estimator_*.engine`, entre 606 MB y 1,41 GB cada uno), diez decodificadores (`decoder_*.engine`, en torno a 659 MB cada uno salvo el último, de 251 MB), un motor de profundidad (`depth.engine`, 1,45 GB), un motor de cabecera (`head.engine`, 94,8 MB), un motor de códec condicionado (`codec_cond.engine`, 49,3 MB) y artefactos auxiliares (`audio.npy`, `muq.npy`, `decoder_split.json`, `estimator_split.json`).

Los motores se han compilado con precisión fp16 y con compatibilidad de hardware y de versión de TensorRT, lo que implica renunciar a optimizaciones específicas de un modelo de GPU concreto a cambio de portabilidad. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esa información correspondería a la ficha del modelo original HeartMuLa-oss-3B. La innovación técnica destacable de esta variante es el empaquetado de la pipeline completa como motores TensorRT con un runner en numpy que prescinde de PyTorch en producción, reduciendo dependencias y facilitando el despliegue.

## Capacidades

- Generación de música y canciones a partir de descripciones textuales (text-to-music y song generation).
- Generación de audio condicionada por texto con una pipeline de varias etapas (estimadores, decodificadores, códec).
- Inferencia de baja latencia en GPUs NVIDIA RTX de las familias 30, 40 y 50 gracias a los motores TensorRT.
- Ejecución sin PyTorch en tiempo de inferencia: el runner usa numpy, TensorRT y Polygraphy.
- Compatibilidad de versión con TensorRT 10.x desde 10.13, sin necesidad de recompilar motores.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada, modo thinking ni multilingüismo explícito.

## Casos de uso

- Generación de bandas sonoras para vídeo y podcasts: el modelo produce clips de audio a partir de descripciones textuales, y con la build TensorRT se obtienen 30 segundos de canción en aproximadamente 54 segundos en una RTX compatible, lo que encaja en flujos de producción semiautomáticos.
- Prototipado musical rápido: compositores y diseñadores de sonido pueden iterar sobre descripciones textuales para explorar ideas melódicas antes de pasar a un DAW, aprovechando la baja latencia de los motores fp16.
- Creación de contenido para redes sociales: generación de jingles cortos o fragmentos musicales personalizados bajo demanda, con despliegue en estaciones de trabajo con GPU RTX 30/40/50.
- Investigación en generación de audio: el paquete incluye artefactos y scripts que permiten reproducir la pipeline completa y comparar contra la build ONNX de referencia, útil para estudios de fidelidad y rendimiento.
- Integración en herramientas de autoría musical: el runner ligero basado en numpy y TensorRT facilita incrustar la generación en aplicaciones de escritorio o servicios sin arrastrar el stack de PyTorch.
- Evaluación de despliegue en GPUs de consumo: sirve como referencia para medir latencia, memoria y calidad de un modelo de audio de 3B parámetros en hardware asequible, con cifras publicadas de pico de memoria (15,3 GB) y tiempo por clip.
- Pruebas de compatibilidad de TensorRT: al ser *version compatible* desde 10.13, resulta útil para validar pipelines de inferencia en entornos con distintas versiones del runtime sin recompilar.

## Benchmarks y rendimiento

La model card publica métricas comparativas de la build TensorRT fp16 frente a la build ONNX fp16 y frente a una ejecución de referencia en CPU float32. No se han publicado resultados de benchmarks estándar de generación musical (tipo MMLU, HumanEval o GSM8K, que no aplican a este dominio) en la información disponible.

| Metrica | Resultado |
|---|---|
| Divergencia KL frente a ONNX fp16 | 0,00014 nats (p95 0,00029) |
| Acuerdo top-1 frente a ONNX fp16 | 98,7 % (codebook 0: 99,0 %) |
| Calidad de codec (frente a CPU float32) | 37,3 dB (la build ONNX fp16: 32,8 dB) |
| Tiempo de generacion de 30 s de cancion | 53,9-54,4 s (ONNX: 59,9-63,0 s) |
| Pico de memoria | 15,3 GB (ONNX: 11,4 GB) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,3 GB de pico según la benchmark publicada para la build fp16.
- GPU recomendadas: NVIDIA RTX 30, 40 y 50 series (Ampere y posteriores). Los motores son *hardware compatible*, por lo que no requieren recompilación por modelo de GPU.
- Cabe en GPU de consumo: sí, siempre que se disponga de al menos 16 GB de VRAM (por ejemplo, RTX 4080, 4090, 5080/5090 y variantes con 16 GB o más). En GPUs con 12 GB o menos no cabría con el pico medido.
- Opciones de despliegue: TensorRT 10.x (desde 10.13) con el runtime lean, Polygraphy y numpy. Instalación indicada por el autor: `pip install "tensorrt-cu12>=10.13,<11" "tensorrt-lean-cu12>=10.13,<11" polygraphy numpy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline de audio.
- Latencia y throughput estimados: 30 segundos de audio generados en 53,9-54,4 segundos en la build fp16, es decir, aproximadamente 0,55x tiempo real en el hardware de referencia del autor (no especificado en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HeartMuLa-oss-3B-TensorRT (este) | 3B | no disponible | Apache 2.0 | Motores TensorRT fp16 | Optimizado para RTX 30/40/50; 30 s de audio en ~54 s; pico 15,3 GB |
| HeartMuLa-oss-3B (base) | 3B | no disponible | Apache 2.0 | Pesos del modelo base (no detallado en la informacion disponible) | Modelo de referencia; esta build es una cuantizacion/compilacion del mismo |
| Build ONNX fp16 de referencia | 3B | no disponible | Apache 2.0 (presumible, no confirmado) | ONNX fp16 | 30 s de audio en 59,9-63,0 s; pico 11,4 GB; calidad de codec 32,8 dB |

No se dispone de información sobre otros modelos comparables de generación musical en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de generación musical, podría reflejar sesgos estilísticos o culturales del dataset de entrenamiento del modelo base.
- Riesgo de alucinación: no aplica en el sentido textual, pero la generación puede producir audio incoherente o de baja calidad ante descripciones ambiguas o fuera de distribución.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en esta ficha; conviene consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base HeartMuLa-oss-3B y de los artefactos auxiliares.
- Caveat de producción: los motores son *hardware compatible* y *version compatible*, lo que implica una pequeña pérdida de velocidad frente a motores compilados para una GPU concreta; además, el pico de 15,3 GB limita el despliegue a GPUs con 16 GB o más.
- Solo se publica precisión fp16; no hay variantes int8 o fp8 en este repositorio, lo que puede ser limitante en GPUs con menos VRAM.
- El runner requiere TensorRT 10.13 o superior; versiones anteriores no son compatibles.
- La fecha de creación del repositorio (2026-12-04) y el arXiv referenciado (2601.10547) no han podido verificarse en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/HeartMuLa-oss-3B-TensorRT
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Paper referenciado en los tags: arXiv:2601.10547 (no verificado en la información disponible)
- Ficheros destacados: `fp16/audio.npy`, `fp16/trt_runner.py`, `fp16/device_chain.py`, `fp16/decoder_split.json`, `fp16/estimator_split.json`
