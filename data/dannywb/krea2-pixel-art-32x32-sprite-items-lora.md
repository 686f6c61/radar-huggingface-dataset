# dannywb/krea2-pixel-art-32x32-sprite-items-lora

## Resumen

Omni 32×32 & 16×16 Pixel Items v2 es un LoRA de rango 64 entrenado sobre el modelo de difusión Krea-2 (base `krea/Krea-2-Raw`, con inferencia sobre `krea/Krea-2-Turbo`) por el usuario dannywb. Su propósito es generar sprites de objetos pixel art para videojuegos, principalmente ítems de estilo RPG isométrico, a resoluciones nativas de 32×32 y 16×16 píxeles, tanto a partir de texto como de imágenes de referencia.

El LoRA emplea un esquema de escalado entero de 16× (`1 píxel nativo = 1 token DiT`), lo que permite que el modelo componga directamente la rejilla de píxeles en lugar de generar una imagen grande y reducirla. Con el modelo base en modo Turbo y entre 4 y 8 pasos de inferencia, produce sprites con contornos negros de 1 píxel, paletas controlables y detalles legibles a tamaño nativo. Además, incluye un modo zero-shot para iconos de 16×16 ejecutado sobre una rejilla de tokens de 24×24 (384×384), más rápido que reducir un 32×32.

El repositorio acompaña los pesos con un estudio independiente en Gradio (`studio/omni_items32_studio.py`), un generador por CLI (`inference.py`), la receta de entrenamiento completa y un dataset abierto de 2.321 ítems propios sin activos con derechos de autor. Es relevante para estudios pequeños y desarrolladores independientes que necesitan pipelines de generación de assets consistente y reproducible sin depender de artistas pixel art dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre un modelo de difusión DiT (Krea-2) |
| Parametros totales | No disponible (adaptador LoRA de 437,5 MB por fichero de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el estudio usa FP8 nativo (Fast-GQA) en GPUs Ada/Hopper/Blackwell y BF16 en Ampere |
| Idiomas soportados | Inglés (`en`) para los prompts |
| Licencia | `krea-2-community-license` (licencia de la comunidad de Krea-2) |
| Formato de pesos | Diffusers (`omni_items32_v2_perfect_edm2_ema_s20_diffusers.safetensors`) y DotSmith/ComfyUI/ai-toolkit (`omni_items32_v2_perfect_edm2_ema_s20_comfyui_dotsmith.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 entrenado sobre `krea/Krea-2-Raw` y pensado para ejecutarse con `krea/Krea-2-Turbo`. La innovación principal es el escalado entero de 16×: el LoRA alinea un píxel nativo de la imagen con un token del transformer de difusión (DiT), de modo que una rejilla de 40×40 tokens (640×640) genera un sprite de 32×32 con contorno de 1 píxel limpio. Reduciendo la rejilla a 24×24 tokens (384×384) se obtienen iconos nativos de 16×16 sin reentrenar el adaptador.

El entrenamiento se realizó con un dataset propio de 2.321 ítems personalizados emparejados con referencias en alta definición, sin activos de videojuegos con derechos de autor, según declara el autor. Los pesos publicados corresponden a una EMA de EDM2 en el paso `s20`. El autor publica la receta completa (`training/RECIPE.md`) y el código de entrenamiento (`training/train_omni_items32_v2_perfect.py`). No se detallan en la información disponible el número total de pasos, el tamaño de lote ni la composición exacta del dataset más allá del recuento de ítems.

## Capacidades

- Generación texto-a-sprite de ítems pixel art isométricos a 32×32 píxeles.
- Generación zero-shot de iconos nativos de 16×16 sobre rejilla de 24×24 tokens, aproximadamente 2,8× más rápida que reducir un 32×32.
- Imagen-a-sprite: pixelización 1:1 a partir de una imagen de referencia.
- Generación de progresiones apilables de 8 etapas en formato 128×64 (`×1, ×2, ×3, ×4, ×5, ×10, ×25, ×100`), con tira de inventario y badges de cantidad.
- Generación de conjuntos completos de equipamiento RPG de 9–10 ranuras (amuleto, casco, mochila, arma, armadura, etc.) y paperdoll.
- Bloqueo de paleta: paleta predefinida, personalizada o extraída de una referencia, y bloqueo de recuento máximo de colores.
- Exportación a PNG individual y a ZIP desde el estudio; exportación con `--save-x8` desde la CLI.
- Prompts en inglés; no se declara soporte multilingüe.

## Casos de uso

- Producción de iconos de inventario para RPG: el modelo genera iconos nativos de 16×16 que encajan 1:1 en la barra de inventario del juego, sin necesidad de reescalado ni retoque manual, gracias a la rejilla de 24×24 tokens.
- Generación de sprites de objetos únicos: un diseñador escribe un prompt en inglés (por ejemplo, "mythic obsidian amulet") y obtiene un ítem de 32×32 con contorno de 1 píxel y paleta bloqueada, listo para importar al motor.
- Progresiones de mejora de objetos: el modo de 8 etapas produce la hoja 128×64 con las variantes `×1` a `×100`, útil para sistemas de mejora o crafting que muestran la evolución visual del ítem.
- Conjuntos de equipamiento coherentes: el estudio genera un set completo de 9–10 ranuras (casco, arma, armadura, mochila, amuleto) con estilo consistente, reduciendo el trabajo de un artista para prototipos y vertical slices.
- Conversión de conceptos a sprite: un artista sube un boceto o render en alta definición y el modo imagen-a-sprite lo pixeliza 1:1 a 32×32 o 16×16, acelerando la iteración de diseño.
- Prototipado rápido en game jams: con 4–8 pasos de inferencia sobre Krea-2-Turbo y una GPU de 16–24 GB, un equipo puede poblar un catálogo de cientos de ítems en una sesión.
- Generación de assets para tiendas o catálogos: la CLI (`inference.py`) permite automatizar lotes de iconos con paleta fija para mantener consistencia visual entre productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente declara una mejora de velocidad de aproximadamente 2,8× en el modo nativo de 16×16 frente a reducir un 32×32, y que la inferencia se ejecuta en 4–8 pasos con Krea-2-Turbo.

## Requisitos de hardware

- VRAM: 16–24 GB o más según el autor. En GPUs Ada, Hopper o Blackwell (RTX 4090, RTX 5090, L40S, H100) se usa FP8 nativo Fast-GQA con aproximadamente 11–14 GB de VRAM; en Ampere (A100, RTX 3090) se ejecuta en BF16.
- GPU recomendadas: RTX 4090, RTX 5090, L40S o H100 para el modo FP8; A100 o RTX 3090 en BF16.
- GPU de consumo: sí cabe en RTX 4090 y RTX 5090; no se indica compatibilidad con GPUs de menos de 16 GB.
- Despliegue: estudio Gradio independiente (`studio/omni_items32_studio.py`), CLI (`inference.py`), y pesos compatibles con Diffusers, ComfyUI, DotSmith y ai-toolkit.
- Latencia y throughput: no disponibles de forma numérica; el modo 16×16 nativo es aproximadamente 2,8× más rápido que reducir un 32×32, y se recomiendan 4–8 pasos de inferencia.
- Requisito adicional: acceso al modelo base `krea/Krea-2-Turbo`, que está restringido en Hugging Face y requiere aceptar su licencia e iniciar sesión con `huggingface-cli login`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el adaptador se apoya en `krea/Krea-2-Raw` (modelo base) y se ejecuta con `krea/Krea-2-Turbo`; no se han encontrado en la información disponible otros LoRA de pixel art comparables con métricas publicadas.

| Modelo | Tipo | Resolución nativa | Licencia | Disponibilidad |
|---|---|---|---|---|
| Omni 32×32 & 16×16 Pixel Items v2 (este) | LoRA rank 64 sobre Krea-2 | 32×32 y 16×16 | krea-2-community-license | Hugging Face, acceso al base restringido |
| Krea-2-Raw / Krea-2-Turbo | Modelo de difusión base | No disponible | krea-2-community-license | Hugging Face, gated |
| Otros LoRA de pixel art | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia: `krea-2-community-license`, con términos específicos que deben revisarse antes de uso comercial; el modelo base `krea/Krea-2-Turbo` está restringido y exige aceptar su licencia.
- Idioma: los prompts están pensados para inglés (`en`); no se declara soporte para otros idiomas.
- Resolución: el adaptador está especializado en 32×32 y 16×16; no se garantiza calidad en otras resoluciones o estilos fuera del pixel art isométrico de ítems.
- Sesgos: no se documentan sesgos conocidos, pero el dataset propio de 2.321 ítems define el estilo y la distribución de objetos; ítems fuera de esa distribución pueden degradar la calidad.
- Alucinación visual: como modelo generativo, puede producir siluetas o detalles incoherentes; el autor recomienda el flujo de dos etapas (concepto HD y pixelizador) para siluetas únicas.
- Dependencia del base: requiere descargar y autenticar `krea/Krea-2-Turbo`, lo que añade fricción al despliegue.
- Hardware: no se indica soporte para GPUs con menos de 16 GB de VRAM.
- Madurez: repositorio con 96 descargas y 0 likes en el momento de la consulta; creado y actualizado en diciembre de 2026, sin validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-pixel-art-32x32-sprite-items-lora
- Dataset: https://huggingface.co/datasets/dannywb/pixel-art-32x32-sprite-items-dataset
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo Turbo (gated): https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea-2 Community: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
