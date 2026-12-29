# BabieDollMonroe/kandinsky-2-2-decoder

## Resumen

Kandinsky 2.2 es un modelo de difusion texto-a-imagen desarrollado por el equipo de Sber AI y AIRI (ai-forever), publicado originalmente bajo la familia `kandinsky-community` y redistribuido en este repositorio por el usuario BabieDollMonroe. El modelo combina un prior de imagenes basado en transformer con un U-Net de difusion latente, siguiendo el enfoque unCLIP de DALL-E 2: primero se predice un embedding de imagen CLIP a partir del texto y despues se genera la imagen condicionada por ambos.

El repositorio presente corresponde unicamente al decodificador (la parte de difusion U-Net y el decoder MoVQGAN), y no incluye el prior, que debe cargarse por separado desde `kandinsky-community/kandinsky-2-2-prior`. El modelo cuenta con aproximadamente 1.253 millones de parametros y se distribuye en formato `safetensors` para la libreria `diffusers` con licencia Apache 2.0. La principal mejora de la version 2.2 respecto a 2.1 es la sustitucion del encoder CLIP-ViT-G, lo que incrementa la estetica de las imagenes generadas y la comprension de instrucciones textuales.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor de la redistribucion no es el desarrollador original. Esto es relevante a efectos de trazabilidad: los datos tecnicos provienen de la model card original de Kandinsky 2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente con prior de imagenes unCLIP (transformer prior + U-Net + decoder MoVQGAN) |
| Parametros totales | 1.253.057.288 (metadata del Hub para este submodelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; se usa `torch.float16` en los ejemplos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kandinsky 2.2 combina ideas de DALL-E 2 (unCLIP) y de difusion latente. El pipeline completo se compone de tres bloques: un prior de imagenes basado en transformer que mapea embeddings de texto CLIP a embeddings de imagen CLIP; un U-Net de difusion que genera el latente condicionado por el prompt de texto y por el embedding de imagen CLIP predicho; y un decoder MoVQGAN que convierte el latente en la imagen final. El texto y la imagen se codifican con un CLIP-ViT-G (en la version 2.2 se sustituye por un encoder de mayor calidad), y el prior se entrena en los espacios latentes de ambos modalidades.

El entrenamiento del prior se realizo sobre LAION Improved Aesthetics y posteriormente se afino con LAION HighRes. El modelo principal de difusion texto-a-imagen se entreno sobre LAION HighRes y se afino con un conjunto de 2 millones de imagenes de alta resolucion con descripciones procedentes de COYO, anime, landmarks_russia y otras fuentes abiertas. No se menciona en la informacion proporcionada el uso de RLHF ni de DPO, ni el numero exacto de tokens o pasos de entrenamiento.

## Capacidades

- Generacion texto-a-imagen a resoluciones de 768x768 y 768x512 en los ejemplos de la model card.
- Generacion imagen-a-imagen guiada por texto mediante `AutoPipelineForImage2Image` con control de fuerza.
- Interpolacion multimodal entre condiciones de texto e imagen con pesos arbitrarios (por ejemplo, `["a cat", img1, img2]` con pesos `[0.3, 0.3, 0.4]`).
- Prompt negativo para filtrar artefactos y baja calidad.
- Integracion nativa con `diffusers` (clases `KandinskyV22Pipeline`, `KandinskyV22PriorPipeline`, `AutoPipelineForText2Image`, `AutoPipelineForImage2Image`).
- Compatibilidad con descarga de modulo a CPU (`enable_model_cpu_offload`) para reducir requisitos de VRAM.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades conversacionales: es un modelo puramente generativo de imagenes.

## Casos de uso

- Generacion de ilustraciones conceptuales para articulos y documentacion tecnica: el modelo produce imagenes de 768x768 con prompts cinematograficos y estilo artistico, adecuado para cabeceras de blog o diagramas ilustrativos.
- Iteracion creativa sobre bocetos: con imagen-a-imagen y un `strength` bajo (0.3 en el ejemplo) se puede refinar un sketch manteniendo la composicion original y aplicando un prompt de estilo.
- Interpolacion de conceptos visuales: combinando un texto y dos imagenes de referencia con pesos ponderados se obtienen morfologias intermedias, util en diseno grafico y storyboards.
- Generacion de variaciones esteticas para catalogos de producto: los prompts negativos permiten filtrar calidad baja, y la resolucion 768x512 encaja con formatos de e-commerce.
- Prototipado rapido de assets para videojuegos o UX: sirve para validar ideas visuales con coste de inferencia bajo en GPU de consumo.
- Exploracion de investigacion en modelos de difusion unCLIP: el repo expone los pesos del decoder para estudios comparativos con SDXL, DALL-E 2 y otros pipelines de dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas como FID, CLIP Score o evaluaciones humanas, ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el decodificador (U-Net + MoVQGAN) con 1.253 millones de parametros en fp16 ocupa aproximadamente 2,5 GB de pesos; sumando activaciones el rango practico es de 4 a 6 GB. El prior, cargado por separado, anade requisitos propios.
- El ejemplo de la model card usa `torch_dtype=torch.float16` y `pipe.to("cuda")`, lo que indica ejecucion directa en GPU con precision media.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4080 y superiores; en imagenes 768x768 tambien es viable en GPUs de 8 GB con `enable_model_cpu_offload()`.
- GPU profesionales recomendadas: A100, H100 o L40 para inferencia por lotes; V100 como referencia.
- Opciones de despliegue: `diffusers` con PyTorch (soporte oficial), con posibilidad de usar `accelerate` para offload de modulos a CPU. No se documenta en la informacion disponible soporte para laina.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (bloque principal) | Resolucion nativa | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 2.2 decoder | 1.253 millones | 768x768 | no aplica (encoder CLIP) | Apache 2.0 | Hub + diffusers |
| Stable Diffusion 1.5 | ~860 millones (U-Net) | 512x512 | 77 tokens CLIP | CreativeML Open RAIL-M | Amplia |
| Stable Diffusion XL | ~2.600 millones (U-Net) | 1024x1024 | 77 tokens (con pooling doble) | CreativeML Open RAIL++-M | Amplia |
| DALL-E 2 | no disponible | 1024x1024 | no aplica | Propietaria | API de OpenAI |

Kandinsky 2.2 supera a SD 1.5 en resolucion nativa (768 frente a 512) y su licencia Apache 2.0 es mas permisiva que las RAIL de Stable Diffusion, al no imponer restricciones de uso comercial basadas en clausulas de conducta. No se dispone de comparativas numericas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Apache 2.0: permite uso comercial sin restricciones explicitas de conducta, pero el usuario debe verificar el cumplimiento al redistribuir pesos o derivados.
- Repositorio redistribuido por terceros: el autor del repo (`BabieDollMonroe`) no coincide con el desarrollador original (`kandinsky-community`). Conviene verificar la integridad de los archivos y priorizar el repo oficial para produccion.
- Solo contiene el decodificador: no incluye el prior. Los ejemplos de texto-a-imagen requieren cargar `kandinsky-community/kandinsky-2-2-prior` por separado o usar `AutoPipelineForText2Image` que lo gestiona.
- No se documentan sesgos conocidos en la informacion disponible; por el uso de datasets LAION, cabe esperar sesgos demograficos y esteticos similares a los de modelos basados en LAION.
- Riesgo de alucinacion visual en prompts complejos o con multiples objetos; el modelo puede omitir elementos del prompt o inventar detalles.
- Idiomas soportados no disponibles: el CLIP-ViT-G original esta orientado principalmente a ingles, por lo que prompts fuera de ingles pueden degradar la fidelidad.
- La model card marca `inference: false` en el frontmatter, aunque los ejemplos muestran uso con `diffusers`; puede deberse a la necesidad de cargar el prior para completar el pipeline.
- No se documenta soporte de cuantizacion (fp8, int8) en la informacion disponible, lo que limita optimizaciones de memoria en GPUs con poca VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BabieDollMonroe/kandinsky-2-2-decoder
- Repositorio oficial del decoder: https://huggingface.co/kandinsky-community/kandinsky-2-2-decoder
- Repositorio oficial del prior: https://huggingface.co/kandinsky-community/kandinsky-2-2-prior
- Repositorio GitHub de Kandinsky 2: https://github.com/ai-forever/Kandinsky-2
- CLIP-ViT-G utilizado como base: https://huggingface.co/laion/CLIP-ViT-g-14-laion2B-s12B-b42K
- Paper de MoVQGAN: https://openreview.net/forum?id=Qb-AoSw4Jnm
- Dataset LAION Improved Aesthetics: https://huggingface.co/datasets/bhargavsdesai/laion_improved_aesthetics_6.5plus_with_images
- Dataset LAION HighRes: https://huggingface.co/datasets/laion/laion-high-resolution
- Perfil de uno de los autores: https://github.com/cene555
