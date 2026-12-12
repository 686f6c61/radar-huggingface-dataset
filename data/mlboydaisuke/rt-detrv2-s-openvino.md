# mlboydaisuke/RT-DETRv2-S-OpenVINO

## Resumen

RT-DETRv2-S-OpenVINO es una conversión y empaquetado del detector de objetos RT-DETRv2-S (variante Small) para su ejecución sobre hardware Intel, incluyendo la NPU integrada "Intel AI Boost" de los procesadores Core Ultra. El modelo original es un transformer de detección (DETR-like, sin anchors ni NMS) y este repositorio lo redistribuye en tres formatos: ONNX, OpenVINO IR con pesos fp32 y blobs precompilados para NPU. El autor del empaquetado es mlboydaisuke, y el modelo base es la versión LiteRT publicada por litert-community (RT-DETRv2-S-LiteRT).

El interés de esta ficha es práctico: demuestra cómo llevar un detector DETR de tamaño S a aceleradores de borde Intel con latencias medidas. La inferencia se divide en dos grafos secuenciales. El grafo A (backbone y encoder) consume una imagen de 640x640; después, un paso en el host construye las entradas del grafo B a partir de las salidas de A y del fichero `host_params.bin`; el grafo B (decoder) devuelve 300 cajas y sus logits de clase.

El repositorio tiene 0,4 GB, licencia Apache 2.0 y se publicó en noviembre de 2026. No incluye datos de entrenamiento propios ni benchmarks de precisión sobre datasets: su aportación es la conversión reproducible y las mediciones de latencia por dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2-S (transformer de deteccion DETR-like, sin anchors ni NMS), dividido en grafo A (backbone + encoder) y grafo B (decoder) |
| Parametros totales | no disponible (el repo no publica el recuento; el IR fp32 del grafo A pesa 66,19 MB y el del grafo B 14,33 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen de 640x640 |
| Tipos de cuantizacion | fp16 en ONNX y blobs NPU; IR de OpenVINO con pesos fp32 |
| Idiomas soportados | no disponible (no aplica; tarea de deteccion de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml/.bin) y blobs precompilados para Intel NPU (.blob) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RT-DETRv2 en su variante Small, un detector basado en transformer que elimina componentes clásicos de las familias YOLO (anchors, NMS) y produce directamente un conjunto fijo de 300 detecciones con sus logits de clase. En este repositorio el modelo se parte en dos subgrafos: el grafo A agrupa el backbone y el encoder y procesa la imagen de 640x640; el grafo B actúa como decoder y recibe entradas construidas en el host a partir de las salidas de A y del fichero `host_params.bin`.

No se documentan en la información disponible los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO), ya que este repositorio es una conversión del modelo LiteRT de litert-community. La innovación técnica destacable es el pipeline de conversión: los `.tflite` se pasaron a ONNX con tf2onnx 1.17.0 (opset 17), con un parche de una línea para corregir un bug de esa versión que descarta el sesgo de 13 capas FULLY_CONNECTED; tras el parche, las salidas coinciden con las del `.tflite` original (coseno ≥ 0,9999). Los blobs NPU se compilaron con OpenVINO 2026.4.1 y el driver Intel NPU 32.0.100.4841.

## Capacidades

- Detección de objetos genérica sobre imágenes de 640x640, con 300 cajas de salida y logits de clase por caja.
- Detección end-to-end sin NMS ni anchors, lo que simplifica el postprocesado en producción.
- Ejecución en Intel NPU (AI Boost), GPU integrada Intel, CPU Intel y GPU NVIDIA mediante ONNX Runtime con CUDA EP.
- Inferencia en dos etapas (grafo A y grafo B) con un paso intermedio en el host que requiere `host_params.bin`.
- No soporta tool calling, agentes, texto, visión generativa, audio ni capacidades multilingües: es exclusivamente un detector de objetos.
- No incluye modo thinking ni etiquetas think.

## Casos de uso

- Visión por computador en portátiles con Core Ultra: el detector puede ejecutarse en la NPU integrada con 12,07 ms para el grafo A y 86,90 ms para el grafo B, liberando CPU y GPU para otras tareas del sistema.
- Detección en tiempo real sobre GPU integrada Intel: con ONNX Runtime y el OpenVINO EP, el grafo A tarda 9,81 ms y el grafo B 35,46 ms (aunque este último falla la comprobación de agreement, véase limitaciones), útil para prototipos y demos en equipos sin GPU dedicada.
- Pipelines de borde con aceleración NVIDIA: usando el CUDA EP sobre RTX 5080 Laptop, el grafo A tarda 6,54 ms y el grafo B 8,23 ms con copia fp16 del ONNX, adecuado para estaciones de trabajo con GPU dedicada.
- Análisis de imágenes por lotes en servidores Intel: el modelo corre en CPU (58,65 ms el grafo A y 76,36 ms el grafo B) sin necesidad de acelerador, útil para procesamiento offline donde prima la compatibilidad sobre la latencia.
- Integración en aplicaciones de escritorio Windows: al distribuirse como ONNX e IR con blobs precompilados, se puede empaquetar en apps nativas que usen OpenVINO o ONNX Runtime sin dependencias de Python en tiempo de ejecución.
- Validación y prototipado de detectores DETR: el repo sirve como referencia reproducible para comparar latencias entre NPU, iGPU, CPU y GPU con una metodología documentada (5 warmups, mediana de 30 ejecuciones, comprobación de coseno ≥ 0,99).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (COCO mAP, etc.) en la información disponible. Sí hay mediciones de latencia por dispositivo, con la metodología indicada en la model card (MSI Stealth 16 AI+, Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11 build 26200.9711, mediana de 30 ejecuciones).

| Grafo | Procesador | Runtime | Fichero | ms | Carga (s) | Comprobación |
|---|---|---|---|---|---|---|
| A | Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU | 12,07 | 0,03 | PASS (cos ≥ 0,9999) |
| A | Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP | .onnx | 9,43 | 10,84 | PASS (cos ≥ 0,9999) |
| A | Intel Graphics (iGPU) | ONNX Runtime + OpenVINO EP | .onnx | 9,81 | 1,27 | PASS (cos ≥ 0,9999) |
| A | RTX 5080 Laptop (95 W) | ONNX Runtime, CUDA EP | .onnx fp16 | 6,54 | 1,19 | PASS (cos ≥ 0,9999) |
| A | RTX 5080 Laptop (95 W) | ONNX Runtime, CUDA EP | .onnx | 7,23 | 1,21 | PASS (cos ≥ 0,9999) |
| A | Core Ultra 9 386H CPU | ONNX Runtime, CPU EP | .onnx | 58,65 | 0,33 | referencia |
| B | Intel AI Boost NPU | OpenVINO 2026.4.1 | blob NPU | 86,90 | 0,05 | PASS (cos ≥ 0,9999) |
| B | Intel AI Boost NPU | ONNX Runtime + OpenVINO EP | .onnx | 87,78 | 65,42 | PASS (cos ≥ 0,9999) |
| B | Intel Graphics (iGPU) | ONNX Runtime + OpenVINO EP | .onnx | 35,46 | 1,25 | FAIL: argmax 265/300 |
| B | RTX 5080 Laptop (95 W) | ONNX Runtime, CUDA EP | .onnx fp16 | 8,23 | 1,19 | PASS (cos ≥ 0,9999) |
| B | RTX 5080 Laptop (95 W) | ONNX Runtime, CUDA EP | .onnx | 9,68 | 0,86 | PASS (cos ≥ 0,9999) |
| B | Core Ultra 9 386H CPU | ONNX Runtime, CPU EP | .onnx | 76,36 | 0,15 | referencia |

## Requisitos de hardware

- NPU Intel AI Boost: requiere OpenVINO 2026.4.1 y driver NPU 32.0.100.4841 (NPU_DRIVER_VERSION 1004841, NPU_COMPILER_VERSION 524292). Si `import_model` rechaza el blob en otra versión, hay que compilar el IR.
- GPU integrada Intel: funciona con ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1, pero el grafo B no supera la comprobación de agreement (265/300 en argmax), por lo que no es fiable para producción en ese dispositivo.
- GPU NVIDIA: el CUDA EP funciona con el ONNX original (7,23 ms / 9,68 ms) y con una copia fp16 no incluida en el repo (6,54 ms / 8,23 ms).
- CPU Intel: ejecución de referencia con ONNX Runtime CPU EP; 58,65 ms (A) y 76,36 ms (B) en un Core Ultra 9 386H.
- VRAM estimada: no disponible explícitamente; el repo pesa 0,4 GB y los ficheros individuales van de 14,3 MB a 76,7 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- Despliegue: OpenVINO (runtime nativo), ONNX Runtime con OpenVINO EP o CUDA EP. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Cabe en GPU consumer: sí, por tamaño de ficheros; no se especifica un mínimo de VRAM.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| RT-DETRv2-S-OpenVINO (este) | RT-DETRv2-S en dos grafos | 640x640 | Apache 2.0 | ONNX, IR, blob NPU | Optimizado para Intel NPU/iGPU/CPU |
| litert-community/RT-DETRv2-S-LiteRT | RT-DETRv2-S | 640x640 | no disponible en la información | .tflite | Modelo base del que se convierte este repo |
| RT-DETRv2-S original (Peking University / Baidu) | RT-DETRv2-S | 640x640 | no disponible en la información | PyTorch | Implementación de referencia; no se compara aquí en latencia |

No se dispone de datos de precisión (mAP) para comparar frente a alternativas como YOLOv8-S o YOLOv11-S en la información proporcionada.

## Limitaciones y advertencias

- El grafo B en la GPU integrada Intel falla la comprobación de agreement (argmax 265/300 frente a la referencia CPU), por lo que ese camino no es apto para producción sin validación adicional.
- Los blobs NPU están compilados para OpenVINO 2026.4.1 y un driver NPU concreto; en otras versiones `import_model` puede rechazarlos y habrá que compilar el IR, con el coste de carga asociado (hasta 65,42 s en el caso del grafo B vía ONNX Runtime).
- La inferencia requiere un paso en el host entre los dos grafos y el fichero `host_params.bin`; no es un pipeline de un solo modelo autocontenido.
- No se publican métricas de precisión (mAP, recall) ni evaluación sobre COCO u otros datasets, solo latencias y comprobaciones de consistencia numérica.
- Es un detector de objetos: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada; al ser un detector, el riesgo relevante es de falsos positivos/negativos, no evaluado aquí.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LiteRT y del RT-DETRv2 original antes de desplegar.
- El autor advierte de que tf2onnx 1.17.0 descarta sesgos en 13 capas FULLY_CONNECTED; solo los ficheros convertidos con el parche son correctos.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/RT-DETRv2-S-OpenVINO
- Modelo base: https://huggingface.co/litert-community/RT-DETRv2-S-LiteRT
- Repositorio con scripts y tabla completa: https://github.com/john-rocky/windows-zoo
