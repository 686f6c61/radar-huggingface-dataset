# canvit/probe-ade20k-40k-s512-c32-archctrl-nnx

## Resumen

CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por el equipo de investigación canvit. A diferencia de los transformers de visión convencionales que procesan una imagen completa de una sola pasada, CanViT observa una escena mediante una secuencia de "glimpses" (fragmentos) y acumula la información en un lienzo (canvas) de representación global. Este checkpoint concreto, `probe-ade20k-40k-s512-c32-archctrl-nnx`, no es el modelo base sino una sonda lineal (linear probe) de segmentación semántica entrenada sobre las características congeladas del checkpoint CanViT-B de control arquitectónico.

El modelo resuelve segmentación semántica sobre ADE20K con 150 clases, operando sobre escenas de 512 px y un canvas de 32 × 32. Su interés radica en que demuestra el paradigma de visión activa: el rendimiento de segmentación mejora a medida que se acumulan glimpses (de 26,86 mIoU en t=0 a 33,69 en t=3), lo que evidencia que el canvas retiene información útil de forma incremental. Está implementado en JAX / Flax NNX y se distribuye con licencia MIT.

La relevancia actual es doble: por un lado, publica resultados en NeurIPS 2026 y arXiv; por otro, ofrece una implementación práctica en JAX que permite evaluar la calidad de las representaciones de un backbone de visión activa sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con canvas de visión activa (CanViT-B) + sonda lineal de segmentación (LayerNorm, dropout, BatchNorm, convolución 1 × 1) |
| Parametros totales | 159.894 (solo la sonda de segmentación; el backbone CanViT-B no está incluido en el recuento de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); canvas de 32 × 32, escenas de 512 px, glimpses de 128 px |
| Tipos de cuantizacion | no disponible (pesos en float32 según la evaluación de referencia) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (el backbone se destila de DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors (checkpoint JAX / Flax NNX) |

## Arquitectura y entrenamiento

El backbone es CanViT-B, un Vision Transformer de visión activa que procesa la escena como una secuencia de glimpses de 128 px muestreados en viewpoints deterministas (EG-C2F en evaluación, R-IID en entrenamiento) y mantiene un estado de canvas de 32 × 32 que se actualiza tras cada glimpse. La sonda de segmentación es una cabeza ligera compuesta por LayerNorm, dropout, BatchNorm y una convolución 1 × 1 que proyecta las características del canvas a 150 clases.

La sonda se entrena sobre características congeladas del checkpoint `canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-archctrl-2026-07-26-nnx`, con 4 rollouts de glimpses de 128 px sobre escenas de 512 px, 40.000 pasos de entrenamiento y batch size 16; los pesos liberados corresponden al último paso. El backbone CanViT se preentrena por destilación desde DINOv3, lo que condiciona las restricciones de licencia del modelo base.

## Capacidades

- Segmentación semántica de 150 clases sobre el dataset ADE20K (scene_parse_150).
- Procesamiento de escenas mediante secuencia de glimpses con acumulación en canvas (visión activa).
- Mejora incremental del rendimiento con el número de glimpses acumulados (t=0 a t=3).
- Evaluación determinista con viewpoints EG-C2F.
- Inferencia en JAX / Flax NNX, con conversión verificada a PyTorch mediante el evaluador oficial.
- No soporta tool calling, agentes, texto, audio ni capacidades multilingües.

## Casos de uso

- Evaluación de representaciones de backbones de visión activa: la sonda permite medir la calidad de las características congeladas de CanViT-B sin reentrenar el backbone, útil para comparar checkpoints de control arquitectónico.
- Segmentación semántica de escenas interiores y exteriores: con 150 clases de ADE20K, puede etiquetar regiones en imágenes de escenas complejas para pipelines de análisis visual.
- Investigación en visión activa: sirve como referencia reproducible para estudiar cómo la acumulación de glimpses mejora la segmentación (curva t=0 a t=3).
- Prototipado en JAX: al estar implementado en Flax NNX, encaja en flujos de investigación que ya usan JAX para entrenamiento y evaluación.
- Validación cruzada de implementaciones: el evaluador en PyTorch permite verificar la equivalencia numérica entre backends (diferencias de ~0,01 mIoU en float32 sobre CPU).
- Docencia y experimentación con sondas lineales: el reducido tamaño de la sonda (159.894 parámetros) facilita experimentos de bajo coste sobre características congeladas.

## Benchmarks y rendimiento

ADE20K mIoU (%) en validación, viewpoints EG-C2F deterministas, escenas de 512 px, canvas 32 × 32, tras cada glimpse:

| Glimpse | mIoU (JAX, autor) | mIoU (PyTorch, float32 CPU) |
|---|---|---|
| t = 0 | 26,86 | 26,84 |
| t = 1 | 30,52 | 30,46 |
| t = 2 | 32,77 | 32,73 |
| t = 3 | 33,69 | 33,68 |

Los valores de JAX son los publicados por el código que entrenó la sonda y figuran en la columna CanViT-B de la tabla "Architecture control: ADE20K mIoU (%) against cumulative forward inference FLOPs" del apéndice del paper. No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la sonda es minúscula (159.894 parámetros), pero requiere cargar el backbone CanViT-B completo para la inferencia.
- GPU recomendadas: no especificadas; al ser JAX, funciona en GPU NVIDIA con CUDA y en CPU (la evaluación de referencia se hizo en CPU en float32).
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del backbone tipo B y la escena de 512 px, aunque no se confirma en la información disponible.
- Despliegue: librería `canvit-nnx` (JAX / Flax NNX); existe evaluador oficial en PyTorch (`canvit-pytorch`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras sondas de segmentación ni con modelos de segmentación semántica de referencia.

## Limitaciones y advertencias

- Es una sonda lineal sobre características congeladas: su rendimiento está acotado por la calidad del backbone CanViT-B y no mejora con fine-tuning del backbone.
- El recuento de 159.894 parámetros corresponde solo a la sonda; el backbone no está incluido en el repositorio y debe descargarse por separado.
- El backbone se destila de DINOv3, cuya licencia (DINOv3 License) puede imponer restricciones adicionales al uso comercial, aunque la sonda se declare MIT.
- Modelo exclusivamente de visión: no procesa texto, no soporta tool calling ni agentes.
- Resultados limitados a ADE20K y a viewpoints EG-C2F deterministas; el comportamiento con otros viewpoints o datasets no está documentado.
- Riesgo de sesgos heredados del dataset ADE20K y de DINOv3; no se documentan análisis de sesgo.
- No hay información sobre cuantización, latencia ni despliegue en producción más allá de la inferencia en JAX/PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c32-archctrl-nnx
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-archctrl-2026-07-26-nnx
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints: https://huggingface.co/canvit
- Evaluador PyTorch: https://github.com/m2b3/CanViT/blob/main/canvit-pytorch/docs/evaluate.md
- DINOv3 (licencia): https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset: https://huggingface.co/datasets/zhoubolei/scene_parse_150
