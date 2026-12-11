# dannywb/krea2-omni-32x32-items-v2

## Resumen

Omni 32×32 Pixel Items v2 es un LoRA de rango 64 para el modelo de difusion Krea-2, desarrollado por el usuario dannywb y publicado bajo la licencia comunitaria de Krea. Su proposito es generar sprites de objetos de videojuego en pixel art isometrico a resolucion nativa de 32×32 píxeles, bien sea a partir de una descripcion textual o de una imagen de referencia de alta definicion. El adaptador se entrena sobre `krea/Krea-2-Raw` y esta pensado para usarse con `krea/Krea-2-Turbo` en 4-8 pasos, sin necesidad de VAE personalizado.

La innovacion principal es el entrenamiento con un escalado entero de 16×, de modo que cada pixel nativo del sprite corresponde a un token del DiT. Esto evita el tipico emborronado del pixel art generado por difusion y permite controlar con precision el recuento de colores y la paleta. El paquete incluye ademas un estudio standalone en Gradio, un generador por linea de comandos y la receta completa de entrenamiento, junto con un dataset abierto de 2.321 objetos creados desde cero sin activos con copyright.

El modelo esta orientado a la produccion de assets para videojuegos RPG: objetos sueltos de 32×32, progresiones apilables de ocho etapas (128×64) y conjuntos completos de equipamiento de diez ranuras. Solo admite prompts en ingles y su acceso requiere aceptar la licencia de Krea-2-Turbo en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre el transformer de difusion (DiT) Krea-2 |
| Parametros totales | no disponible (pesos del adaptador: 458,7 MB, fichero `omni_items32_v2_perfect_edm2_ema_s20_diffusers.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | FP8 nativo (GPU Ada/Hopper/Blackwell) y BF16 (Ampere) en el modelo base; el LoRA se distribuye en safetensors |
| Idiomas soportados | en (solo ingles) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (formato Diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 acoplado a la arquitectura de difusion transformer de Krea-2. Se entrena con un esquema de escalado entero de 16× que mapea cada pixel nativo del sprite 32×32 a un token del DiT, lo que permite generar pixel art nitido sin recurrir a un VAE especifico. Los pesos publicados corresponden a la EMA EDM2 en el paso s20 y se ejecutan con el modelo base `krea/Krea-2-Turbo` en regimen de 4 a 8 pasos de inferencia.

El entrenamiento se realizo sobre un dataset propio de 2.321 objetos personalizados con referencias HD emparejadas y sin activos de juegos con copyright. La model card incluye la receta y el codigo de entrenamiento completos (`training/RECIPE.md` y `training/train_omni_items32_v2_perfect.py`), asi como utilidades de inferencia que aplican cuantizacion de paleta, proteccion de contornos negros y eliminacion topologica de fondos neutros.

## Capacidades

- Generacion text-to-image de sprites de objetos RPG isometricos a 32×32 píxeles.
- Image-to-sprite: conversion 1 a 1 de una imagen de referencia HD a un sprite de 32×32.
- Generacion de progresiones apilables de ocho etapas (`×1, ×2, ×3, ×4, ×5, ×10, ×25, ×100`) en hojas de 128×64.
- Generacion de conjuntos completos de equipamiento RPG de 9-10 ranuras (amuleto, casco, mochila, arma, armadura, mano secundaria, anillo, piernas, botas, reliquia/municion) con visor paperdoll.
- Bloqueo de recuento maximo de colores (8, 12, 16, 24, 32, 48 o 64).
- Bloqueo de paleta por presets (Endesga 32, Dark Fantasy RPG 32, PICO-8, Sweetie 16, Game Boy) o paleta hexadecimal personalizada, con cuantizacion perceptiva.
- Proteccion de contornos negros de un pixel durante la cuantizacion.
- Eliminacion automatica de fondos neutros y huecos cerrados (anillos, cuerdas de arco, asas) sin afectar a metales o blancos.
- Exportacion en PNG RGBA transparente nativo, PNG 4× con vecino mas cercano, PNG con clave magenta y paquetes ZIP.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso; es un modelo puramente generativo de imagen.

## Casos de uso

- Produccion de inventario para RPG: generar cientos de iconos de objetos de 32×32 a partir de descripciones textuales, manteniendo un recuento de colores bajo y coherente con la paleta del juego.
- Conversion de concept art a sprite final: usar el modo image-to-sprite para transformar ilustraciones HD del equipo de arte en assets de 32×32 listos para el motor, con bloqueo de paleta y contorno.
- Sistemas de mejora de objetos: crear las ocho etapas de progresion de un arma o armadura en una sola hoja de 128×64, con tira de inventario y distintivos de cantidad, para integrarla directamente en la UI.
- Generacion de conjuntos de equipamiento tematicos: producir un set completo de diez ranuras con paleta compartida y visor paperdoll, util para vestuario de personajes o recompensas de eventos.
- Prototipado rapido de game jams: el CLI `inference.py` permite generar sprites desde scripts o pipelines de agentes en pocos pasos, acelerando la iteracion de assets durante el desarrollo.
- Creacion de assets libres de copyright: el dataset de entrenamiento no contiene activos de juegos comerciales, lo que reduce el riesgo legal al publicar el juego o el paquete de assets.
- Automatizacion de pipelines de assets: integrar la generacion por lotes en scripts de CI para regenerar iconos tras cambios de paleta o de estilo visual del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16-24 GB o mas para el modelo base; las GPU Ada/Hopper/Blackwell (RTX 4090, RTX 5090, L40S, H100) usan FP8 nativo con Fast-GQA y consumen aproximadamente 11-14 GB de VRAM.
- GPU Ampere (A100, RTX 3090) ejecutan en BF16.
- Cabe en GPU de consumo de gama alta como RTX 4090 y RTX 5090; no se indica soporte para GPU de menos de 16 GB.
- Opciones de despliegue: estudio Gradio standalone (`studio/omni_items32_studio.py`), CLI (`inference.py`) y libreria Diffusers con el modelo base `krea/Krea-2-Turbo`.
- Latencia y throughput: no disponibles; la inferencia se realiza en 4-8 pasos de difusion.
- Requiere aceptar la licencia de `krea/Krea-2-Turbo` en Hugging Face y autenticarse con `huggingface-cli login`.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion nativa | Contexto/condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni 32×32 Pixel Items v2 | LoRA sobre Krea-2 (DiT) | 32×32, hojas 128×64 | Texto e imagen de referencia | krea-2-community-license | Hugging Face, acceso tras aceptar licencia |
| Alternativas de pixel art para difusion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo admite prompts en ingles; no hay soporte multilingue documentado.
- Es un adaptador de imagen, no un modelo de lenguaje: no ofrece razonamiento, codigo ni tool calling.
- El acceso al modelo base `krea/Krea-2-Turbo` esta restringido por licencia y requiere autenticacion en Hugging Face.
- La licencia krea-2-community-license puede imponer restricciones al uso comercial; es necesario revisar el PDF enlazado antes de usarlo en produccion.
- Al ser un modelo de difusion, puede generar resultados inconsistentes entre semillas; la model card recomienda el modo de dos etapas (concepto HD y pixelador) para siluetas unicas.
- El bloqueo de paleta y de recuento de colores puede alterar detalles finos si se aplica de forma agresiva.
- No se han publicado evaluaciones cuantitativas de calidad ni benchmarks; el rendimiento real depende del prompt y de los parametros de muestreo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-omni-32x32-items-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/dannywb/omni-32x32-items-v2-dataset
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo Turbo (gated): https://huggingface.co/krea/Krea-2-Turbo
- Licencia krea-2-community-license: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
