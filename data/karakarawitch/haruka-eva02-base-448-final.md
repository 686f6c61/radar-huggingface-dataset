# KaraKaraWitch/haruka-eva02-base-448-final

## Resumen

Haruka-EVA02-base-448-final es un backbone de visión por computador especializado en ilustración anime y arte digital, publicado por el usuario KaraKaraWitch en Hugging Face. Se trata de la columna vertebral del modelo `haruka-tagger`, extraída como checkpoint independiente para su uso como extractor de características, encoder para clustering o modelo base para clasificadores posteriores. Parte de la arquitectura `eva02_base_patch14_448.mim_in22k_ft_in22k_in1k` de timm, un Vision Transformer con atención 2D RoPE y SwiGLU.

El modelo ha sido ajustado sobre 9,1 millones de ilustraciones deduplicadas de Danbooru y 98.782 etiquetas (32.800 personajes, 40.200 artistas, 7.300 copyrights y 22.300 etiquetas generales), empleando Two-Sided Instance Repeat Factor Sampling (IRFS) y Asymmetric Loss. El resultado es un backbone de 86,3 millones de parámetros que produce representaciones espaciales de 1.024 tokens (rejilla 32x32) de 768 dimensiones cada una, capaces de distinguir estilos de dibujo, personajes y accesorios con grano fino.

Es relevante para la comunidad de visión aplicada a contenido anime porque ofrece una alternativa ajustada al dominio frente al EVA-02 original de ImageNet, manteniendo la compatibilidad directa con timm. No incluye cabecera de clasificación: es un extractor de features puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer EVA-02 (ViT base, patch 14, resolución 448) |
| Parametros totales | 86.348.544 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 448x448 px, 1.024 tokens de parche + 1 token CLS) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch/timm, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de imagen; sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo EVA-02 base con parches de 14x14 y resolución de entrada 448x448, lo que genera una rejilla de 32x32 parches (1.024 tokens) más el token CLS. Emplea atención con RoPE 2D y capas feed-forward con SwiGLU. El checkpoint base original fue preentrenado con MIM (masked image modeling) tipo CLIP sobre ImageNet-22k y ajustado posteriormente en ImageNet-1k, pero este checkpoint concreto se ha co-entrenado desde el paso 0 junto a una cabeza de pooling jerárquica de 2 niveles y 18 queries (`MHAttnPool` con routing `slot_sigmoid` y repulsión espacial) dentro del sistema `haruka-tagger`.

Los datos de entrenamiento son 9,1 millones de ilustraciones deduplicadas de Danbooru con 98.782 etiquetas, usando Two-Sided Instance Repeat Factor Sampling para manejar el desequilibrio de cola larga y Asymmetric Loss para clasificación multietiqueta. El autor documenta un fenómeno interesante: al usar `forward_features()` sin la cabeza de pooling, las características colapsan en similitud coseno (~0,982 entre cualquier par de imágenes) porque dos canales concretos (dims 614 y 672) actúan como sumidero de denominador en LayerNorm, inflando la desviación típica y comiendo el 98,2 % de la norma L2. El autor recomienda un filtro simple (`tokens = torch.where(tokens.abs() > 5.0, 0.0, tokens)`) para eliminar esos canales sin tocar las 766 dimensiones semánticas reales.

## Capacidades

- Extracción de características visuales de grano fino sobre ilustraciones y arte digital (personajes, estilos de artista, ropa, accesorios, trazos).
- Clustering no supervisado de imágenes por similitud visual, con representaciones espaciales que preservan la localidad.
- Clasificación multietiqueta de ilustraciones anime (98.782 etiquetas del vocabulario Danbooru).
- Modelo base para fine-tuning de clasificadores y taggers posteriores.
- Funciona razonablemente bien sobre fotografías reales pese al ajuste en dominio anime, según reporta el autor.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso; es exclusivamente un backbone visual.

## Casos de uso

- Etiquetado automático de ilustraciones anime: usar el backbone como extractor y añadir una cabeza lineal para predecir las 98.782 etiquetas Danbooru, aprovechando que fue co-entrenado con esa taxonomía.
- Búsqueda visual y deduplicación de imágenes: extraer embeddings de 768 dimensiones y aplicar similitud coseno (con el filtro de canales sumidero recomendado) para recuperar ilustraciones similares por personaje, estilo o composición.
- Clustering de estilos de artista: agrupar un corpus de ilustraciones por autoría o escuela artística usando las representaciones espaciales de 32x32, que preservan trazos y técnica.
- Moderación y filtrado de contenido en plataformas de arte: entrenar un clasificador sobre las features para detectar categorías de contenido, personajes concretos o marcas.
- Recomendación visual en galerías y marketplaces de arte: generar embeddings para similitud usuario-ítem y recomendación semántica por personaje, franquicia o paleta.
- Preprocesado para generación condicionada (ControlNet-like, taggers auxiliares): usar el backbone como encoder visual en pipelines de imagen-a-etiquetas o de recuperación aumentada para modelos de difusión.
- Investigación en visión de dominio artístico: servir como baseline ajustado al dominio frente a EVA-02 de ImageNet para experimentos de representación visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~350 MB de pesos (86,3 M parámetros x 4 bytes) más activaciones; en fp16/bf16 ~175 MB de pesos. Con batch pequeño cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060 12 GB o superior para batches grandes; A100/H100 solo necesarias para entrenamiento o extracción masiva a gran escala (el autor usó 8x H100 para el entrenamiento de `haruka-tagger`).
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más, incluso en fp32.
- Opciones de despliegue: timm (vía `timm.create_model("hf_hub:...")`), PyTorch nativo con safetensors, exportación a ONNX/TorchScript para producción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / tokens | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haruka-EVA02-base-448-final | 86,3 M | 448 px / 1.024 tokens | Anime (Danbooru) + transferencia a foto | no disponible | Hugging Face |
| timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k | 86,3 M | 448 px / 1.024 tokens | ImageNet (fotos) | Apache 2.0 (timm) | Hugging Face |
| CLIP ViT-L/14 | ~428 M | 224 px | Multimodal imagen-texto general | MIT (OpenAI) | Hugging Face |
| DINOv2 ViT-B/14 | ~86 M | 518 px | Visión general autosupervisada | Apache 2.0 | Hugging Face |

La comparativa directa más justa es con el EVA-02 base original de timm, del que hereda arquitectura y pesos de partida; la diferencia es el ajuste al dominio anime con 9,1 M de imágenes y 98.782 etiquetas. Frente a CLIP o DINOv2, Haruka es más pequeño y especializado, sin capacidades multimodales ni de texto.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar uso comercial sin consultar al autor.
- El autor documenta el artefacto de los canales sumidero (dims 614 y 672) que provoca similitud coseno artificialmente alta (~0,982) si se usa `forward_features()` directamente; requiere el filtro `> 5σ` para obtener embeddings útiles.
- Entrenado sobre Danbooru, un corpus con sesgos de dominio (predominio de estilos japoneses, personajes de franquicias, posible contenido NSFW en el dataset de origen).
- No es un modelo generativo ni multimodal: no produce texto, no responde a prompts y no soporta tool calling.
- El rendimiento sobre fotos reales es reportado por el autor como anecdótico ("divine benevolence"), sin benchmarks que lo respalden.
- Riesgo de sobreajuste a la taxonomía Danbooru si se usa fuera de ese vocabulario de etiquetas.
- Sin información sobre sesgos demográficos ni evaluaciones de robustez publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/KaraKaraWitch/haruka-eva02-base-448-final
- Modelo base en timm: https://huggingface.co/timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k
- Paper "Vision Transformers Need Registers" (Darcet et al.), citado por el autor en relación con el fenómeno de los canales sumidero: no disponible el enlace exacto en la información proporcionada
- Patrocinador de cómputo: https://huggingface.co/alpindale y https://dphn.ai/
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
