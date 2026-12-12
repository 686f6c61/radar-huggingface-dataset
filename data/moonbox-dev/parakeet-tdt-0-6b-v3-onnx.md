# moonbox-dev/parakeet-tdt-0.6b-v3-ONNX

## Resumen

Parakeet TDT 0.6B v3 ONNX es la conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3, desarrollado originalmente por NVIDIA y exportado por moonbox-dev para su ejecución en dispositivo mediante ONNX Runtime (CPU, CUDA y DirectML). El modelo resuelve la transcripción de audio a texto multilingüe con una arquitectura FastConformer combinada con un decodificador Token-and-Duration Transducer (TDT), y su relevancia actual radica en que permite desplegar un ASR de 0,6 mil millones de parámetros en hardware modesto sin necesidad de PyTorch ni de GPU dedicada.

El repositorio ofrece tres precisiones (fp16, int8 e int4), cada una empaquetada como una carpeta autocontenida con los grafos ONNX, los filtros mel, el tokenizador y un `pipeline.py` que implementa la extracción de características, el prompt y el bucle de decodificación. La cuantización int8 reduce el encoder de 1,22 GB a 614 MB manteniendo un WER de 2,05 % en el conjunto de evaluación de Moonbox, mientras que int4 lo baja a 420 MB con un WER de 2,19 %.

La licencia CC-BY-4.0 del modelo base se mantiene en esta conversión, lo que facilita su uso comercial con atribución. Al estar pensado para ONNX Runtime, encaja en aplicaciones de escritorio, móviles y edge donde el consumo de memoria y la latencia importan más que la precisión absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador Token-and-Duration Transducer (TDT) |
| Parametros totales | 0,6 mil millones (600 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana de atención del encoder no especificada en la información) |
| Tipos de cuantizacion | fp16 (almacenamiento fp16, cómputo fp32), int8, int4 |
| Idiomas soportados | multilingüe (el modelo base v3 es multilingüe; lista concreta no disponible) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos `encoder.onnx`, `decoder.onnx`, `joint.onnx`), más `mel_filters.npy`, `tokenizer.json` y `pipeline.py` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura FastConformer, una variante eficiente del Conformer con atención por bloques que reduce el coste computacional del encoder, acoplada a un decodificador TDT (Token-and-Duration Transducer). El TDT predice conjuntamente el token de salida y su duración, lo que permite un alineamiento más eficiente que los transductores clásicos y acelera la decodificación en streaming. El export a ONNX separa el modelo en tres grafos (encoder, decoder y joint) que se ejecutan secuencialmente desde un bucle de decodificación en Python.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado sobre el modelo base. La model card del export se limita a describir la conversión y los resultados de evaluación, no el proceso de entrenamiento original de NVIDIA.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe: transcripción de audio a texto.
- Decodificación TDT con predicción conjunta de token y duración, adecuada para audio en streaming y por lotes.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- Tres niveles de precisión (fp16, int8, int4) con distintos compromisos entre tamaño, velocidad y fidelidad de transcripción.
- No incluye capacidades de generación de texto libre, razonamiento, código, visión ni tool calling: es un modelo exclusivamente ASR.
- No se documenta soporte de agentes, modo thinking ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: la variante int8 (614 MB) cabe en memoria y se ejecuta en CPU con un RTF de 0,25, suficiente para transcribir en tiempo real en portátiles sin GPU.
- Subtitulado automático en dispositivos edge: la variante int4 (420 MB) permite integrar el modelo en dispositivos con recursos limitados manteniendo un WER de 2,19 % en el conjunto de evaluación.
- Asistentes de voz para atención al cliente: el modelo transcribe la entrada de audio del usuario antes de pasarla a un LLM o a un sistema de intenciones, con latencia baja en CUDA (RTF 0,025 en fp16).
- Dictado por voz en herramientas de productividad: la ejecución vía ONNX Runtime con DirectML permite usar la GPU integrada de equipos Windows sin depender de CUDA.
- Indexación y búsqueda de archivos de audio: procesamiento por lotes de grabaciones con la variante fp16 en GPU para maximizar fidelidad de transcripción.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en aplicaciones móviles o de escritorio, aprovechando el bajo consumo de la variante int8.
- Pipelines de análisis de llamadas: transcripción de conversaciones telefónicas para extracción de métricas y cumplimiento, con despliegue en servidores sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluación de Moonbox (400 utterances de LibriSpeech test-clean de los 40 hablantes, más 200 de AISHELL-1 para modelos que hablan chino):

| Precision | WER | Transcripciones idénticas (de 400) | Palabras leídas distinto | RTF CUDA | RTF CPU |
|---|---|---|---|---|---|
| Original (PyTorch) | 2,06 % | referencia | referencia | no disponible | no disponible |
| fp16 | 2,05 % | 398 | no disponible | 0,025 | idéntico en 100 |
| int8 | 2,05 % | 368 | 0,12 % | 0,043 | 0,25 |
| int4 | 2,19 % | 305 | 0,59 % | 0,041 | 0,084 |

No se han publicado en la información disponible resultados de benchmarks estándar (MLS, Common Voice, FLEURS) para este export.

## Requisitos de hardware

- VRAM estimada: fp16 requiere aproximadamente 1,3 GB para los pesos del encoder más overhead de activaciones; int8 alrededor de 650 MB; int4 alrededor de 450 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060 en adelante) o DirectML (GPU integradas Intel/AMD en Windows). Para fp16 en producción, una RTX 4090 o A100 ofrecen margen sobrado; el modelo es pequeño para H100.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas GPUs con 4 GB de VRAM e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) mediante el `pipeline.py` incluido; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput: RTF de 0,025 en fp16 con CUDA (unas 40 veces más rápido que tiempo real), 0,043 en int8 con CUDA, 0,041 en int4 con CUDA, 0,084 en int4 con CPU y 0,25 en int8 con CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test-clean) | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (este) | 600 M | no disponible | 2,05 % (fp16/int8), 2,19 % (int4) | CC-BY-4.0 | ONNX |
| Parakeet TDT 0.6B v3 (original NVIDIA) | 600 M | no disponible | 2,06 % | CC-BY-4.0 | PyTorch/safetensors |
| Whisper large-v3 | 1.550 M | 30 s de audio | no disponible en esta información | MIT | PyTorch, ONNX, GGUF |
| Whisper small | 244 M | 30 s de audio | no disponible en esta información | MIT | PyTorch, ONNX, GGUF |

Los datos de WER de Whisper no se han incluido porque no aparecen en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona ni soporta tool calling.
- La lista concreta de idiomas soportados no está disponible en la información; el modelo base v3 es multilingüe, pero no se detalla la cobertura.
- La cuantización int4 degrada la fidelidad: solo 305 de 400 transcripciones idénticas al original y un 0,59 % de palabras leídas de forma distinta.
- El benchmark se limita a LibriSpeech test-clean (inglés) y AISHELL-1 (chino); el rendimiento en otros idiomas, acentos o audio ruidoso no está documentado.
- Riesgo de alucinación en segmentos de silencio o ruido, común en modelos ASR basados en transductores; conviene aplicar detección de voz previa.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige mantener el aviso de licencia y citar a los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria; conviene probar el export antes de usarlo en producción.
- Al depender de ONNX Runtime, el rendimiento puede variar entre versiones y proveedores de ejecución (CPU, CUDA, DirectML).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/parakeet-tdt-0.6b-v3-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper Parakeet/NeMo ASR (arXiv:2410.01036): https://arxiv.org/abs/2410.01036
- Paper evaluación ASR multilingüe (arXiv:2509.14128): https://arxiv.org/abs/2509.14128
- Paper relacionado (arXiv:2505.13404): https://arxiv.org/abs/2505.13404
- Paper relacionado (arXiv:2406.00899): https://arxiv.org/abs/2406.00899
- Paper Conformer (arXiv:2005.08100, referenciado en la familia): no disponible en la lista de tags
- Paper SpecAugment (arXiv:1904.08779, contexto de entrenamiento): no disponible en la lista de tags
