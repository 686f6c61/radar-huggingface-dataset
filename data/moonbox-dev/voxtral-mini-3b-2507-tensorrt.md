# moonbox-dev/Voxtral-Mini-3B-2507-TensorRT

## Resumen

Voxtral Mini 3B TensorRT es una compilación a motores TensorRT del modelo de reconocimiento automático del habla Voxtral Mini 3B de Mistral AI, publicada por moonbox-dev para GPUs NVIDIA RTX. El modelo original combina un codificador de audio con un decodificador de lenguaje de 3B parámetros de la familia Mistral, lo que le permite transcribir audio multilingüe y, además, realizar tareas de comprensión semántica sobre el audio (resumen, pregunta-respuesta sobre contenido hablado). Esta versión concreta no es un modelo nuevo, sino una reempaquetado de pesos en formato TensorRT que elimina la dependencia de PyTorch en tiempo de inferencia.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de baja latencia en hardware de consumo (RTX 30, 40 y 50) sin necesidad de recompilar motores por GPU. El repositorio incluye un codificador de audio, un motor de embeddings, un decodificador fragmentado en once partes y utilidades en NumPy/Polygraphy, con un tamaño total de 10,4 GB. La licencia Apache 2.0 del modelo base se mantiene.

Al tratarse de una cuantización/compilación y no de un modelo entrenado desde cero, las capacidades lingüísticas y de razonamiento son las del Voxtral Mini 3B original; los datos de entrenamiento y composición del dataset no se detallan en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (codificador de audio + decodificador de lenguaje Mistral de 3B), compilado a TensorRT |
| Parámetros totales | 3B (según denominación del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (única precisión publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorRT engine (`.engine`), más ficheros auxiliares JSON, NPY y scripts Python |

## Arquitectura y entrenamiento

El modelo base Voxtral Mini 3B sigue una arquitectura de dos torres: un codificador de audio que transforma la señal en representaciones acústicas y un decodificador de lenguaje tipo Mistral de 3B parámetros que genera la transcripción o la respuesta textual. En esta publicación, el codificador se compila como `audio_encoder.engine` (1,43 GB) y el decodificador se fragmenta en once motores (`decoder_0` a `decoder_10`, en torno a 728-850 MB cada uno), junto con un motor de embeddings (`embed.engine`, 849,7 MB). La separación en múltiples motores permite gestionar la memoria y el grafo de forma modular.

Los motores se construyen con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13 mediante el runtime ligero), lo que implica una ligera pérdida de velocidad frente a un motor optimizado para una GPU concreta, pero evita recompilaciones. La inferencia se ejecuta con TensorRT más Polygraphy y NumPy, sin PyTorch. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe, según la etiqueta `multilingual` del repositorio.
- Transcripción de audio a texto con el codificador de audio y el decodificador Mistral.
- Comprensión semántica del audio: al ser un modelo audio-texto, puede responder preguntas o resumir contenido hablado (capacidad heredada del modelo base, no verificada en esta compilación).
- Ejecución sin PyTorch: el runner `trt_runner.py` usa TensorRT, Polygraphy y NumPy.
- Compatibilidad con GPUs Ampere y posteriores (RTX 30, 40 y 50) y con TensorRT 10.x desde 10.13.
- Tokenizador Tekken incluido (`tekken.json`, 14,9 MB).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el motor fp16 del codificador (1,43 GB) y el decodificador fragmentado permiten ejecutar ASR en una RTX de consumo sin depender de la nube, con un RTF de 0,114 medido en el benchmark del autor.
- Subtitulado de vídeo y audio en tiempo casi real: un RTF de 0,114 implica procesar aproximadamente 8,8 segundos de audio por segundo de cómputo, adecuado para pipelines de subtitulado por lotes.
- Asistentes de voz embebidos en estaciones de trabajo: la ausencia de PyTorch en el runtime reduce el peso del stack y facilita el despliegue en entornos con dependencias mínimas.
- Procesamiento por lotes de archivos de audio en servidores con RTX: la compatibilidad de hardware y versión evita recompilar motores al cambiar de GPU dentro de la familia Ampere o superior.
- Investigación en ASR multilingüe: permite comparar el rendimiento del modelo original frente a la compilación TensorRT con las mismas entradas, usando `pipeline.py` y `pipeline_trt.py`.
- Prototipos de comprensión de audio (resumen o Q&A sobre grabaciones): el decodificador Mistral de 3B puede generar texto a partir de las representaciones acústicas, aunque esta capacidad debe validarse con el pipeline incluido.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al benchmark del autor para el motor fp16:

| Métrica | Voxtral Mini 3B TensorRT (fp16) | ONNX fp16 (referencia del autor) | Original |
|---|---|---|---|
| WER | 1,74 % | 1,73 % | 1,77 % |
| RTF | 0,114 | 0,12 | no disponible |
| Pico de memoria | 12,0 GB | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GB de pico en la configuración fp16 según el benchmark del autor.
- GPU recomendadas: NVIDIA RTX 30, 40 y 50 (Ampere y posteriores); el motor es compatible a nivel de hardware y versión de TensorRT 10.x desde 10.13.
- Cabe en GPU de consumo: sí, siempre que dispongan de al menos 12 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, RTX 50 series).
- Opciones de despliegue: runtime TensorRT (`tensorrt-cu12>=10.13,<11` y `tensorrt-lean-cu12>=10.13,<11`), Polygraphy y NumPy; scripts `trt_runner.py`, `pipeline.py`, `pipeline_trt.py`, `trt_llm.py` y `ortllm.py`.
- Latencia y throughput: RTF de 0,114 en el benchmark del autor, lo que equivale a unas 8,8 veces la velocidad en tiempo real sobre el hardware de la prueba (no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Voxtral Mini 3B TensorRT (esta ficha) | 3B | no disponible | Apache 2.0 | TensorRT engine | Compilación fp16 para RTX; WER 1,74 %, RTF 0,114 |
| Voxtral Mini 3B (mistralai) | 3B | no disponible | Apache 2.0 | safetensors (PyTorch) | Modelo base original; WER 1,77 % según el autor |
| Compilación ONNX fp16 (referencia del autor) | 3B | no disponible | Apache 2.0 | ONNX | WER 1,73 %, RTF 0,12 |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica precisión fp16; no hay variantes int8 ni int4 en este repositorio.
- Los motores son compatibles con Ampere y posteriores; GPUs anteriores (Turing, Pascal) no están soportadas.
- Requiere TensorRT 10.x desde 10.13 y el runtime ligero; versiones anteriores no son compatibles.
- El pico de memoria de 12,0 GB limita su uso en GPUs con menos VRAM.
- El WER y el RTF proceden del benchmark del propio autor; no hay validación independiente en la información disponible.
- No se detallan los idiomas soportados ni el comportamiento en dominios con ruido o acentos.
- Riesgo de alucinación inherente al decodificador de lenguaje del modelo base, especialmente en audio ambiguo o de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de TensorRT.
- Al ser una compilación y no un modelo entrenado, no se documentan sesgos específicos; se heredan los del Voxtral Mini 3B original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Voxtral-Mini-3B-2507-TensorRT
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Paper referenciado (arXiv:2507.13264): https://arxiv.org/abs/2507.13264
