# diarizeapp/nemotron-3-diarization-onnx

## Resumen

Nemotron-3-Diarization-ONNX es la exportación a ONNX Runtime del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes (identificar "quién habla y cuándo") desarrollado por NVIDIA. El modelo base se publicó el 23 de septiembre de 2026 y esta variante, mantenida por diarizeapp, ofrece los pesos en formato ONNX para su despliegue con ONNX Runtime en CPU, CUDA, DirectML, TensorRT y NPU Qualcomm Hexagon.

La arquitectura sigue la línea Sortformer: un modelo end-to-end que ordena sus canales de salida según el orden de primera aparición de cada hablante, resolviendo la permutación de hablantes de forma determinista. Soporta hasta 8 hablantes solapados, inferencia en streaming y offline, y una resolución de salida configurable en múltiplos de 10 ms. El checkpoint permite latencias de búfer de entrada tan bajas como 80 ms (recomendado mínimo 0,32 s) y, mediante inferencia por chunks, no limita la duración máxima del audio.

Es relevante porque combina un modelo abierto con licencia permisiva (OpenMDW 1.1) con artefactos ONNX cuantizados listos para producción, incluyendo una variante precompilada para NPU de Qualcomm, lo que facilita el despliegue en dispositivos edge sin depender de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (end-to-end, streaming/offline; AOSC + cola FIFO para streaming) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (búfer de entrada configurable: 80 ms mínimo, 0,32 s recomendado, 30,4 s estilo offline; duración ilimitada por chunks) |
| Tipos de cuantizacion | FP16, INT8 dinámico, EPContext QNN (Hexagon HTP NPU) |
| Idiomas soportados | no disponible (el modelo procesa audio, no texto) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX (diarizer.fp16.onnx, diarizer.int8.onnx, diarizer_qnn_ctx.onnx + .bin) |
| Entrada | Audio PCM mono 16 kHz float32, shape [batch, time_samples] |
| Salida | speaker_probs, shape [batch, frames, 8] float32 a resolución de 10 ms |
| Tamaño del repo | 1,1 GB |
| Pipeline | voice-activity-detection (audio-frame-classification) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Sortformer, en el que la diarización se formula como clasificación de frames de audio con canales de hablante ordenados por primera aparición, evitando la ambigüedad de permutación típica de los sistemas de clustering. Para streaming, incorpora el Arrival-Order Speaker Cache (AOSC) y una cola FIFO introducidos en Streaming Sortformer: el AOSC conserva información de hablantes de chunks anteriores para mantener la identidad a lo largo del tiempo, mientras la cola FIFO aporta contexto reciente de frames en cada paso de procesamiento.

Los detalles concretos de entrenamiento (número de tokens de audio, composición del dataset, uso de RLHF/DPO u otras técnicas) no están disponibles en la información proporcionada. La exportación ONNX se validó contra el forward del modelo original con una diferencia máxima de 3,117e-03 en una sonda de 10 s; las variantes FP16, INT8 y QNN alcanzan cosenos de similitud de 0,999999, 0,999956 y 0,999904 respectivamente. El repositorio incluye diarization_config.json con el contrato de E/S, geometrías del filtro mel y configuraciones de estado de streaming.

## Capacidades

- Diarización de hablantes end-to-end con hasta 8 hablantes solapados.
- Inferencia en streaming con latencia de búfer configurable (80 ms mínimo, 0,32 s recomendado) y en modo offline (30,4 s).
- Duración de audio ilimitada mediante inferencia por chunks.
- Resolución de salida configurable en múltiplos de 10 ms.
- Salida de probabilidades por hablante y frame (speaker_probs), apta para postprocesado propio.
- Integración con ASR para etiquetado de hablante a nivel de palabra (vía NeMo-Speech.cpp: transcribe --diarize --json).
- Ejecución con ONNX Runtime en CPU, CUDA, DirectML, TensorRT y NPU Qualcomm Hexagon.
- No es un modelo generativo: no realiza tool calling, agentes, razonamiento ni generación de texto.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablante: combinando el modelo con un ASR (por ejemplo, mediante NeMo-Speech.cpp con --diarize --json) se obtiene una transcripción con etiquetas de hablante por palabra, adecuada para actas automáticas y búsqueda por participante.
- Atención al cliente y centros de contacto: el modelo separa agente y cliente (y hasta 8 voces) en grabaciones de llamadas; la resolución de 10 ms y el soporte de solapamiento permiten detectar interrupciones y medir tiempos de habla.
- Streaming en tiempo real para subtitulado o asistencia en directo: con búfer de 0,32 s (o 80 ms en aplicaciones críticas en latencia) y AOSC, se mantiene la identidad del hablante entre chunks sin límite de duración.
- Despliegue en dispositivos edge con NPU: la variante diarizer_qnn_ctx.onnx precompilada para Qualcomm Hexagon HTP permite ejecutar diarización en hardware móvil o embebido sin GPU dedicada.
- Análisis de grabaciones judiciales, médicas o de investigación: la salida probabilística por frame permite auditoría y umbralización ajustable, y la licencia OpenMDW 1.1 permite uso comercial.
- Integración en pipelines de CI/CD de audio: el formato ONNX con ONNX Runtime simplifica el empaquetado en contenedores y la ejecución en servidores CPU sin dependencias de PyTorch.
- Segmentación previa para sistemas de reconocimiento de voz: la salida de actividad de voz y hablante por frame sirve para trocear audio antes de pasar cada segmento a un ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del upstream menciona tablas de benchmarks preservadas, pero no se incluyen valores numéricos en la información proporcionada. Los únicos datos de validación disponibles son las métricas de fidelidad de la exportación ONNX frente al modelo original:

| Artefacto | Similitud coseno | Diferencia máxima |
|---|---|---|
| diarizer.fp16.onnx | 0,999999 | 3,117e-03 (sonda de 10 s) |
| diarizer.int8.onnx | 0,999956 | no disponible |
| diarizer_qnn_ctx.onnx | 0,999904 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB, por lo que la variante FP16 requiere del orden de 1 GB de memoria y la INT8 aproximadamente la mitad.
- GPU recomendadas: no disponible; la exportación soporta CUDA, DirectML y TensorRT, por lo que es compatible con GPU NVIDIA y con GPU vía DirectML en Windows.
- Cabe en GPU de consumo: sí, presumiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, DirectML, TensorRT), NPU Qualcomm Hexagon HTP mediante EPContext, NeMo-Speech.cpp (runtime C++ nativo) y NVIDIA NeMo Speech (PyTorch) para entrenamiento o ajuste fino.
- Latencia y throughput estimados: no disponible; la latencia de búfer de entrada es configurable desde 80 ms (mínimo) hasta 30,4 s (offline), con 0,32 s como configuración recomendada más baja.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes máx. | Streaming | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-ONNX | Sortformer | 8 | Sí (AOSC + FIFO) | openmdw-1.1 | ONNX |
| nvidia/Nemotron-3-Diarization | Sortformer | 8 | Sí | openmdw-1.1 | safetensors (transformers) |
| Streaming Sortformer (referencia) | Sortformer | no disponible | Sí | no disponible | no disponible |
| Sortformer original | Sortformer | no disponible | No (offline) | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base y a las referencias citadas en la model card (Sortformer y Streaming Sortformer); no se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos de idioma, acento o género en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la salida probabilística puede asignar hablantes erróneos en audio con solapamiento intenso, ruido o voces similares; se recomienda umbralizar y validar.
- Limitaciones de contexto: el modelo está diseñado para un máximo de 8 hablantes; con más voces simultáneas la asignación será incorrecta. La resolución mínima de salida es de 10 ms.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card; conviene revisar los términos completos de la licencia antes de redistribuir.
- Caveats para producción: la exportación ONNX es una variante derivada mantenida por un tercero (diarizeapp), no por NVIDIA; la validación frente al modelo original se hizo con una sonda de 10 s, por lo que se recomienda validar con audio propio antes de desplegar. La entrada debe ser PCM mono a 16 kHz en float32; el postprocesado debe truncar los frames de padding según el número de muestras (1 frame = 10 ms = 160 muestras).
- Idiomas soportados: no disponible; el modelo procesa audio y no depende de texto, pero no se documenta el rendimiento por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/nemotron-3-diarization-onnx
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Blog de NVIDIA: https://huggingface.co/blog/nvidia/nemotron-diarization
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guía de diarización NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/cli.md#diarize-audio
- NVIDIA NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Artículos referenciados en las etiquetas: arxiv:2409.06656, arxiv:2507.18446, arxiv:2605.15442, arxiv:2507.09226, arxiv:2408.13106
