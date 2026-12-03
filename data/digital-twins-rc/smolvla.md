# digital-twins-rc/smolvla

## Resumen

SmolVLA es un modelo de política robótica (vision-language-action, VLA) desarrollado por el equipo digital-twins-rc para el hackathon Reality Check. Se trata de un ajuste fino de lerobot/smolvla_base, que a su vez se construye sobre el backbone SmolVLM2-500M-Video-Instruct de Hugging Face. El modelo resuelve el problema de traducir instrucciones en lenguaje natural e imágenes de cámara en acciones de control para un robot, permitiendo manipulación guiada por lenguaje.

La relevancia de esta publicación es acotada: no es un modelo de propósito general, sino un artefacto de competición con pesos entrenados sobre un dataset concreto (w3joe/reality-check-dataset, run `clean1`, checkpoint `last`). El repositorio incluye tanto la política entrenada como una copia sin modificar del backbone SmolVLM2 de 500M de parámetros, empaquetada porque el entorno de evaluación del hackathon opera sin conexión a red.

Arquitectónicamente combina un modelo de visión-lenguaje compacto (SmolVLM2, aproximadamente 500M de parámetros) con una cabeza de acción que produce comandos motores. El repositorio ocupa 9,0 GB y se distribuye en formatos safetensors y ONNX bajo licencia Apache-2.0. No se dispone de información sobre el número total de parámetros de la política completa, la longitud de contexto efectiva ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); backbone SmolVLM2-500M-Video-Instruct con cabeza de política |
| Parametros totales | no disponible (backbone: ~500M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA: un backbone de visión-lenguaje (SmolVLM2-500M-Video-Instruct, copia sin modificar incluida en el repositorio) procesa observaciones visuales e instrucciones textuales, y una cabeza de acción añadida por SmolVLA genera comandos motores. SmolVLA está integrado en la librería LeRobot, orientada a políticas robóticas reproducibles.

El ajuste fino se realizó sobre el dataset w3joe/reality-check-dataset, en la ejecución `clean1` y tomando el checkpoint `last`. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia integración VLA y la exportación a ONNX para despliegue.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural.
- Procesamiento de entrada de vídeo/imagen mediante el backbone SmolVLM2-500M-Video-Instruct.
- Ejecución de políticas de manipulación entrenadas para el entorno del dataset Reality Check.
- Exportación a ONNX para inferencia en entornos sin dependencias de PyTorch.
- Integración con el ecosistema LeRobot para carga y ejecución de políticas.
- Capacidades de tool calling, agentes, matemáticas o razonamiento multi-paso: no disponibles (fuera del alcance del modelo).

## Casos de uso

- Manipulación robótica guiada por lenguaje: el modelo recibe una instrucción textual y la observación de cámara del robot y emite comandos motores, adecuado para tareas de pick-and-place en entornos controlados.
- Reproducción de experimentos del hackathon Reality Check: permite a otros equipos cargar los pesos y comparar resultados bajo el mismo entorno de evaluación offline.
- Evaluación de políticas VLA en investigación: sirve como referencia de un ajuste fino concreto de SmolVLA sobre un dataset específico para estudiar variabilidad de resultados.
- Despliegue en hardware embebido: la exportación ONNX y el backbone de 500M facilitan la ejecución en dispositivos con recursos limitados frente a VLA de mayor tamaño.
- Integración en pipelines LeRobot: el formato y la librería permiten incorporar la política a flujos de entrenamiento y evaluación existentes.
- Docencia y prototipado de robótica: el tamaño compacto del backbone y la licencia permisiva facilitan su uso en entornos académicos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone de ~500M de parámetros sugiere un consumo moderado (del orden de unos pocos GB en fp16), pero la política completa y el tamaño del repositorio (9,0 GB) no permiten una estimación fiable.
- GPU recomendadas: no disponibles. Por el tamaño del backbone, es plausible su ejecución en GPU consumer, aunque no se confirma en la información.
- Cabe en GPU consumer: probablemente sí para el backbone; sin confirmación para la política completa.
- Opciones de despliegue: LeRobot (librería nativa), ONNX Runtime para los pesos exportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| digital-twins-rc/smolvla | no disponible (backbone ~500M) | no disponible | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500M | no disponible | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos referenciados en la información disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo de competición: los pesos están entrenados para el entorno y dataset del hackathon Reality Check, por lo que su generalización a otras tareas robóticas es limitada.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento que permita evaluar su calidad frente a alternativas.
- Dataset de entrenamiento específico (run `clean1`, checkpoint `last`): puede presentar sobreajuste a las condiciones de dicho dataset.
- Idiomas soportados no especificados: no se puede garantizar el comportamiento con instrucciones en castellano u otros idiomas.
- Sesgos y alucinaciones: no documentados; en modelos VLA el riesgo se traduce en acciones incorrectas o inseguras ante entradas fuera de distribución.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la ausencia de garantías y de documentación técnica completa desaconseja su uso en producción sin validación exhaustiva.
- Repositorio de gran tamaño (9,0 GB) que incluye una copia duplicada del backbone, lo que incrementa los requisitos de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digital-twins-rc/smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/w3joe/reality-check-dataset
- Backbone: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
