# diarizeapp/cohere-transcribe-2.0-nano-onnx-qnn

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 450 millones de parámetros desarrollado por Cohere Labs. Este repositorio concreto, publicado por `diarizeapp`, no contiene los pesos originales en formato PyTorch, sino una compilación precompilada de grafos ONNX con contexto EP (EPContext) para el Hexagon HTP de Qualcomm mediante el `QNNExecutionProvider`. El objetivo es ejecutar la inferencia del encoder y del decoder directamente sobre la NPU del Snapdragon X Elite, evitando la compilación en tiempo de ejecución y reduciendo la latencia y el consumo.

El paquete incluye buckets estáticos tanto para el encoder (en función del número de frames mel: 500, 1000, 2000 y 3000) como para el decoder (en función del tamaño de la caché KV: 64, 128 y 256). Los buckets comparten pesos entre sí, de modo que el repositorio completo ocupa 1,0 GB. Es relevante para quienes despliegan ASR en portátiles Windows on ARM con Snapdragon X Elite y necesitan una ruta de ejecución acelerada por hardware sin depender de CUDA ni de CPU.

El modelo base cubre 14 idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano) y se distribuye bajo licencia CC-BY-4.0. La compilación está pensada para pipelines de transcripción con diarización, dado el perfil del mantenedor (`diarizeapp`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (transformer) compilado a ONNX con QNN EPContext |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de frames mel; buckets hasta 3000 frames) |
| Tipos de cuantizacion | no disponible (grafos QNN precompilados; el repo no detalla precision, probablemente int8/float16 en HTP) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (EPContext) + binarios `.bin` de pesos QNN |
| Tamano del repositorio | 1,0 GB |
| Hardware objetivo | Qualcomm Snapdragon X Elite (Hexagon HTP) |
| Execution provider | QNNExecutionProvider |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer con 450M de parámetros. El encoder procesa frames mel de audio y el decoder genera tokens de transcripción con una caché KV. Esta publicación no incluye información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o ajuste supervisado; esos detalles corresponden a la model card del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, no a este repositorio.

La innovación de esta compilación es la exportación a EPContext de Qualcomm: los grafos ONNX se precompilan para el Hexagon HTP con buckets estáticos de forma. El encoder tiene cuatro buckets según el número de frames mel (500, 1000, 2000, 3000) y el decoder tres buckets según el tamaño de la caché KV (64, 128, 256). Los buckets comparten pesos mediante binarios `.bin` comunes, lo que reduce el tamaño total y permite al runtime de `diarize` seleccionar el grafo adecuado según la duración del audio y la longitud de la secuencia generada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Soporte multilingüe en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Ejecución acelerada en NPU Hexagon HTP de Snapdragon X Elite mediante QNNExecutionProvider.
- Gestión de distintas duraciones de audio mediante buckets de frames mel (500 a 3000).
- Gestión de distintas longitudes de salida mediante buckets de caché KV (64 a 256).
- Integración con el ecosistema `diarize` para resolución automática de modelos según hardware.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en portátiles Windows on ARM: ejecutar ASR directamente sobre la NPU del Snapdragon X Elite permite transcribir reuniones o notas de voz sin cargar la CPU ni la GPU, con menor consumo energético.
- Diarización de reuniones: el mantenedor (`diarizeapp`) orienta el paquete a pipelines de diarización, de modo que la transcripción por hablante se puede combinar con la salida del ASR en aplicaciones de actas automáticas.
- Subtitulado local de vídeo: para audios de hasta varios minutos, el bucket de 3000 frames mel cubre ventanas largas y permite generar subtítulos sin conexión a la nube.
- Asistentes de voz en aplicaciones de escritorio: la inferencia en NPU reduce la latencia y hace viable la transcripción en tiempo casi real en herramientas de dictado.
- Transcripción multilingüe en atención al cliente: los 14 idiomas soportados permiten procesar llamadas o chats de voz en distintos mercados con un único modelo.
- Procesamiento por lotes en el borde: al no requerir GPU dedicada, se puede desplegar en equipos de campo con Snapdragon X Elite para transcribir entrevistas o informes de forma local y privada.
- Investigación en ASR sobre hardware Qualcomm: sirve como referencia para medir el rendimiento de modelos encoder-decoder en Hexagon HTP con distintos buckets de forma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm Snapdragon X Elite con Hexagon HTP y soporte de QNNExecutionProvider.
- VRAM estimada: no aplica (ejecución en NPU); el repositorio ocupa 1,0 GB en disco.
- GPU recomendadas: no aplica; no está pensado para CUDA ni para GPU discretas.
- Compatibilidad con GPU de consumo: no; requiere NPU Hexagon HTP.
- Opciones de despliegue: ONNX Runtime con QNNExecutionProvider; el ecosistema `diarize` resuelve el modelo según hardware.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| diarizeapp/cohere-transcribe-2.0-nano-onnx-qnn | 450M | no disponible | 14 | cc-by-4.0 | ONNX QNN, Snapdragon X Elite |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450M | no disponible | 14 | cc-by-4.0 | PyTorch/safetensors, GPU/CPU genérica |
| Whisper large-v3 (referencia ASR) | 1550M | 30 s de audio | ~99 | MIT | PyTorch/ONNX/GGUF, GPU/CPU |
| Whisper small (referencia ASR) | 244M | 30 s de audio | ~99 | MIT | PyTorch/ONNX/GGUF, GPU/CPU |

La comparativa con Whisper es orientativa por categoría (ASR multilingüe); no se dispone de métricas comparativas publicadas para este paquete.

## Limitaciones y advertencias

- Solo funciona en hardware Qualcomm Snapdragon X Elite con Hexagon HTP; no es portable a GPU NVIDIA, AMD ni a CPU genérica sin recompilar.
- Los buckets son estáticos: audios fuera de los rangos cubiertos (menos de 500 frames mel o más de 3000, o salidas fuera de 64-256 tokens de caché KV) pueden requerir otro bucket o no estar soportados.
- No se detalla la precisión numérica de los grafos QNN, por lo que puede haber degradación frente al modelo base en PyTorch.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, acentos marcados o solapamiento de hablantes.
- Sesgos lingüísticos y de dominio heredados del modelo base; no se documentan evaluaciones por idioma en este repositorio.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente y sin validación comunitaria.
- No se documentan requisitos de versión de ONNX Runtime ni de QNN SDK.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/cohere-transcribe-2.0-nano-onnx-qnn
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Perfil del mantenedor: https://huggingface.co/diarizeapp
- ONNX Runtime QNN Execution Provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
