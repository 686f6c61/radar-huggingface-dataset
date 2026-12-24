# ExclusiveMoviesOfficial/sdxl-base-1.0

## Resumen

`sdxl-base-1.0` es una réplica en Hugging Face del modelo base de Stable Diffusion XL (SDXL) 1.0, un modelo de difusión latente texto-a-imagen desarrollado originalmente por Stability AI. El repositorio, publicado por el usuario `ExclusiveMoviesOfficial`, expone los pesos en formatos `diffusers`, `safetensors` y `onnx`, con una licencia CreativeML Open RAIL++-M. El modelo genera imágenes a partir de descripciones textuales y puede utilizarse de forma autónoma o combinado con el modelo refinador oficial (`stableai/stable-diffusion-xl-refiner-1.0`) en una arquitectura de tipo "ensemble of experts".

La relevancia de SDXL radica en su salto de calidad frente a Stable Diffusion 1.5 y 2.1, documentado por Stability AI mediante comparativas de preferencia de usuario: el modelo base supera a las variantes anteriores y la combinación base+refiner obtiene el mejor resultado global. Frente a propuestas posteriores de difusión como Flux, SDXL sigue siendo un estándar muy extendido en despliegues locales y en pipelines de `diffusers`, con soporte maduro en cuantización, ONNX y OpenVINO.

Este repositorio tiene 298 descargas y 0 "likes" en el momento de la consulta, por lo que debe tratarse como un espejo no oficial; para uso en producción conviene verificar la integridad de los pesos frente al repositorio original de Stability AI y comprobar las condiciones de la licencia Open RAIL++-M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente (Latent Diffusion Model) con pipeline "ensemble of experts"; U-Net con bloques transformer y dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo texto-a-imagen; el prompt se tokeniza con los codificadores CLIP) |
| Tipos de cuantización | no especificados en el repositorio; las variantes publicadas oficialmente incluyen FP16; el formato ONNX permite cuantización posterior |
| Idiomas soportados | no disponibles |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | `safetensors`, `onnx` y formato `diffusers` |

Tamaño del repositorio: 21,5 GB. Pipeline declarado: `text-to-image`. Librería: `diffusers` (`StableDiffusionXLPipeline`).

## Arquitectura y entrenamiento

SDXL es un modelo de difusión latente: el ruido se predice en el espacio latente de un VAE, y la condición textual se obtiene mediante dos codificadores de texto congelados, OpenCLIP-ViT/G y CLIP-ViT/L, cuyas representaciones se concatenan. El pipeline de "ensemble of experts" descrito en la model card consiste en usar el modelo base para generar latentes ruidosos y, opcionalmente, un modelo refinador especializado en los pasos finales de eliminación de ruido. La integración puede hacerse con `denoising_end` / `denoising_start` (reparto 80/20 típico con 40 pasos) o mediante SDEdit (img2img) sobre los latentes del primer paso.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; la model card no los detalla. Los papers referenciados en las etiquetas del repositorio son SDXL (arXiv:2307.01952), la estrategia de ensemble of experts (arXiv:2211.01324), SDEdit (arXiv:2108.01073) y Latent Diffusion (arXiv:2112.10752). Se menciona además el uso de una marca de agua invisible (`invisible_watermark`) en el pipeline de inferencia recomendado.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image).
- Edición de imágenes mediante img2img / SDEdit y variantes de refinado con el modelo refinador oficial.
- Generación en resoluciones altas propias de SDXL (la model card muestra comparativas de calidad, sin listar resoluciones concretas).
- Condicionamiento dual mediante dos codificadores de texto (OpenCLIP-ViT/G y CLIP-ViT/L).
- Ejecución en FP16 con `safetensors`, compatible con `torch.compile` para acelerar la inferencia entre un 20 % y un 30 % con PyTorch >= 2.0.
- Soporte de descarga de memoria mediante *cpu offloading* (`enable_model_cpu_offload`).
- Exportación y ejecución mediante ONNX Runtime y OpenVINO a través de Optimum.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Generación de ilustraciones para blogs y medios: el modelo produce imágenes a partir de prompts descriptivos, y el modo base+refiner mejora el detalle en los pasos finales de eliminación de ruido.
- Prototipado de conceptos de diseño gráfico: permite iterar rápidamente sobre bocetos visuales antes de pasar a herramientas vectoriales o de render.
- Creación de material para redes sociales: con `diffusers` y FP16 se pueden generar lotes de imágenes en una GPU de consumo, integrándolo en un script de publicación programada.
- Edición y retoque de imágenes existentes: usando SDEdit (img2img) sobre una imagen base se pueden aplicar cambios de estilo o de composición manteniendo la estructura original.
- Generación de fondos y texturas para interfaces o videojuegos: el modelo sirve para producir assets de fondo a partir de prompts, con reutilización de semillas para mantener coherencia.
- Despliegue en entornos sin GPU NVIDIA: la exportación a ONNX y OpenVINO permite ejecutar la inferencia en CPU o en hardware Intel, útil para demos locales y entornos de desarrollo.
- Investigación en difusión latente: el repositorio `generative-models` de Stability AI implementa entrenamiento e inferencia, y el modelo base sirve como punto de partida para fine-tuning o destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (FID, CLIP score, etc.) en la información disponible. La model card incluye únicamente una comparativa visual de preferencia de usuario frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 21,5 GB, pero no se debe inferir el tamaño del modelo a partir de ese dato.
- La model card recomienda cargar en FP16 (`torch_dtype=torch.float16`) y usar `pipe.enable_model_cpu_offload()` cuando la VRAM sea limitada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentación disponible; el *cpu offloading* está documentado como mitigación para VRAM limitada.
- Opciones de despliegue: `diffusers` (>= 0.19.0), ONNX Runtime vía Optimum, OpenVINO vía Optimum, y el repositorio `generative-models` de Stability AI.
- Latencia y throughput: no disponibles. Se documenta una mejora del 20-30 % al usar `torch.compile` con PyTorch >= 2.0.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SDXL 1.0 base (este repositorio) | Espejo de Stability AI | Difusión latente texto-a-imagen | CreativeML Open RAIL++-M | Hugging Face (espejo no oficial, 298 descargas) | Formatos safetensors, ONNX y diffusers |
| stable-diffusion-xl-base-1.0 | Stability AI | Difusión latente texto-a-imagen | CreativeML Open RAIL++-M | Repositorio oficial en Hugging Face | Referencia canónica; misma arquitectura |
| stable-diffusion-xl-refiner-1.0 | Stability AI | Modelo refinador | CreativeML Open RAIL++-M | Hugging Face | Se usa junto al base en el pipeline ensemble of experts |
| Stable Diffusion 1.5 | Stability AI | Difusión latente texto-a-imagen | CreativeML Open RAIL-M | Hugging Face | Generación anterior; SDXL supera a SD 1.5 en preferencia de usuario según la model card |
| Stable Diffusion 2.1 | Stability AI | Difusión latente texto-a-imagen | CreativeML Open RAIL++-M | Hugging Face | Generación anterior; SDXL supera a SD 2.1 en preferencia de usuario según la model card |

Los datos numéricos comparativos entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; los modelos de difusión entrenados con datos web suelen reproducir estereotipos de género, etnia y profesión.
- Riesgo de alucinación visual: el modelo puede generar detalles incoherentes, anatomía incorrecta o texto ilegible en las imágenes.
- Limitaciones de idioma: los idiomas soportados no están documentados; los prompts en idiomas distintos del inglés pueden degradar la calidad.
- Restricciones de licencia: la licencia CreativeML Open RAIL++-M incluye cláusulas de uso restringido; es obligatorio revisar el texto completo antes de un uso comercial. La licencia exige además mantener las restricciones de uso en obras derivadas.
- Repositorio no oficial: el autor es `ExclusiveMoviesOfficial`, no Stability AI. Conviene verificar los pesos frente al repositorio oficial y comprobar que no han sido modificados.
- Marca de agua: el pipeline recomendado instala `invisible_watermark`; si se omite, las imágenes pueden carecer de la marca de agua prevista por el autor original.
- Sin datos de benchmarks ni de requisitos de hardware en la información disponible; cualquier estimación de rendimiento o VRAM debe validarse empíricamente antes de pasar a producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sdxl-base-1.0
- Repositorio oficial de SDXL base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refinador oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- Código fuente (`generative-models`): https://github.com/Stability-AI/generative-models
- Demo de inferencia (Clipdrop): https://clipdrop.co/stable-diffusion
- Informe SDXL en arXiv: https://arxiv.org/abs/2307.01952
- Ensemble of experts en arXiv: https://arxiv.org/abs/2211.01324
- SDEdit en arXiv: https://arxiv.org/abs/2108.01073
- Latent Diffusion en arXiv: https://arxiv.org/abs/2112.10752
- Documentación de SDXL en diffusers: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion_xl
- Optimum: https://github.com/huggingface/optimum
- OpenVINO: https://docs.openvino.ai/latest/index.html
- ONNX Runtime: https://onnxruntime.ai/
