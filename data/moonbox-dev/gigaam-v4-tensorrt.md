# moonbox-dev/GigaAM-v4-TensorRT

## Resumen

GigaAM-v4-TensorRT es una compilación de los motores TensorRT del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por Sber (ai-sage) y portado a TensorRT por moonbox-dev para GPUs NVIDIA de la familia RTX. El modelo base es un reconocedor de voz de 238 millones de parámetros con arquitectura Zapformer y decodificación RNN-T, entrenado para ruso e inglés, que produce dos salidas: una con texto formateado (puntuación y mayúsculas, cabeza "e2e") y otra con texto plano en minúsculas (cabeza "raw").

El problema que resuelve esta variante es el de la latencia en producción: el modelo original se distribuye en ONNX, y esta compilación lo convierte en dos motores TensorRT (encoder y decodificador greedy RNN-T) que reducen el factor de tiempo real de 0,012 a 0,0047 sobre una RTX 3080 Laptop, manteniendo exactamente el mismo WER y transcripciones idénticas en las 700 muestras de evaluación. Los motores se construyen como "hardware compatible" (Ampere y posteriores: RTX 30, 40 y 50) y "version compatible" (cualquier TensorRT 10.x desde 10.13), de modo que no requieren recompilación por GPU ni por versión del runtime.

La entrada es audio mono a 16 kHz, con ventanas de 1 a 30 segundos por fragmento (100 a 3.000 frames de log-mel con salto de 10 ms). La licencia es MIT y el repositorio ocupa 1,1 GB, dominado por el motor del encoder (1,04 GB). Es relevante ahora porque ofrece una vía de despliegue de ASR de baja latencia sin PyTorch, usando solo TensorRT, Polygraphy y numpy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer con decodificación RNN-T (dos cabezas de salida: e2e y raw) |
| Parámetros totales | 238 M (modelo base GigaAM-v4) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 1 a 30 s (100 a 3.000 frames log-mel, salto de 10 ms) |
| Tipos de cuantización | fp16 (pesos del encoder almacenados en fp16 y leídos como fp32; matemática efectiva fp32 sin TF32). No hay int8 en esta compilación; el autor remite al build ONNX int4 para archivos más pequeños |
| Idiomas soportados | ruso e inglés |
| Licencia | MIT |
| Formato de pesos | motores TensorRT (`.engine`) más tokenizadores SentencePiece (`.model`), filtros mel (`.npy`) y scripts Python; no incluye safetensors ni GGUF |
| Entrada de audio | mono, 16 kHz (otras frecuencias se remuestrean con soxr) |
| Compatibilidad de hardware | Ampere y posteriores (RTX 30, 40 y 50) |
| Compatibilidad de runtime | TensorRT 10.x desde 10.13 (tensorrt-cu12 o tensorrt-lean-cu12) |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un reconocedor de voz de 238 M de parámetros con arquitectura Zapformer (variante de conformer orientada a ASR) y decodificación RNN-T. La compilación TensorRT reproduce el pipeline del build ONNX del autor: extracción de características log-mel en numpy, ejecución de dos grafos como motores y decodificación SentencePiece también en numpy. El motor `encoder.engine` recibe `audio_signal` [1, 64, T] y `length` [1] y devuelve `encoded_len` [1] y `head_outputs` [2, 1, T/4, 320] (la proyección del encoder de cada cabeza, e2e primero). El motor `advance.engine` implementa la decodificación greedy RNN-T de ambas cabezas con un bucle dentro del grafo (como máximo 10 símbolos por frame): recibe `projected` [2, 1, T', 320] y `lengths` [1] y devuelve `tokens` [steps, 2, 1] con -1 donde una fila ha terminado.

Los motores fp16 se construyeron a partir del build ONNX fp16, cuyos pesos del encoder están almacenados en fp16 y se leen como fp32; los casts se pliegan en pesos fp32, por lo que la matemática de los motores es fp32 como la del build ONNX, también sin TF32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la compatibilidad doble (hardware y versión) de los motores, que evita recompilaciones a costa de una pequeña pérdida de velocidad frente a un motor compilado para una GPU concreta.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio mono a 16 kHz, en ruso e inglés.
- Dos cabezas de salida: "e2e" genera texto formateado con puntuación y mayúsculas; "raw" genera texto plano en minúsculas.
- Procesamiento de fragmentos de audio de 1 a 30 segundos por invocación; las grabaciones más largas deben dividirse antes.
- Decodificación greedy RNN-T integrada en el propio motor `advance.engine`, con hasta 10 símbolos por frame.
- Remuestreo automático de audio a frecuencias distintas de 16 kHz mediante soxr.
- Ejecución sin PyTorch: solo TensorRT, Polygraphy, numpy y SentencePiece.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento; es un modelo puramente de transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa fragmentos de hasta 30 segundos con la cabeza e2e, que añade puntuación y mayúsculas, lo que reduce el postprocesado necesario para actas y resúmenes.
- Subtitulado y transcripción de contenido audiovisual en ruso e inglés: la cabeza raw en minúsculas es adecuada para generar subtítulos que luego se formatean o alinean con marcas de tiempo.
- Dictado por voz en aplicaciones de escritorio: el factor de tiempo real de 0,0047 sobre una RTX 3080 Laptop permite transcripción prácticamente instantánea de clips cortos, apta para interfaces interactivas.
- Atención al cliente con voz: integrado en un pipeline de telefonía o VoIP, transcribe las intervenciones del usuario para que un sistema posterior las analice; la ventana de 30 segundos cubre turnos de conversación típicos.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones divididas en segmentos de 1 a 30 segundos para construir índices de texto searchables.
- Despliegue en estaciones de trabajo con GPU consumer: al requerir solo TensorRT 10.13 o superior y caber en GPUs RTX 30/40/50, permite montar servicios de ASR locales sin infraestructura de centro de datos ni dependencia de PyTorch.
- Evaluación y prototipado de ASR en investigación: los scripts `trt_runner.py` y `pipeline_trt.py` permiten reproducir el pipeline completo en numpy y comparar contra el build ONNX con las mismas 700 muestras de referencia.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el conjunto de evaluación del laboratorio: 400 clips de LibriSpeech test-clean (inglés) y 300 clips de FLEURS ru_ru test (ruso), decodificación greedy con la cabeza e2e sobre una RTX 3080 Laptop GPU.

| Métrica | ONNX fp16 (CUDA) | TensorRT fp16 |
|---|---|---|
| WER inglés | 2,19 % | 2,19 % |
| WER ruso | 3,84 % | 3,84 % |
| Transcripciones idénticas al build ONNX | - | 700 de 700 |
| Factor de tiempo real (pipeline completo) | 0,012 | 0,0047 |

El criterio de aceptación fijado antes de la primera ejecución era un WER como máximo 1 punto por encima del build ONNX en cada idioma; el resultado lo iguala exactamente. El factor de tiempo real incluye extracción de características y decodificación. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB y el motor del encoder 1,04 GB; se recomienda al menos 2-3 GB de VRAM libre para cargar los motores y operar con margen, aunque el autor no publica una cifra exacta.
- GPU compatibles: Ampere y posteriores, es decir, RTX 30, 40 y 50 series, además de las GPU de centro de datos de esas generaciones (A100, H100) por compatibilidad de arquitectura.
- Cabe en GPU consumer: sí, en cualquier RTX 30-series o superior; el benchmark se ejecutó en una RTX 3080 Laptop.
- Opciones de despliegue: TensorRT 10.13 o superior mediante `tensorrt-cu12` o `tensorrt-lean-cu12`, más Polygraphy, numpy, SentencePiece, soundfile y soxr. No se soportan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: factor de tiempo real de 0,0047 en el pipeline completo sobre RTX 3080 Laptop, es decir, aproximadamente 213 veces más rápido que el tiempo real en esa configuración.
- Los motores son compatibles a nivel de versión y hardware, por lo que no requieren recompilación al cambiar de GPU Ampere o posterior ni al actualizar dentro de TensorRT 10.x.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | RTF / notas |
|---|---|---|---|---|---|
| GigaAM-v4-TensorRT (esta ficha) | 238 M | ruso, inglés | motores TensorRT | MIT | 0,0047 (RTX 3080 Laptop) |
| GigaAM-v4 ONNX fp16 (ai-sage) | 238 M | ruso, inglés | ONNX | MIT | 0,012 (RTX 3080 Laptop) |
| Whisper (variantes pequeñas/medianas, OpenAI) | no disponible en la información | multilingüe | safetensors, GGUF, etc. | MIT | no disponible en la información |

La comparación directa más fiable es contra el build ONNX del mismo modelo base: misma precisión (WER idéntico y 700 de 700 transcripciones iguales) y una mejora de aproximadamente 2,5 veces en el factor de tiempo real. Frente a Whisper no se dispone de datos de rendimiento en la información proporcionada, por lo que no se establece comparación numérica.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no hay soporte multilingüe adicional documentado.
- La ventana de entrada está limitada a 30 segundos (3.000 frames); las grabaciones más largas deben dividirse manualmente antes de la inferencia.
- No incluye cuantización int8 en esta compilación; para reducir tamaño hay que recurrir al build ONNX int4 del autor original.
- Los motores están compilados para Ampere y posteriores; GPUs anteriores (Turing, Volta) no están soportadas.
- Requiere TensorRT 10.13 o superior; versiones anteriores del runtime no son compatibles.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes; el WER de referencia es de 2,19 % en inglés limpio y 3,84 % en ruso, y será peor en condiciones reales.
- No se dispone de información sobre sesgos demográficos o acústicos específicos en la documentación proporcionada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base ai-sage/GigaAM-v4, del que este repositorio es una cuantización.
- Al ser una conversión de un tercero (moonbox-dev) y no del autor original, la responsabilidad de validación en producción recae en quien lo despliega; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/GigaAM-v4-TensorRT
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Licencia del build fp16: https://huggingface.co/moonbox-dev/GigaAM-v4-TensorRT/blob/main/fp16/LICENSE
- Motor del encoder: https://huggingface.co/moonbox-dev/GigaAM-v4-TensorRT/blob/main/fp16/encoder.engine
- Motor del decodificador: https://huggingface.co/moonbox-dev/GigaAM-v4-TensorRT/blob/main/fp16/advance.engine
- Script del pipeline: https://huggingface.co/moonbox-dev/GigaAM-v4-TensorRT/blob/main/fp16/pipeline_trt.py
- Runner de TensorRT: https://huggingface.co/moonbox-dev/GigaAM-v4-TensorRT/blob/main/fp16/trt_runner.py
