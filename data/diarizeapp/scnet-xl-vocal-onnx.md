# diarizeapp/scnet-xl-vocal-onnx

## Resumen

`diarizeapp/scnet-xl-vocal-onnx` es un conjunto de artefactos ONNX optimizados por hardware para la separación e aislamiento de voces (vocal isolation) en audio, derivados del modelo SCNet-XL. Lo publica el autor `diarizeapp` como parte de su ecosistema de herramientas de diarización y procesado de audio, y está pensado para ser consumido automáticamente por la librería `diarize`, que selecciona el artefacto más adecuado según el hardware disponible.

El repositorio no contiene pesos en formato original ni una model card técnica convencional: es un paquete de artefactos cuantizados en ONNX (principalmente FP16, con política de selección para FP8, INT8 e INT4 en función del Execution Provider) que implementan la inferencia del modelo SCNet-XL. El tamaño total del repo es de aproximadamente 1.0 GB, aunque los artefactos individuales publicados en la tabla de cuantización rondan los 103 MiB cada uno.

Su relevancia radica en la integración con ONNX Runtime y en el enrutado automático por hardware (CUDA, TensorRT, DirectML, CPU SIMD y NPU Hexagon), lo que facilita desplegar separación vocal en entornos muy distintos sin recompilar ni reconvertir el modelo. No obstante, la información pública sobre arquitectura interna, datos de entrenamiento y licencia es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (modelo de separación de fuentes de audio); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de procesado por bloques `b128f`, `b256f`, `b474f`) |
| Tipos de cuantizacion | FP16 (publicado); política de auto-selección hacia FP8 E4M3FN, INT8 QDQ, INT4 W4A16 y variantes QNN (W4A16/W8A16) |
| Idiomas soportados | no disponible (procesa audio, no texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (artefactos `monolithic`); pesos FP32 legacy eliminados |
| Libreria de inferencia | onnxruntime |
| Pipeline | audio-to-audio |
| Tamano del repo | ~1.0 GB |
| Execution Providers soportados | CUDAExecutionProvider, TensorrtExecutionProvider, DmlExecutionProvider, CPU SIMD, Qualcomm Hexagon HTP NPU |
| Requisito minimo GPU | SM >= 7.5 (Turing o superior) para artefactos FP16 |

## Arquitectura y entrenamiento

El modelo base es SCNet, una arquitectura de separación de fuentes de audio orientada al aislamiento de voces. La información proporcionada no detalla la arquitectura interna (número de capas, tipo de bloques, mecanismos de atención o convoluciones), el número de parámetros ni la composición del dataset de entrenamiento. Tampoco se documenta si hubo fine-tuning con RLHF/DPO (no aplicable en un modelo de audio) ni procesos de destilación.

Lo que sí se documenta con precisión es la capa de despliegue: los artefactos ONNX se distribuyen en tres variantes monolíticas con distintos tamaños de bloque (`b128f`, `b256f`, `b474f`), todas en FP16, con métricas de fidelidad frente a los pesos FP32 originales (coseno ≥ 0.999994 y SNR entre 49.03 y 49.43 dB). El sistema de enrutado selecciona el artefacto y la precisión según el hardware: FP8/INT4/INT8 en GPUs NVIDIA Ada/Blackwell con TensorRT, INT8 o INT4 W4A16 en Turing/Ampere, y variantes QNN precompiladas para NPU Hexagon. Esta política de auto-selección es la innovación técnica más destacable del paquete.

## Capacidades

- Separación e aislamiento de la pista vocal a partir de una mezcla de audio (vocal isolation).
- Procesamiento audio-to-audio con distintos tamaños de bloque para adaptarse a latencia y memoria.
- Ejecución acelerada en múltiples backends: CUDA, TensorRT, DirectML, CPU SIMD y NPU Hexagon.
- Enrutado automático de artefacto y precisión según el hardware detectado.
- Compatibilidad con la librería `diarize` para flujos de diarización y separación combinados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; es un modelo exclusivamente de audio.

## Casos de uso

- Limpieza de pistas vocales para podcasting y vídeo: se pasa la mezcla por el artefacto FP16 adecuado y se obtiene una pista vocal aislada para mezclar con música o efectos.
- Preprocesado para transcripción ASR: aislar la voz antes de enviar el audio a un motor de reconocimiento reduce el ruido de fondo y mejora la precisión en entornos ruidosos.
- Diarización de reuniones: combinado con la librería `diarize`, permite separar voces antes de asignar hablantes, útil en actas automáticas y análisis de llamadas.
- Producción musical y karaoke: extracción de la voz para generar versiones instrumentales o para remezclar pistas existentes.
- Archivística y restauración de audio: separar la voz de grabaciones históricas con música o ruido para su conservación y estudio.
- Despliegue en edge y NPU: gracias a las variantes QNN W4A16/W8A16, puede ejecutarse en dispositivos con Qualcomm Hexagon HTP para procesado local sin nube.
- Integración en pipelines de vídeo: separar voz en tiempo casi real en herramientas de edición o en servicios de transcripción con CUDA/TensorRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de fidelidad de cuantización frente a FP32:

| Artefacto | Precision | Tamano | Coseno vs FP32 | SNR (dB) |
|---|---|---|---|---|
| `scnet_xl_b128f.fp16.onnx` | FP16 | 102.7 MiB | 0.999994 | 49.15 |
| `scnet_xl_b256f.fp16.onnx` | FP16 | 102.9 MiB | 0.999994 | 49.43 |
| `scnet_xl_b474f.fp16.onnx` | FP16 | 103.5 MiB | 0.999994 | 49.03 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los artefactos FP16 rondan los 103 MiB, por lo que la huella de pesos es muy reducida y el consumo dominante será el de activaciones y buffers según el tamaño de bloque.
- GPU recomendadas: NVIDIA con SM >= 7.5 (Turing, Ampere, Ada, Blackwell). En Ada/Blackwell se prefiere FP8 E4M3FN con TensorRT; en Turing/Ampere, INT8 QDQ o INT4 W4A16.
- Cabe en GPU consumer: sí, cualquier GPU NVIDIA desde Turing en adelante; también en GPUs con DirectML y en CPU con SIMD.
- Opciones de despliegue: ONNX Runtime (CUDA EP, TensorRT EP, DirectML EP, CPU EP), NPU Qualcomm Hexagon HTP con binarios EPContext, y la librería `diarize` para enrutado automático.
- Latencia y throughput: no disponibles en la información proporcionada.
- Restricción de VRAM: la política sugiere INT4 W4A16 cuando el VRAM disponible es <= 8 GB en CUDA EP.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas (Demucs, Spleeter, MDX-Net u otros separadores vocales), ya que no se han publicado parámetros, benchmarks ni licencia del modelo base SCNet-XL en la información disponible.

| Modelo | Parametros | Contexto/ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/scnet-xl-vocal-onnx` | no disponible | bloques b128f/b256f/b474f | no disponible | ONNX | Hugging Face |
| Alternativas (Demucs, Spleeter, MDX-Net) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de integrarlo en producción.
- Sesgos conocidos: no documentados; al ser un modelo de audio, puede degradarse en idiomas, acentos o tipos de voz poco representados en su entrenamiento (no disponible).
- Riesgo de artefactos y alucinaciones vocales: la separación de fuentes puede introducir artefactos o voces fantasma en pasajes con mezclas densas; no hay métricas publicadas de calidad perceptual (SDR, SI-SDR) en la información disponible.
- Dependencia del enrutado automático: el rendimiento real depende de que la librería `diarize` seleccione el artefacto correcto; un mal enrutado (por ejemplo, FP16 en GPU sin soporte) puede fallar o degradar resultados.
- Los pesos FP32 legacy han sido eliminados, por lo que no es posible reproducir la referencia original desde este repo.
- No hay información sobre el modelo base SCNet-XL (arquitectura, datos, sesgos) en la información proporcionada.
- Repositorio con 0 descargas y 0 likes: ecosistema muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/scnet-xl-vocal-onnx
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales en la información proporcionada.
