# canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-archctrl-2026-07-26-nnx

## Resumen

CanViT-B (Canvas Vision Transformer, variante B) es un modelo de visión activa desarrollado por el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna) y presentado en NeurIPS 2026. A diferencia de un ViT convencional que procesa la imagen completa de una vez, CanViT observa una escena mediante una secuencia de "glimpses" (recortes de 128 px sobre escenas de 512 px) y acumula la información en un lienzo ("canvas") de 32 × 32 celdas que actúa como memoria espacial persistente. El checkpoint concreto de esta ficha pertenece al brazo de "control de arquitectura" del paper: compara CanViT-B frente a una línea base AdaGlimpse bajo el mismo profesor DINOv3, mismos datos y mismo presupuesto de glimpses.

Se trata de un modelo de extracción de características de imagen (pipeline `image-feature-extraction`), no de un modelo generativo: produce representaciones latentes destiladas de DINOv3 ViT-B/16. Con 98.114.176 parámetros y un repositorio de 0,4 GB, es un modelo de escala media pensado para investigación en visión activa y para servir de base a cabezas de tarea (segmentación, detección) mediante sondas lineales o ajuste fino.

Su relevancia actual radica en que explora un paradigma alternativo al procesamiento denso de imágenes: en lugar de atender todos los píxeles a resolución completa, aprende a seleccionar y memorizar regiones, lo que abre la puerta a modelos de visión con coste computacional controlado por el número de glimpses. El checkpoint está implementado en JAX/Flax NNX y se distribuye en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con visión activa (canvas memory + glimpses secuenciales), destilación de DINOv3 ViT-B/16 |
| Parametros totales | 98.114.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); escena de 512 px, canvas de 32 × 32 celdas, 4 glimpses de 128 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente float32/bfloat16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (con la salvedad de la licencia del profesor DINOv3) |
| Formato de pesos | safetensors (JAX/Flax NNX) |

## Arquitectura y entrenamiento

CanViT es un transformer de visión con un mecanismo de percepción activa: el modelo recibe un glimpse (un recorte de 128 px muestreado en una posición concreta de la escena de 512 px) junto con un estado de canvas de 32 × 32 celdas, y actualiza ese estado. La inferencia se realiza en 4 pasos secuenciales, cada uno con su propio glimpse, de modo que el modelo construye una representación global de la escena de forma incremental. El checkpoint se corresponde con la clase `CanViTForPretraining` de la librería `canvit-nnx`.

El entrenamiento es por destilación latente densa desde DINOv3 ViT-B/16: el profesor proporciona características de patch y CLS de las escenas, precalculadas y estandarizadas con los momentos por posición del propio run (guardados en los estandarizadores). Se realizaron 26.875 pasos con batch size 512, warmup de 2.500 pasos y peso de pérdida CLS de 1, con retropropagación a través de los 4 glimpses, sobre un slice Cloud TPU v6e-8 en JAX/Flax NNX. El dataset de preentrenamiento es ILSVRC/imagenet-1k. La conversión desde el checkpoint JAX original se validó sobre 8 escenas de validación de ADE20K a lo largo de 4 glimpses, con un error L2 relativo del canvas de como máximo 5,5e-03 en float32 (los kernels de atención originales siguen calculando en bfloat16) y al menos el 99,85 % de las celdas conservando la clase de la sonda.

## Capacidades

- Extracción de características de imagen mediante visión activa secuencial (4 glimpses de 128 px sobre escenas de 512 px).
- Construcción de una representación global de escena en un canvas de 32 × 32 celdas, actualizable paso a paso.
- Destilación de características DINOv3 ViT-B/16 (patch y CLS), útil como backbone para tareas posteriores.
- Soporte de estado persistente entre llamadas (`init_state`, actualización del `state`), lo que permite procesamiento incremental.
- Base para sondas de segmentación (ADE20K) y detección de objetos (COCO) mediante ajuste fino.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Investigación en visión activa: reproducción del brazo de control de arquitectura del paper para comparar CanViT-B con AdaGlimpse bajo idéntico profesor, datos y presupuesto de glimpses, usando el checkpoint como referencia.
- Segmentación semántica con sonda lineal: congelar el backbone y entrenar una cabeza sobre las características del canvas para ADE20K, evaluando el mIoU tras cada glimpse (el paper reporta esta métrica en la sonda `probe-ade20k-40k-s512-c32-archctrl-nnx`).
- Detección de objetos: partir de este checkpoint para el detector afinado en COCO (`canvitb16-add-vpe-detect-...-from-archctrl`), útil para estudiar cómo la memoria de canvas afecta a la localización.
- Extracción de embeddings para recuperación de imágenes: usar las características CLS/patch destiladas de DINOv3 como descriptor para búsqueda por similitud, con la ventaja de un coste controlado por número de glimpses.
- Estudio de eficiencia computacional: comparar el coste de procesar 4 recortes de 128 px frente a una pasada densa de 512 px, midiendo precisión frente a presupuesto de percepción.
- Base para experimentos de destilación: reutilizar el pipeline JAX/Flax NNX (`canvit-nnx`) para destilar otros profesores o variar el número de glimpses y el tamaño del canvas.
- Prototipado en investigación académica: al ser MIT y de 0,4 GB, permite iterar en entornos con recursos limitados frente a backbones de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite las métricas a la sonda ADE20K (`canvit/probe-ade20k-40k-s512-c32-archctrl-nnx`), que reporta el mIoU tras cada glimpse, y al detector COCO afinado desde este checkpoint, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con 98,1 M de parámetros, los pesos en float32 ocupan aproximadamente 0,39 GB; en bfloat16, unos 0,20 GB. El estado del canvas (32 × 32 celdas) y las activaciones de 4 glimpses añaden overhead, pero el modelo cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en float32; para entrenamiento o ajuste fino se recomienda A100, H100 o RTX 4090. El entrenamiento original se realizó en un slice Cloud TPU v6e-8.
- Cabe en GPU consumer: sí, en RTX 3060/4060, RTX 4090 y similares.
- Opciones de despliegue: al estar implementado en JAX/Flax NNX, el despliegue natural es mediante la librería `canvit-nnx` (instalable con `uv add canvit-nnx`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanViT-B (este checkpoint) | 98,1 M | 512 px, 4 glimpses de 128 px, canvas 32 × 32 | Visión activa, destilación DINOv3 | MIT | Hugging Face (canvit) |
| DINOv3 ViT-B/16 (profesor) | ~86 M (ViT-B) | Imagen completa densa | ViT autosupervisado | DINOv3 License | GitHub facebookresearch/dinov3 |
| AdaGlimpse (línea base del paper) | no disponible | Glimpses secuenciales | Visión activa (baseline) | no disponible | no disponible |

La comparación con AdaGlimpse es la más directa, ya que el paper la usa como control bajo el mismo profesor y presupuesto; sin embargo, no se dispone de sus parámetros ni de su disponibilidad en la información proporcionada. Frente a DINOv3 ViT-B/16, CanViT-B ofrece un paradigma de percepción incremental con coste controlado, a cambio de una representación construida por pasos en lugar de una pasada densa.

## Limitaciones y advertencias

- Es un checkpoint de control de arquitectura, no el modelo insignia del paper; los resultados no deben extrapolarse al CanViT-B principal.
- Modelo exclusivamente de visión: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No se documentan sesgos; al entrenarse sobre ImageNet-1k, hereda los sesgos de composición y etiquetado de ese dataset.
- Riesgo de alucinación no aplica en el sentido generativo, pero las representaciones pueden ser imprecisas en escenas fuera de la distribución de ImageNet-1k.
- La licencia es MIT, pero el modelo se destila de DINOv3, liberado bajo la DINOv3 License; conviene revisar esa licencia para uso comercial, ya que puede imponer restricciones adicionales sobre los pesos derivados.
- La conversión desde JAX conserva un error L2 relativo de hasta 5,5e-03 en float32 porque los kernels de atención originales calculan en bfloat16; para aplicaciones sensibles a la precisión conviene tenerlo en cuenta.
- El estado del canvas debe gestionarse explícitamente entre llamadas (`init_state` y actualización del `state`); un uso incorrecto degrada la representación.
- No hay integraciones documentadas con runtimes de inferencia estándar (ONNX, TensorRT, vLLM), lo que limita su despliegue en producción fuera del ecosistema JAX.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-archctrl-2026-07-26-nnx
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c32-archctrl-nnx
- Detector COCO: https://huggingface.co/canvit/canvitb16-add-vpe-detect-g128px-s512px-coco-from-archctrl-2026-07-27-nnx
- DINOv3 (profesor): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
