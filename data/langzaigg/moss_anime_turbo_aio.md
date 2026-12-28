# Langzaigg/moss_anime_turbo_aio

## Resumen

MOSS Anime Turbo AIO v2.1 es un modelo de difusion de imagenes (text-to-image) orientado al estilo anime, desarrollado por el usuario Langzaigg como un fine-tune no oficial de la familia MoE DiT de MOSS-Image, partiendo del checkpoint OpenMOSS-Team/MOSS-Image-SFT. Emplea una arquitectura de Diffusion Transformer con recetas de destilacion de pocos pasos (turbo) y se distribuye en formato de archivo unico safetensors para ComfyUI, con tres variantes estilisticas: general, painterly (v2.1m) y cel-shading (v2.1s).

El modelo resuelve la generacion rapida de ilustraciones anime mediante sampling de 8 pasos con CFG 1.0, ademas de ofrecer modos de layout estructurado, tags y referencia de imagen. Su relevancia actual radica en que permite ejecutar un DiT de gran tamano en bf16 o en int8 ConvRot (5,04 GiB por archivo) sobre hardware de consumo, integrándose en flujos de ComfyUI y en el nodo ComfyUI-AnimaFlow con seleccion de variante en tiempo de peticion.

Es una publicacion reciente (noviembre de 2026, ultima actualizacion en diciembre de 2026) con 4.285 descargas y 2 likes, licencia Apache 2.0 y un repositorio de 88,8 GB que conserva versiones anteriores (v1.2, v1.3, v2.0). Al tratarse de un modelo solo de pesos DiT, requiere text encoder Qwen3.5-9B INT8 y un VAE FLUX.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), variante turbo de pocos pasos; base MOSS-Image |
| Parametros totales | no disponible (168 capas de proyeccion en formato INT8 ConvRot) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image sin contexto textual declarado) |
| Tipos de cuantizacion | INT8 ConvRot (por defecto) y BF16 |
| Idiomas soportados | Prompts en ingles recomendado; chino soportado; lista de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file); solo DiT |
| Tamano por archivo v2.1 INT8 ConvRot | 5.413.692.248 bytes (5,04 GiB) |
| Steps recomendados | 8 (rango 4-10) |
| Sampler / scheduler / CFG | euler / simple / 1,0 |
| Shift | 5 |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) de la familia MOSS-Image, adaptada mediante una receta turbo que reduce el numero de pasos de sampling a 8 con CFG 1,0. Los archivos son exclusivamente DiT ("DiT-only"): los componentes Turbo y LoRA de estilo ya estan fusionados en los pesos, por lo que no deben apilar LoRAs Turbo adicionales en inferencia. En la variante INT8 ConvRot se cuantizan rowwise a INT8 con escalas FP32 y tamano de grupo 256 las proyecciones de 168 capas transformer; las norm, embedders, modulaciones y cabezas de salida permanecen en BF16. La variante BF16 se distribuye en paralelo.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO; el modelo base (OpenMOSS-Team/MOSS-Image-SFT) procede de la familia MOSS-Image. Se han publicado tres variantes v2.1 con preentrenamiento de estilo diferenciado (general, painterly y cel-shading), compartiendo prompts y workflow. La integracion recomendada es el flujo de tres nodos `UNETLoader` + `CLIPLoader` + `VAELoader` en ComfyUI, con text encoder Qwen3.5-9B INT8 (`mossImage_sft_txt_int8.safetensors`) y VAE FLUX.2 (`flux2-vae.safetensors`).

## Capacidades

- Generacion de imagenes anime text-to-image con prompt hibrido: bloque de tags estructurados seguido de una frase `nltags` en lenguaje natural (ingles recomendado; chino funcional).
- Variantes de estilo seleccionables: general (2.1), painterly (2.1m) y cel-shading (2.1s), tambien controlables con tags `cel shading` o `painterly shading` en la variante general.
- Tres variantes comparten workflow, defaults de sampling y modos de operacion.
- Modo Layout con `summary` y `items` en caja (estructura de composicion).
- Modos de imagen de referencia (reference-image modes).
- Prompt negativo vacio por defecto; uso de tag `safe` para salida SFW conservadora.
- Sampling rapido: 8 pasos con rango 4-10, CFG 1,0, denoise 1,0 en text-to-image.
- Integracion en ComfyUI y en ComfyUI-AnimaFlow con seleccion de variante global, por peticion (`/moss/generate` y herramienta MCP `generate_moss_image`) y endpoint `GET /moss/info`.
- No soporta (o no esta publicado): tool calling, agentes, razonamiento multi-paso, vision, audio, thinking mode.

## Casos de uso

- Generacion de ilustraciones anime en estudio independiente: el modelo produce imagenes con 8 pasos y CFG 1,0 partiendo de un prompt con tags estructurados y frase nltags, lo que reduce el tiempo de iteracion en comparacion con modelos de sampling tradicional de 30-50 pasos.
- Creacion de assets para videojuegos o novelas visuales: la variante cel-shading (2.1s) o painterly (2.1m) permite mantener consistencia estilistica entre lotes, compartiendo el mismo workflow y los mismos defaults de sampling.
- Pipelines automatizados en ComfyUI: el nodo ComfyUI-AnimaFlow permite lanzar generaciones via HTTP (`/moss/generate`) o MCP (`generate_moss_image`), seleccionando la variante con el campo `moss_variant` sin cambiar el sampler.
- Prototizado de portadas y carteles: el modo Layout (`summary` + `items` en caja) ayuda a componer elementos estructurados en la imagen.
- Edicion/referencia asistida: los modos de imagen de referencia sirven para mantener un personaje o paleta fija en una serie de imagenes, util en webs de personajes o merchandising.
- Despliegue en GPU de consumo: los archivos INT8 ConvRot (5,04 GiB) pueden cargarse en GPUs de gama alta de consumo mediante el flujo UNETLoader + CLIPLoader + VAELoader de ComfyUI, para generacion local sin dependencia de la nube.
- Experimentacion comparativa entre versiones: el repositorio conserva v1.2, v1.3, v2.0m y v2.0s, lo que permite hacer rollback o comparar entre recetas y estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de FID, CLIP score, aesthetics score ni comparativas cuantitativas en la model card.

## Requisitos de hardware

- Los archivos DiT v2.1 INT8 ConvRot ocupan 5.04 GiB cada uno; el BF16 tiene aproximadamente el doble de tamano (no se indica cifra exacta en la informacion disponible).
- Componentes obligatorios adicionales: text encoder Qwen3.5-9B INT8 (`mossImage_sft_txt_int8.safetensors`) y VAE FLUX.2 (`flux2-vae.safetensors`), que suman memoria adicional no cuantificada en la model card.
- El repositorio completo ocupa 88,8 GB en disco por la retencion de versiones previas (v1.2, v1.3, v2.0m, v2.0s).
- La model card indica que INT8 ConvRot consume aproximadamente la mitad de memoria DiT que BF16, lo que reduce el requisito de VRAM.
- No se especifican GPUs minimas ni recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Despliegue: ComfyUI con soporte MOSS-Image y flujo `UNETLoader + CLIPLoader + VAELoader`; no usar `CheckpointLoaderSimple`. Integracion adicional con ComfyUI-AnimaFlow.
- No hay datos de throughput (iteraciones por segundo) ni latencia por imagen en la informacion disponible.
- No se menciona soporte en vLLM, llama.cpp u Ollama: al ser un modelo de difusion, no son aplicables estos runners.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion disponible con otros modelos anime text-to-image de similar arquitectura o tamano. La unica comparacion interna es entre variantes del propio repositorio:

| Variante | Estilo | Formato | Tamano | Licencia |
|---|---|---|---|---|
| v2.1 | General | INT8 ConvRot / BF16 | 5,04 GiB (INT8) | Apache 2.0 |
| v2.1m | Painterly | INT8 ConvRot / BF16 | 5,04 GiB (INT8) | Apache 2.0 |
| v2.1s | Cel-shading | INT8 ConvRot / BF16 | 5,04 GiB (INT8) | Apache 2.0 |
| v2.0m | Painterly | INT8 ConvRot | no disponible | Apache 2.0 |
| v2.0s | Cel-shading | BF16 / INT8 ConvRot | no disponible | Apache 2.0 |
| v1.3 | General | BF16 / INT8 ConvRot | no disponible | Apache 2.0 |
| v1.2 | General | BF16 / INT8 ConvRot | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo no oficial (fine-tune de terceros sobre MOSS-Image), por lo que el soporte y la calidad no estan garantizados por OpenMOSS-Team.
- Riesgo de alucinacion visual y artefactos en prompts complejos o fuera de dominio anime; no hay evaluaciones cuantitativas publicadas.
- Sesgos conocidos no documentados en la informacion disponible; el estilo anime puede heredar sesgos de estetica y representacion del dataset de entrenamiento.
- No utilices `CheckpointLoaderSimple` con estos archivos DiT-only; requiere el flujo de tres nodos `UNETLoader + CLIPLoader + VAELoader`.
- No apiles otro LoRA Turbo en inferencia: los componentes Turbo y los LoRA de estilo ya estan fusionados en los pesos.
- La variante BF16 de v2.1 no estaba completamente subida en el momento de la model card referenciada; el repositorio conserva versiones previas para rollback.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (OpenMOSS-Team/MOSS-Image-SFT) antes de produccion.
- El idioma de prompt recomendado es ingles; el chino es soportado; no se han documentado otros idiomas.
- No se especifican requisitos minimos de VRAM ni GPUs soportadas; conviene verificar en la practica el consumo del text encoder Qwen3.5-9B INT8 y del VAE FLUX.2.
- Los SHA-256 publicados en la model card permiten verificar integridad de los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Langzaigg/moss_anime_turbo_aio
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio ComfyUI-AnimaFlow: https://github.com/Langzaigg/ComfyUI-AnimaFlow
