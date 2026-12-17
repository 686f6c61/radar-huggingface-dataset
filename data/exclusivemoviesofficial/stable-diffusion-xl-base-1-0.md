# ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0

## Resumen

`ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0` es una réplica de los pesos de `stabilityai/stable-diffusion-xl-base-1.0` (revisión `462165984030d82259a11f4367a4eed129e94a7b`), republicada por EXCLUSIVE MOVIES LTD. Según la propia model card, los 55 ficheros compartidos con el repositorio original son idénticos byte a byte (verificado por sha256 el 2026-12-09) y la organización no ha entrenado, ajustado ni evaluado nada. Es, por tanto, un espejo del modelo base SDXL, no un modelo nuevo.

SDXL es un modelo de difusión latente texto-a-imagen desarrollado por Stability AI que genera imágenes a partir de prompts en lenguaje natural. Utiliza dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L) y una arquitectura de "ensemble of experts": un modelo base produce los latentes ruidosos y opcionalmente un modelo refinador especializado completa los últimos pasos de denoising. El base puede usarse de forma autónoma.

Su relevancia radica en que SDXL 1.0 fue uno de los modelos texto-a-imagen abiertos de referencia de su generación, con licencia OpenRAIL++-M y soporte nativo en `diffusers`, lo que facilita su integración en pipelines de generación de imágenes. Este repositorio concreto es útil únicamente como espejo de descarga; para documentación y atribución conviene remitirse al repositorio original de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-based text-to-image (Latent Diffusion Model) con ensemble of experts; dos text encoders fijos (OpenCLIP-ViT/G y CLIP-ViT/L) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repositorio incluye variantes safetensors y ONNX |
| Idiomas soportados | no disponible |
| Licencia | openrail++ (CreativeML Open RAIL++-M License) |
| Formato de pesos | safetensors y ONNX (libreria diffusers) |

## Arquitectura y entrenamiento

SDXL se basa en un modelo de difusión latente. En una primera etapa, el modelo base genera latentes ruidosos a partir del prompt; en una segunda etapa opcional, un modelo refinador especializado en los pasos finales de denoising (disponible en `stabilityai/stable-diffusion-xl-refiner-1.0`) mejora la imagen. El base puede emplearse como módulo independiente o combinado en un pipeline de dos etapas mediante SDEdit (img2img) con el mismo prompt.

El modelo emplea dos codificadores de texto preentrenados y fijos, OpenCLIP-ViT/G y CLIP-ViT/L. La model card original reporta una evaluación de preferencia de usuarios en la que SDXL (con y sin refinamiento) supera a SDXL 0.9, Stable Diffusion 1.5 y 2.1, siendo la combinación con el refinador la de mejor resultado global. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Este repositorio en concreto no ha modificado ni reentrenado los pesos: es una copia byte a byte del original.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image).
- Modificación de imágenes existentes mediante SDEdit / img2img en el pipeline base + refinador.
- Generación a resoluciones altas propias de SDXL, con opción de usar el refinador para los pasos finales de denoising.
- Soporte de integración en `diffusers` (StableDiffusionXLPipeline) y en `endpoints_compatible`.
- Aceleración con `torch.compile` (mejora de velocidad del 20-30% con torch >= 2.0, según la model card original).
- Descarga de memoria mediante *cpu offloading* (`enable_model_cpu_offload`) para GPUs con VRAM limitada.
- No es un modelo de lenguaje: no ofrece tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Generación de ilustraciones y conceptos visuales: uso directo del pipeline texto-a-imagen para producir imágenes a partir de prompts descriptivos, adecuado por su calidad reportada frente a SD 1.5 y 2.1.
- Prototipado rápido de diseño gráfico: generación de variantes visuales para explorar ideas antes de producción, aprovechando la inferencia gratuita vía Clipdrop o el despliegue local con `diffusers`.
- Edición de imágenes con img2img: combinación del modelo base con el refinador y SDEdit para modificar imágenes existentes manteniendo el prompt, útil en retoque y variaciones de composición.
- Generación de recursos para videojuegos o prototipos de apps: creación de assets visuales (fondos, conceptos de personajes) en pipelines internos, al ser un modelo abierto con licencia OpenRAIL++-M.
- Investigación en difusión latente: base para experimentos de fine-tuning, LoRA o destilación sobre arquitecturas SDXL, dado que el repositorio reproduce los pesos originales sin modificaciones.
- Pipelines de generación por lotes en servidor: despliegue con `diffusers` y `torch.compile` para acelerar la inferencia en producción, con soporte de `endpoints_compatible`.
- Espejo de descarga y archivado: uso del repositorio como copia verificada (sha256) de los pesos originales para garantizar disponibilidad y trazabilidad.

## Benchmarks y rendimiento

La model card original incluye una gráfica de preferencia de usuarios que compara SDXL (con y sin refinamiento) frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, indicando que el base supera significativamente a las variantes anteriores y que la combinación con el refinador logra el mejor rendimiento global. No se publican cifras numéricas de benchmarks (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 95.5 GB en total, pero ese tamaño corresponde al conjunto de variantes (safetensors fp16, ONNX, etc.), no a una única carga en memoria. La model card original indica que se puede habilitar *cpu offloading* si la VRAM es limitada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `diffusers` (DiffusionPipeline / StableDiffusionXLPipeline), con soporte de `torch.compile` y `enable_model_cpu_offload`; `endpoints_compatible`; variantes ONNX incluidas en el repositorio.
- Latencia y throughput: no disponible; la model card original menciona una mejora del 20-30% con `torch.compile` en torch >= 2.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL 1.0 base (este espejo) | Difusión latente texto-a-imagen | no disponible | no aplica | openrail++ | Hugging Face (espejo) |
| Stable Diffusion 1.5 | Difusión latente texto-a-imagen | no disponible | no aplica | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion 2.1 | Difusión latente texto-a-imagen | no disponible | no aplica | CreativeML OpenRAIL++-M | Hugging Face |
| SDXL 0.9 | Difusión latente texto-a-imagen | no disponible | no aplica | no disponible | Hugging Face |

Según la model card original, SDXL 1.0 base supera en preferencia de usuarios a SDXL 0.9, Stable Diffusion 1.5 y 2.1, y la combinación base + refinador obtiene el mejor resultado global. No se dispone de cifras numéricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es una copia no modificada del modelo original de Stability AI; no debe atribuirse a EXCLUSIVE MOVIES LTD ninguna capacidad, entrenamiento o evaluación.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión: la model card original no detalla sesgos conocidos en la información disponible.
- La licencia OpenRAIL++-M impone restricciones de uso (uso responsable, prohibición de usos dañinos); conviene revisar el texto completo de la licencia antes de uso comercial.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados: no disponibles en la información proporcionada; el modelo trabaja con prompts de texto, pero no se documentan idiomas concretos.
- El tamaño del repositorio (95.5 GB) incluye múltiples variantes de pesos; descargar el conjunto completo puede ser costoso en almacenamiento y ancho de banda.
- Para documentación, atribución y soporte conviene remitirse al repositorio original `stabilityai/stable-diffusion-xl-base-1.0`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Repositorio original: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refinador: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0/
- Código fuente: https://github.com/Stability-AI/generative-models
- Demo (Clipdrop): https://clipdrop.co/stable-diffusion
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- OpenCLIP: https://github.com/mlfoundations/open_clip
- CLIP: https://github.com/openai/CLIP/tree/main
