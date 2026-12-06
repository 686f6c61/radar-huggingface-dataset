# canvit/probe-ade20k-40k-s512-c32-in1k

## Resumen

CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de los transformers de visión convencionales que procesan la imagen completa en una sola pasada, CanViT observa la escena mediante una secuencia de vistazos (glimpses) y acumula la informacion en un lienzo (canvas) de memoria de 32 × 32 celdas. Este checkpoint concreto es un probe lineal de segmentacion semantica ADE20K entrenado sobre las caracteristicas congeladas del backbone preentrenado.

El repositorio `canvit/probe-ade20k-40k-s512-c32-in1k` no es un modelo generativo ni un LLM: es un cabezal de segmentacion (LayerNorm, dropout, BatchNorm y convolucion 1 × 1) acoplado al backbone CanViT-B/16 preentrenado por destilacion desde DINOv3. Se entreno durante 40.000 pasos con lotes de 16 sobre escenas de 512 px, usando rollouts de 10 vistazos de 128 px con viewpoints R-IID. Los pesos liberados corresponden al paso 36.500, seleccionado por mIoU en validacion de ADE20K.

Su relevancia es doble: por un lado valida empiricamente el paradigma de vision activa sobre un benchmark consolidado como ADE20K (150 clases); por otro, ofrece un punto de partida reproducible para investigadores que quieran evaluar representaciones de canvas sin reentrenar el backbone. La licencia MIT facilita su uso comercial, aunque el backbone subyacente hereda restricciones de la licencia DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con canvas de memoria (CanViT-B/16) + probe lineal de segmentacion (LayerNorm, dropout, BatchNorm, conv 1 × 1) |
| Parametros totales | 159.894 (solo el probe; el backbone se carga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; canvas de 32 × 32 celdas, escenas de 512 px, vistazos de 128 px |
| Tipos de cuantizacion | no disponible (pesos safetensors en bfloat16 durante entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (backbone DINOv3 sujeto a DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone CanViT-B/16 procesa la escena como una secuencia de vistazos de 128 px muestreados en viewpoints R-IID y escribe la informacion en un canvas de 32 × 32. El probe es una cabeza ligera compuesta por LayerNorm, dropout (0,1), BatchNorm y una convolucion 1 × 1 que proyecta las caracteristicas del canvas a las 150 clases de ADE20K. El entrenamiento se realizo con el backbone congelado, optimizador AdamW con learning rate pico 3e-4 y weight decay 1e-3, calentamiento lineal de 1.500 pasos seguido de decaimiento coseno, precision bfloat16 con autocast.

Los datos de entrenamiento provienen del dataset `zhoubolei/scene_parse_150` (ADE20K). Se aplicaron las transformaciones de segmentacion de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsion fotometrica. Cada rollout consta de 10 vistazos de 128 px sobre escenas de 512 px. El checkpoint publicado corresponde al paso 36.500 de los 40.000 totales, elegido por mIoU en el conjunto de validacion.

## Capacidades

- Segmentacion semantica densa en 150 clases de ADE20K sobre el canvas de 32 × 32.
- Procesamiento de escenas mediante secuencia de vistazos (vision activa) en lugar de imagen completa.
- Razonamiento espacial sobre el canvas de memoria, que permite agregar informacion de multiples vistazos.
- Integracion con el ecosistema `canvit-pytorch` (version >= 0.2) mediante `CanViTForSemanticSegmentation.from_pretrained_with_probe`.
- Soporte de inferencia en bfloat16 con `torch.inference_mode`.
- No soporta tool calling, function calling, agentes, texto ni audio: es exclusivamente un modelo de vision para segmentacion.

## Casos de uso

- Segmentacion semantica de escenas interiores y exteriores: el modelo etiqueta cada celda del canvas de 32 × 32 con una de las 150 clases de ADE20K, util para anotacion automatica o preetiquetado en pipelines de datos.
- Investigacion en vision activa: sirve como referencia para comparar estrategias de muestreo de vistazos (R-IID frente a politicas aprendidas) midiendo mIoU sobre ADE20K con el mismo protocolo.
- Evaluacion de representaciones de backbone: al ser un probe lineal sobre caracteristicas congeladas, permite medir la calidad de un checkpoint CanViT sin reentrenar el backbone, util en ablaciones.
- Preetiquetado para datasets de conduccion autonoma o robotica: la segmentacion por clases (carretera, edificio, vegetacion, persona) sobre escenas de 512 px alimenta etapas de anotacion humana.
- Analisis de imagenes satelitales o aereas de baja resolucion: el canvas de 32 × 32 ofrece un mapa semantico compacto adecuado para tareas de clasificacion por region.
- Prototipado rapido de sistemas de percepcion en entornos con recursos limitados: el probe tiene solo 159.894 parametros, por lo que la cabeza es trivial de almacenar y desplegar junto al backbone.
- Docencia y reproduccion de resultados: el protocolo de entrenamiento (40.000 pasos, batch 16, AdamW) esta completamente documentado, lo que facilita replicar el experimento con variaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (mIoU, mAcc, etc.) en la informacion disponible. La model card solo menciona que el checkpoint se selecciono por mIoU en validacion de ADE20K, sin reportar el valor.

## Requisitos de hardware

- VRAM estimada para inferencia: el probe ocupa unos pocos MB; el backbone CanViT-B/16 (aproximadamente 86 M de parametros, no confirmado en la informacion) requiere entre 2 y 4 GB en bfloat16 para escenas de 512 px con canvas de 32 × 32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas.
- Opciones de despliegue: `canvit-pytorch >= 0.2` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c32-in1k | 159.894 (probe) | canvas 32 × 32, escenas 512 px | Segmentacion ADE20K (150 clases) | MIT | Hugging Face |
| Backbone canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16 | no disponible en la informacion | canvas 32 × 32, vistazos 128 px | Vision activa (preentrenamiento) | MIT (con DINOv3 License) | Hugging Face |
| DINOv3 (backbone del que se destila) | no disponible en la informacion | no disponible | Vision general (destilacion) | DINOv3 License | GitHub facebookresearch/dinov3 |

No se dispone de datos de rendimiento comparativo (mIoU) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un probe de segmentacion, no un modelo generativo: no admite prompts de texto ni tareas fuera de la segmentacion semantica ADE20K.
- La resolucion efectiva del mapa de etiquetas es 32 × 32, lo que limita la precision en bordes y objetos pequenos.
- El probe se entreno exclusivamente con las 150 clases de ADE20K; cualquier clase fuera de ese vocabulario se etiquetara erroneamente.
- El backbone se preentreno por destilacion desde DINOv3, por lo que el uso comercial del conjunto puede estar sujeto a la DINOv3 License ademas de la MIT del probe.
- No se han publicado metricas de sesgo, robustez ni mIoU en la informacion disponible; no se puede garantizar comportamiento en dominios distintos de ADE20K (por ejemplo, imagenes medicas o industriales).
- La model card advierte de que los archivos de la version 0.1 de `canvit-pytorch` requieren `revision="canvit-pytorch-0.1"`; usar la version incorrecta puede provocar errores de carga.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir segmentaciones plausibles pero incorrectas en regiones ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c32-in1k
- Backbone base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-2026-06-22
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Project page: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (repositorio): https://github.com/facebookresearch/dinov3
- DINOv3 License: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
