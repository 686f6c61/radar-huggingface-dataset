# christianengel/tipsv2-so400m14-dpt-ONNX

## Resumen

TIPSv2-SO400M/14 DPT (ONNX) es una exportación autónoma a ONNX del modelo `google/tipsv2-so400m14-dpt`, publicada por el usuario christianengel. El modelo original, desarrollado por Google Research, combina un backbone ViT-SO400M/14 con cabeceras DPT multitarea para predecir profundidad, normales de superficie y segmentación semántica de 150 clases en una sola pasada hacia delante. Esta versión ONNX elimina la dependencia de `trust_remote_code`, PyTorch y `sentencepiece` en tiempo de ejecución.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue ligera y portable para pipelines de visión por computador en producción, con paridad numérica verificada frente a la referencia PyTorch FP32. El repositorio incluye dos variantes (FP32 y FP16 mixta) con latencias medidas en GPU y CPU, lo que facilita la planificación de infraestructura.

El modelo cuenta con 532,9 millones de parámetros y procesa entradas RGB de 448x448 píxeles. La licencia Apache-2.0 del modelo base se mantiene en esta conversión, que solo contiene grafos ONNX y metadatos de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-SO400M/14 (backbone) + cabeceras DPT multitarea |
| Parametros totales | 532,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 448x448) |
| Tipos de cuantizacion | FP32 y FP16 mixta (FP32 en normas y resize) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, `onnx/model_fp16.onnx` FP16 mixta) |

## Arquitectura y entrenamiento

El modelo original emplea un backbone Vision Transformer ViT-SO400M/14, que divide la imagen de entrada en parches de 14x14 píxeles y los procesa mediante atención global. Sobre este backbone se montan cabeceras DPT (Dense Prediction Transformer) multitarea que producen simultáneamente un mapa de profundidad, un mapa de normales de superficie y logits de segmentación semántica de 150 clases (ADE20K). La inferencia se realiza en una única pasada hacia delante con entrada fija de 448x448 píxeles.

Los detalles sobre el dataset de entrenamiento, el número de tokens vistos y si se emplearon técnicas de ajuste fino adicionales no están disponibles en la información proporcionada. La conversión a ONNX fue verificada contra la referencia PyTorch FP32 en tres entradas RGB aleatorias de 448x448, con correlación de 1.000000 para profundidad y normales, y 100% de coincidencia Top-1 en segmentación. La revisión del modelo fuente es `545c26eaa6a4ce74a54d9ba287eee015635b94d4`.

## Capacidades

- Estimación de profundidad densa: genera un mapa de profundidad de resolución completa (`float32[batch, 1, 448, 448]`).
- Predicción de normales de superficie: produce un mapa de normales de tres canales (`float32[batch, 3, 448, 448]`).
- Segmentación semántica de 150 clases: devuelve logits por clase (`float32[batch, 150, 448, 448]`) compatibles con el etiquetado ADE20K.
- Inferencia multitarea en una sola pasada: las tres salidas se obtienen simultáneamente sin necesidad de ejecutar tres modelos separados.
- Ejecución sin dependencias de PyTorch ni `trust_remote_code`: el grafo ONNX es autónomo y se ejecuta con onnxruntime.
- Compatibilidad con CUDA y CPU: el mismo grafo funciona con `CUDAExecutionProvider` y `CPUExecutionProvider`.
- Procesamiento por lotes: la dimensión de batch es dinámica en la firma de entrada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y realidad aumentada: el mapa de profundidad y las normales de superficie permiten generar mallas o nubes de puntos en tiempo real para aplicaciones de AR, con latencia de 201,7 ms en GPU RTX 3090 usando la variante FP16.
- Segmentación semántica en pipelines de visión: los logits de 150 clases ADE20K se integran directamente en flujos de etiquetado de escenas urbanas o interiores, sustituyendo modelos separados de segmentación.
- Robótica y navegación autónoma: la combinación de profundidad y normales proporciona información geométrica densa del entorno para planificación de trayectorias y evitación de obstáculos, con despliegue en CPU a 5,4 s por imagen si no hay GPU disponible.
- Preprocesado para modelos generativos 3D: las salidas de profundidad y normales sirven como condiciones geométricas en pipelines de generación de mallas o texturizado, al ejecutarse sin PyTorch y facilitar la integración en entornos de inferencia heterogéneos.
- Análisis de imágenes satelitales o aéreas: la segmentación de 150 clases y el mapa de profundidad permiten clasificar coberturas del terreno y estimar elevaciones relativas en un solo paso.
- Despliegue en entornos edge con onnxruntime: la variante FP16 (1146,1 MB) reduce el uso de memoria y se ejecuta en CPU a 5,4 s por imagen, adecuada para dispositivos sin acelerador dedicado.
- Automatización de control de calidad industrial: la detección de normales de superficie permite identificar irregularidades o defectos en piezas mediante análisis de orientación de la superficie.

## Benchmarks y rendimiento

Los datos de paridad y latencia publicados en la model card son los siguientes:

| Variante | Precision | Tamano | Profundidad r (max abs) | Normales r (max abs) | Seg Top-1 | GPU p50 (RTX 3090) | CPU 1-img (Ryzen 9 5950X) |
|---|---|---|---|---|---|---|---|
| `model.onnx` | FP32 | 2131,9 MB | 1,000000 (4,0e-6) | 1,000000 (6,0e-6) | 100,000% | 225,8 ms | 5446,4 ms |
| `model_fp16.onnx` | FP16 mixta | 1146,1 MB | 0,999994 (2,8e-3) | 1,000000 (1,2e-3) | 100,000% | 201,7 ms | 5396,6 ms |

Referencia PyTorch FP32 en CPU para una imagen de 448x448: 5974,5 ms.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para la variante FP32 y 1,1 GB para la variante FP16 mixta, según el tamaño de los pesos.
- GPU recomendadas: RTX 3090 (mediciones publicadas), A100, H100, RTX 4090 y cualquier GPU con soporte CUDA y al menos 2-3 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: onnxruntime con `CUDAExecutionProvider` o `CPUExecutionProvider`; también es compatible con otros runtimes ONNX (TensorRT, OpenVINO) previa conversión.
- Latencia: 225,8 ms (FP32) y 201,7 ms (FP16) por imagen de 448x448 en RTX 3090 con CUDA ORT; 5446,4 ms (FP32) y 5396,6 ms (FP16) en CPU Ryzen 9 5950X.
- Throughput: no disponible de forma explícita; se puede estimar en aproximadamente 4,4 imágenes/s en GPU con FP32 y 5,0 imágenes/s con FP16 para batch de 1.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| TIPSv2-SO400M/14 DPT (ONNX) | 532,9 M | Profundidad + normales + segmentación 150 clases | 448x448 fijo | Apache-2.0 | ONNX |
| `google/tipsv2-so400m14-dpt` (original) | 532,9 M | Profundidad + normales + segmentación 150 clases | 448x448 fijo | Apache-2.0 | PyTorch (safetensors) |
| Depth Anything V2 (modelos DPT) | variable (24 M - 1,3 B) | Profundidad monocula | resolución variable | Apache-2.0 / CC-BY-NC | PyTorch, ONNX |
| DINOv2 + cabeceras DPT | variable (86 M - 1,1 B) | Profundidad, segmentación (según cabecera) | resolución variable | Apache-2.0 | PyTorch |

La ventaja principal de esta variante ONNX frente al modelo original es la ausencia de dependencias de PyTorch y `trust_remote_code`, junto con la reducción de tamaño de la variante FP16. Frente a Depth Anything V2 y DINOv2, la diferencia clave es la predicción multitarea en una sola pasada, aunque con entrada fija de 448x448 y sin datos públicos de benchmarks comparativos estándar en la información disponible.

## Limitaciones y advertencias

- Entrada fija de 448x448: no admite resoluciones variables sin reescalado previo, lo que puede degradar la calidad en imágenes de relación de aspecto muy distinta.
- Modelo puramente visual: no procesa texto ni lenguaje, por lo que no soporta instrucciones, tool calling ni razonamiento.
- Sesgos del dataset de entrenamiento: al estar entrenado sobre ADE20K y datos no especificados, puede presentar sesgos en la clasificación de escenas y objetos poco representados.
- Riesgo de error en segmentación: la coincidencia Top-1 del 100% se verificó solo en tres entradas aleatorias; en producción pueden aparecer errores en clases minoritarias o escenas atípicas.
- Precisión FP16: la variante FP16 mixta introduce un error máximo absoluto de 2,8e-3 en profundidad y 1,2e-3 en normales, aceptable para la mayoría de aplicaciones pero no despreciable en tareas de alta precisión geométrica.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener la atribución a Google Research y conservar el aviso de licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.
- No hay información sobre el proceso de entrenamiento ni sobre los datos exactos utilizados, lo que limita la evaluación de sesgos y la reproducibilidad.

## Enlaces

- Repositorio ONNX: https://huggingface.co/christianengel/tipsv2-so400m14-dpt-ONNX
- Modelo base original: https://huggingface.co/google/tipsv2-so400m14-dpt
- Revisión del modelo fuente: `545c26eaa6a4ce74a54d9ba287eee015635b94d4`
