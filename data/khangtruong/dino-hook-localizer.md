# KhangTruong/dino-hook-localizer

## Resumen

`dino-hook-localizer` es un conjunto de checkpoints de investigación publicados por el usuario KhangTruong para la tarea de localización de manipulaciones en imágenes (image manipulation localization): detectar y segmentar qué región de una imagen ha sido alterada. El modelo combina un backbone DINOv3 ViT-L/16 (cargado desde `timm`), adaptadores LoRA entrenados y una cabeza de segmentación basada en ViT-Hook con FPN, con inferencia a 768 píxeles.

El repositorio incluye dos etapas de entrenamiento: `stageB_lora640/checkpoint_best.pt` (checkpoint evaluado, con LoRA sobre el backbone) y `stageA_frozen_lora448/` (primera etapa con el backbone congelado y solo la cabeza entrenada). El autor indica explícitamente que este modelo obtiene un rendimiento inferior al especialista DINOv3+LoRA en el protocolo MVSS-v1 (0,610 frente a 0,638 de IoU), por lo que debe considerarse un checkpoint de investigación y no un modelo listo para producción.

Es relevante como referencia reproducible de una receta de entrenamiento concreta (código, receta y resultados publicados en la rama `research/dino-hook-localizer` del repositorio `khangtruong-ui/ai-detection-unet-gpu`), y porque muestra el uso de adaptadores LoRA sobre un backbone de visión autosupervisado de gran tamaño para una tarea densa de segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 (backbone) + LoRA + cabeza ViT-Hook + FPN |
| Parametros totales | no disponible (el repo ocupa 7,1 GB; solo se almacenan los tensores entrenados, el backbone se carga desde `timm`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; inferencia a 768 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | dinov3-license (licencia de DINOv3 de Meta) |
| Formato de pesos | checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone DINOv3 ViT-L/16, un Vision Transformer de DINOv3 con parches de 16x16, sobre el que se aplican adaptadores LoRA. La cabeza de predicción es un ViT-Hook con un FPN (Feature Pyramid Network), un diseño habitual para segmentación densa que permite combinar características de múltiples escalas y producir mapas de probabilidad por píxel de la región manipulada.

El entrenamiento se organiza en dos etapas: `stageA_frozen_lora448`, en la que el backbone permanece congelado y solo se entrena la cabeza, y `stageB_lora640`, en la que se entrena con LoRA y se evalúa a 768 px. El repositorio incluye además mapas de probabilidad en caché, puntuaciones y los informes oficiales de evaluación cruzada. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Localización de manipulaciones en imágenes: genera mapas de probabilidad por píxel que indican las regiones alteradas.
- Segmentación densa mediante cabeza ViT-Hook + FPN con predicciones a nivel de píxel.
- Aprovechamiento de características de un backbone de visión autosupervisado (DINOv3 ViT-L/16) cargado desde `timm`.
- Adaptación eficiente mediante LoRA, lo que permite almacenar solo los tensores entrenados en lugar del backbone completo.
- Evaluación reproducible con mapas de probabilidad en caché y puntuaciones incluidas en el repositorio.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Detección de retoque y falsificación en imágenes de prensa: el modelo produce mapas de probabilidad que permiten señalar visualmente las zonas manipuladas para revisión editorial.
- Verificación de integridad en imágenes de documentos: aplicar el localizador para destacar regiones sospechosas antes de una revisión humana en flujos de digitalización.
- Investigación en forense de imágenes: usar los checkpoints y la receta publicada como línea base reproducible para comparar métodos de localización bajo el protocolo MVSS-v1.
- Análisis de imágenes de productos en comercio electrónico: detectar ediciones en fotografías de catálogo que puedan inducir a error al comprador.
- Auditoría de contenido en plataformas: integrar el modelo como primer filtro que prioriza imágenes con alta puntuación de manipulación para revisión posterior.
- Experimentación con adaptadores LoRA sobre backbones de visión: el repositorio sirve como ejemplo práctico de entrenamiento en dos etapas (cabeza congelada y luego LoRA) para tareas de segmentación.
- Evaluación comparativa de cabezas de segmentación: los informes de evaluación cruzada incluidos permiten contrastar ViT-Hook + FPN frente a otras arquitecturas de cabeza.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es el resultado en el protocolo MVSS-v1:

| Modelo | Metrica | Valor |
|---|---|---|
| dino-hook-localizer (stageB_lora640) | IoU (MVSS-v1) | 0,610 |
| Especialista DINOv3+LoRA | IoU (MVSS-v1) | 0,638 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de visión de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 7,1 GB, pero solo contiene los tensores entrenados; el backbone DINOv3 ViT-L/16 se carga aparte desde `timm`, por lo que el consumo real depende del backbone completo más la cabeza.
- GPU recomendadas: no disponible. Por el tamaño del backbone (ViT-L) y la resolución de inferencia (768 px), se requiere una GPU con memoria suficiente para un ViT-L a esa resolución; no hay datos publicados que confirmen modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia en PyTorch con el backbone cargado desde `timm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto / resolucion | Rendimiento (MVSS-v1 IoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dino-hook-localizer | DINOv3 ViT-L/16 + LoRA + ViT-Hook + FPN | Inferencia a 768 px | 0,610 | dinov3-license | Hugging Face (KhangTruong/dino-hook-localizer) |
| Especialista DINOv3+LoRA | DINOv3 + LoRA | no disponible | 0,638 | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de localización de manipulaciones en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al especialista DINOv3+LoRA en MVSS-v1 (0,610 frente a 0,638 de IoU), según reconoce el propio autor.
- Es un checkpoint de investigación: no hay garantías de robustez ni de soporte para producción.
- Licencia `dinov3-license`: los pesos derivados de DINOv3 heredan la licencia de DINOv3 de Meta, con las restricciones que esta impone; debe revisarse antes de cualquier uso comercial.
- El backbone no está incluido en el repositorio y debe cargarse desde `timm`, lo que introduce una dependencia externa y posibles diferencias de versión.
- No hay información sobre sesgos, dominios de entrenamiento ni comportamiento fuera de la distribución evaluada.
- No se han publicado datos de cuantización, latencia ni requisitos de hardware verificados.
- El modelo no procesa texto ni tiene capacidades multilingües; cualquier uso fuera de localización de manipulaciones en imágenes no está soportado.

## Enlaces

- Hugging Face: https://huggingface.co/KhangTruong/dino-hook-localizer
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Repositorio de código y receta: rama `research/dino-hook-localizer` de `khangtruong-ui/ai-detection-unet-gpu` (documentación en `docs/dino_hook_integration.md`)
