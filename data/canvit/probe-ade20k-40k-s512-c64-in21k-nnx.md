# canvit/probe-ade20k-40k-s512-c64-in21k-nnx

## Resumen

El modelo `canvit/probe-ade20k-40k-s512-c64-in21k-nnx` es una sonda de segmentación semántica (linear probe) para ADE20K, empaquetada en el formato de la librería `canvit-nnx` (JAX/Flax NNX). No se trata de un modelo autónomo: es la cabeza de segmentación que se carga junto al checkpoint de CanViT, el Canvas Vision Transformer, un modelo fundacional de visión activa que percibe una escena mediante una secuencia de vistazos (glimpses) y la reconstruye sobre un lienzo (canvas) de memoria global.

CanViT, desarrollado por investigadores del grupo de Suresh Krishna en la Universidad de Montreal (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand, B. Suresh Krishna), se presenta en NeurIPS 2026 y propone un paradigma alternativo a los ViT de atención global: en lugar de procesar la imagen completa de una vez, el modelo muestrea parches en coordenadas arbitrarias y acumula la información en un canvas espacial de 64 × 64 celdas. Esta sonda concreta se entrenó sobre ADE20K con escenas de 512 px y vistazos de 128 px, y expone 150 clases semánticas.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de evaluación reproducible en JAX para segmentación con visión activa; por otro, ilustra el formato de publicación de la familia CanViT, donde el backbone y las sondas se distribuyen por separado. El número de parámetros reportado en safetensors (159.894) corresponde únicamente a la cabeza de segmentación, no al backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear probe (cabeza de segmentación) sobre Canvas Vision Transformer (CanViT) |
| Parametros totales | 159.894 (solo la sonda; el backbone CanViT se distribuye aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); canvas de 64 × 64 celdas, escenas de 512 px, vistazos de 128 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (el backbone CanViT se destila de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors (backend JAX / Flax NNX) |

## Arquitectura y entrenamiento

La sonda es una cabeza lineal de segmentación semántica que se aplica sobre las representaciones del canvas de CanViT. El backbone CanViT es un vision transformer de visión activa: recibe vistazos de 128 px muestreados en un viewpoint concreto, los codifica y los escribe en un canvas de 64 × 64 celdas que actúa como memoria espacial persistente de la escena. La sonda proyecta las características del canvas a 150 clases de ADE20K, produciendo logits de forma `[batch, 64, 64, 150]`.

El entrenamiento de CanViT se basa en destilación desde DINOv3, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de preentrenamiento ni si se emplearon técnicas de RLHF o DPO (poco probables en un modelo puramente visual). La sonda ADE20K se entrenó con escenas de 512 px, vistazos de 128 px y canvas de 64 × 64; el sufijo `40k` del identificador sugiere 40.000 pasos o muestras de entrenamiento, aunque este extremo no se confirma en la documentación.

## Capacidades

- Segmentación semántica densa sobre ADE20K con 150 clases, generando un mapa de logits de 64 × 64 sobre el canvas.
- Procesamiento de escenas mediante visión activa: selección de viewpoints y muestreo de vistazos en lugar de procesamiento global de la imagen.
- Memoria espacial persistente a través del canvas, que permite acumular información de múltiples vistazos.
- Integración con el ecosistema JAX / Flax NNX mediante la clase `CanViTForSemanticSegmentation`.
- Carga combinada de backbone y sonda con `from_pretrained_with_probe`.
- Soporte de viewpoint `full_scene` para inferencia sobre la escena completa en un solo paso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Segmentación semántica de imágenes aéreas o de satélite: el canvas de 64 × 64 y los vistazos de 128 px permiten cubrir escenas de 512 px con un coste de cómputo controlado, útil para cartografía de coberturas del suelo con las 150 clases de ADE20K.
- Evaluación de modelos fundacionales de visión activa: la sonda sirve como benchmark reproducible para medir la calidad de las representaciones del canvas de CanViT frente a otros backbones.
- Investigación en eficiencia computacional: al procesar vistazos en lugar de la imagen completa, el modelo es adecuado para estudiar el compromiso entre número de vistazos y precisión de segmentación.
- Prototipado en robótica con percepción activa: el paradigma de vistazos secuenciales encaja con cámaras que exploran una escena y necesitan mantener memoria espacial.
- Segmentación de interiores y escenas urbanas: ADE20K cubre clases como paredes, suelos, muebles, vehículos y vegetación, lo que permite aplicaciones en análisis de imágenes de interior y exterior.
- Reproducción de experimentos en JAX: investigadores que trabajan con Flax NNX pueden cargar el checkpoint directamente sin conversión a PyTorch, facilitando la comparación con otros modelos del ecosistema JAX.
- Docencia y divulgación: ejemplo compacto de cómo se publica una sonda de segmentación separada del backbone en el formato `canvit-nnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la sonda tiene 159.894 parámetros (menos de 1 MB en FP32), por lo que su huella es despreciable; el consumo real depende del backbone CanViT, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: cualquier GPU compatible con JAX (NVIDIA con CUDA, TPU, o CPU para pruebas). Para el backbone se recomienda al menos una GPU con memoria suficiente para el canvas de 64 × 64 y los vistazos de 128 px, aunque no se especifican cifras.
- Cabe en GPU de consumo: sí, la sonda por sí sola cabe en cualquier GPU consumer; el backbone requiere verificar su tamaño.
- Opciones de despliegue: JAX / Flax NNX con la librería `canvit-nnx` (instalación vía `uv add canvit-nnx`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c64-in21k-nnx | Sonda lineal sobre CanViT | 159.894 (sonda) | Canvas 64 × 64, escenas 512 px | MIT | Hugging Face |
| Segment Anything (SAM) | Modelo de segmentación promptable | no disponible en la información | Imágenes de alta resolución | Apache 2.0 | Meta AI |
| DINOv3 + cabeza lineal | Backbone ViT con sonda | no disponible en la información | Imagen completa | DINOv3 License | Meta AI |

La comparación directa es limitada porque esta sonda no es un modelo autónomo y depende del backbone CanViT. SAM resuelve una tarea distinta (segmentación promptable, no semántica cerrada) y DINOv3 es el origen de la destilación de CanViT, por lo que la comparación más justa sería contra otras sondas ADE20K sobre backbones ViT, cuyos datos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La sonda no funciona de forma aislada: requiere cargar el checkpoint de CanViT (`canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-nnx`) junto con ella.
- El número de parámetros reportado (159.894) corresponde solo a la cabeza de segmentación; no debe interpretarse como el tamaño total del sistema.
- El modelo está limitado a las 150 clases de ADE20K; no generaliza a categorías fuera de ese conjunto.
- La geometría de ejemplo (512 px de escena, 128 px de vistazo, canvas 64 × 64) condiciona el rendimiento; otras resoluciones pueden requerir ajustes.
- El backbone se destila de DINOv3, cuya licencia (DINOv3 License) puede imponer restricciones adicionales al uso comercial del conjunto, aunque la sonda se publique como MIT.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de segmentación, el riesgo principal es la clasificación errónea de píxeles en clases ambiguas o poco representadas.
- No hay información sobre cuantización, por lo que el despliegue en entornos con memoria limitada debe validarse empíricamente.
- El repositorio tiene 0.0 GB de tamaño y 101 descargas, lo que sugiere un artefacto pequeño y de nicho; conviene verificar la integridad del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k-nnx
- Modelo base: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Checkpoint CanViT: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-nnx
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
