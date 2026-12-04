# moonbox-dev/MOSS-Transcribe-Diarize-TensorRT

## Resumen

MOSS-Transcribe-Diarize-TensorRT es una compilación en motores TensorRT del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize 0.9B, publicada por moonbox-dev. El modelo base es un transcriptor de audio de formato largo desarrollado por OpenMOSS que combina reconocimiento automático del habla (ASR) con diarización de hablantes y marcas de tiempo por segmento, en chino e inglés, sobre entrada mono a 16 kHz. Esta versión no es un modelo nuevo, sino una reimplementación del pipeline ONNX original ejecutando cada grafo como un engine TensorRT de precisión fp16.

La relevancia de esta ficha está en el empaquetado: los engines se construyen con compatibilidad de hardware (Ampere y posteriores, es decir, RTX serie 30, 40 y 50) y compatibilidad de versión (cualquier TensorRT 10.x desde 10.13 mediante su runtime ligero), de modo que no hace falta recompilar para cada GPU. El runner es una pieza pequeña de numpy más Polygraphy, sin PyTorch, lo que reduce el peso del despliegue y las dependencias en producción.

El repositorio ocupa 2,7 GB e incluye el encoder de audio, cuatro decoders, un módulo de embeddings, el tokenizador y los scripts del pipeline. La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de datos de benchmarks generales (MMLU, HumanEval) porque la tarea del modelo es exclusivamente de voz; los únicos números publicados son métricas de ASR y diarización descritas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ASR con encoder de audio tipo Whisper-medium, fusión de frames 4x, adaptador VQ y decodificador autorregresivo dividido en cuatro engines |
| Parametros totales | 0.9B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s procesadas en lotes de 1 a 4; longitud de texto no disponible |
| Tipos de cuantizacion | fp16 (única precisión publicada en este repo) |
| Idiomas soportados | Chino e inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (`.engine`), más `tokenizer.json`, `mel_filters.npy` y scripts Python |

## Arquitectura y entrenamiento

El pipeline replica el del modelo base: las características mel se calculan en ventanas de 30 s y se pasan al `audio_encoder.engine`, que integra el encoder de Whisper-medium, una fusión de frames 4x y un adaptador VQ, y devuelve una secuencia de 375 posiciones con dimensión 1024. Sobre esas representaciones se construye un prompt en numpy que incluye los embeddings de audio y sus marcas de tiempo; la decodificación codiciosa de segmentos con formato `[start][Sxx]texto[end]` se ejecuta en los cuatro engines del decodificador, con la caché de clave/valor en GPU.

El modelo base fue entrenado por OpenMOSS; esta publicación no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable aquí es de despliegue, no de entrenamiento: motores con compatibilidad de hardware y versión que evitan recompilaciones por GPU, un runner mínimo basado en numpy y Polygraphy sin PyTorch, y una división del decodificador en cuatro engines que facilita la gestión de memoria. La model card cita el paper arXiv:2601.01554 como referencia del modelo base.

## Capacidades

- Reconocimiento automático del habla en formato largo sobre audio mono a 16 kHz.
- Diarización de hablantes: identifica quién habla en cada turno mediante etiquetas `[Sxx]`.
- Marcas de tiempo por segmento en el texto de salida (inicio y fin de cada intervención).
- Transcripción multilingüe limitada a chino e inglés según la model card.
- Procesamiento por ventanas de 30 s con lotes de 1 a 4, adecuado para reuniones y grabaciones extensas.
- Salida en texto estructurado parseable mediante la función `segments()` del pipeline.
- No se documenta soporte de tool calling, agentes, visión ni audio en streaming.

## Casos de uso

- Transcripción de reuniones con actas por hablante: el pipeline devuelve segmentos con inicio, fin, hablante y texto, lo que permite generar actas atribuidas directamente sin postprocesado de diarización.
- Subtitulado de vídeo con marcas de tiempo: las marcas por segmento se pueden convertir en ficheros SRT o VTT para plataformas de formación o medios.
- Análisis de atención al cliente: transcribir llamadas grabadas en chino o inglés y separar agente y cliente para métricas de tiempos de habla y cumplimiento de guiones.
- Investigación cualitativa: transcripción de entrevistas semiestructuradas con atribución de turnos, útil en estudios con múltiples participantes.
- Indexación y búsqueda de archivos de audio corporativos: generar transcripciones con timestamps para motores de búsqueda internos y recuperación por fragmento.
- Despliegue en estaciones RTX: al ser engines compatibles con Ampere y posteriores y no requerir PyTorch, encaja en equipos con RTX serie 30, 40 o 50 para procesamiento local sin nube.
- Pipelines de accesibilidad: generación de transcripciones en directo o diferido para contenido en chino e inglés con identificación de interlocutores.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas internas del build fp16 frente al build ONNX fp16 de referencia. No hay resultados de benchmarks generales de LLM.

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER | 2.10 % | 2.06 % |
| CER | 2.04 % | 2.04 % |
| Transcripciones idénticas | 397 de 400 | referencia |
| CER idénticas | 199 de 200 | referencia |
| Turnos de hablante correctos en diálogos | 37 de 37 | no disponible |
| RTF (real-time factor) | 0.076 | 0.125 |

El RTF de 0.076 implica procesar aproximadamente 13 segundos de audio por segundo de cómputo, frente a 8 segundos por segundo en la versión ONNX, es decir, alrededor de un 64 % más rápido en la métrica indicada. La ligera pérdida de WER (0.04 puntos) es coherente con la cuantización fp16.

## Requisitos de hardware

- GPU: Ampere o posterior, es decir, RTX serie 30, 40 y 50; también A100, H100 y L40S por compatibilidad de arquitectura, aunque la model card menciona específicamente RTX.
- VRAM estimada: no publicada; el conjunto de engines suma aproximadamente 2,3 GB en disco (encoder 710,5 MB, cuatro decoders entre 350 y 458 MB, embed 355,5 MB), por lo que la inferencia debería caber holgadamente en GPUs consumer con 8 GB o más, aunque el dato exacto no está disponible.
- Cabe en GPU consumer: sí, en RTX serie 30 y posteriores según la model card.
- Dependencias: `tensorrt-cu12>=10.13,<11` o `tensorrt-lean-cu12>=10.13,<11`, `polygraphy`, `numpy`, `tokenizers` y `soundfile`.
- Opciones de despliegue: el runner propio `trt_runner.py` y `pipeline_trt.py`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0.076 en el build fp16 según la model card; no se publican cifras absolutas de latencia por minuto de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Diarizacion | Licencia | Formato |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-TensorRT (esta ficha) | 0.9B | Chino, inglés | Sí, con timestamps | Apache 2.0 | TensorRT fp16 |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | 0.9B | Chino, inglés | Sí, con timestamps | Apache 2.0 | ONNX / PyTorch (según repo base) |
| Whisper large-v3 | 1.55B | Multilingüe amplio | No nativa | MIT | safetensors, GGUF, etc. |
| Whisper medium | 769M | Multilingüe amplio | No nativa | MIT | safetensors, GGUF, etc. |

La ventaja frente a Whisper es la diarización y los timestamps integrados en una sola pasada, además del rendimiento en RTX mediante TensorRT. La desventaja es la cobertura de idiomas, limitada a chino e inglés, y la dependencia de TensorRT 10.13 o superior. No se dispone de comparativas de WER frente a Whisper en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre chino e inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización fp16 introduce una pérdida pequeña pero medible de WER (2.10 % frente a 2.06 % en ONNX) y un 0,75 % de transcripciones no idénticas.
- Requiere GPU Ampere o posterior y TensorRT 10.13 o superior; no funciona en GPUs más antiguas ni en CPU.
- No se han publicado evaluaciones de sesgos, robustez ante ruido, acentos o solapamiento de hablantes.
- La diarización se limita a los turnos detectados en la ventana procesada; en conversaciones con hablantes que se pisan, la precisión puede degradarse, aunque no hay datos públicos al respecto.
- Riesgo de alucinación en pasajes con silencio, ruido o audio musical no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de Whisper-medium utilizados en el encoder.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del build.
- El pipeline asume entrada mono a 16 kHz; otras frecuencias o canales requieren remuestreo previo.

## Enlaces

- Repositorio TensorRT: https://huggingface.co/moonbox-dev/MOSS-Transcribe-Diarize-TensorRT
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Paper citado en la model card: arXiv:2601.01554
