# 36shui6gao/MOSS-Image

## Resumen

MOSS-Image es un modelo de generacion de imagenes por difusion desarrollado por OpenMOSS-Team. Este repositorio concreto, publicado por el usuario 36shui6gao, no es un modelo nuevo sino un reempaquetado de los pesos originales en formato single-file para su uso directo en ComfyUI. Incluye los checkpoints base y SFT en bf16 e int8, dos LoRAs (control de color/profundidad y edicion de imagen), los codificadores de texto Qwen3.5 9B y los VAE de Flux 2.

El modelo resuelve tareas de generacion texto-a-imagen, edicion de imagen guiada por instrucciones y generacion guiada por layout (bounding boxes), todo dentro del ecosistema ComfyUI mediante plantillas oficiales de workflow. Su relevancia es practica: empaqueta en un unico repositorio todos los componentes necesarios (checkpoints, LoRAs, text encoders y VAE) con cuantizaciones int8 y w4a8 para reducir requisitos de memoria.

El repositorio ocupa 68,8 GB y la licencia es Apache 2.0. No se dispone de datos sobre arquitectura interna detallada en la informacion proporcionada; los componentes visibles indican un pipeline de difusion con codificador de texto Qwen3.5 9B y VAE derivado de Flux 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (pipeline texto-a-imagen) con codificador de texto Qwen3.5 9B y VAE de Flux 2; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, int8 (convrot), w4a8 GPTQ (para el text encoder Qwen3.5 9B) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

Componentes incluidos en el repositorio:

- Diffusion models: `moss_image_base_bf16.safetensors`, `moss_image_base_int8_convrot.safetensors`, `moss_image_sft_bf16.safetensors`, `moss_image_sft_int8_convrot.safetensors`
- LoRAs: `moss_image_color_depth_control.safetensors`, `moss_image_edit_lora_rank_64_bf16.safetensors`
- Text encoders: `qwen3.5_9b_bf16.safetensors`, `qwen3.5_9b_int8_convrot.safetensors`, `qwen3.5_9b_w4a8_gptq.safetensors`
- VAE: `flux2-vae_small.safetensors`, `flux2-vae.safetensors`

## Arquitectura y entrenamiento

Los pesos se presentan como un pipeline de difusion con codificador de texto Qwen3.5 de 9B parametros y un VAE derivado de Flux 2, empaquetados para ComfyUI como ficheros unicos (`diffusion-single-file`). Se ofrecen dos variantes del modelo de difusion: Base y SFT. El repositorio original incluye LoRAs adicionales de rank 64 (edicion de imagen) y de control de color y profundidad, lo que indica que el modelo acepta condicionamiento adicional por imagenes de control y soporta edicion guiada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas de la arquitectura. Todo ello debe considerarse "no disponible" en este repositorio.

## Capacidades

- Generacion texto-a-imagen (workflows "Text to Image" y "Base: Text to Image").
- Edicion de imagen mediante LoRA de edicion con prompt (workflows "Image Edit LoRA").
- Generacion guiada por layout mediante bounding boxes ("Layout-Guided Text to Image").
- Control de color y profundidad mediante LoRA especifico ("Color & Depth Control").
- Integracion nativa con ComfyUI mediante plantillas oficiales y ficheros single-file.
- Cuantizacion int8 (convrot) y w4a8 GPTQ para reducir huella de memoria.
- No se indican capacidades de tool calling, agentes, vision o audio (es un modelo generativo de imagen, no un LLM conversacional).

## Casos de uso

- Ilustracion y generacion de imagenes en flujos de disenho: usar el checkpoint SFT con la plantilla "Text to Image" de ComfyUI para producir imagenes a partir de prompts de texto dentro de un pipeline personal.
- Edicion de imagenes existentes por prompt: aplicar el LoRA `moss_image_edit_lora_rank_64_bf16` en el workflow "Image Edit LoRA" para modificar atributos de una imagen sin reentrenar.
- Generacion guiada por layout: emplear "Layout-Guided Text to Image" con bounding boxes para controlar la posicion de elementos en composiciones editoriales o mockups.
- Control de color y profundidad: usar el LoRA `moss_image_color_depth_control` para fijar paletas cromaticas o preservar la estructura de profundidad en pipelines de retoque.
- Iteracion rapida en ComfyUI: al estar empaquetado como single-file con cuantizaciones int8 y w4a8, permite prototipar y comparar variantes sin gestionar multiples dependencias.
- Integracion en pipelines de generacion automatizada: usar los ficheros single-file como nodos de difusion dentro de flujos ComfyUI exportables, con el text encoder cuantizado a w4a8 para reducir VRAM.
- Demos reproducibles: usar las plantillas oficiales de `Comfy-Org/workflow_templates` para replicar exactamente los ejemplos "Before/After" publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio; depende de la variante (bf16 vs int8 convrot para el diffusion model, bf16/int8/w4a8 para el text encoder Qwen3.5 9B).
- GPU recomendadas: no disponibles; el margen de cuantizacion (int8, w4a8 GPTQ) sugiere despliegue en GPUs con memoria limitada, pero no se proporcionan cifras concretas.
- Uso en GPU consumer: probablemente viable con las variantes int8/w4a8 segun los componentes, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (formato nativo `diffusion-single-file`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 36shui6gao/MOSS-Image (repackaging ComfyUI) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (repo empaquetado) |
| OpenMOSS-Team/MOSS-Image-Base | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| darask0/MOSS-Image-color-depth-control | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (LoRA) |
| chinoll/Moss-Image-Edit | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (LoRA) |

Los cuatro repositorios referenciados son el upstream y los ajustes de MOSS-Image que este paquete reempaqueta; no se dispone de comparativas con modelos externos.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo, sino un reempaquetado para ComfyUI; los pesos, licencias y meritos atribuibles al modelo original corresponden a los repositorios de OpenMOSS-Team.
- No se detallan sesgos conocidos, tasa de alucinacion ni limitaciones de calidad en la informacion proporcionada.
- No se especifican idiomas soportados para los prompts.
- El repositorio ocupa 68,8 GB; la descarga y el almacenamiento son considerables.
- La licencia Apache 2.0 aparece en el repositorio de reempaquetado, pero debe verificarse la licencia de los repositorios originales antes de uso comercial, ya que en la informacion disponible no se confirma.
- No se ofrecen datos sobre calidad, benchmarks ni requisitos de hardware especificos; validar en el entorno de produccion antes de desplegar.
- Se recomienda mantener la estructura de carpetas indicada (diffusion_models, loras, text_encoders, vae) para que los workflows de ComfyUI carguen correctamente los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/36shui6gao/MOSS-Image
- Modelo base original: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Version SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de color y profundidad: https://huggingface.co/darask0/MOSS-Image-color-depth-control
- LoRA de edicion de imagen: https://huggingface.co/chinoll/Moss-Image-Edit
- Workflow T2I: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_t2i.json
- Workflow Base T2I: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_base_t2i.json
- Workflow Edit LoRA: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_edit.json
- Workflow Layout-Guided T2I: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_t2i_bboxes.json
- Workflow Color & Depth Control: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_color_depth_control.json
- Workflow Base Layout-Guided T2I: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_base_t2i_bboxes.json
