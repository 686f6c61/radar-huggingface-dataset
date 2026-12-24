# HuginnAI/flux-3-image-klein-comfy

## Resumen

FLUX 3 Image Klein es un modelo de generacion y edicion de imagenes de 5,6B parametros (transformer de imagenes) desarrollado por Black Forest Labs, distribuido aqui por HuginnAI como paquete listo para ComfyUI. Resuelve tres tareas con un unico modelo: edicion de imagen a partir de una instruccion, generacion texto-a-imagen y composicion multi-referencia con hasta 10 imagenes de entrada. Utiliza Qwen3-VL-4B-Instruct como codificador de texto y un upsampler de prompts basado en Qwen3.5-9B.

El modelo combinando pesos en BF16, int8 y NVFP4 dentro de un unico repositorio de 93,7 GB, con el transformer destilado (16 pasos, sin guidance) y la variante base sin destilar (50 pasos, guidance 3.5) para fine-tuning y LoRA. Es relevante ahora porque permite ejecutar inferencia en GPU de consumption (int8 en 8 GB, NVFP4 en Blackwell) y porque la licencia FLUX Kommunity permite uso no comercial y una excepcion de output comercial para usuarios cualificados. La etiqueta de 5,6B no incluye el codificador de texto ni el upsampler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (el repo indica "image transformer"); codificador de texto Qwen3-VL-4B-Instruct; upsampler Qwen3.5-9B; VAE flux2 |
| Parametros totales | 5,6B en el transformer de imagenes (codificador de texto y upsampler separados) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, int8 (convrot), NVFP4, w4a8 (solo upsampler) |
| Idiomas soportados | en (ingles) |
| Licencia | other (FLUX Kommunity License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FLUX 3 Image Klein se compone de un transformer de imagenes de 5,6B parametros que procesa prompts y hasta 10 imagenes de referencia, un codificador de texto Qwen3-VL-4B-Instruct y un VAE denominado flux2-vae. El pipeline soporta cajas delimitadoras en un grid 0-1000 dentro del prompt para guiar colocacion y escala de elementos, ademas de generar texto legible dentro de la imagen. La model card indica que un mismo modelo cubre edicion, texto-a-imagen y composicion multi-referencia.

El repositorio incluye dos checkpoints: la variante destilada ("Klein", 16 pasos, sin guidance, la que hay detrás de la API de BFL) y la base ("Klein Base", undistilled, 50 pasos, guidance 3,5) pensada para fine-tuning, entrenamiento de LoRA e investigacion. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO. Se indica también que el modelo se entrena con captions completos de escena y que un prompt corto produce resultados genericos; por eso se recomienda siempre ejecutar el prompt upsampler (Qwen3.5-9B) o cualquier LLM con un system prompt que expanda la peticion.

## Capacidades

- Generacion texto-a-imagen a partir de un prompt en ingles.
- Edicion de imagen a partir de una instruccion (recolorear, mover, reemplazar o eliminar elementos).
- Composicion multi-referencia: hasta 10 imagenes de entrada y una imagen de salida.
- Guiado de layout mediante cajas delimitadoras en grid 0-1000 dentro del prompt.
- Renderizado de texto legible dentro de la imagen generada.
- Difusion destilada (16 pasos, sin guidance) o sin destilar (50 pasos, guidance 3.5).
- Prompt upsampling integrado mediante Qwen3.5-9B (BF16, int8 y w4a8).
- No se indica soporte de tool calling, agentes ni modo thinking; no disponible.

## Casos de uso

- Edicion de producto para ecommerce: la variante destilada permite recolorear, mover o eliminar elementos de una foto con una sola instruccion en 16 pasos, sin pipeline de inpainting separado.
- Generacion de imagenes para marketing: entra el prompt en ingles y el upsampler Qwen3.5-9B lo expande a un caption completo, lo que mejora resultados frente a prompts cortos.
- Composicion multi-referencia: hasta 10 imagenes de partida permiten combinar productos, personajes o estilos en una sola salida a partir de esas referencias.
- Layout con cajas: colocar elementos en posiciones concretas con boxes 0-1000 y luego recolorear o sustituir elementos manteniendo la disposicion.
- Ilustracion con texto integrado: renderiza texto legible en la imagen generada, util para carteles, banners o mockups.
- Investigacion y fine-tuning: la variante Klein Base (undistilled, 50 pasos, guidance 3.5, BF16) sirve de punto de partida para LoRA y estudios.
- Generacion de imagenes en ComfyUI: los pesos se han repaquetado en precisamente las carpetas de ComfyUI (`diffusion_models`, `text_encoders`, `vae`) con cuantizaciones listas para RTX 3070 (int8) o Blackwell (NVFP4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (transformer): BF16 11,1 GB; int8 5,8 GB; NVFP4 5,3 GB.
- Codificador de texto Qwen3-VL-4B: BF16 8,9 GB; int8 4,9 GB.
- Upsampler Qwen3.5-9B: BF16 18,8 GB; int8 9,8 GB; w4a8 6,7 GB.
- VAE flux2-vae: 0,3 GB.
- La model card indica que los ficheros int8 se ejecutan en GPU de 8 GB como la RTX 3070 y en GPU sin soporte FP8 (serie RTX 30 o anterior).
- NVFP4 requiere una GPU Blackwell.
- Opcion de despliegue principal: ComfyUI (todos los ficheros estan repaquetados para sus carpetas). No se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; solo se indica que la variante destilada usa 16 pasos y la base 50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| FLUX 3 Image Klein | 5,6B transformer | no disponible | no disponible | FLUX Kommunity License |
| FLUX 3 Image Klein Base | 5,6B transformer | no disponible | no disponible | FLUX Kommunity License |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

En esta ficha la unica comparativa de peso disponible es entre la variante destilada (16 pasos, sin guidance, para inferencia y la API de BFL) y la base (50 pasos, guidance 3.5, para fine-tuning y LoRA). No se han aportado datos de otros modelos de difusion de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- Idioma: solo ingles (`language: en`); no hay soporte multilingue declarado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la ficha; el modelo es de difusion, sin datos sobre fiabilidad de ediciones o fidelidad a referencias.
- Los prompts cortos producen salida generica: la model card exige ejecutar el prompt upsampler (Qwen3.5-9B o un LLM externo con system prompt explandido) para obtener resultados correctos.
- Las cajas delimitadoras guian colocacion y escala, pero no restringen los pixeles a una mascara estricta.
- Licencia FLUX Kommunity: uso no comercial permitido y excepcion de output comercial para usuarios cualificados según terminos; conviene revisar los terminos antes de uso industrial.
- NVFP4 solo en Blackwell; int8 requerido en GPU sin soporte FP8.
- El repositorio de HuginnAI es una copia byte-a-byte de los pesos originales sin cambios; no se ha reentrenado nada. La fiabilidad del tracking debe aspirar a las repos originales de Black Forest Labs.
- Repo de 93,7 GB y 0 descargas y 0 likes en el momento de redactar esta ficha; no hay evidencia externa de uso en produccion.
- No se indica soporte de tool calling, agentes ni multi-step reasoning.
- El VAE se etiqueta `flux2-vae.safetensors`; la nomenclatura puede despistar respecto a FLUX 3.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/flux-3-image-klein-comfy
- Repositorio original (modelo): https://huggingface.co/black-forest-labs/flux-3-image-klein
- Repositorio original (base): https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Prompt upsampler: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- System prompts del upsampler: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup/blob/main/system_prompts.json
- Codigo de inferencia (GitHub): https://github.com/black-forest-labs/flux-3-image-klein
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
