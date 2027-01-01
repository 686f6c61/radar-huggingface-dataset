# ExclusiveMovies/stable-diffusion-xl-refiner-1.0

## Resumen
ExclusiveMovies/stable-diffusion-xl-refiner-1.0 es un finetune del modelo de refinamiento de SDXL 1.0, publicado por el usuario ExclusiveMovies como un espejo bajo su propia licencia propietaria. Se trata de un modelo de difusion latente de tipo image-to-image que actua en la segunda etapa del pipeline SDXL de dos fases: recibe latentes o imagenes generadas por el modelo base (no incluido en este repo) y aplica denoising adicional mediante SDEdit para mejorar detalle y resolucion.

El modelo hereda la arquitectura del refinador oficial: un UNet de difusion latente con dos codificadores de texto fijos (OpenCLIP ViT/G y CLIP ViT/L) y un VAE decoder. El repo pesa 30,9 GB e incluye pesos en safetensors (con variantes fp16) y 2.259.526.660 parametros. Su pipeline declarado es image-to-image y la libreria es diffusers.

Su relevancia es limitada: apenas tiene 167 descargas y 0 likes, la ficha no documenta ningun cambio respecto al modelo base y la redistribucion queda restringida por una licencia propietaria. La licencia original de Stability AI (CreativeML Open RAIL++-M) se envia como LICENSE.md sin modificar, lo que crea una ambiguedad legal relevante para quien quiera desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion latente (UNet) con doble codificador de texto fijo (OpenCLIP ViT/G y CLIP ViT/L) y VAE; modelo de refinamiento image-to-image |
| Parametros totales | 2.259.526.660 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no basado en tokens de texto) |
| Tipos de cuantizacion | no disponible (repositorio publicado en safetensors, con variante fp16) |
| Idiomas soportados | no disponibles (independientes del idioma en la interfaz) |
| Licencia | proprietary-exclusive-movies-ltd (la MCard original menciona CreativeML Open RAIL++-M, enviada como LICENSE.md sin modificar) |
| Formato de pesos | safetensors (repo de 30,9 GB) |

## Arquitectura y entrenamiento
El refinador es la segunda fase del pipeline SDXL, un esquema de "ensemble of experts" para difusion latente. El modelo base genera latentes ruidosos a la resolucion de salida y el refinador aplica tecnicas de SDEdit (img2img) sobre esos latentes con el mismo prompt para los pasos finales de denoising. Esto exige mas evaluaciones de funcion que usar solo el base, pero mejora el resultado final. La arquitectura concreta es un UNet de difusion latente con dos codificadores de texto congelados (OpenCLIP-ViT/G y CLIP-ViT/L) y un VAE decoder, en linea con el paper SDXL (arXiv:2307.01952).

No se documenta en la informacion disponible ningun proceso de entrenamiento adicional, dataset propio, tokens vistos, uso de RLHF/DPO ni innovaciones sobre el modelo base. El repo es un finetune declarado sobre stabilityai/stable-diffusion-xl-refiner-1.0, pero la model card no describe que datos o hiperparametros se usaron en ese finetune.

## Capacidades
- Refinamiento image-to-image: toma una imagen o latentes existentes y aplica denoising adicional para añadir detalle y nitidez.
- Generacion condicionada por prompt de texto via los dos codificadores CLIP fijos.
- Integracion con el pipeline `StableDiffusionXLImg2ImgPipeline` de diffusers.
- Uso como segunda etapa de un pipeline SDXL de dos fases junto al modelo base.
- Ejecucion con `torch.compile` (mejora de velocidad del 20-30 % segun la card con torch >= 2.0).
- Soporte de offloading a CPU (`enable_model_cpu_offload`) para entornos con VRAM limitada.
- Watermark invisible mediante `invisible_watermark`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion de imagen.

## Casos de uso
- Refinamiento de imagenes generadas con SDXL base: aplicar esta segunda etapa sobre latentes del modelo base mejora el detalle final en resoluciones altas (1024x1024) y se integra directamente con `StableDiffusionXLImg2ImgPipeline`.
- Flujos de upscaling artistico en produccion de ilustracion: dados latentes o imagenes de baja resolucion, el refinador aplica denoising controlado (SDEdit) para suavizar artefactos y añadir textura.
- Prototipado de diseno grafico: combinado con el base SDXL, permite iterar composiciones con mejor acabado en menos pasos que entrenando un modelo propio.
- Investigacion sobre difusion latente: el modelo sirve como referencia para estudiar tecnicas de refinamiento, SDEdit y comportamiento del UNet en los pasos finales.
- Evaluacion de sesgos y seguridad en modelos generativos: el refinador es un sujeto de estudio util para medir como cambian los sesgos visuales durante la fase de refinamiento.
- Demostraciones academicas de pipelines de dos fases: permite ilustrar el coste computacional y la mejora de calidad frente a usar solo el modelo base.
- Integracion en pipelines de investigacion con diffusers: cualquier proyecto que ya use `stabilityai/stable-diffusion-xl-base-1.0` puede enchufar este refinador si acepta la licencia propietaria.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card solo incluye una grafica de preferencia de usuario (comparison.png) que indica que SDXL con refinamiento obtiene mejor valoracion que SDXL base, SDXL 0.9, SD 1.5 y SD 2.1, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 2.259.526.660 parametros; en fp16 se situa en el rango de 8-12 GB para pesos mas buffers de inferencia, no confirmado en la card.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia comoda sin offloading; se puede ejecutar en GPUs consumer de gama alta.
- Cabe en GPU consumer: si, en GPUs de 16-24 GB con fp16; con VRAM menor, usar `enable_model_cpu_offload`.
- Opciones de despliegue: diffusers (>= 0.18.0) con `StableDiffusionXLImg2ImgPipeline`, `torch.compile` para accelerator, offloading a CPU. No se mencionan vLLM, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponibles. La card solo indica que `torch.compile` mejora la velocidad un 20-30 % con torch >= 2.0 y que el refinador es mas lento que usar solo el base por requerir mas evaluaciones de funcion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMovies/stable-diffusion-xl-refiner-1.0 | 2.259.526.660 | no disponible | Sin benchmarks numericos; preferencia de usuario favorable frente a SDXL base y SD 1.5/2.1 | Propietaria (proprietary-exclusive-movies-ltd) | Hugging Face, 167 descargas, 0 likes |
| stabilityai/stable-diffusion-xl-refiner-1.0 | 2.259.526.660 | no disponible | Sin numeros, misma grafica comparativa | CreativeML Open RAIL++-M | Hugging Face, ampliamente descargado |
| stabilityai/stable-diffusion-xl-base-1.0 | no disponible | no disponible | Peor en preferencia de usuario que SDXL con refinador | CreativeML Open RAIL++-M | Hugging Face |
| Stable Diffusion 2.1 | no disponible | no disponible | Peor en preferencia de usuario que SDXL con refinador | CreativeML Open RAIL++-M | Hugging Face |

## Limitaciones y advertencias
- Licencia propietaria: el repo declara `license: other` con `license_name: proprietary-exclusive-movies-ltd` y una restriccion de redistribucion bajo sus propios terminos. Aunque mantiene LICENSE.md de Stability con CreativeML Open RAIL++-M, la capa propietaria añade incertidumbre legal para uso comercial y redistribucion.
- Sin justificacion tecnica del finetune: la model card es practicamente copia de la original de Stability sin documentar datos, hiperparametros ni motivo del ajuste.
- No consigue fotorrealismo perfecto segun la card.
- No renderiza texto legible.
- Dificultades con composiciones complejas (por ejemplo, "un cubo rojo sobre una esfera azul").
- Rostros y personas pueden no generarse correctamente.
- El codificador automatico (VAE) es con perdida (lossy).
- Sesgos sociales: puede reforzar o exacerbar sesgos.
- Uso fuera de alcance: no esta entrenado para representaciones fieles de personas o eventos, por lo que generar contenido asi queda fuera de su proposito.
- Estado del repositorio privado: el autor indica que mantiene el repo privado por la licencia propietaria, lo que añade riesgo de disponibilidad futura.
- Metadatos incompletos: sin idiomas declarados ni variantes de cuantizacion documentadas.
- Etiquetas think: no aplica, es un modelo de difusion sin razonamiento textual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/stable-diffusion-xl-refiner-1.0
- Modelo base en Hugging Face: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Licencia original CreativeML Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0/blob/main/LICENSE.md
- Repositorio de codigo: https://github.com/Stability-AI/generative-models
- Demo (Clipdrop): https://clipdrop.co/stable-diffusion
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- OpenCLIP: https://github.com/mlfoundations/open_clip
- CLIP: https://github.com/openai/CLIP/tree/main
- Documentacion diffusers SDXL: https://huggingface.co/docs/diffusers/main/en/api/pipelines/stable_diffusion/stable_diffusion_xl
