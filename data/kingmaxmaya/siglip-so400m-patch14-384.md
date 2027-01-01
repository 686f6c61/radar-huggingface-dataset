# kingmaxmaya/siglip-so400m-patch14-384

## Resumen
`siglip-so400m-patch14-384` es un modelo multimodal vision-lenguaje de tipo SigLIP (Sigmoid Loss for Language Image Pre-Training) que empareja imagenes y textos para tareas de clasificacion zero-shot y recuperacion imagen-texto. Lo desarrolla Google Research (Zhai et al., 2023) y esta copia concreta del repositorio corresponde al usuario `kingmaxmaya`, con arquitectura SoViT-400m (shape-optimized ViT) a resolucion 384x384 y parches de 14x14.

Frente a CLIP, sustituye la loss contrastiva con softmax por una loss sigmoidea evaluada par a par, lo que elimina la necesidad de normalizar similitudes de forma global y permite escalar el tamano de batch y mejorar el rendimiento en batches pequenos. Es relevante como encoder visual-texto de referencia para clasificacion zero-shot, filtrado de datos, recuperacion multimodal y como base para modelos de vision-lenguaje.

El repositorio pesa 3,5 GB y los metadatos del Hub informan de 877.960.498 parametros totales del estado de pesos. La model card es la de Google/Hugging Face reutilizada por el autor de la copia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje dual (ViT shape-optimized SoViT-400m, parches 14x14, entrada 384x384) |
| Parametros totales | 877.960.498 (metadatos Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como LLM; textos tokenizados y padding a 64 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento, sin GGUF publicado en la informacion) |
| Idiomas soportados | no disponible (cotejo imagen-texto, dependiente del tokenizador de textos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
SigLIP es un modelo dual tipo CLIP: un encoder visual basado en ViT y un encoder de texto, entrenados para maximizar la similitud imagen-texto mediante una loss sigmoidea aplicada a cada par. Esta variante usa la arquitectura SoViT-400m derivada de los scaling laws de "Getting ViT in Shape" (Alabdulmohsin et al., 2023), con parches de 14x14 y entrenamiento a 384x384. Las imagenes se redimensionan a 384x384 y se normalizan por canal RGB con media 0,5 y desviacion tipica 0,5; los textos se tokenizan y se hacen padding a 64 tokens.

El preentrenamiento se realizo sobre el dataset WebLI (Chen et al., 2023) durante tres dias en 16 chips TPU-v4. La innovacion principal es la funcion de perdida sigmoidea: al no requerir normalizacion global de las similitudes entre pares, reduce el coste de memoria y permiten TAMANOS de batch mayores con mejor rendimiento en batches pequenos respecto a la loss contrastiva clasica de CLIP. No se informa de RLHF, DPO ni etapas de fine-tuning en la model card.

## Capacidades
- Clasificacion zero-shot de imagenes con etiquetas en lenguaje natural.
- Recuperacion imagen-texto y texto-imagen (embedding dual).
- Similitud imagen-texto para rankings, filtrado y clustering multimodal.
- Procesamiento de imagenes a 384x384 con parches 14x14.
- Emision de logits por par imagen-texto y probabilidades via sigmoide.
- Integracion con `transformers` (AutoModel, AutoProcessor) y `pipeline` de `zero-shot-image-classification`.
- Compatibilidad con el ecosistema `big_vision` de Google Research.
- No dispone de generacion de texto, tool calling, agentes ni modo think; es un encoder, no un modelo generativo.

## Casos de uso
- Clasificacion zero-shot en produccion: etiquetar imagenes subidas por usuarios con etiquetas definidas en tiempo de ejecucion sin reentrenar, usando la pipeline `zero-shot-image-classification`.
- Moderacion y filtrado de contenido: puntuar similitud entre imagenes y descripciones de politicas o terminos prohibidos via embeddings duales.
- Busqueda multimodal en catalogos: indexar imagenes (e-commerce, multimedia) con embeddings visuales y recuperarlas por consultas textuales o viceversa.
- Filtrado de datasets para entrenamiento: puntuar pares imagen-texto de un corpus (como en pipelines tipo DataComp) para retirar pares de baja similitud.
- Deduplicacion y clustering visual: generar embeddings de imagenes a 384x384 y agrupar por vecinos cercanos para detectar duplicados o similaridad semantica.
- Base para modelos vision-lenguaje: usar el encoder visual SoViT-400m preentrenado con SigLIP como inicializacion en tareas posteriores (VQA, captioning, grounding).
- Anotacion asistida: proponer etiquetas probables a cargas masivas de imagenes y revisar solo los casos de confianza baja.

## Benchmarks y rendimiento
La model card incluye una imagen con la tabla comparativa de evaluacion de SigLIP frente a CLIP extraida del paper, pero los valores numericos no estan presentes en la informacion textual disponible y no se pueden citar sin inventarlos. En la informacion proporcionada no se incluye la tabla de resultados con cifras concretas (por ejemplo, ImageNet zero-shot, COCO retrieval o similar).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en FP32: en torno a 3,5 GB solo para pesos (877,96 M parametros); con overhead de activaciones y batch razonable, entre 4 y 6 GB.
- VRAM estimada en FP16/BF16: alrededor de 1,8 GB para pesos; con procesamiento de imagen y batch pequeno, entre 2 y 4 GB.
- GPU recomendadas: cualquier GPU con >= 4 GB en FP16 para inferencia basica; A100/H100/L4 para extraccion masiva; RTX 4090 sobrada para pipelines de alto throughput.
- GPU de consumo: cabe en GPUs de consumo modernas con 4-8 GB (por ejemplo, RTX 3060, RTX 4070), en FP16 y con batches moderados; en CUDA de gamas bajas (GTX 1650 4 GB) es ajustado.
- Despliegue: `transformers` con PyTorch; servidor con TGI o vLLM si se necesita escalado de un modelo de embeddings (verificar soporte de SigLIP en la version concreta); no hay conversiones GGUF/llama.cpp publicadas en la informacion disponible para este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada; el coste es dominado por el encoder visual a 384x384 y por el batch.
- Almacenamiento: repo de 3,5 GB (safetensors).

## Comparativa con modelos similares
| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| `kingmaxmaya/siglip-so400m-patch14-384` (esta copia) | 877,96 M | 384x384, parches 14 | Apache 2.0 | Copia de la version SigLIP SoViT-400m de Google |
| `google/siglip-so400m-patch14-384` | ~878 M | 384x384, parches 14 | Apache 2.0 | Version original de Google Research; fuente de la model card citada |
| `google/siglip-base-patch16-384` | ~203 M (familia SigLIP base) | 384x384, parches 16 | Apache 2.0 | Version mas pequena de SigLIP, menor coste y capacidad |
| `openai/clip-vit-large-patch14-336` | ~428 M (encoder + texto) | 336x336, parches 14 | MIT | CLIP clasico con loss contrastiva, alternativa de referencia |

Nota: los parametros de los modelos de contraste se incluyen con caracter orientativo segun la categoria; los detalles de esta copia (`kingmaxmaya/...`) se recogen de los metadatos del Hub.

## Limitaciones y advertencias
- Es una copia subida por un usuario (`kingmaxmaya`), no el repositorio oficial de Google; no hay garantia de integridad, versionado ni mantenimiento posteriores. Para uso en produccion conviene preferir el repositorio oficial `google/siglip-so400m-patch14-384` y comparar pesos.
- La model card no ha sido escrita por el equipo de SigLIP; es la descripcion de Hugging Face reutilizada. No hay informacion especifica sobre sesgos de esta copia.
- Los datos de entrenamiento (WebLI) provienen de web scrapeada y pueden arrastrar sesgos de representacion, idioma y contexto; no hay analisis de sesgos reportado en la informacion disponible.
- La resolucion de imagen esta fijada a 384x384; el detalle de imagenes de mayor resolucion se pierde al redimensionar.
- Los textos se limitan a 64 tokens; etiquetas o descripciones mas largas quedan truncadas, lo que afecta a tareas de retrieval con frases extensas.
- Es un encoder imagen-texto: no genera texto ni mantiene contexto conversacional; usarlo como si fuera un LLM no es valido.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del dataset de preentrenamiento si el caso de uso es sensible (por ejemplo, datasets scrapeados de la web).
- Los idiomas soportados no estan documentados en la informacion disponible; el rendimiento multilingue depende del tokenizador de texto y puede variar entre idiomas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingmaxmaya/siglip-so400m-patch14-384
- Repositorio original (referenciado en la model card): https://huggingface.co/google/siglip-so400m-patch14-384
- Paper SigLIP: https://arxiv.org/abs/2303.15343
- Paper SoViT (shape-optimized ViT): https://arxiv.org/abs/2305.13035
- Paper WebLI: https://arxiv.org/abs/2209.06794
- Repositorio big_vision: https://github.com/google-research/big_vision
- Documentacion de SigLIP en transformers: https://huggingface.co/transformers/main/model_doc/siglip.html
- Busqueda de otros checkpoints SigLIP: https://huggingface.co/models?search=google/siglip
- Hilo de uno de los autores sobre SigLIP: https://twitter.com/giffmana/status/1692641733459267713
