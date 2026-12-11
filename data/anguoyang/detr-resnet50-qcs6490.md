# anguoyang/detr-resnet50-qcs6490

## Resumen

DETR-ResNet50 es un modelo de detección de objetos end-to-end que combina un backbone convolucional ResNet-50 con un transformer encoder-decoder y un mecanismo de consultas (queries) que predice directamente el conjunto de detecciones sin necesidad de anclas ni supresión no máxima (NMS). El repositorio `anguoyang/detr-resnet50-qcs6490` no publica pesos ni artefactos compilados: es una ficha de medición que documenta el primer perfil público de este modelo sobre el SoC Qualcomm QCS6490, en la placa Dragonwing RB3 Gen 2 Vision Kit.

La relevancia de esta entrada es de carácter práctico para despliegue en el borde: aporta un dato de latencia medido con el runtime QNN de Qualcomm (414,9 ms por imagen de 640×640, precisión fp32 sin cuantización explícita) obtenido mediante un único perfil de grafo con la API de Qualcomm AI Hub. El autor señala que no existía entrada previa para esta combinación de modelo y dispositivo en el `perf.yaml` de `qai-hub-models` 0.66.0.

Se trata, por tanto, de una referencia de rendimiento y metodología, no de un modelo entrenado por el autor. El modelo subyacente es el DETR original de Facebook AI Research, con licencia Apache-2.0 en su versión upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DETR: backbone ResNet-50 + transformer encoder-decoder con 100 object queries |
| Parámetros totales | no disponible (el ONNX exportado ocupa 168.617.491 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1×3×640×640) |
| Tipos de cuantización | fp32 (ONNX); el autor no aplicó cuantización explícita en la compilación |
| Idiomas soportados | no aplica (visión; etiquetas COCO en inglés) |
| Licencia | Apache-2.0 (modelo upstream); la ficha no redistribuye pesos |
| Formato de pesos | no se publican pesos; el autor exportó ONNX desde `qai-hub-models` 0.66.0 y compiló con QNN |

## Arquitectura y entrenamiento

DETR sustituye el pipeline clásico de detección (anclas, propuestas, NMS) por un enfoque de predicción de conjuntos: un backbone ResNet-50 extrae características, un transformer encoder las procesa globalmente y un decoder con 100 consultas aprendidas emite en paralelo las cajas y las clases. El entrenamiento original emplea una pérdida de matching bipartito húngaro, lo que elimina la necesidad de post-procesado NMS y simplifica el grafo de inferencia, algo especialmente útil en despliegues embebidos donde cada operador adicional cuesta latencia.

Esta ficha no aporta información sobre el dataset de entrenamiento, el número de tokens (no aplica) ni sobre fases de RLHF o ajuste fino. El autor únicamente documenta el proceso de exportación: ONNX generado a partir de la definición `detr_resnet50` de `qai-hub-models` 0.66.0 y compilado con las opciones por defecto de AI Hub, sin cuantización explícita, para su ejecución con el runtime QNN sobre el QCS6490.

## Capacidades

- Detección de objetos end-to-end en una sola pasada, con salida de 100 detecciones (cajas, logits de clase y clases).
- Predicción de conjuntos sin NMS ni generación de anclas, lo que reduce el post-procesado.
- Entrada de imagen RGB de 640×640 píxeles.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa ni audio.

## Casos de uso

- Detección de objetos en dispositivos de borde con QCS6490: el modelo se ejecuta íntegramente en el SoC con QNN, sin depender de la nube, lo que permite cámaras inteligentes y sensores con procesamiento local.
- Visión para robótica móvil y AGV: la salida de 100 detecciones por fotograma sirve para evitar obstáculos y localizar personas u objetos en tiempo casi real (≈2,4 fps a 414,9 ms por imagen).
- Analítica de vídeo en retail o industria: conteo de personas y productos sobre streams de cámara, aceptando la latencia de ~415 ms por fotograma.
- Prototipado de pipelines de detección en Qualcomm AI Hub: el dato publicado permite estimar el coste de integración antes de invertir en optimización o cuantización.
- Referencia para comparativas de hardware: sirve como punto de partida para medir el impacto de cuantizar a int8 o de reducir la resolución de entrada en el mismo dispositivo.
- Docencia e investigación en despliegue embebido: ejemplo reproducible de exportación ONNX → compilación QNN → perfilado, con identificadores de job públicos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 414,9 ms (414.869 µs) |
| Entrada | 1 × 3 × 640 × 640 |
| Salida | 100 detecciones (cajas, logits, clases) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones por defecto de AI Hub |
| Fecha de medición | 2026-11-25 |
| Jobs | compilación `jp2q72m4p`, perfilado `jp8d3l7x5` |

El propio autor advierte que se trata de una estimación por grafo (`execution_summary.estimated_inference_time`) y no de la latencia extremo a extremo de una aplicación. No se publican métricas de precisión (mAP, recall) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en el NPU/SoC del QCS6490, no en GPU dedicada.
- GPU recomendadas: no aplica para este despliegue; para inferencia en servidor con el DETR original se requieren GPU tipo A100, H100 o RTX 4090, aunque no hay datos medidos en esta ficha.
- Consumer GPU: el DETR-ResNet50 original (≈40 M de parámetros en el backbone más el transformer) cabe en GPUs de consumo con suficiente memoria, pero esta ficha no aporta cifras.
- Opciones de despliegue: Qualcomm AI Hub con runtime QNN sobre QCS6490; para el modelo upstream, PyTorch, ONNX Runtime o TensorRT.
- Latencia y throughput: 414,9 ms por imagen en QCS6490, equivalente a unos 2,4 fotogramas por segundo en fp32 sin cuantizar.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DETR-ResNet50 (esta ficha) | ResNet-50 + transformer, 100 queries | no disponible | 640×640 | Apache-2.0 (upstream) | Solo medición; sin pesos |
| DETR-ResNet50 upstream (Facebook) | ResNet-50 + transformer | ≈41 M | 800×1333 habitual | Apache-2.0 | Pesos en Hugging Face |
| YOLOv8n / YOLO11n | CNN, anchor-free | 3,2 M / 2,6 M | 640×640 | AGPL-3.0 o comercial | Pesos y exportaciones |
| Faster R-CNN ResNet-50 | CNN con RPN y NMS | ≈41 M | variable | Apache-2.0 (referencia) | Pesos en torchvision |

No se dispone de datos de rendimiento comparativos medidos en el QCS6490 para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La ficha no publica pesos, artefactos compilados ni código de inferencia: solo números y método.
- El dato de 414,9 ms es una estimación por grafo, no una latencia de aplicación; el rendimiento real puede diferir.
- Medición en fp32 sin cuantización: una compilación int8 podría reducir la latencia, pero no se ha medido.
- DETR original tiene dificultades conocidas con objetos pequeños y escenas densas, y converge más lento que detectores CNN modernos.
- El modelo está entrenado sobre COCO; su vocabulario de clases es limitado (80 categorías) y no cubre dominios especializados sin reentrenamiento.
- No hay información sobre sesgos demográficos o de clase del modelo subyentente; conviene evaluarlos antes de uso en producción.
- La licencia Apache-2.0 corresponde al modelo upstream; el uso comercial del despliegue en QCS6490 puede estar sujeto además a los términos de Qualcomm AI Hub y del SDK QNN.
- El autor ofrece servicios de evaluación e integración a través de forwarddeployedge.com, lo que conviene tener en cuenta al interpretar la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/detr-resnet50-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
- Modelo upstream DETR (Facebook AI Research): https://huggingface.co/facebook/detr-resnet-50
- Paper DETR: https://arxiv.org/abs/2005.12872
- Qualcomm AI Hub: https://aihub.qualcomm.com/
