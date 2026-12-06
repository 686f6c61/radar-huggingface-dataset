# canvit/probe-ade20k-40k-s512-c24-in21k

## Resumen

CanViT (Canvas Vision Transformer) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de los transformers de visión convencionales que procesan la imagen completa de una vez, CanViT observa una escena mediante una secuencia de vistazos (glimpses) y va construyendo una representación global sobre un lienzo (canvas) de tamaño fijo. Este checkpoint concreto no es el modelo fundacional completo, sino una sonda lineal (linear probe) de segmentación semántica ADE20K entrenada sobre las características congeladas del canvas de 24 × 24 del modelo base `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16`.

El modelo base emplea un backbone ViT-B/16 (DINOv3) con 128 px por vistazo y escenas de 512 px, preentrenado sobre ImageNet-21k. La sonda añade una cabeza ligera compuesta por LayerNorm, dropout, BatchNorm y una convolución 1 × 1 que proyecta las características del canvas a las 150 clases de ADE20K. El resultado es un modelo de segmentación semántica de 159.894 parámetros (dato real de safetensors) que produce logits de forma `[1, 150, 24, 24]`.

Su relevancia es doble: por un lado, demuestra la calidad de las representaciones aprendidas por CanViT en una tarea densa como la segmentación; por otro, sirve como referencia reproducible del protocolo de probing del paper. La licencia es MIT, aunque el modelo base se destila de DINOv3, lo que introduce una dependencia de licencia adicional a tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre canvas de CanViT (ViT-B/16 DINOv3 como backbone congelado); cabeza LayerNorm + dropout + BatchNorm + conv 1 × 1 |
| Parametros totales | 159.894 (solo la sonda; el backbone no se incluye en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de texto; canvas de 24 × 24 posiciones, escenas de 512 px, vistazos de 128 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | MIT (modelo base derivado de DINOv3, con su propia licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda se entrena sobre las características congeladas del canvas de 24 × 24 del checkpoint base. La cabeza está formada por LayerNorm, dropout (0,1), BatchNorm y una convolución 1 × 1 que mapea las dimensiones del canvas a las 150 clases de ADE20K. El entrenamiento usa rollouts de 10 vistazos de 128 px con viewpoints R-IID sobre escenas de 512 px, durante 40.000 pasos con batch size 16 y precisión bfloat16 con autocast.

El optimizador es AdamW con learning rate pico de 0,0003 y weight decay de 0,001, con un schedule de 1.500 pasos de warmup lineal seguido de decaimiento coseno. Se aplican las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clases, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 37.500, seleccionado por mIoU en validación de ADE20K.

La innovación conceptual subyacente es el paradigma de visión activa de CanViT: el modelo no procesa la imagen entera de golpe, sino que acumula información en un canvas de tamaño fijo a partir de vistazos sucesivos. Esta sonda demuestra que dicha representación conserva suficiente información espacial como para resolver segmentación densa con una cabeza lineal muy ligera.

## Capacidades

- Segmentación semántica densa sobre 150 clases de ADE20K a resolución de canvas 24 × 24.
- Extracción de características visuales a partir de una secuencia de vistazos con viewpoints arbitrarios (R-IID o escena completa).
- Mantenimiento de estado entre pasos mediante `init_state` y actualización incremental del canvas.
- Procesamiento de escenas de 512 px con vistazos de 128 px.
- No soporta generación de texto, tool calling, agentes, matemáticas ni capacidades multilingües.
- No dispone de modo thinking, visión multimodal con lenguaje, audio ni otras capacidades generativas.

## Casos de uso

- Segmentación semántica de escenas interiores y exteriores: el modelo etiqueta cada posición del canvas 24 × 24 con una de las 150 clases de ADE20K, útil para pipelines de etiquetado automático o preanotación en datasets de visión.
- Evaluación de representaciones de modelos fundacionales: sirve como sonda de referencia para medir la calidad de las características de CanViT frente a otros backbones bajo el mismo protocolo.
- Investigación en visión activa: permite estudiar cómo afecta el número y la distribución de vistazos a la calidad de la segmentación, ya que el modelo acepta secuencias de viewpoints.
- Preprocesado para robótica o navegación: al trabajar con vistazos parciales y un canvas persistente, encaja en escenarios donde un agente percibe el entorno de forma incremental.
- Prototipado rápido de segmentación de bajo coste: con solo 159.894 parámetros en la sonda, el coste de almacenamiento y despliegue de la cabeza es mínimo.
- Reproducción de resultados del paper: el checkpoint publicado permite replicar las cifras de probing reportadas por los autores paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los pesos se seleccionaron por mIoU en validación de ADE20K en el paso 37.500, pero no se proporciona el valor numérico alcanzado ni comparaciones con otras sondas.

## Requisitos de hardware

- VRAM estimada: la sonda ocupa menos de 1 MB en safetensors; el consumo real lo determina el backbone CanViT base (ViT-B/16), no incluido en este repo.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB para ejecutar el backbone ViT-B/16 a 512 px con bfloat16; A100, H100 o RTX 4090 son adecuadas para lotes mayores.
- Cabe en GPU de consumo: sí, el backbone ViT-B/16 a 512 px es viable en RTX 3060/4060 en adelante con precisión mixta; la sonda en sí es trivial.
- Opciones de despliegue: `canvit-pytorch>=0.2` (librería oficial); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-s512-c24-in21k | 159.894 (sonda) | Canvas 24 × 24, escenas 512 px | Segmentación semántica ADE20K | MIT | Hugging Face |
| Sondas lineales sobre DINOv2/DINOv3 | no disponible | Depende del backbone | Segmentación semántica ADE20K | DINOv2: Apache 2.0; DINOv3: licencia propia | Hugging Face / GitHub |
| Segmentores supervisados tipo UPerNet o Mask2Former | Millones a cientos de millones | Imagen completa | Segmentación semántica/cosa | Varía (MIT, Apache, etc.) | Hugging Face |

La comparación directa con segmentores densos convencionales no es del todo equivalente: este checkpoint es una sonda de evaluación sobre un backbone congelado, no un segmentor entrenado de extremo a extremo. Su interés comparativo está en medir la calidad de las representaciones de CanViT frente a sondas equivalentes sobre otros backbones.

## Limitaciones y advertencias

- No es un modelo generativo ni de lenguaje: no responde a prompts de texto ni soporta tool calling.
- La resolución de salida es de 24 × 24 posiciones, muy inferior a la resolución de entrada de 512 px; las máscaras requieren postprocesado (upsampling) para uso práctico.
- Solo cubre las 150 clases de ADE20K; no generaliza a categorías fuera de ese vocabulario.
- Depende del checkpoint base `canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02`, que debe descargarse por separado; la sonda sola no es funcional.
- El modelo base se destila de DINOv3, cuya licencia es distinta de MIT; conviene revisar las condiciones de DINOv3 antes de un uso comercial del conjunto.
- Riesgo de alucinación en el sentido de asignar clases plausibles pero incorrectas en regiones ambiguas o de baja textura, inherente a la segmentación densa.
- No se han publicado métricas de sesgo ni evaluaciones de robustez fuera de ADE20K.
- Los pesos publicados corresponden al paso 37.500, no al final del entrenamiento (40.000); pequeñas diferencias respecto a la configuración final son esperables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c24-in21k
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Colección de checkpoints CanViT: https://huggingface.co/canvit
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3 (backbone de destilación): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
