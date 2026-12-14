# dannywb/krea2-omni-32x32-items-v2

## Resumen

Omni 32×32 Pixel Items v2 es un LoRA de rango 64 para el modelo de difusión Krea-2, desarrollado por el usuario dannywb. Su propósito es generar sprites de ítems isométricos de 32×32 píxeles para videojuegos de rol, a partir de texto o de imágenes de referencia, con control estricto sobre la paleta y el número de colores. El adaptador se entrena sobre `krea/Krea-2-Raw` y se usa en inferencia con `krea/Krea-2-Turbo` en 4-8 pasos, sin VAE personalizado.

El modelo resuelve un problema muy concreto del desarrollo de videojuegos indie: producir assets de píxel art coherentes, con recuento de colores limitado y paletas bloqueadas, sin depender de artistas ni de pipelines manuales de cuantización. Además de sprites individuales, incluye modos para progresiones apilables de 8 etapas (×1 a ×100) y conjuntos completos de equipamiento RPG de 10 ranuras.

La relevancia actual radica en su enfoque de "1 píxel nativo = 1 token del DiT" mediante un upscaling entero de 16×, lo que permite que el modelo de difusión opere directamente en el espacio de píxeles del sprite. El repositorio incluye pesos en formato Diffusers y DotSmith/ComfyUI, un estudio standalone en Gradio, un generador CLI, la receta de entrenamiento completa y un dataset abierto de 2.321 ítems sin assets con copyright.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre el modelo de difusión Krea-2 (DiT) |
| Parámetros totales | No disponible (pesos del adaptador de 437,5 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; resolución nativa de sprite 32×32) |
| Tipos de cuantización | FP8 nativo (Fast-GQA) en GPUs Ada/Hopper/Blackwell; BF16 en Ampere |
| Idiomas soportados | Inglés (en) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (Diffusers y DotSmith/ComfyUI) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre Krea-2, un transformer de difusión (DiT). La innovación principal es el entrenamiento con upscaling entero de 16×, de forma que cada píxel nativo del sprite de 32×32 corresponde a un token del DiT. Esto evita que el modelo tenga que aprender la rejilla de píxeles de forma implícita y permite un control preciso de la cuantización de color en la salida. Los pesos publicados corresponden a un checkpoint EDM2 con EMA en el paso s20, en dos variantes: formato Diffusers y un remapeo sin pérdida de las claves `diffusion_model.*` (258/258 capas) para DotSmith, ComfyUI y ai-toolkit.

El entrenamiento se realizó sobre el dataset abierto `dannywb/pixel-art-32x32-sprite-items-dataset`, con 2.321 ítems personalizados y referencias HD emparejadas, sin assets de juegos con copyright. La model card incluye la receta completa y el script de entrenamiento (`training/RECIPE.md` y `train_omni_items32_v2_perfect.py`). No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, algo esperable por otra parte en un adaptador de difusión.

## Capacidades

- Generación texto-a-sprite de ítems isométricos RPG de 32×32 píxeles.
- Generación imagen-a-sprite: conversión de una imagen de referencia en un sprite de 32×32 con correspondencia 1 a 1.
- Progresiones apilables de 8 etapas en hoja de 128×64: ×1, ×2, ×3, ×4, ×5, ×10, ×25 y ×100.
- Generación de conjuntos completos de equipamiento RPG de 9-10 ranuras (amuleto, casco, mochila, arma, armadura, mano secundaria, anillo, piernas, botas y reliquia/munición) con visor paperdoll interactivo.
- Bloqueo de recuento máximo de colores: 8, 12, 16, 24, 32, 48 o 64 colores, o sin bloqueo.
- Bloqueo de paleta por presets (Endesga 32, Dark Fantasy RPG 32, PICO-8, Sweetie 16, Game Boy) o paleta hexadecimal personalizada.
- Bloqueo de paleta a partir de una imagen de referencia, extrayendo sus colores dominantes.
- Protección de contornos: mantiene los bordes de 1 píxel en negro puro al cuantizar.
- Cuantización conjunta de las 10 ranuras de un conjunto de equipamiento para que compartan una paleta cohesiva.
- Eliminación topológica de fondo (v3.2): retira fondos grises neutros y huecos encerrados.
- Exportación a PNG individual, tira de inventario con contadores y ZIP.

## Casos de uso

- Producción de assets para juegos indie: el estudio standalone genera sprites de ítems con recuento de colores controlado (por ejemplo, 16 colores) listos para integrarse en un atlas de texturas sin retoque manual.
- Diseño de inventarios RPG: el modo de conjunto completo produce las 10 ranuras de equipamiento con una paleta compartida, lo que garantiza coherencia visual en la interfaz de inventario.
- Iteración conceptual rápida: un diseñador escribe una descripción textual y obtiene variantes de silueta en cada semilla gracias a la etapa previa de concepto HD y pixelización.
- Conversión de arte existente: el modo imagen-a-sprite permite subir un boceto o render HD y obtener su versión de 32×32 con la paleta del proyecto.
- Sistemas de progresión: las hojas apilables de ×1 a ×100 sirven para generar automáticamente las etapas de mejora de un ítem en un juego de crafting.
- Prototipado de paletas: el bloqueo a Game Boy (4 colores) o PICO-8 (16 colores) permite validar estilos retro concretos antes de comprometerse con una dirección artística.
- Generación por lotes en CI: el CLI `inference.py` permite automatizar la creación de sprites para un catálogo de objetos definido en un fichero de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11-14 GB en GPUs Ada/Hopper/Blackwell con FP8 nativo (Fast-GQA); BF16 en GPUs Ampere.
- GPU recomendadas: RTX 4090, RTX 5090, L40S, H100 (FP8 nativo); A100 y RTX 3090 (BF16).
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 con FP8; en RTX 3090 con BF16.
- Requisito mínimo indicado por el autor: cualquier GPU NVIDIA CUDA con 16-24 GB de VRAM.
- Opciones de despliegue: estudio Gradio standalone incluido (`studio/omni_items32_studio.py`), CLI (`inference.py`), Diffusers, ComfyUI, DotSmith y ai-toolkit.
- Acceso: `krea/Krea-2-Turbo` está restringido en Hugging Face; requiere aceptar la licencia e iniciar sesión con `huggingface-cli login`.
- Latencia y throughput: no disponibles; el autor indica 4-8 pasos de inferencia con Krea-2-Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución nativa | Control de paleta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni 32×32 Pixel Items v2 | LoRA sobre Krea-2 | 32×32 | Bloqueo de colores y paletas | krea-2-community-license | Hugging Face |
| Pixel art LoRAs para SDXL | LoRA sobre SDXL | 1024×1024 (reescalado) | Limitado o nulo | Según modelo base | Hugging Face, Civitai |
| Pixel art LoRAs para Flux | LoRA sobre Flux | 1024×1024 (reescalado) | Limitado o nulo | Según modelo base | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para sprites isométricos de ítems de 32×32; no es un generador de imágenes general.
- Solo soporta inglés en las descripciones textuales.
- Requiere acceso aprobado a `krea/Krea-2-Turbo`, que está restringido en Hugging Face.
- La licencia krea-2-community-license impone condiciones específicas para uso comercial; es necesario revisar el PDF enlazado antes de desplegar en producción.
- Riesgo de alucinación visual: los sprites pueden presentar formas incoherentes o detalles ilegibles a 32×32, especialmente con descripciones ambiguas.
- El bloqueo de paleta y de recuento de colores puede degradar la legibilidad del sprite si se fijan paletas muy reducidas (por ejemplo, 4 colores) en ítems complejos.
- El dataset de entrenamiento tiene 2.321 ítems; la cobertura de categorías poco representadas puede ser limitada.
- La eliminación de fondo puede fallar con fondos que no sean gris neutro o con huecos no encerrados.
- No se han publicado métricas objetivas de calidad ni comparativas con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-omni-32x32-items-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/dannywb/pixel-art-32x32-sprite-items-dataset
- Modelo base Krea-2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Licencia krea-2-community-license: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
