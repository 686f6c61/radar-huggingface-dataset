# easygoing0114/MOSS-Image-8steps_clear

## Resumen

MOSS-Image-8steps_clear es un modelo de generacion de imagenes texto-a-imagen derivado de la familia MOSS-Image, publicado por el usuario easygoing0114. Se construye fusionando el LoRA de destilacion DMD de 8 pasos (MOSS-Image-SFT-8-steps-dmd, de lodestones) dentro del modelo base MOSS-Image-SFT de OpenMOSS-Team, y aplicando posteriormente un ajuste ligero de los pesos fusionados. El resultado es un checkpoint autonomo que genera imagenes en 8-12 pasos de muestreo sin necesidad de cargar el LoRA por separado.

La relevancia practica del modelo reside en su perfil de inferencia: al integrar la destilacion DMD en los pesos, reduce el numero de pasos necesarios (frente a los 20-50 habituales en modelos de difusion no destilados) y simplifica los flujos de trabajo en ComfyUI, donde se usa con CFG 1, sampler euler y scheduler normal. Esta orientado a generacion de ilustracion estilo anime y fotorrealismo, con un ajuste de contraste y luminosidad que produce tonos de piel mas brillantes y saturados que la aplicacion estandar del LoRA original.

El repositorio ocupa 31,9 GB e incluye pesos en formato safetensors, workflows de ComfyUI embebidos en imagenes PNG y comparativas visuales frente a la combinacion base + LoRA. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (familia MOSS-Image); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | No disponible en la model card; el autor publica comparativas externas de precision BF16, Int8_ConvRot, FP8_svd_scaled, MXFP8 y NVFP4 |
| Idiomas soportados | No disponible (prompts en ingles y japones en la documentacion externa) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamano del repo: 31,9 GB) |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado (merge) de dos componentes: MOSS-Image-SFT (OpenMOSS-Team), modelo base texto-a-imagen afinado, y MOSS-Image-SFT-8-steps-dmd (lodestones), un LoRA de destilacion DMD (Distribution Matching Distillation) que permite muestreo en 8 pasos. Tras la fusion de pesos, el autor aplica un ajuste ligero de los pesos fusionados, que segun la model card desplaza el balance de contraste y brillo hacia imagenes mas luminosas.

La destilacion DMD sustituye el muestreo iterativo clasico de decenas de pasos por un esquema de pocos pasos (8-12 recomendados) con CFG 1, lo que reduce coste computacional y latencia. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables de forma directa a un modelo de difusion). Tampoco se detalla la arquitectura interna del denoiser (tipo UNet o DiT) ni el numero de parametros.

## Capacidades

- Generacion de imagenes texto-a-imagen en 8-12 pasos de muestreo.
- Estilos cubiertos: ilustracion anime y fotorrealismo, segun las comparativas publicadas.
- Integracion con ComfyUI mediante workflows incluidos como metadatos en imagenes PNG del repositorio.
- Flujo image-to-prompt combinado con upscaling de IA (workflow documentado).
- Ajuste de tono orientado a mayor brillo, viveza y saturacion, especialmente en tonos de piel.
- No se documentan capacidades de edicion de imagen, inpainting, control por profundidad o pose, ni tool calling (no aplica).

## Casos de uso

- Generacion rapida de ilustracion anime en produccion: con 8 pasos y CFG 1, el modelo permite iterar prompts en segundos en una GPU consumer, adecuado para equipos que generan variaciones de personajes o escenas en lotes.
- Prototipado de concept art fotorrealista: la mayor luminosidad y saturacion del merge resulta util para bocetos de iluminacion y paletas antes de pasar a un pipeline de render final.
- Pipeline de ComfyUI con image-to-prompt y upscaling: el workflow documentado permite tomar una imagen de referencia, generar un prompt y reescalar el resultado con un modelo de upscaling externo, util para ampliar resolucion de ilustraciones.
- Generacion de assets para videojuegos o contenido editorial: al ser un checkpoint autonomo sin LoRA externo, simplifica el despliegue en entornos donde no se quiere gestionar cargas adicionales de adaptadores.
- Experimentacion con cuantizacion de precision reducida: el autor publica comparativas de BF16, Int8_ConvRot, FP8, MXFP8 y NVFP4, lo que facilita evaluar el modelo en GPUs con distintos formatos numericos.
- Demostraciones interactivas en Hugging Face Spaces: el autor mantiene un Space publico de text-to-image para probar el modelo sin infraestructura propia.
- Comparacion de tecnicas de fusion de LoRA: el modelo sirve como caso de estudio de merge de LoRA DMD en un modelo base SFT y del efecto de ajustes posteriores sobre contraste y exposicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente comparativas visuales cualitativas frente a MOSS-Image-SFT + MOSS-Image-SFT-8-steps-dmd-lora (strength 1.0), sin metricas cuantitativas como FID, CLIP score o evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 31,9 GB en safetensors, lo que sugiere un modelo de varios miles de millones de parametros; en BF16 requeriria del orden de 20-30 GB de VRAM solo para pesos, mas el text encoder (qwen3.5_9b) y el VAE (flux2-vae_small).
- GPU recomendadas: no disponibles en la model card. Por tamano del repo, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A6000) serian el minimo razonable en BF16; A100/H100 para despliegue en servidor.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizacion o descarga parcial; no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI (flujos oficiales incluidos en el repo), Hugging Face Spaces (demo publica). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput estimados: no disponibles. El muestreo en 8-12 pasos con CFG 1 reduce la latencia frente a modelos no destilados, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-8steps_clear | No disponible | No aplica | Sin benchmarks; comparativa visual frente a base + LoRA | Apache-2.0 | Hugging Face, Civitai, HF Spaces |
| MOSS-Image-SFT (OpenMOSS-Team) | No disponible | No aplica | Modelo base SFT, sin destilacion DMD | No disponible en la informacion | Hugging Face |
| MOSS-Image-SFT-8-steps-dmd (lodestones) | No disponible | No aplica | LoRA de destilacion DMD de 8 pasos | No disponible en la informacion | Hugging Face |
| MOSS-Image-SFT + 8-steps-dmd-lora (1.0) | No disponible | No aplica | Referencia visual de la comparativa; menor brillo y saturacion | No disponible en la informacion | Combinacion manual |

No se dispone de datos de otros modelos de difusion comparables (por ejemplo, familias Flux o SDXL) en la informacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Riesgo de sobreexposicion: la model card advierte explicitamente de que el mayor contraste y brillo del merge puede provocar sobreexposicion, especialmente en imagenes fotorrealistas.
- Sesgo de estilo: el ajuste de pesos favorece tonos de piel mas brillantes y saturados, lo que puede no ser deseable en todos los contextos artisticos o fotograficos.
- Dependencia de modelos externos: requiere un text encoder (qwen3.5_9b) y un VAE (flux2-vae_small) de Comfy-Org/MOSS-Image, ademas de un upscaler opcional con licencia no comercial (4x_IllustrationJaNai_V3denoise_FDAT_M_47k_fp16.safetensors), lo que puede restringir el uso comercial de los flujos de upscaling.
- Licencia: el modelo declara Apache-2.0, pero los modelos auxiliares recomendados tienen sus propias licencias; el upscaler indicado es no comercial.
- Sin datos de benchmarks ni de parametros: no es posible estimar calidad objetiva ni requisitos exactos de VRAM a partir de la informacion disponible.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto reciente y poco validado por la comunidad.
- No se documentan limitaciones de idioma en prompts, aunque la documentacion externa esta en ingles y japones.
- No se documentan sesgos demograficos ni de contenido; se recomienda evaluar en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/easygoing0114/MOSS-Image-8steps_clear
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/easygoing0114/MOSS-Image-8steps_clear-text-to-image-demo
- Civitai: https://civitai.com/models/3073205/moss-image-8stepsclear
- Guia en ingles: https://www.ai-image-journey.com/2026/12/moss-image-8steps-clear.html
- Guia en japones: https://note.com/ai_image_journey/n/nf1c5b870a0ab
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- Text encoder qwen3.5_9b: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/text_encoders
- VAE flux2-vae_small: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/vae
- Upscaler (no comercial): https://huggingface.co/easygoing0114/AI_upscalers/tree/main
- Licencia Apache-2.0: https://huggingface.co/easygoing0114/MOSS-Image-8steps_clear/blob/main/LICENSE
- Guia MOSS-Image-SFT_clear: https://www.ai-image-journey.com/2026/10/moss-image-sft-clear.html
- Comparativa de precision BF16/Int8/FP8/MXFP8/NVFP4: https://www.ai-image-journey.com/2026/06/floating-point-precision-speed.html
