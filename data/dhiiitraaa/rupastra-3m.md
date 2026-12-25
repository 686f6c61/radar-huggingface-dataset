# dhiiitraaa/rupastra-3M

## Resumen

Rupastra 3M es un modelo de generacion de texto a imagen autoregresivo de 3,27 millones de parametros desarrollado por dhiiitraaa (WRSPATI). Genera imagenes RGB de 64x64 pixeles en estilo pixel-art a partir de descripciones textuales sencillas, entrenado desde cero con el conjunto de datos `m1guelpf/nouns` (49.859 muestras). Su relevancia radica en que demuestra que es posible obtener generacion de imagenes utilizable con un presupuesto de parametros muy reducido (tres ordenes de magnitud por debajo de los difusores habituales), lo que permite desplegarlo en CPU o hardware muy modesto.

El modelo combina una arquitectura Transformer personalizada con Grouped Query Dual-Attention (GQDA), embeddings rotacionales multidimensionales (RoPE-2D), embeddings factorizados de bajo rango con weight tying y una cache KV estatica para acelerar la inferencia autoregresiva. La secuencia de generacion integra hasta 32 tokens de texto y 64 parches de imagen, con una longitud combinada de 96 tokens.

La salida es una imagen de 64x64 pixeles decodificada mediante un VQ-VAE externo (el subdirectorio `vqvae` de `CompVis/ldm-super-resolution-4x-openimages`). Opcionalmente puede reescalarse a 512x512 con interpolacion por vecino mas cercano para conservar el aspecto pixelado. La licencia es Apache 2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo personalizado (`RupastraFastForConditionalGeneration`) con GQDA, RoPE-2D y embeddings factorizados |
| Parametros totales | 3.273.488 (~3,27 M) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 96 tokens combinados (32 de texto + 64 parches de imagen); texto maximo de 32 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer densa de 6 capas con `d_model = 192`, 6 cabezas de query y 2 de key-value (GQDA), `ffn_dim = 512` con activacion SwiGLU y embeddings factorizados de rango `r = 64` con weight tying entre embeddings y cabeza de salida. La imagen se representa sobre una rejilla latente de 16x16 (256 posiciones latentes) agrupada en parches de 2x2, lo que da una rejilla de 8x8 parches = 64 tokens de imagen que se generan autoregresivamente junto a los 32 tokens de texto. La posicion espacial se codifica con RoPE-2D. En inferencia utiliza cache KV estatica y muestreo Gumbel-Max fusionado.

El entrenamiento se realizo desde cero con el dataset `m1guelpf/nouns` (49.859 muestras de personajes tipo Nouns). No se documentan en la informacion disponible ni el numero de tokens totales, ni la composicion detallada del dataset, ni la presencia de fases de RLHF/DPO o ajuste fino preferencial. La tokenizacion de texto es un BPE personalizado con longitud maxima de 32 tokens.

## Capacidades

- Generacion de imagenes pixel-art de 64x64 pixeles a partir de prompts de texto cortos (hasta 32 tokens) en ingles.
- Generacion autoregresiva condicionada por texto con control exacto del numero de parches de imagen.
- Muestreo con Gumbel-Max, sin necesidad de pasos de difusion.
- Reutilizacion de contexto mediante cache KV estatica, lo que reduce el coste de atencion en cada paso.
- No soporta tool calling, function calling ni agentes multi-paso: es un modelo puro de texto a imagen.
- No dispone de modo de razonamiento ni de capacidades de vision en entrada.
- Solo maneja prompts en ingles.

## Casos de uso

- Generacion de sprites pixel-art para videojuegos: con 3,27 M de parametros el modelo se ejecuta en CPU y permite generar variantes de personajes en bucles de content pipelines sin GPU dedicada.
- Prototipado rapido de assets en game jams o herramientas de diseno: genera una imagen 64x64 en pocos milisegundos y puede escalarse a 512x512 con `NEAREST` para conservar el estilo pixelado.
- Generacion procedimental de avatares o iconos en aplicaciones web的教育/retro: al ser Apache 2.0 se puede incrustar directamente en el cliente o en un servidor sin costes de licencia.
- Educacion en IA generativa: el modelo es lo bastante pequeno para entrenarse o afinarse en un portatil, sirviendo como ejemplo practico de Transformer autoregresivo multimodal.
- Investigacion sobre modelos compactos: sirve como base de comparacion para estudiar el efecto de GQDA, RoPE-2D y embeddings factorizados con presupuestos de parametros muy bajos.
- Aumento de datos sinteticos para clasificadores o detectores en dominios de pixel-art: generate pares prompt-imagen etiquetados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (~13 MB); el decodificador VQ-VAE externo anade algo mas, pero sigue siendo inferior a 1 GB en total.
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4090, GTX 1080) y funciona tambien en CPU sin necesidad de GPU.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`, seguido de `model.tie_weights()` y `model.rebuild_buffers()`. Al usar arquitectura personalizada (`custom_code`), la integracion en vLLM, TGI o Ollama no esta documentada.
- Latencia y throughput estimados: no disponible, aunque con 96 tokens de secuencia y 6 capas de 192 dimensiones se esperan decenas o centenares de imagenes por segundo en CPU moderna; no se ofrecen cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rupastra 3M | 3,27 M | 32 tokens texto, 64x64 RGB | Apache 2.0 | Hugging Face (transformers) |
| Stable Diffusion 1.5 | 983 M (UNet) | prompts largos, 512x512 | CreativeML OpenRAIL-M | Hugging Face (diffusers) |
| PixArt-Alpha | 611 M (transformer) | prompts largos, 512-1024 px | OpenRAIL | Hugging Face (diffusers) |
| DALL-E mini / craiyon | ~400 M | prompts cortos, 256x256 | Apache 2.0 | Hugging Face |

Rupastra 3M ocupa el extremo miniatura del espacio: es tres ordenes de magnitud mas pequeno que los difusores modernos y genera 64x64 en vez de 512x512, pero a cambio funciona en CPU y con un coste insignificante. Los demas modelos de la tabla no generan pixel-art especificamente y requieren GPU.

## Limitaciones y advertencias

- Riesgo alto de alucinacion visual: con 3,27 M de parametros y un dataset de ~50k muestras, la fidelidad al prompt es limitada y el estilo esta muy acotado a la distribucion de `m1guelpf/nouns`.
- Solo soporta ingles y prompts de hasta 32 tokens: prompts largos o con matices seran truncados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Requiere `trust_remote_code=True` en `transformers` y llamadas manuales a `tie_weights()` y `rebuild_buffers()`; olvidarlas puede producir pesos no inicializados correctamente.
- Depende de un VQ-VAE externo (`CompVis/ldm-super-resolution-4x-openimages`, subcarpeta `vqvae`) cuyas condiciones de uso deben revisarse por separado de la licencia Apache 2.0 del modelo.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se ofrecen garantias ni sobre la originalidad de las imagenes ni sobre los sesgos del dataset de origen.
- El modelo tiene 0 likes y 79 descargas en el momento de la ficha: comunidad practicamente nula, sin soporte ni mantenimiento documentado.
- No dispone de modo thinking, tool calling ni capacidades multimodales de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/dhiiitraaa/rupastra-3M
- Perfil del autor en Hugging Face: https://hf.co/wrspatii
- Web del proyecto: https://wrspati.ai.id
- Dataset `m1guelpf/nouns`: https://huggingface.co/datasets/m1guelpf/nouns
- Decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
