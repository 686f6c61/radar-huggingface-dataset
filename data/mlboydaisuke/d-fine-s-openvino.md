# mlboydaisuke/D-FINE-S-OpenVINO

## Resumen

D-FINE-S-OpenVINO es una conversión del detector de objetos D-FINE-S (variante Small) al ecosistema Intel, empaquetada por el usuario mlboydaisuke. El modelo original D-FINE es un detector de objetos de la familia DETR con refinamiento iterativo de cajas, y en este repositorio se distribuye en tres formatos: ONNX (opset 17), OpenVINO IR con pesos fp32 y blobs precompilados para la NPU integrada de Intel (Intel AI Boost). El pipeline declarado es `object-detection`.

La relevancia de esta ficha es práctica más que algorítmica: el autor publica mediciones reproducibles de latencia en CPU, iGPU, NPU y GPU dedicada sobre un mismo equipo (MSI Stealth 16 AI+, Core Ultra 9 386H, RTX 5080 Laptop a 95 W), lo que permite evaluar el coste real de desplegar un detector DETR pequeño en hardware Intel. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

El modelo se organiza en dos grafos: el grafo A (backbone y encoder) procesa una imagen de 640×640, y un paso en host construye las entradas del grafo B (decoder) a partir de las salidas de A y del fichero `host_params.bin` del repositorio base. El grafo B devuelve 300 cajas con sus logits de clase. Conviene señalar que el autor no documenta métricas de precisión (mAP) en esta model card, solo latencias y comprobaciones de equivalencia numérica frente a la referencia en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | D-FINE-S (detector DETR con refinamiento iterativo de cajas), exportado como dos grafos ONNX: A (backbone + encoder) y B (decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640) |
| Tipos de cuantización | fp16 (ONNX e IR con pesos fp32 según la model card); blobs NPU precompilados en fp16 |
| Idiomas soportados | no disponible (modelo de detección de objetos, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml + .bin) y blobs precompilados para Intel NPU |

Tamaños de fichero declarados: `dfine_graphA_fp16.onnx` 25.224.269 bytes; `openvino/dfine_graphA_fp16.bin` 24.222.828 bytes; `npu/dfine_graphA_fp16.blob` 18.370.696 bytes; `dfine_graphB_fp16.onnx` 17.758.341 bytes; `openvino/dfine_graphB_fp16.bin` 16.665.968 bytes; `npu/dfine_graphB_fp16.blob` 60.096.662 bytes.

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo original: no hay número de tokens, composición del dataset, ni mención de RLHF o DPO (no aplica a un detector). Lo que sí documenta es la cadena de conversión. Los ficheros ONNX se obtuvieron de los `.tflite` del repositorio `litert-community/D-FINE-S-LiteRT` con tf2onnx 1.17.0 (opset 17). El autor advierte de un defecto de esa versión de tf2onnx: descarta el bias de 15 capas FULLY_CONNECTED en ambos grafos, por lo que aplicó un parche de una línea (`convert/patch_tf2onnx.py`) y verificó que las salidas coinciden con los `.tflite` originales.

La innovación técnica destacable no está en el modelo sino en el empaquetado: los blobs de NPU se compilaron con OpenVINO 2026.4.1 y el driver Intel NPU 32.0.100.4841 (NPU_DRIVER_VERSION 1004841, NPU_COMPILER_VERSION 524292), de modo que `import_model` carga el blob sin recompilar (0,01 s en el grafo A, 0,04 s en el B). Si el driver o la versión de OpenVINO no coinciden, el autor indica que debe compilarse el IR en su lugar. La partición en dos grafos responde a la necesidad de intercalar un paso en host entre encoder y decoder, algo que complica el despliegue como grafo único.

## Capacidades

- Detección de objetos en imágenes de 640×640 píxeles, con 300 cajas de salida y logits de clase por caja.
- Ejecución en CPU Intel, iGPU Intel y NPU Intel AI Boost mediante OpenVINO, y en GPU NVIDIA mediante el execution provider CUDA de ONNX Runtime.
- Inferencia en dos etapas con paso intermedio en host (construcción de entradas del decoder a partir de `host_params.bin`).
- Equivalencia numérica verificada frente a la referencia en CPU fp32: coseno ≥ 0,99, sin NaN ni Inf, y coincidencia de top-1 ≥ 0,99 en las puntuaciones de clase.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.
- No se documenta soporte de segmentación, pose, OCR ni otras tareas más allá de la detección de cajas.

## Casos de uso

- Despliegue en mini-PC y portátiles con Core Ultra: el grafo A corre en 11,14 ms sobre la NPU y el grafo B en 96,94 ms, lo que permite un detector DETR funcional sin GPU dedicada en equipos con Intel AI Boost.
- Visión artificial en el borde con bajo consumo: al ejecutar en NPU integrada, el consumo energético y la carga de CPU son menores que en una ejecución equivalente en CPU, algo relevante en dispositivos alimentados por batería o en cajas fanless.
- Preprocesado en pipelines de vídeo: con ~108 ms por imagen en NPU (suma de ambos grafos) se obtienen del orden de 9 FPS, suficiente para vigilancia, conteo de personas o control de aforo en tiempo casi real.
- Detección en aplicaciones de escritorio Windows: el autor mide sobre Windows 11 build 26200, de modo que el paquete encaja en aplicaciones nativas que ya usan OpenVINO o quieran evitar dependencias de CUDA.
- Prototipado rápido con ONNX Runtime: el execution provider OpenVINO permite probar el mismo `.onnx` en CPU, iGPU y NPU sin cambiar de fichero, útil para comparar hardware antes de fijar el destino de producción.
- Automatización industrial con requisitos de reproducibilidad: los hashes SHA-256 publicados para cada fichero permiten verificar la integridad del artefacto desplegado en planta.
- Sustitución de backends TensorFlow Lite: si un proyecto ya usa D-FINE-S vía LiteRT y necesita migrar a OpenVINO, esta conversión ofrece paridad numérica comprobada con los `.tflite` originales.

## Benchmarks y rendimiento

El autor publica latencias medidas en un MSI Stealth 16 AI+ (Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11 build 26200.9711), con 5 ejecuciones de calentamiento y mediana de 30 ejecuciones, entrada y salida en numpy.

Grafo A (backbone + encoder):

| Procesador | Runtime | Fichero | Latencia (ms) | Carga (s) | Verificación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob (`import_model`) | 11,14 | 0,01 | PASS (cos ≥ 0,9973) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 8,61 | 12,75 | PASS (cos ≥ 0,9973) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 8,89 | 1,36 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 | 6,80 | 1,29 | PASS (cos ≥ 0,9999) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | 7,22 | 1,37 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | 44,49 | 0,26 | referencia |

Grafo B (decoder):

| Procesador | Runtime | Fichero | Latencia (ms) | Carga (s) | Verificación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob (`import_model`) | 96,94 | 0,04 | PASS (cos ≥ 0,9999) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 97,99 | 51,92 | PASS (cos ≥ 0,9999) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 88,00 | 3,14 | FAIL: 80 Inf; coincidencia argmax 189/300 |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 | 9,60 | 1,27 | FAIL: 80 Inf |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | 9,66 | 1,23 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | 67,99 | 0,11 | referencia |

No se publican métricas de precisión (mAP, AP50, AP75) ni comparaciones con otros detectores en la información disponible. Los datos de Snapdragon se excluyeron del repositorio porque Qualcomm AI Hub midió los ficheros antes del parche de bias.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, el grafo A ocupa unos 25 MB y el B unos 18 MB en ONNX, y los blobs NPU 18 MB y 60 MB respectivamente. La huella en memoria es del orden de decenas de MB, muy por debajo de una GPU consumer.
- GPU recomendadas: RTX 5080 Laptop (medida por el autor), cualquier GPU NVIDIA con soporte CUDA EP de ONNX Runtime; en Intel, iGPU integrada y NPU Intel AI Boost (Core Ultra).
- Cabe en GPU consumer: sí, con amplio margen; también en iGPU y NPU integradas.
- Opciones de despliegue: OpenVINO 2026.4.1 (IR y blobs NPU), ONNX Runtime 1.31.1 con execution providers CPU, OpenVINO y CUDA, y LiteRT para los `.tflite` originales.
- Latencia y throughput: en NPU, ~108 ms por imagen (11,14 + 96,94 ms), es decir, unos 9 FPS; en RTX 5080 Laptop, ~17 ms por imagen (~59 FPS); en CPU, ~112 ms por imagen (~9 FPS). La carga del blob NPU es de 0,05 s en total, frente a 51,92 s si se compila el grafo B en ONNX Runtime con OpenVINO EP.
- El grafo B falla la verificación en iGPU y en la copia fp16 para CUDA (80 valores Inf), por lo que esas rutas no son aptas en producción sin revisión.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| D-FINE-S-OpenVINO (este) | DETR pequeño | 640×640 | Apache 2.0 | ONNX, OpenVINO IR, blob NPU | Conversión enfocada a hardware Intel; sin mAP publicado |
| litert-community/D-FINE-S-LiteRT | DETR pequeño | 640×640 | no disponible en la información | TFLite | Modelo base del que se parte; referencia numérica |
| D-FINE (original) | DETR con refinamiento | variable | no disponible en la información | PyTorch | Familia completa; esta ficha solo cubre la variante S convertida |

No se dispone de datos de otros detectores comparables (YOLO, RT-DETR, etc.) en la información proporcionada, ni de métricas de precisión que permitan una comparación justa.

## Limitaciones y advertencias

- No se publican métricas de precisión (mAP, AP50, AP75) en esta model card; solo latencias y verificaciones de equivalencia numérica. No es posible evaluar la calidad de detección a partir de este repositorio.
- El grafo B produce 80 valores Inf en iGPU Intel y en la copia fp16 para CUDA, y la coincidencia de argmax cae a 189/300 en iGPU. Esas rutas no deben usarse en producción sin corregir el problema.
- Los blobs NPU están compilados para OpenVINO 2026.4.1 y driver Intel NPU 32.0.100.4841; con otras versiones `import_model` puede rechazarlos y habrá que recompilar el IR.
- El parche a tf2onnx 1.17.0 es imprescindible: sin él, 15 capas FULLY_CONNECTED pierden el bias y las salidas no coinciden con los `.tflite`. Cualquier reconversión debe reproducir ese parche.
- La partición en dos grafos con paso intermedio en host complica la integración en frameworks que esperan un grafo único.
- No hay información sobre sesgos, dominios de entrenamiento ni clases del dataset original (COCO u otro), por lo que no puede evaluarse su comportamiento fuera del dominio previsto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo original D-FINE y del repositorio LiteRT del que deriva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/D-FINE-S-OpenVINO
- Modelo base: https://huggingface.co/litert-community/D-FINE-S-LiteRT
- Repositorio GitHub con scripts y mediciones: https://github.com/john-rocky/windows-zoo
