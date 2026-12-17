# dannywb/krea2-omni-32x32-items-v2

## Resumen

Omni 32×32 & 16×16 Pixel Items v2 es un LoRA de rango 64 entrenado sobre el modelo de difusion Krea-2 (base `krea/Krea-2-Raw`, inferencia con `krea/Krea-2-Turbo`) por el usuario dannywb. Su proposito es generar sprites de items RPG/isometricos de 32×32 pixeles y, de forma nativa y zero-shot, iconos de 16×16 pixeles, tanto a partir de texto como de imagenes de referencia. El entrenamiento emplea un esquema de escalado entero 16× (1 pixel nativo = 1 token del DiT), lo que permite que el modelo componga pixel art nitido sin VAE personalizado.

El adaptador se distribuye en formato Diffusers (`safetensors`, 437,5 MB) y en una variante con remapeo de claves para ComfyUI/DotSmith (258/258 capas). Incluye ademas un estudio standalone en Gradio (`studio/omni_items32_studio.py`), un generador por CLI (`inference.py`) y la receta completa de entrenamiento, junto con el dataset abierto de 2.321 items personalizados.

Su relevancia actual reside en que cubre un nicho muy concreto del desarrollo de videojuegos (asset generation de pixel art consistente y de bajo coste) con un pipeline reproducible, licencia comunitaria de Krea-2 y soporte para progresiones de 8 etapas (`×1` a `×100`) y sets completos de equipamiento RPG de 10 slots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre modelo de difusion Krea-2 (DiT) |
| Parametros totales | No disponible (LoRA de 437,5 MB en safetensors; el modelo base no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); rejilla de tokens 40×40 (640×640) para 32×32 y 24×24 (384×384) para 16×16 |
| Tipos de cuantizacion | FP8 nativo (Fast-GQA en Ada/Hopper/Blackwell) y BF16 (Ampere) |
| Idiomas soportados | Ingles (prompts en `en`) |
| Licencia | krea-2-community-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (Diffusers y variante ComfyUI/DotSmith) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre el transformer de difusion (DiT) de Krea-2. La innovacion principal es el mapeo 1 pixel nativo = 1 token del DiT mediante escalado entero 16×, lo que permite generar sprites de 32×32 directamente en una rejilla de 40×40 tokens (640×640) y, reduciendo la rejilla a 24×24 tokens (384×384), producir iconos nativos de 16×16 sin reentrenamiento y aproximadamente 2,8× mas rapido que el modo 32×32. El checkpoint publicado corresponde a EDM2 EMA `s20`.

El entrenamiento se realizo sobre el dataset abierto `dannywb/pixel-art-32x32-sprite-items-dataset`, con 2.321 items personalizados y referencias HD emparejadas, sin assets con copyright de videojuegos. La inferencia se ejecuta con `krea/Krea-2-Turbo` en 4-8 pasos (6 pasos en los ejemplos de la model card) y sin VAE personalizado. El repositorio incluye la receta y el script de entrenamiento (`training/RECIPE.md` y `training/train_omni_items32_v2_perfect.py`).

## Capacidades

- Generacion text-to-image de sprites de items RPG isometricos a 32×32 pixeles.
- Generacion nativa zero-shot de iconos de 16×16 pixeles (modo `--icon16` en CLI y modo dedicado en el estudio).
- Image-to-sprite: conversion 1:1 de una imagen de referencia a sprite pixelado, con drag-and-drop y pegado desde portapapeles.
- Progresiones apilables de 8 etapas (`×1, ×2, ×3, ×4, ×5, ×10, ×25, ×100`) en hoja de 128×64, con tira de inventario estilo RPG y exportacion ZIP de los 8 PNG individuales.
- Sets completos de equipamiento RPG de 9-10 slots (amuleto, casco, mochila, arma, armadura, etc.) con paperdoll y PNG individuales.
- Bloqueo de paleta (predefinida, personalizada o de referencia) y bloqueo de conteo maximo de colores.
- Control de pasos de difusion (4-8 pasos con Turbo) y seleccion de seed.
- Galeria en vivo y exportacion ZIP en el estudio Gradio.

## Casos de uso

- Generacion de assets para juegos indie: el estudio permite producir cientos de sprites 32×32 de items (pociones, armas, cofres) a partir de prompts en ingles, listos para importar en motores como Godot o Unity, con bloqueo de paleta para mantener coherencia visual.
- Creacion de iconos de inventario 16×16: el modo nativo zero-shot genera iconos legibles con contornos de 1 px sin reescalado, adecuados para barras de inventario clasicas y HUDs de baja resolucion.
- Progresiones de mejora de objetos: el modo de 8 etapas produce la secuencia completa `×1` a `×100` de un mismo item (una espada que evoluciona), exportable como hoja 128×64 y como PNG individuales, util para sistemas de crafteo o mejora.
- Sets de equipamiento coherentes: el modo de 10 slots genera un conjunto tematico completo (casco, armadura, arma, mochila, amuleto) con estilo consistente, evitando la incoherencia estilistica de generar cada pieza por separado.
- Conversion de concept art a pixel art: la funcion image-to-sprite convierte ilustraciones HD existentes en sprites 32×32 o iconos 16×16 1:1, util para prototipado rapido a partir de bocetos.
- Prototipado de tiendas y catalogos: generacion masiva de items con la CLI (`inference.py`) para poblar tiendas in-game, menus de crafteo o recompensas, con salida reproducible por seed.
- Integracion en pipelines de contenido: el script de inferencia y los pesos en formato Diffusers permiten automatizar la generacion de sprites en un pipeline de CI o en un servidor, aunque requiere acceso al modelo base gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una ventaja cualitativa: el modo nativo 16×16 es aproximadamente 2,8× mas rapido que el modo 32×32 y produce iconos mas nitidos que el reescalado de 32×32 a 16×16.

## Requisitos de hardware

- VRAM estimada: 11-14 GB en GPUs Ada/Hopper/Blackwell (RTX 4090, RTX 5090, L40S, H100) con FP8 nativo Fast-GQA; BF16 en Ampere (A100, RTX 3090).
- GPU recomendadas: NVIDIA CUDA con 16-24 GB+ de VRAM; RTX 4090/5090, L40S o H100 para el modo FP8; A100 o RTX 3090 en BF16.
- Cabe en GPU consumer: si, en RTX 4090/5090 (16-24 GB) y previsiblemente en GPUs de 16 GB o mas; no se especifica soporte en GPUs de menos VRAM.
- Opciones de despliegue: estudio Gradio standalone (`studio/omni_items32_studio.py`), CLI (`inference.py`), Diffusers, ComfyUI y DotSmith/ai-toolkit mediante el checkpoint con remapeo de claves.
- Latencia y throughput: no disponible; la unica referencia es que el modo 16×16 es ~2,8× mas rapido que el de 32×32, y que la generacion usa 4-8 pasos con Krea-2-Turbo (6 pasos en los ejemplos).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros LoRA o modelos de pixel art en la informacion proporcionada. La unica referencia interna es el propio modelo base `krea/Krea-2-Raw`/`krea/Krea-2-Turbo`, sobre el que este LoRA anade la especializacion en sprites 32×32 y 16×16.

| Modelo | Parametros | Contexto/rejilla | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni 32×32 & 16×16 Pixel Items v2 (este) | LoRA rango 64 (437,5 MB) | Rejilla 40×40 (640×640) y 24×24 (384×384) | No disponible | krea-2-community-license | Hugging Face, requiere aceptar licencia de Krea-2-Turbo |
| Krea-2 base | No disponible | No disponible | No disponible | krea-2-community-license | Gated en Hugging Face |
| Alternativas de pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia: `krea-2-community-license`, no una licencia abierta estandar; el uso comercial y la redistribucion estan sujetos a los terminos de Krea-2, y el modelo base `krea/Krea-2-Turbo` esta gated en Hugging Face (requiere aceptar la licencia e iniciar sesion con `huggingface-cli login`).
- Idioma: los prompts estan pensados para ingles (`en`); no se garantiza calidad con otros idiomas.
- Ambito muy restringido: el LoRA esta especializado en items RPG isometricos de 32×32 y 16×16; no es un modelo generalista de pixel art ni de otras resoluciones.
- Dependencia del modelo base: requiere descargar y ejecutar Krea-2-Turbo, por lo que el coste de VRAM y de acceso recae en el modelo base, no en el LoRA.
- Riesgo de alucinacion visual: como modelo de difusion, puede producir siluetas o detalles inconsistentes entre seeds; la model card recomienda el pipeline de 2 etapas (concepto HD a pixelizer) para siluetas unicas.
- Dataset de entrenamiento limitado a 2.321 items propios; no se documenta cobertura de estilos fuera del RPG isometrico.
- Requisitos de hardware: 16-24 GB+ de VRAM; el modo FP8 solo se aplica automaticamente en GPUs Ada/Hopper/Blackwell.
- No hay benchmarks publicados que permitan comparar la calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-omni-32x32-items-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/dannywb/pixel-art-32x32-sprite-items-dataset
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo base de inferencia (gated): https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea-2 Community: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Repositorio del LoRA (clonable): https://huggingface.co/dannywb/krea2-pixel-art-32x32-sprite-items-lora
