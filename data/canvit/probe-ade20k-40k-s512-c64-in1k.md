# canvit/probe-ade20k-40k-s512-c64-in1k

## Resumen

CanViT es un modelo de visión artificial de tipo "active vision" (visión activa): en lugar de procesar una imagen completa de una sola vez, observa la escena mediante una secuencia de vistazos (glimpses) y va acumulando la información en un lienzo (canvas) de memoria de ámbito global. Este repositorio concreto, `canvit/probe-ade20k-40k-s512-c64-in1k`, no contiene el modelo fundacional completo, sino una sonda lineal (linear probe) de segmentación semántica sobre el canvas de 64×64 de CanViT, entrenada con las características congeladas del checkpoint base `canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-2026-06-22`.

El modelo base es un Vision Transformer con parches de 16 px (ViT-B/16), preentrenado por destilación desde DINOv3 sobre ImageNet-1k con escenas de 512 px y un canvas de 64×64. La sonda añade una capa de normalización, dropout, BatchNorm y una convolución 1×1 que proyecta las características del canvas a las 150 clases de ADE20K (dataset `zhoubolei/scene_parse_150`).

Es relevante porque sirve como referencia reproducible del protocolo de evaluación del paper de CanViT (NeurIPS 2026): demuestra que las características congeladas del canvas son linealmente separables para segmentación semántica sin reentrenar el backbone, y permite a investigadores validar la calidad de las representaciones de un modelo de visión activa con un coste de entrenamiento muy bajo (40.000 pasos, batch 16).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) con canvas de memoria y sonda lineal de segmentación (LayerNorm + dropout + BatchNorm + conv 1×1) |
| Parametros totales | 159.894 (pesos safetensors del repositorio de la sonda; el backbone CanViT-B/16 no está incluido en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); canvas de 64×64 posiciones, escenas de entrada de 512 px y vistazos de 128 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (el backbone se destila de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un ViT-B/16 de CanViT que procesa vistazos de 128 px muestreados desde escenas de 512 px y escribe sus representaciones en un canvas de 64×64. La sonda aquí publicada opera sobre esas características congeladas: normaliza, aplica dropout (0,1) y BatchNorm y proyecta con una convolución 1×1 a 150 clases semánticas de ADE20K. El entrenamiento usa rollouts de 10 vistazos con puntos de vista R-IID, precisión bfloat16 con autocast, optimizador AdamW (lr pico 0,0003, weight decay 0,001), calentamiento lineal de 1.500 pasos y decaimiento coseno, durante 40.000 pasos con batch de 16. Se aplican las transformaciones de segmentación de DINOv3: jitter de escala entre 0,5× y 2×, recortes aleatorios de 512 px con rechazo por ratio de clases, volteo horizontal con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 33.000, seleccionado por mIoU en validación de ADE20K.

La innovación subyacente es el paradigma de visión activa de CanViT: la memoria en canvas permite integrar información de múltiples vistazos sin procesar la imagen entera de una vez, lo que reduce el coste computacional por observación y habilita razonamiento espacial incremental. El preentrenamiento del backbone se realiza por destilación desde DINOv3.

## Capacidades

- Segmentación semántica de 150 clases sobre escenas de 512 px, produciendo logits de forma `[1, 150, 64, 64]`.
- Extracción de características congeladas de un backbone ViT-B/16 preentrenado por destilación de DINOv3.
- Procesamiento por vistazos con estado persistente (canvas) mediante la API `init_state` / `sample_at_viewpoint` de `canvit-pytorch`.
- Evaluación lineal (linear probing) reproducible del protocolo del paper de CanViT.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento explícito ni de capacidades de audio.

## Casos de uso

- Evaluación de representaciones de un backbone de visión activa: investigadores que quieran medir la calidad de las características del canvas de CanViT en segmentación semántica sin reentrenar el backbone, usando la sonda como referencia fija.
- Segmentación semántica de escenas interiores y exteriores: la sonda clasifica cada posición del canvas de 64×64 en una de las 150 clases de ADE20K, útil para prototipos de etiquetado denso.
- Baseline para comparativas de métodos de probing: al estar entrenada con el protocolo exacto del paper, sirve como punto de comparación para nuevas sondas o cabezas de segmentación.
- Investigación en visión activa: permite analizar cómo la política de vistazos (10 glimpses de 128 px, R-IID) afecta a la calidad de la segmentación resultante.
- Docencia y reproducción de resultados: el bajo coste de entrenamiento (40.000 pasos, batch 16) y la licencia MIT facilitan la reproducción en entornos académicos.
- Integración en pipelines de percepción robótica: el esquema de memoria en canvas y vistazos incrementales encaja con agentes que exploran una escena de forma secuencial y necesitan un mapa semántico acumulado.
- Preetiquetado asistido en anotación de datasets: generar máscaras semánticas preliminares sobre imágenes de 512 px para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los pesos se seleccionaron por mIoU en validación de ADE20K (paso 33.000), pero no se proporciona el valor numérico de esa métrica ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de la sonda ocupa 0,0 GB y contiene 159.894 parámetros, pero la inferencia requiere cargar además el backbone CanViT-B/16 (~86 M parámetros), lo que sitúa el uso de memoria en el rango de pocos GB en bfloat16.
- GPU recomendadas: no documentadas. Por tamaño del backbone, una GPU consumer con 8-16 GB (RTX 3060/4070/4090) debería ser suficiente para inferencia en bfloat16.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone ViT-B/16, aunque no hay cifras oficiales.
- Opciones de despliegue: la librería oficial `canvit-pytorch` (>=0.2) mediante `CanViTForSemanticSegmentation.from_pretrained_with_probe`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c64-in1k | 159.894 (sonda) + backbone ViT-B/16 | canvas 64×64, escenas 512 px | Segmentación semántica ADE20K (150 clases) | MIT | Hugging Face, librería canvit-pytorch |
| Segmentadores lineales sobre DINOv3 (ViT-B/16) | ~86 M (backbone) | parches de 16 px sobre imagen completa | Segmentación semántica | DINOv3 License | Pesos DINOv3 públicos |
| Segmentadores lineales sobre DINOv2 (ViT-B/14) | ~86 M (backbone) | parches de 14 px sobre imagen completa | Segmentación semántica | Apache 2.0 (DINOv2) | Pesos DINOv2 públicos |

No se dispone de datos de rendimiento comparativo (mIoU) en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El repositorio contiene únicamente la sonda lineal; sin el backbone base `canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-2026-06-22` no es funcional.
- La sonda está entrenada exclusivamente sobre ADE20K (150 clases); no generaliza a otros vocabularios semánticos sin reentrenamiento.
- Resolución fija de trabajo: escenas de 512 px, vistazos de 128 px y canvas de 64×64; no se documenta comportamiento con otras resoluciones.
- El backbone se destila de DINOv3, por lo que puede heredar sesgos presentes en los datos de preentrenamiento de DINOv3; no se detallan en la model card.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de errores de segmentación en clases poco representadas o escenas fuera de distribución.
- Aunque la licencia del repositorio es MIT, el uso comercial del backbone derivado de DINOv3 puede estar condicionado por la DINOv3 License; conviene revisarla antes de desplegar en producción.
- La compatibilidad con `canvit-pytorch` 0.1 requiere fijar la revisión `canvit-pytorch-0.1`, lo que añade fricción en entornos con versiones antiguas.
- No se publican métricas de robustez, calibración ni evaluación por clase, lo que limita la evaluación de riesgos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in1k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-2026-06-22
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints CanViT: https://huggingface.co/canvit
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (modelo del que se destila): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
