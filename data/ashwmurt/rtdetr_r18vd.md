# ashwmurt/rtdetr_r18vd

## Resumen

RT-DETR-R18vd es un detector de objetos transformer en tiempo real, sin NMS, con backbone ResNet-18. Esta ficha corresponde a la receta publicada por el usuario ashwmurt en Hugging Face, derivada de la implementación original de RT-DETR y empaquetada como receta independiente compatible con la CLI de Qualcomm AI Hub Models. El modelo original está preentrenado sobre COCO y Objects365 y resuelve la detección end-to-end con consultas aprendidas, evitando el paso de supresión no máxima (NMS) que lastra la latencia de los detectores densos tipo YOLO.

La relevancia de esta publicación no está en un modelo nuevo, sino en su empaquetado para despliegue en dispositivo: puede registrarse con `qai-hub-models`, exportarse a formatos de runtime edge (TensorFlow Lite, ONNX Runtime o Qualcomm AI Engine Direct) y perfilarse o evaluarse en dispositivos Snapdragon reales a través de Qualcomm AI Hub Workbench. El repo ocupa 0,1 GB, se distribuye como pesos PyTorch y bajo licencia Apache-2.0. La longitud de contexto y el número de parámetros no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (detector transformer end-to-end sin NMS) con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la model card; exporta a TensorFlow Lite, ONNX Runtime y Qualcomm AI Engine Direct |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (repo de 0,1 GB) |
| Tarea | object-detection |
| Backbone | ResNet-18 |
| Preentrenamiento | COCO + Objects365 |

## Arquitectura y entrenamiento

RT-DETR es un DETR de tiempo real: emplea un codificador de imagen eficiente y un decodificador transformer que refina un conjunto fijo de consultas de objeto hasta producir las cajas y clases finales, de modo que la detección es end-to-end y no requiere NMS posterior. La variante R18vd usa un backbone ResNet-18, lo que reduce el coste computacional frente a las variantes con backbone ResNet-50 o ResNet-101 del mismo linaje. El artículo de referencia es "DETRs Beat YOLOs on Real-time Object Detection" (arXiv:2304.08069) y la implementación base es el repositorio lyuwenyu/RT-DETR.

El entrenamiento declarado en la model card es sobre COCO y Objects365, aunque no se detallan el número de tokens, la composición exacta del dataset, la fase de ajuste fino ni si hubo técnicas de alineación o supervisión adicional. Tampoco se documenta la configuración de aumentos de datos ni el coste de entrenamiento. La contribución concreta de esta publicación es el empaquetado reproducible para Qualcomm AI Hub: registro, instalación de dependencias, demo local en PyTorch y exportación para despliegue en dispositivo a través de Workbench.

## Capacidades

- Deteccion de objetos en imagenes con salida end-to-end (cajas y clases sin NMS).
- Inferencia en tiempo real sobre backbone ResNet-18, adecuada para dispositivos edge.
- Exportacion a formatos de runtime edge: TensorFlow Lite, ONNX Runtime y Qualcomm AI Engine Direct.
- Perfilado y evaluacion en dispositivos Snapdragon reales mediante Qualcomm AI Hub Workbench.
- Ejecucion local en PyTorch mediante la CLI `qai-hub-models demo rtdetr_r18vd`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Deteccion de objetos en Android: el modelo se exporta a TensorFlow Lite o Qualcomm AI Engine Direct y se integra en una aplicación Android para detección en tiempo real con la CPU/GPU/NPU del dispositivo.
- Vigilancia y analitica de video en camaras IP: el detector procesa fotogramas en streaming y al eliminar NMS reduce la latencia por fotograma en dispositivos de borde.
- Automocion y robótica embarcada: detección de obstáculos o personas en plataformas con Snapdragon, con la ventaja de un backbone ResNet-18 de bajo coste.
- Control de calidad en fabricación: inspección visual en cadenas de producción usando la exportación a ONNX Runtime o TensorFlow Lite para ejecución en hardware dedicado.
- Prototipado de modelos de visión con Qualcomm AI Hub Models: la receta sirve como plantilla reproducible para registrar, perfilar y evaluar modelos en dispositivos reales vía Workbench.
- Investigación y benchmarks de detectores sin NMS: el modelo permite comparar el coste de latencia y precisión de RT-DETR frente a detectores densos en dispositivos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, latencia ni throughput; únicamente indica que el modelo se puede perfilar y evaluar en dispositivos Snapdragon mediante Qualcomm AI Hub Workbench.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo pesa 0,1 GB y el backbone es ResNet-18, por lo que la inferencia cabe en GPU consumer.
- GPU recomendadas: no especificadas por el autor; para el perfilado oficial se usa Qualcomm AI Hub Workbench con dispositivos Snapdragon en la nube.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no hay medidas publicadas.
- Opciones de despliegue: PyTorch local, TensorFlow Lite, ONNX Runtime y Qualcomm AI Engine Direct; el flujo de registro y exportación se gestiona con la CLI `qai-hub-models`.
- Latencia y throughput: no disponibles; deben medirse con `qai-hub-models export` y el perfilado de Workbench en el dispositivo objetivo.

## Comparativa con modelos similares

| Modelo | Backbone | NMS | Licencia | Disponibilidad |
|---|---|---|---|---|
| RT-DETR-R18vd (esta receta) | ResNet-18 | No | Apache-2.0 | Hugging Face (ashwmurt/rtdetr_r18vd) |
| RT-DETR-R18vd original (PekingU) | ResNet-18 | No | Según enlace de licencia del original | Hugging Face (PekingU/rtdetr_r18vd_coco_o365) |
| RT-DETR-R50 / R101 | ResNet-50 / ResNet-101 | No | Según implementación original | Repositorio lyuwenyu/RT-DETR |
| Detectores tipo YOLO de tiempo real | Varios | Sí | Variable | Múltiples repositorios |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un detector de objetos: no genera texto, no razona, no soporta tool calling ni agentes.
- No se documentan sesgos ni la composición del dataset de entrenamiento, más allá de COCO y Objects365.
- Riesgo de alucinación de detecciones inherente a los detectores; no hay métricas publicadas que permitan cuantificar falsos positivos.
- El rendimiento en dominios fuera de COCO/Objects365 no está evaluado en la información disponible.
- La receta depende de Qualcomm AI Hub Models y su CLI; la versión de Python soportada es 3.10 <= versión < 3.14.
- El perfilado en dispositivo requiere cuenta y token de API de Qualcomm AI Hub Workbench.
- La licencia de la implementación original de RT-DETR-R18vd debe consultarse en el enlace a PekingU/rtdetr_r18vd_coco_o365; esta receta declara Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/ashwmurt/rtdetr_r18vd
- Paper: https://arxiv.org/abs/2304.08069
- Implementación original: https://github.com/lyuwenyu/RT-DETR
- Qualcomm AI Hub Models: https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentación de Workbench: https://workbench.aihub.qualcomm.com/docs/
- Modelo original en Hugging Face: https://huggingface.co/PekingU/rtdetr_r18vd_coco_o365
- Comunidad Slack de AI Hub: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: ai-hub-support@qti.qualcomm.com
