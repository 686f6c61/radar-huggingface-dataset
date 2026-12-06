# canvit/probe-ade20k-40k-s512-c8-in21k

## Resumen

CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de los transformers de visión convencionales que procesan la imagen completa en una sola pasada, CanViT observa la escena mediante una secuencia de vistas parciales (glimpses) y acumula la información en un lienzo (canvas) de representación global. Este repositorio concreto no contiene el modelo base, sino una sonda lineal (linear probe) de segmentación semántica entrenada sobre las características congeladas del canvas de 8 × 8 del checkpoint base.

El modelo base es un ViT-B/16 adaptado a visión activa, preentrenado por destilación desde DINOv3 sobre un dataset de 21.000 clases (IN21k) con escenas de 512 px y glimpses de 128 px. La sonda aquí publicada añade una cabeza de segmentación (LayerNorm, dropout, BatchNorm y convolución 1 × 1) que proyecta las características del canvas a las 150 clases de ADE20K.

La relevancia de esta ficha es doble: por un lado documenta un checkpoint de evaluación de un paradigma emergente (visión activa) frente al paradigma pasivo dominante; por otro, sirve como referencia práctica para reproducir el protocolo de probing del paper y para integrar CanViT en pipelines de segmentación con recursos limitados, dado que el backbone permanece congelado y solo se entrena la sonda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con visión activa (canvas + glimpses); sonda lineal de segmentación sobre canvas 8 × 8 |
| Parametros totales | 159.894 (solo la sonda; el backbone ViT-B/16 se carga aparte desde el repo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); canvas de 8 × 8 celdas, escenas de 512 px, glimpses de 128 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo base admite las cuantizaciones estándar de PyTorch, no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (el backbone se destila de DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda es una cabeza de segmentación semántica compuesta por LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que mapea las características del canvas de 8 × 8 a 150 clases de ADE20K. Se entrena sobre las características congeladas del checkpoint base `canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`, que es un ViT-B/16 con parches de 16 px, preentrenado por destilación desde DINOv3 sobre IN21k con escenas de 512 px y glimpses de 128 px.

El entrenamiento de la sonda sigue el protocolo del paper: 40.000 pasos con batch de 16, AdamW con learning rate máximo 0,0003 y weight decay 0,001, warmup lineal de 1.500 pasos seguido de decaimiento coseno, precisión bfloat16 con autocast. Cada rollout simula 10 glimpses de 128 px muestreados con viewpoints R-IID sobre escenas de 512 px. La aumentación replica las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteo horizontal con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 27.000, seleccionado por mIoU en validación de ADE20K.

## Capacidades

- Segmentación semántica de 150 clases sobre el dataset ADE20K a partir de las características del canvas de CanViT.
- Procesamiento de escenas de 512 px mediante secuencia de 10 glimpses de 128 px con viewpoints R-IID.
- Acumulación de información en un canvas de 8 × 8 celdas que actúa como memoria espacial de la escena.
- Integración con el ecosistema `canvit-pytorch` (versión >= 0.2) mediante `CanViTForSemanticSegmentation.from_pretrained_with_probe`.
- Inferencia en modo evaluación con `torch.inference_mode()` y estado inicializable por batch (`init_state`).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Evaluación de representaciones de visión activa: la sonda permite medir la calidad de las características del canvas de CanViT sin reentrenar el backbone, útil para comparar checkpoints o configuraciones de preentrenamiento en investigación.
- Segmentación semántica de interiores y escenas (ADE20K): adecuada para tareas de comprensión de escenas en robótica doméstica o análisis de imágenes de interior, con 150 clases etiquetadas en `CLASS_NAMES`.
- Prototipado rápido de pipelines de segmentación: al ser una sonda lineal sobre features congeladas, el coste de entrenamiento y de inferencia es mínimo comparado con un fine-tuning completo.
- Baseline en benchmarks de segmentación: sirve como referencia para comparar arquitecturas de visión activa frente a ViT pasivos en el protocolo estándar de ADE20K.
- Investigación en memoria visual y atención activa: el canvas de 8 × 8 y la secuencia de glimpses permiten estudiar cómo se acumula información espacial a lo largo de múltiples vistas.
- Despliegue en entornos con recursos limitados: el backbone congelado más una sonda de 160 K parámetros permite ejecutar segmentación en GPUs de gama media sin necesidad de fine-tuning del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el checkpoint publicado (paso 27.000) fue seleccionado por mIoU en validación de ADE20K, pero no reporta el valor numérico ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone ViT-B/16 congelado más la sonda de 160 K parámetros requiere típicamente menos de 4 GB en fp16 para escenas de 512 px, pero este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone (ViT-B/16) es compatible con GPUs consumer de gama media-alta.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone, aunque no hay confirmación oficial.
- Opciones de despliegue: `canvit-pytorch >= 0.2` (instalable con `uv add "canvit-pytorch>=0.2"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c8-in21k | Sonda lineal sobre ViT-B/16 de visión activa | 159.894 (sonda) + backbone ViT-B/16 | Canvas 8 × 8, escenas 512 px | MIT (backbone DINOv3 License) | Hugging Face, 96 descargas |
| DINOv3 (ViT-B/16) | ViT pasivo auto-supervisado | ~86 M | Resolución variable | DINOv3 License | Hugging Face / GitHub |
| Segment Anything (SAM) | Segmentación promptable | ~90 M (ViT-B) | Resolución variable | Apache 2.0 | Hugging Face / GitHub |

La comparación directa con DINOv3 es pertinente porque CanViT se destila de él; la diferencia clave es el paradigma activo (secuencia de glimpses) frente al pasivo (imagen completa). SAM se incluye como referencia de segmentación, aunque su tarea es promptable y no semántica de 150 clases. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente la sonda; el backbone debe cargarse por separado desde el repo base, lo que añade complejidad de despliegue.
- Solo cubre las 150 clases de ADE20K; no generaliza a otras taxonomías sin reentrenar la sonda.
- El protocolo de inferencia exige simular la secuencia de glimpses y viewpoints; no es un modelo de segmentación de un solo paso.
- Riesgo de sesgos heredados del preentrenamiento en IN21k y del dataset ADE20K (predominio de escenas de interiores y exteriores de ciertas regiones).
- La licencia MIT de la sonda no exime del cumplimiento de la DINOv3 License del backbone, que puede imponer restricciones adicionales para uso comercial.
- No hay resultados de benchmarks publicados que permitan estimar la calidad real de la segmentación.
- Modelo de investigación con muy pocas descargas (96) y sin likes; no hay evidencia de uso en producción.
- La model card advierte de que la versión 0.1 de `canvit-pytorch` requiere `revision="canvit-pytorch-0.1"`, lo que puede provocar errores de carga si no se especifica.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c8-in21k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (repositorio): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
