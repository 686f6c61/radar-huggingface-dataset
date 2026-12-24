# litert-community/D-FINE-S-LiteRT

## Resumen

D-FINE-S en LiteRT es la conversión a LiteRT (`.tflite`) de D-FINE-Small, un detector de objetos basado en transformer desarrollado por la Universidad de Ciencia y Tecnología de China (USTC) y publicado en 2024. El modelo original es una variante de DETR en tiempo real que emplea un backbone HGNetV2, un encoder híbrido AIFI/CCFM y un decoder con refinamiento de distribución fina (FDR). El repositorio `litert-community/D-FINE-S-LiteRT` ofrece los artefactos preparados para ejecución en dispositivo (móvil, Raspberry Pi y navegador) mediante la librería LiteRT.

La relevancia de esta conversión radica en que D-FINE es incompatible con GPU de serie por el uso de `grid_sample` deformable y una selección de queries en dos etapas; aquí se ha resuelto dividiendo la inferencia en dos grafos GPU (`dfine_graphA_fp16.tflite` y `dfine_graphB_fp16.tflite`) con un paso intermedio en el host. El resultado son latencias medidas de 19,7 ms p50 en GPU de un Galaxy S26, 23,8 ms en NPU y 358 ms en CPU de Raspberry Pi 5, lo que permite detección de objetos COCO (80 clases) completamente en dispositivo sin fallback a CPU en el camino transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector D-FINE: backbone HGNetV2 + encoder híbrido AIFI/CCFM + decoder FDR |
| Parametros totales | no disponible (tamaño de ficheros fp16: 13,0 MB grafo A + 8,8 MB grafo B + 0,9 MB host_params) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 1x3x640x640) |
| Tipos de cuantizacion | fp16 (grafo A y B); pesos fp32 en host_params.bin |
| Idiomas soportados | no disponible (modelo de visión, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (.tflite) + host_params.bin (fp32 little-endian) |

## Arquitectura y entrenamiento

El modelo base es `ustc-community/dfine-small-coco`, un detector DETR de la familia D-FINE. Su arquitectura combina un backbone CNN HGNetV2 con un encoder híbrido AIFI/CCFM y un decoder FDR (Fine-grained Distribution Refinement) que refina distribuciones de probabilidad para localización de cajas, en lugar de predecir directamente coordenadas. La conversión a LiteRT la realiza el proyecto `litert-torch`, generando dos grafos: el grafo A (backbone + encoder híbrido + cabeza de clasificación) produce `enc_class[1,8400,80]` y `memory_raw[1,8400,256]`; el grafo B (combinación en dos etapas + decoder FDR + cabezas finales) produce `boxes[1,300,4]` en formato cxcywh y `logits[1,300,80]`. Entre ambos grafos se ejecuta en el host una selección top-300 por puntuación máxima de clase y un pequeño MLP por token (`enc_output` + `enc_bbox_head`) cargado desde `host_params.bin`.

No se han publicado en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO; el modelo trabaja sobre el conjunto COCO de 80 clases. La innovación técnica principal de la conversión es evitar un bug de fan-out en secuencias 3D del delegado Mali: la salida de memoria del grafo A se restringe a dos hojas "limpias" en fp16 y el cálculo por token se desplaza al host, lo que preserva la precisión del decoder FDR.

## Capacidades

- Detección de objetos en imágenes RGB de 640x640 con 80 clases COCO (ids 0–79 en `coco_labels.txt`).
- Salida de hasta 300 detecciones por imagen con cajas en formato `cxcywh` en `[0,1]` y logits por clase (`[1,300,80]`).
- Inferencia completamente en dispositivo: GPU (ML Drift en Android), NPU (QNN/HTP), CPU (XNNPACK) y WebGPU en navegador.
- Post-procesado en host: sigmoid, umbralización, conversión `cxcywh` a `xyxy` y NMS ligera.
- Soporte de ejecución con LiteRT 2.2.0 en Android (Kotlin) y LiteRT.js 2.5.3 en navegador (WebGPU).
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingües (es un detector de visión).

## Casos de uso

- Detección de objetos en apps Android: usar `CompiledModel` con acelerador GPU para procesar fotogramas en 19,7 ms p50 en un Galaxy S26, suficiente para tareas de monitorización o asistencia visual en tiempo real sin subir imágenes a la nube.
- Inferencia con NPU en móvil: en dispositivos con QNN/HTP (23,8 ms p50), útil cuando se quiere ahorrar batería delegando en acelerador especializado.
- Detección en Raspberry Pi 5: con CPU/XNNPACK a 358 ms p50, viable para aplicaciones de vigilancia o robótica con tasa de ~3 fps donde no hay GPU disponible.
- Aplicaciones web sin backend: LiteRT.js con WebGPU (47,1 ms p50 en M4 Max) permite ejecutar detección en el navegador para demos, filtrado de contenido o herramientas de edición de imagen local.
- Automatización de inventario o seguimiento de objetos en dispositivo: el procesamiento local evita enviar imágenes a servidores, útil por privacidad y latencia en logística con dispositivos Android.
- Prototipado e investigación de detectores D-FINE en dispositivos: la división en dos grafos y los scripts de verificación en Python sirven como plantilla para convertir otros detectores DETR a LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre mAP u otras métricas de precisión. Los datos medidos disponibles son de latencia en dispositivo:

| Plataforma | Backend | Configuración | Latencia p50 |
|---|---|---|---|
| Galaxy S26 | GPU (ML Drift) | edge-compat, dfine_grapha_fp16 | 19,7 ms |
| Galaxy S26 | NPU (QNN/HTP) | edge-compat, dfine_grapha_fp16 | 23,8 ms |
| Raspberry Pi 5 | CPU/XNNPACK, 4 hilos | edge-compat, dfine_grapha_fp16 | 358 ms |
| Chromium 151 en M4 Max | WebGPU (LiteRT.js 2.5.3) | edge-compat, dfine_grapha_fp16 | 47,1 ms (salida coincide con CPU) |
| Galaxy S26 | GPU (ML Drift) | edge-compat, dfine_graphb_fp16 | 134 ms |
| Galaxy S26 | NPU (QNN/HTP) | edge-compat, dfine_graphb_fp16 | 172 ms |
| Raspberry Pi 5 | CPU/XNNPACK, 4 hilos | edge-compat, dfine_graphb_fp16 | 1019 ms |
| Chromium 151 en M4 Max | WebGPU (LiteRT.js 2.5.3) | edge-compat, dfine_graphb_fp16 | 25,7 ms (salida difiere de CPU, máx. dif. rel. 4,3e+04) |

## Requisitos de hardware

- Grafo A: 13,0 MB en fp16; grafo B: 8,8 MB; host_params: 0,9 MB. El peso total en disco es pequeño, pero la VRAM necesaria depende de los buffers intermedios (entradas `1x3x640x640`, tensores `1x8400x80` y `1x8400x256`).
- GPUs validadas: GPU (ML Drift) en Galaxy S26, NPU (QNN/HTP) en Galaxy S26, CPU XNNPACK en Raspberry Pi 5 con 4 hilos rinde 358 ms p50 (grafo A).
- Navegador: Chromium 151 con WebGPU en M4 Max (LiteRT.js 2.5.3) con 47,1 ms p50 en grafo A.
- No se han publicado requisitos para A100, H100 ni RTX 4090; el modelo está orientado a ejecución en dispositivo.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android) con aceleradores GPU y NPU, `ai_edge_litert.interpreter.Interpreter` en Python para escritorio, LiteRT.js en navegador con WebGPU.
- Advertencia de rendimiento: el grafo B muestra un comportamiento anómalo en WebGPU (salida distinta de CPU, diferencia relativa máxima 4,3e+04) y tiempos notablemente peores en GPU/NPU que en grafo A; conviene validar numéricamente antes de desplegar.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-FINE-S LiteRT (este modelo) | Detector DETR transformado a LiteRT | ~23 MB fp16 (A+B+host) | imagen 640x640 | Apache 2.0 | Hugging Face, litert-community |
| ustc-community/dfine-small-coco | D-FINE-S original (PyTorch) | no disponible en esta ficha | imagen 640x640 | no disponible en esta ficha | Hugging Face |
| DETR / RT-DETR variantes | Detectores transformer | no disponible | imagen | Apache 2.0 (según variante) | repositorios y Hugging Face |

No se dispone de resultados comparativos de mAP entre estas alternativas en la información proporcionada; la ventaja práctica de esta versión es la ejecución en dispositivo vía LiteRT.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento o tool calling.
- El grafo B en WebGPU produce salidas que difieren de CPU (diferencia relativa máxima 4,3e+04), por lo que no debe usarse en producción en navegador sin verificación.
- En WebGPU, el grafo B es más rápido (25,7 ms) que el A (47,1 ms) en el M4 Max, pero la corrección numérica está comprometida; el criterio de aceptación recomendado es IoU de detección sobre imágenes reales, no la correlación de tensores.
- Existe un bug conocido del delegado Mali con fan-out de tensores 3D `[1,N,256]`, que obligó a rediseñar el grafo A; futuras conversiones deben evitarlo.
- Riesgo de falsos positivos y alucinaciones de detección mitigado parcialmente por sigmoid + umbral + NMS en host; requiere calibrar umbrales por caso de uso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a `ustc-community/dfine-small-coco`; conviene revisar la ficha del modelo base para condiciones adicionales.
- No se han publicado métricas de precisión (mAP) en esta conversión, por lo que no se garantiza que coincida exactamente con el modelo original.
- No hay información sobre sesgos del modelo; al entrenarse sobre COCO, hereda los sesgos y clases limitadas (80 clases) del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/D-FINE-S-LiteRT
- Repositorio D-FINE (USTC): https://github.com/Peterande/D-FINE
- Modelo base: https://huggingface.co/ustc-community/dfine-small-coco
- Registro de mediciones edge-compat (grafo A): https://github.com/john-rocky/edge-compat/blob/main/cards/d-fine-s__dfine_grapha_fp16/CARD.md
- Registro de mediciones edge-compat (grafo B): https://github.com/john-rocky/edge-compat/blob/main/cards/d-fine-s__dfine_graphb_fp16/CARD.md
- Muestras de object_detection en litert-samples: no disponible URL directa en la información
