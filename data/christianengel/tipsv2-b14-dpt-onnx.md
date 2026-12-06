# christianengel/tipsv2-b14-dpt-ONNX

## Resumen

TIPSv2-B/14 DPT (ONNX) es una exportación independiente a formato ONNX del modelo `google/tipsv2-b14-dpt` de Google Research. Se trata de un modelo de visión por computador basado en un backbone ViT-B/14 (Vision Transformer base con parches de 14x14 píxeles) con 158,0 millones de parámetros, al que se le acoplan cabezas DPT multi-tarea. En una sola pasada hacia delante predice tres salidas densas: mapa de profundidad, normales de superficie y segmentación semántica de 150 clases (ADE20K).

La relevancia de esta ficha no reside en un modelo nuevo, sino en el formato: el autor (christianengel) ha convertido los pesos originales a grafos ONNX ejecutables con `onnxruntime`, eliminando la dependencia de `trust_remote_code`, PyTorch y `sentencepiece` en tiempo de inferencia. Esto simplifica el despliegue en entornos de producción donde no se quiere arrastrar el stack completo de Transformers.

El repositorio incluye dos variantes verificadas contra la referencia PyTorch FP32: una FP32 (632,2 MB) y una FP16 mixta (364,1 MB), con paridad numérica documentada y latencias medidas en GPU (RTX 3090) y CPU (Ryzen 9 5950X). La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (Vision Transformer) con cabezas DPT multi-tarea |
| Parametros totales | 158,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 448x448) |
| Tipos de cuantizacion | FP32 y FP16 mixta (normas y resize en FP32); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo original combina un backbone ViT-B/14 con cabezas DPT (Dense Prediction Transformer) que comparten representación y producen tres salidas densas simultáneas: profundidad (`float32[batch, 1, 448, 448]`), normales de superficie (`float32[batch, 3, 448, 448]`) y logits de segmentación de 150 clases ADE20K (`float32[batch, 150, 448, 448]`). La entrada es un tensor `pixel_values` de forma `float32[batch, 3, 448, 448]`, RGB reescalado a `[0.0, 1.0]` sin resta de media ni desviación estándar, coherente con el `preprocessor_config.json` original.

Esta ficha corresponde únicamente a la conversión ONNX. El autor no documenta detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO), que habría que consultar en la model card de `google/tipsv2-b14-dpt`. La innovación técnica destacable del repositorio es la exportación standalone: se elimina la necesidad de `trust_remote_code` y de código Python personalizado en inferencia, y se verifica la paridad numérica frente a PyTorch FP32 sobre tres entradas RGB aleatorias de 448x448. La variante FP16 mixta mantiene normas y operaciones de resize en FP32 para preservar estabilidad numérica.

## Capacidades

- Estimación de profundidad densa por píxel a partir de una imagen RGB.
- Predicción de normales de superficie (mapa de 3 canales).
- Segmentación semántica densa de 150 clases del dataset ADE20K.
- Inferencia multi-tarea en una sola pasada hacia delante (una sola llamada a `sess.run`).
- Ejecución con `onnxruntime` en CPU y GPU (CUDAExecutionProvider), sin PyTorch ni Transformers en runtime.
- Soporte de batch (`batch` dinámico en la primera dimensión del tensor de entrada).
- No soporta tool calling, agentes, texto, audio ni modo thinking: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y realidad aumentada: la salida de profundidad y normales de superficie permite generar mallas o nubes de puntos aproximadas a partir de una sola imagen RGB, útil en pipelines de captura y modelado.
- Segmentación semántica de escenas interiores y exteriores: los logits de 150 clases ADE20K permiten etiquetar píxeles para tareas de comprensión de escena, robótica móvil o análisis de imágenes satelitales.
- Preprocesado para modelos generativos: los mapas de profundidad y normales sirven como condicionamiento (ControlNet y similares) en pipelines de difusión para imagen-a-imagen con control estructural.
- Despliegue en entornos sin PyTorch: al ser ONNX puro, se puede integrar en servicios en C++, C#, Java o Node.js mediante `onnxruntime`, sin instalar el stack de Transformers.
- Automoción y asistencia a la conducción: estimación de profundidad monocular y normales para percepción de obstáculos en tiempo real, con latencias de ~103 ms en RTX 3090.
- Inspección industrial y análisis de documentos: segmentación densa de componentes en imágenes de producto o planos, aprovechando la salida de 150 clases.
- Procesado por lotes en CPU: la variante FP16 mixta ofrece 3,1 s por imagen en Ryzen 9 5950X, adecuada para trabajos offline de gran volumen donde no hay GPU disponible.

## Benchmarks y rendimiento

El autor documenta paridad numérica y latencias, no benchmarks de calidad sobre datasets estándar (MMLU, HumanEval, etc. no aplican a un modelo de visión).

| Variante | Precision | Tamano | Depth r (max abs) | Normals r (max abs) | Seg Top-1 | GPU p50 (RTX 3090) | CPU 1-img (Ryzen 9 5950X) |
|---|---|---:|---:|---:|---:|---:|---:|
| `onnx/model.onnx` | FP32 | 632,2 MB | 1,000000 (2,0e-6) | 1,000000 (5,0e-6) | 100,000% | 103,4 ms | 4183,6 ms |
| `onnx/model_fp16.onnx` | FP16 mixta | 364,1 MB | 0,999992 (2,5e-3) | 1,000000 (1,9e-3) | 99,997% | 109,5 ms | 3056,6 ms |

Referencia PyTorch FP32 en CPU para una imagen 448x448: 7119,5 ms. La exportación ONNX FP32 es 1,70x más rápida y la FP16 mixta 2,33x más rápida en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo FP32 ocupa 632,2 MB en disco y, con activaciones para batch 1 a 448x448, cabe holgadamente en cualquier GPU con 4 GB o más; la variante FP16 mixta reduce el peso a 364,1 MB.
- GPU recomendadas: RTX 3090 (103,4 ms p50 con FP32), A100, H100, RTX 4090. Cualquier GPU con soporte CUDA y al menos 4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en iGPU con suficiente memoria compartida, aunque con latencias mayores.
- Opciones de despliegue: `onnxruntime` (CPU y CUDAExecutionProvider), exportación a TensorRT u OpenVINO si se requiere, y servidores compatibles con ONNX (Triton Inference Server, ONNX Runtime Server). No requiere vLLM, llama.cpp ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 103,4 ms por imagen en RTX 3090 con FP32 (batch 1); 4183,6 ms en CPU con FP32 y 3056,6 ms con FP16 mixta. El throughput escala con el tamaño de batch, que es dinámico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIPSv2-B/14 DPT (ONNX) | 158,0 M | 448x448 fijo | Depth, normales, segmentación 150 clases | Apache-2.0 | ONNX en HF |
| google/tipsv2-b14-dpt (original) | 158,0 M | 448x448 fijo | Depth, normales, segmentación 150 clases | Apache-2.0 | PyTorch en HF, requiere `trust_remote_code` |
| Depth Anything V2 (variantes base) | ~97 M (ViT-S) a ~335 M (ViT-L) | resolución variable | Solo depth | Apache-2.0 / CC-BY-NC-4.0 según variante | PyTorch en HF |
| DPT-Hybrid (Intel) | ~123 M | 384x384 | Solo depth | Apache-2.0 | PyTorch en HF |

La ventaja diferencial de esta ficha frente a los alternativas es la combinación de tres salidas densas en una sola pasada y el formato ONNX sin dependencias de PyTorch. Frente a Depth Anything V2, TIPSv2 ofrece además normales y segmentación, a costa de una resolución de entrada fija.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Entrada fija a 448x448: imágenes de otra resolución deben redimensionarse, lo que puede degradar la precisión en escenas con detalles finos o relaciones de aspecto extremas.
- La segmentación se limita a las 150 clases de ADE20K; clases fuera de ese vocabulario se asignarán a la categoría más cercana, con posible confusión.
- No se documentan sesgos específicos del modelo original en esta ficha; al ser un modelo entrenado sobre datasets de visión (presumiblemente ADE20K y otros), puede heredar sesgos de representación geográfica y demográfica de dichos datasets.
- Riesgo de alucinación en el sentido de predicciones densas plausibles pero incorrectas en regiones ambiguas, oclusiones o texturas repetitivas; conviene validar con métricas aguas abajo antes de producción.
- La variante FP16 mixta introduce un error máximo absoluto de 2,5e-3 en profundidad y 1,9e-3 en normales; para aplicaciones de alta precisión (metrología, reconstrucción 3D fina) se recomienda la variante FP32.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a Google Research por los pesos y arquitectura originales.
- El repositorio solo contiene grafos ONNX y metadatos de verificación; no incluye código de entrenamiento ni fine-tuning.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio ONNX: https://huggingface.co/christianengel/tipsv2-b14-dpt-ONNX
- Modelo base original: https://huggingface.co/google/tipsv2-b14-dpt
- Revisión del modelo fuente: `da81b552538c453432e7a1efea39737c89580424`
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
- Dataset ADE20K: https://groups.csail.mit.edu/vision/datasets/ADE20K/
