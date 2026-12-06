# canvit/probe-ade20k-40k-s1024-c64-abl-no-vpe

## Resumen

`canvit/probe-ade20k-40k-s1024-c64-abl-no-vpe` es una sonda lineal (linear probe) de segmentación semántica sobre ADE20K, construida sobre las características congeladas del modelo base CanViT-B/16 (`canvit/canvitb16-abl-no-vpe-2026-03-03`). No es un modelo generativo ni un detector autónomo: es un cabezal de segmentación entrenado sobre el canvas de 64 × 64 que produce CanViT, y sirve para evaluar la calidad de las representaciones aprendidas por el modelo base bajo el protocolo de probing del paper.

CanViT (Canvas Vision Transformer) es un modelo de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. En lugar de procesar la imagen completa de una vez, observa la escena mediante una secuencia de vistazos (glimpses) y acumula la información en un canvas de memoria de tamaño fijo. Este checkpoint concreto evalúa esa representación en segmentación semántica de 150 clases.

El modelo es relevante para investigadores que quieran reproducir los resultados de probing del paper o reutilizar el cabezal de segmentación sobre el backbone CanViT. El repositorio es muy ligero (0,0 GB) y contiene únicamente los pesos de la sonda, no el backbone completo, que debe cargarse por separado desde el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre vision transformer (CanViT-B/16); cabezal con LayerNorm, dropout, BatchNorm y convolucion 1 × 1 |
| Parametros totales | 159.894 (solo la sonda; el backbone se carga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision); canvas de 64 × 64, escenas de 1024 px, glimpses de 128 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenados en bfloat16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda opera sobre las características congeladas del canvas de 64 × 64 del modelo base CanViT-B/16. Su cabezal es deliberadamente simple: LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que proyecta a las 150 clases de ADE20K. El backbone no se entrena; solo se ajusta la sonda, siguiendo el protocolo de probing del paper.

El entrenamiento usó 40.000 pasos con batch de 16, optimizador AdamW (lr pico 0,0003, weight decay 0,001), calentamiento lineal de 1.500 pasos y decaimiento coseno, en autocast bfloat16. Cada rollout simula 10 vistazos de 128 px con viewpoints R-IID sobre escenas de 1024 px. Las aumentaciones replican las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 1024 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 35.500, seleccionado por mIoU en validación de ADE20K. El dataset es `zhoubolei/scene_parse_150`.

## Capacidades

- Segmentación semántica densa de 150 clases sobre el canvas de 64 × 64, con logits por píxel del canvas.
- Evaluación de representaciones: mide la calidad de las características congeladas del backbone CanViT bajo un protocolo de linear probing reproducible.
- Procesamiento de escenas de 1024 px mediante vistazos de 128 px y viewpoints configurables (incluido `Viewpoint.full_scene`).
- Estado de memoria persistente entre vistazos (`init_state` / `state`), lo que permite rollouts multi-glimpse.
- Integración con la librería `canvit-pytorch` (>= 0.2) mediante `CanViTForSemanticSegmentation.from_pretrained_with_probe`.
- No soporta tool calling, agentes, generación de texto, código ni matemáticas: es exclusivamente un modelo de visión para segmentación.
- Sin capacidades multilingües ni de audio.

## Casos de uso

- Reproducción de benchmarks del paper CanViT: cargar el backbone y esta sonda para verificar la mIoU reportada en ADE20K bajo el protocolo de probing.
- Investigación en visión activa: comparar variantes del backbone (por ejemplo, ablaciones sin VPE) usando la misma sonda como referencia fija.
- Segmentación de escenas interiores y exteriores en prototipos: el modelo devuelve etiquetas de 150 clases sobre el canvas, útil para pipelines de análisis de escena.
- Evaluación de características congeladas: medir cuánta información semántica retiene el canvas de 64 × 64 sin ajuste fino del backbone.
- Docencia y experimentación: el bajo número de parámetros de la sonda (159.894) permite estudiar el efecto del probing sin coste computacional elevado.
- Base para transferencia a otros datasets de segmentación: la sonda sirve como punto de partida para comparar dominios con el mismo backbone congelado.
- Integración en pipelines de robótica o percepción que ya usen CanViT como extractor de características y necesiten una salida semántica ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los pesos se seleccionaron por mIoU en validación de ADE20K (paso 35.500), pero no incluye la cifra concreta ni comparaciones numéricas.

## Requisitos de hardware

- La sonda en sí ocupa 159.894 parámetros (menos de 1 MB en bfloat16), por lo que su carga es trivial.
- El coste real lo determina el backbone CanViT-B/16, que debe cargarse desde `canvit/canvitb16-abl-no-vpe-2026-03-03`; no se dispone de cifras de VRAM del backbone en la información proporcionada.
- Al procesar escenas de 1024 px con vistazos de 128 px, la memoria depende del tamaño del canvas (64 × 64) y del batch; un batch de 1 debería caber en GPUs consumer modernas, aunque no se confirma en la documentación.
- Despliegue mediante la librería `canvit-pytorch` (instalación con `uv add "canvit-pytorch>=0.2"`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s1024-c64-abl-no-vpe | 159.894 (sonda) | canvas 64 × 64, escenas 1024 px | Segmentación semántica ADE20K (150 clases) | MIT | Hugging Face |
| Backbone CanViT-B/16 (canvitb16-abl-no-vpe-2026-03-03) | no disponible | canvas 64 × 64 | Vision foundation model (vision activa) | MIT | Hugging Face |
| Sondas lineales DINOv3 sobre ADE20K | no disponible | parches de imagen | Segmentación semántica | DINOv3 License | Repositorio DINOv3 |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el backbone CanViT-B/16 por separado; el repositorio solo contiene la sonda.
- La resolución efectiva de salida es el canvas de 64 × 64, muy inferior a la de segmentadores densos de alta resolución; los detalles finos se pierden.
- Entrenado exclusivamente en ADE20K (`scene_parse_150`); el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de sesgos heredados del dataset ADE20K y del backbone destilado de DINOv3.
- La licencia es MIT, pero el backbone CanViT se destila de DINOv3, sujeto a la DINOv3 License; conviene revisar las condiciones de uso comercial del modelo base.
- No dispone de capacidades de texto, agentes ni tool calling; no debe presentarse como un modelo de propósito general.
- No se publican cifras de mIoU ni de latencia, lo que dificulta evaluar su idoneidad en producción sin ejecutar pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s1024-c64-abl-no-vpe
- Modelo base: https://huggingface.co/canvit/canvitb16-abl-no-vpe-2026-03-03
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints CanViT: https://huggingface.co/canvit
- Dataset: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
