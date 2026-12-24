# ExclusiveMoviesOfficial/blip-image-captioning-base

## Resumen

BLIP (Bootstrapping Language-Image Pre-training) es un modelo de visión-lenguaje desarrollado por Salesforce Research que unifica tareas de comprensión y generación entre imagen y texto. Esta ficha corresponde a la variante base con backbone ViT base, especializada en *image captioning* (generación de descripciones en inglés a partir de una imagen), y admite tanto generación condicional (dada la imagen más un prefijo de texto) como incondicional.

El repositorio analizado, `ExclusiveMoviesOfficial/blip-image-captioning-base`, es una réplica de los pesos de `Salesforce/blip-image-captioning-base` en la revisión `82a37760`, republicada por EXCLUSIVE MOVIES LTD. Según su propia model card, 8 archivos fueron verificados por sha256 y son idénticos bit a bit a los del repositorio original; el tamaño del repositorio es de 3,0 GB. No se ha entrenado, ajustado ni evaluado nada de forma adicional en esta copia.

La relevancia de esta ficha es doble: por un lado, documenta un modelo clásico de referencia en captioning (publicado en arXiv:2201.12086) ampliamente usado como baseline; por otro, advierte de que el artefacto que se descarga desde este ID no es un modelo nuevo ni modificado, sino un espejo, por lo que para cualquier decisión técnica o de citación conviene referirse al repositorio de Salesforce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Pre-training BLIP: backbone ViT base (imagen) + transformer de texto, con tareas de ITC, ITM y LM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no documentados; el repositorio incluye pesos en fp32 y se documenta el uso en fp16 (`torch.float16`) |
| Idiomas soportados | ingles (segun el campo `languages: en` de la model card) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (safetensors / binarios en LFS); tags de modelo: pytorch, tf; tamano del repo 3,0 GB |

## Arquitectura y entrenamiento

BLIP es un framework de preentrenamiento visión-lenguaje que combina un codificador visual ViT base con un transformer de texto multitarea, capaz de ejecutar tres objetivos complementarios: contrastivo imagen-texto (ITC), matching imagen-texto (ITM) e modelado de lenguaje (LM). Esta variante "base" corresponde a un checkpoint final ajustado para captioning sobre el dataset COCO, por lo que genera descripciones cortas en inglés a partir de una imagen.

El entrenamiento se apoya en una técnica de *bootstrapping* de datos: un captioner genera subtítulos sintéticos sobre pares imagen-texto ruidosos procedentes de la web y un filtro descarta los de baja calidad, de modo que el modelo aprende a la vez de texto humano y de texto sintetizado y filtrado. Segun el resumen del articulo 2201.12086, este enfoque reporta mejoras de +2,7 % en recall@1 medio en recuperación imagen-texto, +2,8 % en CIDEr en captioning y +1,6 % en VQA score respecto al estado del arte anterior en el momento de su publicación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de descripciones de imagen en inglés, en modo condicional (prefijo de texto + imagen) e incondicional (solo imagen).
- Comprensión imagen-texto subyacente (objetivos ITC/ITM del pretraining), utilizable como base para recuperación imagen-texto o VQA por transferencia.
- Especialización en tareas de captioning sobre escenas de COCO.
- No incluye tool calling, function calling ni soporte de agentes.
- No dispone de modo *thinking* ni de capacidades de audio.
- Capacidad multilingüe limitada al inglés segun el campo `languages`.

## Casos de uso

- Etiquetado automático de catálogos de imágenes: generar pies de foto cortos en inglés para bibliotecas de activos y acelerar la indexación posterior.
- Accesibilidad: producir texto alternativo básico para imágenes en documentos o páginas web en inglés.
- Dataset augmentation: crear descripciones iniciales que luego se revisan o reescriben manualmente para construir conjuntos de entrenamiento propios.
- Búsqueda visual: usar las descripciones generadas como índice textual que alimente un buscador semántico de imágenes.
- Baseline de evaluación: servir como referencia de calidad de captioning frente a modelos propios o más recientes antes de invertir en un pipeline mayor.
- Prototipado de asistentes visuales: validate rápidamente aplicaciones de generación de texto desde imagen en CPU o en una GPU de gama media, dado el tamaño moderado del checkpoint.
- Moderación y clasificación de contenido: convertir imágenes en texto y aplicar sobre ese texto reglas de filtrado en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta réplica. El artículo original de BLIP (arXiv:2201.12086) reporta mejoras agregadas sobre el estado del arte anterior (+2,7 % en recall@1 medio, +2,8 % en CIDEr y +1,6 % en VQA score), pero en la información proporcionada no se ofrece una tabla desglosada por benchmark comparable a MMLU, HumanEval o GSM8K, que además no son aplicables a un modelo de captioning.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,0 GB, por lo que en fp32 se requiere aproximadamente esa cifra de memoria; en fp16 se reduce a la mitad. Cabe en CPU y en GPU consumer.
- GPU recomendadas: funciona en cualquier GPU CUDA moderna; en la model card se documenta uso en CPU, en GPU en precisión completa y en `float16`.
- Cabe en GPU consumer: sí, en tarjetas con 4-6 GB de VRAM o más, y también en CPU.
- Opciones de despliegue: `transformers` (clase `BlipProcessor` y `BlipForConditionalGeneration`) es la ruta documentada. No se dispone en la información de conversiones GGUF/llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLIP base (esta réplica) | ViT base + transformer de texto | no disponible | Mejoras del paper: +2,8 % CIDEr en captioning | BSD-3-Clause | Hugging Face (réplica de Salesforce) |
| Salesforce/blip-image-captioning-base | Idéntica | no disponible | Idéntico bit a bit a esta réplica | BSD-3-Clause | Hugging Face (origen) |
| Alternativas de captioning | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos comparables, por lo que no se ofrece una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Esta réplica no fue entrenada, ajustada ni evaluada por EXCLUSIVE MOVIES LTD.; las afirmaciones sobre entrenamiento y rendimiento son de los autores originales.
- Modelo especializado en inglés: no ofrece generación en castellano ni multilingüe.
- Todo lo que no sea la model card es una copia: si se necesita trazabilidad, conviene usar el repositorio original de Salesforce y citar la revisión `82a37760796d32b1411fe092ab5d4e227313294b`.
- Riesgo de alucinación y descripciones imprecisas propio de un captioner entrenado en COCO con frases cortas; las descripciones son brevess y no aptas para atribuciones finas.
- Licencia BSD-3-Clause: permite uso comercial con las condiciones de la licencia (conservación del copyright y de la cláusula de no aval).
- No dispone de tool calling, agentes ni contexto largo documentado; no debe seleccionarse para tareas conversacionales o de razonamiento.
- En despliegue, fijar `torch_dtype` y dispositivo de forma explícita; la model card muestra ejemplos separados para CPU, fp32 en GPU y fp16.

## Enlaces

- Hugging Face (esta réplica): https://huggingface.co/ExclusiveMoviesOfficial/blip-image-captioning-base
- Hugging Face (origen): https://huggingface.co/Salesforce/blip-image-captioning-base
- Paper BLIP: https://arxiv.org/abs/2201.12086
- Repositorio oficial: https://github.com/salesforce/BLIP
- Ficha de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/blip-image-captioning-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
