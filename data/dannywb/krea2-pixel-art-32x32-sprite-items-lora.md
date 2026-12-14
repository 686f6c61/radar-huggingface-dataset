# dannywb/krea2-pixel-art-32x32-sprite-items-lora

## Resumen

Omni 32×32 Pixel Items v2 es un adaptador LoRA de rango 64 para el modelo de difusión Krea-2, desarrollado por el usuario dannywb y publicado en Hugging Face. Su propósito es generar sprites isométricos de objetos para videojuegos RPG en resolución nativa de 32×32 píxeles, a partir de texto o de imágenes de referencia, además de hojas de progresión apilables de 128×64 y conjuntos completos de equipamiento RPG de hasta diez ranuras. Se apoya en el modelo base krea/Krea-2-Raw y se distribuye con un estudio independiente en Gradio, un generador CLI y la receta de entrenamiento completa.

La relevancia del adaptador reside en su enfoque de entrenamiento con escalado entero de 16× (un píxel nativo equivale a un token del DiT), lo que evita las pérdidas de fidelidad típicas de los pipelines de pixelización posteriores. Según el autor, funciona con el modelo stock krea/Krea-2-Turbo en 4-8 pasadas sin necesidad de un VAE personalizado, y el repositorio incluye dos variantes de pesos de 437,5 MB cada una (formato Diffusers y formato ComfyUI/DotSmith) más un dataset abierto de 2.321 objetos sin activos con derechos de autor.

El modelo está orientado exclusivamente a inglés, cuenta con 67 descargas y 0 likes en el momento de la consulta, y su licencia es la Krea-2 Community License, que impone restricciones de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre DiT de Krea-2; adaptador de difusión text-to-image |
| Parametros totales | No disponible (adaptador LoRA; pesos de 437,5 MB por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | FP8 nativo en GPUs Ada/Hopper/Blackwell; BF16 en Ampere; pesos en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Krea-2 Community License (license: other) |
| Formato de pesos | safetensors (variante Diffusers y variante ComfyUI/DotSmith con remapeo de claves diffusion_model.*) |
| Modelo base | krea/Krea-2-Raw (relacion: adapter) |
| Resolucion de salida | 32×32 nativo; hojas de 128×64; conjuntos de equipamiento por ranura |
| Tamano del repositorio | 0,9 GB |
| Libreria | diffusers |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre el transformer de difusión (DiT) de Krea-2. La innovación declarada por el autor es el entrenamiento con escalado entero de 16×, de forma que cada píxel nativo del sprite de 32×32 se corresponde con un token del DiT. Esto permite que el modelo aprenda la rejilla de píxeles de forma directa en lugar de generar una imagen de alta resolución y pixelizarla después, lo que según la model card preserva siluetas y paletas con mayor precisión. El adaptador se entrenó sobre el dataset propio dannywb/pixel-art-32x32-sprite-items-dataset, compuesto por 2.321 objetos personalizados con referencias HD emparejadas y sin activos de juegos con derechos de autor.

Los pesos publicados corresponden a la iteración EDM2 EMA s20 y se ofrecen en dos formatos: uno nativo para Diffusers y otro para ComfyUI/DotSmith con un remapeo sin pérdida de las claves diffusion_model.* que cubre las 258 capas. La model card indica que la inferencia funciona con el modelo stock krea/Krea-2-Turbo en 4-8 pasadas y sin VAE personalizado, y que el repositorio incluye la receta de entrenamiento completa (training/RECIPE.md y el script de entrenamiento). No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, que en un modelo de difusión no resultan directamente aplicables.

## Capacidades

- Generación text-to-sprite de objetos isométricos RPG en 32×32 píxeles nativos.
- Image-to-sprite: conversión de una imagen de referencia (arrastrar y soltar o pegar) en un sprite de 32×32 con correspondencia 1 a 1.
- Generación de hojas de progresión apilables de 128×64 con ocho etapas (×1, ×2, ×3, ×4, ×5, ×10, ×25, ×100), exportables como hoja, tira de inventario con contadores y ZIP de PNG individuales.
- Generación de conjuntos completos de equipamiento RPG temático de 9-10 ranuras (amuleto, casco, mochila, arma, armadura, mano secundaria, anillo, piernas, botas y reliquia/munición) con visor paperdoll interactivo y reroll por ranura.
- Bloqueo de recuento máximo de colores (8, 12, 16, 24, 32, 48 o 64) y bloqueo de paleta por presets (Endesga 32, Dark Fantasy RPG 32, PICO-8, Sweetie 16, Game Boy) o paleta hexadecimal personalizada.
- Extracción de paleta a partir de la imagen de referencia y cuantización conjunta de las diez ranuras para que todo el conjunto comparta una paleta coherente.
- Protección de contornos de 1 píxel en negro puro durante la cuantización.
- Eliminador topológico de fondos (v3.2) que retira fondos neutros #808080 y huecos cerrados.
- Interfaz Gradio independiente con galería en vivo, exportación ZIP y flags de servidor para LAN, RunPod o Colab.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento, por tratarse de un modelo de generación de imágenes.

## Casos de uso

- Producción de assets para videojuegos indie: el adaptador genera sprites de objetos de 32×32 listos para motores 2D con paleta bloqueada, lo que reduce el trabajo de un artista de píxeles para prototipos y contenido de relleno.
- Diseño de inventarios RPG: la generación de hojas de 128×64 con ocho etapas de mejora permite crear de una vez la progresión visual de un objeto (de común a legendario) y exportar la tira de inventario con contadores.
- Creación de conjuntos de equipamiento coherentes: el modo de conjunto completo con bloqueo de paleta conjunta produce las diez ranuras de una armadura temática con estética uniforme, útil para sets de personaje o DLC.
- Iteración de concepto a sprite: el flujo de dos etapas (concepto HD y pixelizador integrado) permite a un diseñador partir de una idea textual o de una referencia y obtener variantes de silueta distintas en cada semilla.
- Conversión de arte existente: la función image-to-sprite con arrastrar y soltar convierte ilustraciones o capturas en sprites de 32×32, útil para adaptar material promocional o fan art a la rejilla del juego.
- Generación de contenido para mods y comunidades: al estar entrenado con un dataset sin activos con derechos de autor, el adaptador puede emplearse para producir objetos originales en proyectos de modding con requisitos de licencia estrictos.
- Automatización por CLI: el script inference.py permite generar lotes de sprites desde pipelines de build o CI para rellenar catálogos de objetos de forma programática.
- Prototipado rápido en talleres o docencia: el estudio Gradio con paletas predefinidas (PICO-8, Game Boy) sirve para enseñar restricciones de paleta y diseño de píxeles sin infraestructura compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16-24 GB o más según la model card; en GPUs Ada/Hopper/Blackwell (RTX 4090, RTX 5090, L40S, H100) el modo FP8 nativo Fast-GQA consume aproximadamente 11-14 GB; en Ampere (A100, RTX 3090) se usa BF16.
- GPU recomendadas: NVIDIA con CUDA; RTX 4090, RTX 5090, L40S, H100 para FP8; A100 y RTX 3090 en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 con FP8; en RTX 3090 con BF16 dentro del rango de 24 GB.
- Opciones de despliegue: estudio Gradio independiente (studio/omni_items32_studio.py), CLI (inference.py), Diffusers, ComfyUI y DotSmith/ai-toolkit mediante la variante de pesos remapeada.
- Requisito de acceso: krea/Krea-2-Turbo está restringido en Hugging Face; hay que aceptar su licencia e iniciar sesión con huggingface-cli login antes del primer uso.
- Latencia y throughput: no disponibles de forma numérica; la model card menciona inferencia en 4-8 pasadas con Krea-2-Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni 32×32 Pixel Items v2 (este) | LoRA sobre Krea-2 | No disponible (adaptador) | 32×32 nativo, hojas 128×64 | Krea-2 Community License | Hugging Face, 67 descargas |
| LoRA de pixel art genéricos sobre Stable Diffusion | LoRA sobre SD/SDXL | No disponible (adaptador) | Resolucion SD/SDXL con pixelizacion posterior | Variable (CreativeML, etc.) | Amplia en Hugging Face y Civitai |
| Krea-2-Raw / Krea-2-Turbo (modelo base) | DiT text-to-image | No disponible en la informacion | No disponible | Krea-2 Community License | Hugging Face, acceso restringido |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo de este adaptador con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con un dataset propio de 2.321 objetos, la diversidad estilística queda acotada a ese corpus.
- Riesgo de alucinación visual: como modelo generativo, puede producir sprites con geometría incoherente, detalles fuera de la rejilla o paletas inconsistentes entre generaciones; el bloqueo de paleta y el recuento máximo de colores mitigan pero no eliminan este riesgo.
- Limitación de idioma: solo se declara soporte de inglés, tanto en prompts como en documentación.
- Restricción de licencia: la Krea-2 Community License no es una licencia de código abierto; es imprescindible revisar sus términos antes de uso comercial, y el modelo base krea/Krea-2-Turbo exige aceptar la licencia y autenticarse en Hugging Face.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere descargar Krea-2-Turbo, con los requisitos de VRAM y acceso asociados.
- Resolución fija: está especializado en 32×32 y 128×64; no está pensado para otros tamaños de sprite sin reentrenamiento.
- Madurez: 67 descargas y 0 likes indican un proyecto reciente y de adopción limitada; conviene validar la calidad en producción antes de integrarlo en pipelines críticos.
- Requisitos de hardware: por debajo de 16 GB de VRAM el despliegue no está garantizado según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-pixel-art-32x32-sprite-items-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/dannywb/pixel-art-32x32-sprite-items-dataset
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea-2 Community License: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Contador de visitas de la model card: https://hits.sh/huggingface.co/dannywb/krea2-pixel-art-32x32-sprite-items-lora/
