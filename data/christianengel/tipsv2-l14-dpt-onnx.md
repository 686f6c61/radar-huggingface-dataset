# christianengel/tipsv2-l14-dpt-ONNX

## Resumen

TIPSv2-L/14 DPT (ONNX) es una exportación independiente a formato ONNX del modelo `google/tipsv2-l14-dpt` desarrollado por Google Research. Se trata de un modelo de visión por computador que resuelve tres tareas densas de forma simultánea en una sola pasada hacia delante: estimación de profundidad, predicción de normales de superficie y segmentación semántica de 150 clases (ADE20K). La arquitectura combina un codificador ViT-L/14 con cabeceras DPT multitarea, sumando 405,7 millones de parámetros.

La relevancia de esta conversión reside en la eliminación de dependencias de ejecución: no requiere PyTorch, ni `trust_remote_code`, ni `sentencepiece`, lo que simplifica el despliegue en entornos de producción basados en ONNX Runtime. El repositorio ofrece dos variantes (FP32 y FP16 mixta) con paridad verificada frente a la referencia PyTorch, junto con latencias medidas en GPU y CPU.

El modelo es de código abierto bajo licencia Apache-2.0 y está pensado para pipelines de percepción visual que necesiten múltiples salidas geométricas y semánticas a partir de una única imagen RGB de 448x448 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (codificador) + cabeceras DPT multitarea |
| Parametros totales | 405,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 448x448 RGB) |
| Tipos de cuantizacion | FP32 y FP16 mixta (normas y resize en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema TIPSv2 (ViT-L/14 como codificador de imagen) acoplado a cabeceras DPT multitarea que producen tres salidas densas por píxel: profundidad (`1x448x448`), normales de superficie (`3x448x448`) y logits de segmentación de 150 clases ADE20K (`150x448x448`). La entrada es un tensor `float32[batch, 3, 448, 448]` con valores RGB reescalados a `[0.0, 1.0]` sin sustracción de media ni desviación estándar, en coherencia con el `preprocessor_config.json` original.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card de esta conversión se limita a documentar el proceso de exportación ONNX y la verificación de paridad numérica frente a la referencia PyTorch FP32 sobre tres entradas aleatorias de 448x448. La revisión de origen del modelo base es `eaca790d7d78a4aae1e94c885846d03e81f909df`.

## Capacidades

- Estimación de profundidad densa por píxel a partir de una imagen RGB.
- Predicción de normales de superficie (tres canales por píxel).
- Segmentación semántica densa con 150 clases del dataset ADE20K.
- Inferencia multitarea en una única pasada hacia delante (tres salidas simultáneas).
- Ejecución sin PyTorch, sin `trust_remote_code` y sin `sentencepiece` en tiempo de inferencia.
- Compatibilidad con ONNX Runtime en proveedores CUDA y CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Reconstrucción 3D y fotogrametría: la salida conjunta de profundidad y normales permite generar mapas de profundidad y campos de normales consistentes para reconstrucción de escenas a partir de imágenes individuales, sin necesidad de múltiples pasadas.
- Segmentación semántica en pipelines de etiquetado automático: los logits de 150 clases ADE20K sirven para preanotar imágenes en proyectos de anotación, reduciendo el trabajo manual en datasets de interiores y exteriores.
- Robótica y navegación: la profundidad y las normales densas alimentan módulos de evitación de obstáculos y planificación de superficies en tiempo real, con latencias de 146,5 ms en GPU (FP16).
- Realidad aumentada: la estimación de profundidad y normales permite anclar objetos virtuales sobre superficies reales y gestionar la oclusión en aplicaciones móviles o de escritorio.
- Modelado y renderizado 3D: las normales de superficie se pueden usar para generar mapas de normales en motores de renderizado o para mejorar el sombreado de mallas reconstruidas.
- Análisis de escenas para conducción asistida: la segmentación semántica densa identifica clases como carretera, vehículos o vegetación, útil en pipelines de percepción de bajo coste computacional.
- Despliegue en entornos sin PyTorch: gracias a la exportación ONNX pura, el modelo se integra en servicios basados en ONNX Runtime, incluidos entornos embebidos o contenedores mínimos donde instalar PyTorch no es viable.

## Benchmarks y rendimiento

Paridad frente a la referencia PyTorch FP32 (verificada sobre tres entradas aleatorias de 448x448) y latencias medidas:

| Variante | Precision | Tamano | Correlacion profundidad (max abs) | Correlacion normales (max abs) | Seg Top-1 | GPU p50 | CPU 1 imagen |
|---|---|---|---|---|---|---|---|
| `onnx/model.onnx` | FP32 | 1623,0 MB | 1,000000 (5,0e-6) | 1,000000 (6,0e-6) | 100,000 % | 155,0 ms | 3328,6 ms |
| `onnx/model_fp16.onnx` | FP16 mixta | 879,7 MB | 0,999997 (3,0e-3) | 1,000000 (2,4e-3) | 99,999 % | 146,5 ms | 3637,1 ms |

Referencia PyTorch FP32 en CPU para una imagen de 448x448: 2817,7 ms.

No se han publicado resultados de benchmarks de calidad (por ejemplo, RMSE de profundidad o mIoU de segmentación sobre datasets estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante FP32 ocupa 1623,0 MB de pesos; la FP16 mixta, 879,7 MB. A ello hay que sumar la memoria de activaciones para el tensor de entrada `1x3x448x448` y las tres salidas densas.
- GPU recomendadas: RTX 3090 (medición de referencia con CUDA Execution Provider), así como A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, incluso en tarjetas con 4-8 GB de VRAM, dado el reducido tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` o `CPUExecutionProvider`; también puede ejecutarse en CPU con latencias de 3,3 a 3,6 segundos por imagen.
- Latencia: 155,0 ms (FP32) y 146,5 ms (FP16) en RTX 3090 con ORT CUDA; 3328,6 ms (FP32) y 3637,1 ms (FP16) en CPU Ryzen 9 5950X.
- Throughput: no disponible de forma explícita; se puede estimar a partir de la latencia p50 por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| TIPSv2-L/14 DPT (este) | 405,7 M | Profundidad + normales + segmentacion 150 clases | 448x448 | Apache-2.0 | ONNX |
| `google/tipsv2-l14-dpt` (original) | 405,7 M | Profundidad + normales + segmentacion 150 clases | 448x448 | Apache-2.0 | PyTorch (safetensors) |
| Otros modelos DPT monofunción | no disponible | Una sola tarea densa | variable | variable | variable |

La comparación con alternativas de la misma categoría (por ejemplo, Depth Anything, MiDaS o modelos de segmentación tipo SegFormer) no está disponible en la información proporcionada, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni lenguaje, por lo que no aplica soporte multilingüe ni de instrucciones.
- Resolución de entrada fija de 448x448; imágenes de otra resolución deben redimensionarse, lo que puede degradar la calidad de las salidas densas.
- La verificación de paridad se realizó sobre tres entradas aleatorias, no sobre un conjunto de validación representativo; la calidad real sobre datos naturales no está documentada en esta ficha.
- La variante FP16 mixta introduce pequeñas desviaciones (hasta 3,0e-3 en profundidad) frente a la referencia FP32.
- Riesgo de alucinación geométrica: como todo modelo de profundidad monocular, puede generar superficies plausibles pero incorrectas en regiones ambiguas u ocluidas.
- Sesgos potenciales heredados del dataset de entrenamiento del modelo base (no documentados en la información disponible), especialmente en la segmentación de 150 clases ADE20K.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución a Google Research y revisar los términos del modelo base.
- El repositorio contiene únicamente grafos ONNX convertidos y metadatos de verificación; no incluye los pesos originales ni el código de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/christianengel/tipsv2-l14-dpt-ONNX
- Modelo base: https://huggingface.co/google/tipsv2-l14-dpt
- Revision de origen: `eaca790d7d78a4aae1e94c885846d03e81f909df`
- Documentacion de ONNX Runtime: https://onnxruntime.ai/
- Dataset ADE20K: https://groups.csail.mit.edu/vision/datasets/ADE20K/
