# litert-community/RF-DETR-Seg-Nano-LiteRT

## Resumen

RF-DETR-Seg Nano LiteRT es una conversión del modelo de segmentación de instancias RF-DETR-Seg Nano de Roboflow, empaquetado en formato LiteRT (TFLite) para ejecución íntegra en GPU móvil mediante el delegado ML Drift. El modelo original pertenece a la familia DETR e incorpora un backbone DINOv2-S/12, un decodificador con atención deformable y una cabeza de máscaras de estilo ConvNeXt, con 33,6 millones de parámetros y un AP50 de segmentación sobre COCO de 63,0. La conversión la mantiene la comunidad litert-community y está publicada bajo licencia Apache 2.0.

El interés de esta versión radica en que el modelo original no es directamente compatible con aceleradores GPU: el muestreo deformable se traduce en operaciones GATHER_ND, la selección de consultas en dos etapas genera TOPK/GATHER, la atención SDPA se convierte en multiplicaciones batched de rango 3 y varias constantes grandes horneadas en el grafo se ejecutan de forma incorrecta en el delegado. La conversión reescribe el grafo operación a operación con litert-torch y lo divide en dos subgrafos GPU con un pequeño paso de host intermedio, consiguiendo latencias de decenas de milisegundos en dispositivos móviles de gama alta.

El resultado es un segmentador de instancias listo para producción en el dispositivo, sin fallback a CPU ni a ONNX, con pesos en fp16 y un tamaño total de repositorio de 0,1 GB. La entrada es una imagen RGB de 312×312 píxeles y la salida son hasta 100 instancias con cajas, logits de clase y máscaras de 78×78.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DETR con backbone DINOv2-S/12, decodificador de atención deformable y cabeza de máscaras estilo ConvNeXt |
| Parámetros totales | 33,6 M (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 312×312 px) |
| Tipos de cuantización | fp16 (grafos A y B en fp16) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT/TFLite (`rfdetrseg_graphA_fp16.tflite`, `rfdetrseg_graphB_fp16.tflite`) más constantes en `.bin` float32 |
| Entrada | imagen `[1,3,312,312]` RGB, normalización ImageNet (media 0.485/0.456/0.406, desviación 0.229/0.224/0.225) |
| Salidas | `boxes[1,100,4]` (cxcywh en [0,1]), `logits[1,100,91]`, `masks[1,100,78,78]` |
| Clases | 91 (COCO) |
| Tamaño de grafos | 47,0 MB (grafo A) + 14,8 MB (grafo B) |
| Runtime | LiteRT 2.2.0 (móvil), LiteRT.js 2.5.3 (navegador), ai_edge_litert (Python) |

## Arquitectura y entrenamiento

El modelo base es RF-DETR-Seg Nano de Roboflow (versión rf-detr 1.9.3), un segmentador de instancias de la familia DETR. El backbone es DINOv2-S/12, que extrae características de la imagen de 312×312; el codificador y las cabezas de propuesta producen 676 consultas con logits de clase y deltas de caja, y el decodificador con atención deformable refina 100 consultas finales que alimentan las cabezas de caja, clase y máscara. La cabeza de máscaras sigue un diseño ConvNeXt y genera máscaras de 78×78 por instancia. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron etapas de ajuste fino con RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La innovación técnica de esta ficha no está en el entrenamiento sino en la conversión. El grafo original se reescribe operación a operación y se divide en dos grafos GPU. El grafo A (backbone, codificador y cabezas de propuesta) emite `enc_class`, `enc_delta` y dos copias de `memory`; el paso de host divide `memory` entre dos, combina la rejilla de propuestas (26×26, con `cxcy = (grid+0.5)/26` y `wh = 0.05`, independiente de la imagen), selecciona las 100 mejores por puntuación máxima de clase, aplica gather y reparametriza con `refpoint_embed`. El grafo B (decodificador y cabezas de caja, clase y máscara) recibe `memory`, `refpoint` y `query_feat`. Tres constantes (embedding cls+pos, pos-embed de parches y query embedding del decodificador) se inyectan como entradas en tiempo de ejecución desde ficheros `.bin` porque el delegado GPU ML Drift ejecuta incorrectamente cadenas que consumen constantes grandes horneadas en el grafo, con independencia de la precisión. El postproceso final (sigmoide, umbral y NMS por clase) se ejecuta en el host; una máscara se considera interior cuando el logit es mayor que cero.

## Capacidades

- Segmentación de instancias: detecta y segmenta hasta 100 objetos por imagen, con máscara por instancia, caja delimitadora y clase COCO.
- Detección de objetos: las cajas y los logits de clase permiten usar el modelo como detector aunque no se necesiten las máscaras.
- Inferencia en el dispositivo: ejecución completa en GPU móvil (ML Drift), NPU (QNN/HTP) o CPU (XNNPACK) sin dependencia de servidores.
- Ejecución en navegador: soporte mediante LiteRT.js y WebGPU, con salidas que difieren de la referencia CPU (diferencia relativa máxima de 0,19 en el grafo A y 15 en el grafo B).
- Ejecución en placas embebidas: validado en Raspberry Pi 5 con CPU y XNNPACK a 4 hilos.
- Sin capacidades de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es un modelo puramente visual.
- No dispone de modo thinking, visión generativa, audio ni generación de lenguaje.

## Casos de uso

- Inspección visual en fábrica: el modelo segmenta piezas y defectos sobre imágenes de 312×312 en la propia línea de producción, con latencias de 22,7–64,1 ms en un Galaxy S26, lo que permite descartar unidades defectuosas sin enviar imágenes a la nube.
- Realidad aumentada móvil: la segmentación por instancia a 16,7 ms p50 en navegador con WebGPU permite superponer efectos o etiquetas sobre objetos detectados en tiempo real dentro de una aplicación web o Android.
- Análisis de imágenes en Raspberry Pi 5: con 325–695 ms p50 en CPU según el grafo, es adecuado para vigilancia de bajo consumo, conteo de objetos en almacenes o monitorización agrícola donde no hay GPU disponible.
- Aplicaciones de privacidad por diseño: al ejecutarse 100 % en el dispositivo, permite segmentar personas u objetos en fotos sin que las imágenes salgan del teléfono, útil en apps de edición o salud.
- Automatización de inventario con cámara: integrado en una app Android, detecta y segmenta productos en estanterías para actualizar stock; la ventana de 100 consultas y las 91 clases COCO cubren objetos cotidianos.
- Preprocesado para pipelines de visión: las máscaras y cajas generadas en el borde pueden enviarse a un servidor para tareas posteriores (OCR, clasificación fina) reduciendo el ancho de banda y la latencia.
- Prototipado rápido en navegador: con LiteRT.js y WebGPU se puede validar un flujo de segmentación en una página web antes de portarlo a Android, aunque debe tenerse en cuenta la divergencia numérica respecto a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, AP50) en la información proporcionada más allá del dato de la model card del modelo base (COCO seg AP50 63,0). Los datos disponibles son mediciones de latencia en dispositivo:

| Plataforma | Runtime y acelerador | Grafo A (p50) | Grafo B (p50) |
|---|---|---|---|
| Galaxy S26 | LiteRT 2.2.0, GPU ML Drift | 35,3 ms | 22,7 ms |
| Galaxy S26 | LiteRT 2.2.0, NPU QNN/HTP | 27,8 ms | 64,1 ms |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU XNNPACK 4 hilos | 695 ms | 325 ms |
| Chromium 151 en M4 Max | LiteRT.js 2.5.3, WebGPU | 24,9 ms | 16,7 ms |

Las mediciones de navegador presentan divergencia numérica respecto a CPU: diferencia relativa máxima de 0,19 en el grafo A y de 15 en el grafo B, por lo que la salida web no es equivalente bit a bit a la de referencia.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU de escritorio; en móvil, los dos grafos fp16 suman unos 62 MB de pesos, más buffers intermedios de `memory`, `enc_class`, `enc_delta`, `refpoint`, `boxes`, `logits` y `masks`.
- GPU recomendadas: GPU móvil compatible con ML Drift (validado en Galaxy S26 y Pixel 8a), NPU QNN/HTP en Snapdragon, GPU integrada vía WebGPU en navegador (validado en M4 Max) y CPU con XNNPACK en Raspberry Pi 5.
- GPU de consumo en escritorio: no se proporcionan datos de ejecución en RTX 4090, A100 o H100; el formato LiteRT está orientado a dispositivos y navegador, no a servidores con CUDA.
- Opciones de despliegue: LiteRT CompiledModel API en Android (Kotlin) y Python (`ai_edge_litert.compiled_model`), LiteRT.js con WebGPU en navegador, y ejecución en CPU con XNNPACK.
- Latencia y throughput: p50 de 22,7–35,3 ms por grafo en GPU móvil, 16,7–24,9 ms en WebGPU, 27,8–64,1 ms en NPU y 325–695 ms en CPU de Raspberry Pi 5; el paso de host (top-100, gather, reparametrización, sigmoide y NMS) añade un coste no cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| RF-DETR-Seg Nano LiteRT (esta ficha) | 33,6 M | 312×312 | no aplica | Apache 2.0 | Hugging Face, LiteRT | Segmentación de instancias en dispositivo, dos grafos GPU |
| Roboflow/rf-detr-seg-nano | 33,6 M | 312×312 | no aplica | Apache 2.0 | Hugging Face | Modelo base original, no compatible con GPU LiteRT sin reescritura |
| Otros segmentadores DETR de tamaño nano | no disponible | no disponible | no aplica | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas como Mask2Former, FastSAM o YOLO-seg en términos de precisión y latencia en dispositivo; esos datos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada por el tamaño nano: el AP50 de 63,0 sobre COCO indica un rendimiento modesto frente a segmentadores de mayor tamaño; objetos pequeños o muy solapados pueden segmentarse mal.
- Divergencia numérica en WebGPU: la salida del navegador difiere de la de CPU (diferencia relativa máxima de 15 en el grafo B), por lo que no debe asumirse equivalencia con la referencia.
- Dependencia del delegado ML Drift: la conversión está ajustada a un comportamiento concreto del delegado GPU; cambios de versión de LiteRT o del delegado pueden alterar resultados o romper la ejecución.
- Paso de host obligatorio: el pipeline no es un único grafo; requiere implementar en el host la división de `memory`, la combinación de propuestas, el top-100, el gather, la reparametrización y el NMS, lo que añade complejidad de integración y superficie de error.
- Constantes inyectadas en tiempo de ejecución: los ficheros `.bin` deben cargarse y escribirse en los buffers correctos; un error de orden o de tamaño produce salidas incorrectas sin aviso.
- Sin información sobre sesgos: no se dispone de datos sobre sesgos demográficos o de dominio del modelo base ni de esta conversión.
- Riesgo de alucinación visual: como todo detector, puede producir detecciones falsas con alta confianza en imágenes fuera de distribución; el umbral y el NMS deben calibrarse por aplicación.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y verificar las licencias de las dependencias (LiteRT, rf-detr) y de las imágenes de ejemplo.
- Idiomas no aplicables: no procesa texto; no debe usarse para tareas lingüísticas.
- Sin datos de entrenamiento ni de evaluación propios: no se han publicado métricas de esta conversión sobre COCO u otros conjuntos, solo latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/RF-DETR-Seg-Nano-LiteRT
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Registro de mediciones edge-compat (grafo A): https://github.com/john-rocky/edge-compat/blob/main/cards/rf-detr-seg-nano__rfdetrseg_grapha_fp16/CARD.md
- Registro de mediciones edge-compat (grafo B): https://github.com/john-rocky/edge-compat/blob/main/cards/rf-detr-seg-nano__rfdetrseg_graphb_fp16/CARD.md
- Imagen de ejemplo (Pexels): https://www.pexels.com/photo/1108099/
