# canvit/probe-ade20k-40k-dv3s-384px

## Resumen

`canvit/probe-ade20k-40k-dv3s-384px` es una sonda lineal (linear probe) de segmentación semántica entrenada sobre características congeladas de DINOv3 ViT-S/16 a resolución de 384 píxeles, evaluada en el conjunto ADE20K. No es un modelo generativo ni un transformer completo entrenado de cero: es un cabezal ligero de segmentación que consume los parches de features que produce el backbone DINOv3 y los proyecta a 150 clases semánticas. Lo desarrolla el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), en el contexto de su trabajo sobre modelos de visión activa presentado en NeurIPS 2026.

Su relevancia es doble. Por un lado, sirve como referencia pasiva (*passive-vision reference*) dentro del paper de CanViT: permite comparar el rendimiento de un modelo de visión activa basado en *glimpses* contra un baseline estándar de visión pasiva sobre las mismas features de DINOv3. Por otro, es un artefacto reutilizable: cualquiera que quiera hacer segmentación semántica de 150 clases con DINOv3 ViT-S/16 congelado puede cargar esta sonda y obtener logits por parche sin reentrenar nada.

El modelo es extremadamente pequeño (59.286 parámetros según el safetensors del repo), con licencia MIT para la sonda, aunque las features subyacentes de DINOv3 están sujetas a la DINOv3 License de Meta. El repo ocupa prácticamente 0 GB y se distribuye en formato safetensors compatible con la librería `canvit-pytorch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal: dropout + BatchNorm + convolución 1×1 sobre parches de features de DINOv3 ViT-S/16 |
| Parametros totales | 59.286 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 384×384 px, rejilla de 24×24 parches) |
| Tipos de cuantizacion | no disponible (el repo no publica variantes cuantizadas; al ser un cabezal de 59k parámetros, la cuantización es irrelevante en la práctica) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (la sonda); las features de DINOv3 ViT-S/16 se rigen por la DINOv3 License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda es un cabezal de segmentación compuesto por dropout (p=0.1), BatchNorm y una convolución 1×1 que mapea el vector de features de cada parche (384 dimensiones, correspondientes a la anchura de ViT-S/16 de DINOv3) a las 150 clases de ADE20K. Se aplica sobre la rejilla de 24×24 parches que resulta de procesar una imagen de 384×384 píxeles con un patch size de 16. El backbone DINOv3 permanece completamente congelado: la sonda solo aprende la proyección lineal final.

El entrenamiento siguió el protocolo de probing del paper de CanViT: 40.000 pasos con batch size 16, optimizador AdamW con learning rate pico de 0,0003 y weight decay de 0,001, schedule de warmup lineal de 1.500 pasos seguido de decaimiento coseno, y precisión bfloat16 con autocast. La aumentación replica las transformaciones de segmentación de DINOv3: *scale jitter* de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clase, *flips* horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 36.000, seleccionado por mIoU en el split de validación de ADE20K, no al paso final. El dataset de entrenamiento es `zhoubolei/scene_parse_150` (ADE20K).

## Capacidades

- Segmentación semántica densa de 150 clases sobre imágenes RGB de 384×384 píxeles, produciendo un mapa de logits de forma `[1, 150, 24, 24]` que se reescala a la resolución original.
- Extracción de features por parche a través del backbone DINOv3 ViT-S/16 congelado, reutilizable para otras tareas de visión (clasificación, detección, retrieval) mediante cabezales propios.
- Funciona como referencia pasiva para comparar contra modelos de visión activa (CanViT): misma entrada, mismo backbone, misma métrica.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es puramente un modelo de visión.
- Sin capacidades multilingües, de audio ni de vídeo.
- No dispone de modo *thinking* ni etiquetas think: no es un modelo de lenguaje.

## Casos de uso

- Segmentación semántica de escenas interiores y exteriores: cargar la sonda sobre DINOv3 y obtener un mapa de 150 clases (pared, suelo, mesa, cielo, vegetación, etc.) útil para anotación automática de datasets o preetiquetado en pipelines de etiquetado humano en el bucle.
- Baseline de investigación en visión activa: usar esta sonda como referencia pasiva al evaluar CanViT u otros modelos de *glimpses*, garantizando que las diferencias de mIoU se deben al paradigma de visión y no al backbone.
- Preprocesado para robótica móvil o navegación: la segmentación por parche a 384 px permite distinguir suelo transitable, obstáculos y superficies de referencia con un coste computacional mínimo (59k parámetros en el cabezal).
- Análisis de imágenes médicas o de microscopía fuera de dominio: como sonda lineal sobre DINOv3, sirve para prototipar rápidamente un segmentador de 150 clases antes de invertir en un fine-tuning completo del backbone.
- Control de calidad en producción industrial: segmentar imágenes de línea de montaje para detectar piezas, superficies y defectos visibles, aprovechando que el backbone DINOv3 ya está preentrenado en LVD-1689M y generaliza razonablemente a dominios nuevos.
- Docencia y experimentación con probing: el tamaño reducido del repo (0 GB, 59k parámetros) y el código de ejemplo de la model card permiten reproducir el flujo completo en CPU en segundos, ideal para demostrar el protocolo de *linear probing* sobre features congeladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los pesos se seleccionaron por mIoU en el split de validación de ADE20K (paso 36.000), pero no reporta el valor numérico de mIoU ni comparaciones con otras sondas o modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para la sonda (59k parámetros, ~0,24 MB en fp32); el grueso del coste lo determina el backbone DINOv3 ViT-S/16 (~21M parámetros, ~85 MB en fp16), por lo que el conjunto cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100, H100. También funciona en CPU, como demuestra el ejemplo de la model card (`torch.device("cpu")`).
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería oficial `canvit-pytorch>=0.2` junto con `transformers` para cargar DINOv3; el ejemplo de la model card usa `uv add "canvit-pytorch>=0.2" transformers`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Al tratarse de una pasada de ViT-S/16 sobre 384×384 px más una convolución 1×1, la latencia esperada es de milisegundos en GPU moderna, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-dv3s-384px | Sonda lineal de segmentación sobre DINOv3 ViT-S/16 | 59.286 | Imagen 384×384 px (rejilla 24×24) | MIT (sonda) / DINOv3 License (backbone) | Hugging Face, `canvit-pytorch` |
| facebook/dinov3-vits16-pretrain-lvd1689m | Backbone ViT auto-supervisado | ~21M | Imagen variable (patch 16) | DINOv3 License | Hugging Face, `transformers` |
| Segment Anything (SAM) ViT-B | Segmentación promptable | ~91M | Imagen 1024×1024 px | Apache 2.0 | Repo Meta, múltiples integraciones |
| DeepLabv3+ con backbone ResNet-50 | Segmentación semántica supervisada | ~26M (backbone) + cabezal | Imagen variable | BSD-3 / MIT según implementación | torchvision, mmsegmentation |

La comparación directa con SAM o DeepLabv3+ no es del todo justa: esta sonda no es un segmentador entrenado de extremo a extremo, sino un cabezal lineal sobre features congeladas, pensado como referencia metodológica. Su ventaja es el coste de entrenamiento (40k pasos, batch 16) y el tamaño (59k parámetros); su desventaja es que hereda todas las limitaciones del backbone DINOv3 ViT-S/16 y no ofrece segmentación promptable ni resolución completa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; cualquier expectativa de uso como LLM es incorrecta.
- La sonda hereda los sesgos del dataset ADE20K (escenas interiores y exteriores mayoritariamente occidentales) y del preentrenamiento de DINOv3 en LVD-1689M; el rendimiento puede degradarse en dominios muy distintos (imágenes médicas, satelitales, microscopía).
- Riesgo de alucinación en sentido figurado: la sonda puede asignar clases plausibles a regiones ambiguas o de baja textura, sin mecanismo de abstención ni puntuación de incertidumbre calibrada.
- Resolución fija de 384×384 px: objetos pequeños o detalles finos pueden perderse en la rejilla de 24×24 parches; para imágenes de alta resolución conviene hacer *tiling* o upsampling explícito.
- Licencia: la sonda es MIT, pero las features de DINOv3 ViT-S/16 están sujetas a la DINOv3 License de Meta, que impone restricciones adicionales para uso comercial. Verificar la licencia del backbone antes de desplegar en producción.
- El repo de Hugging Face indica 0 GB de tamaño y 71 descargas en el momento de la consulta; es un artefacto de investigación, no un modelo con soporte a largo plazo ni garantías de mantenimiento.
- La model card menciona compatibilidad con `canvit-pytorch 0.1` mediante `revision="canvit-pytorch-0.1"`; con versiones anteriores a 0.2 hay que pasar explícitamente esa revisión a `from_pretrained`.
- No se han publicado métricas de mIoU ni comparaciones numéricas con otras sondas, lo que dificulta evaluar su calidad relativa sin reproducir el experimento.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-dv3s-384px
- Modelo base (DINOv3 ViT-S/16): https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código (GitHub): https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints de CanViT: https://huggingface.co/canvit
- Dataset ADE20K (`zhoubolei/scene_parse_150`): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
