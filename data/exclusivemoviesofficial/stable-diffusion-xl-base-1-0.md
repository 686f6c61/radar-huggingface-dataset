# ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0

## Resumen

SDXL 1.0-base es un modelo de difusión latente texto-a-imagen desarrollado por Stability AI. Este repositorio concreto es una réplica no modificada de los pesos oficiales de `stabilityai/stable-diffusion-xl-base-1.0` (revisión `462165984030d82259a11f4367a4eed129e94a7b`) republicada por EXCLUSIVE MOVIES LTD el 6 de diciembre de 2026. Según la model card, los 55 ficheros compartidos con el origen son idénticos byte a byte (verificado por SHA-256 el 9 de diciembre de 2026); la organización no entrenó, ajustó ni evaluó el modelo.

Técnicamente es un Latent Diffusion Model que emplea dos codificadores de texto fijos y preentrenados (OpenCLIP-ViT/G y CLIP-ViT/L) y una arquitectura UNet con mecanismos de atención. Forma parte de un pipeline de "ensemble of experts": el modelo base genera latentes ruidosos y un modelo refinador opcional (`stable-diffusion-xl-refiner-1.0`) completa los pasos finales de eliminación de ruido, aunque el modelo base funciona de forma autónoma.

Su relevancia radica en que es la versión de referencia de SDXL, ampliamente integrada en `diffusers`, ComfyUI y el ecosistema de generación de imágenes open source, con licencia OpenRAIL++ que permite uso comercial con restricciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Model (UNet) con dos codificadores de texto congelados: OpenCLIP-ViT/G y CLIP-ViT/L |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repositorio no ha sido verificado y no se debe inferir a partir del tamano del repo (96,2 GB, que incluye multiples variantes y formatos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de tokens; la limitacion practica es la longitud maxima de los prompts aceptada por los codificadores CLIP (77 tokens por codificador) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors/ONNX; la cuantizacion depende de herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | openrail++ (CreativeML Open RAIL++-M License) |
| Formato de pesos | safetensors y ONNX (etiquetas del repositorio: diffusers, onnx, safetensors) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de difusión latente: una UNet opera en el espacio latente de un autoencoder variacional (VAE) en lugar del espacio de píxeles, reduciendo el coste computacional. La condicion textual se inyecta mediante dos torres de texto independientes (OpenCLIP-ViT/G y CLIP-ViT/L), lo que permite explotar representaciones complementarias. En el modo "ensemble of experts", el modelo base se detiene en un porcentaje de pasos de denoising (`denoising_end`, por ejemplo 0,8) y entrega los latentes al refinador, que completa los pasos restantes (`denoising_start`). Alternativamente, el refinador puede aplicarse con SDEdit (img2img) sobre los latentes producidos.

La model card no documenta en este repositorio el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden al informe técnico de SDXL en arXiv (2307.01952) y a la model card de origen. Sí se describe la evaluación del modelo mediante preferencia humana frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, donde SDXL base supera a las variantes previas y la combinación con el refinador obtiene el mejor resultado global. La librería recomendada es `diffusers` >= 0.19.0, con `torch.compile` sobre la UNet para acelerar la inferencia entre un 20 % y un 30 % en PyTorch >= 2.0.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) en alta resolución.
- Modificación de imágenes existentes (img2img) mediante SDEdit con el refinador.
- Generación por etapas: pipeline base + refinador en modo ensemble of experts, o uso independiente del modelo base.
- Integración con la librería `diffusers` mediante `StableDiffusionXLPipeline`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte para `torch.compile` (mejora de velocidad del 20-30 % en PyTorch >= 2.0).
- Soporte de cpu offloading (`enable_model_cpu_offload`) para entornos con VRAM limitada.
- No es un modelo de lenguaje: no dispone de tool calling, razonamiento de múltiples pasos ni generación de código.

## Casos de uso

- Generación de ilustraciones y material gráfico: el modelo produce imágenes de alta resolución a partir de descripciones textuales, adecuado para prototipado visual y contenido editorial.
- Diseño de concepto y mockups: iteración rápida sobre ideas de producto o escenarios mediante prompts, sin necesidad de un refinador si se acepta la calidad del modelo base.
- Edición y retoque de imágenes (img2img): el refinador con SDEdit permite transformar imágenes existentes manteniendo la composición general, útil en pipelines de retoque.
- Generación de fondo y assets para videojuegos o multimedia: la arquitectura latente y la disponibilidad en ONNX y safetensors facilitan la integración en pipelines de producción.
- Investigación en modelos generativos: es la base de referencia de SDXL, útil como punto de partida para estudiar difusión latente o como backbone para ajustes finos posteriores.
- Servicios de inferencia mediante `diffusers` y `endpoints_compatible`: puede desplegarse detrás de APIs gestionadas o propios servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye unicamente una comparativa de preferencia humana (grafica `comparison.png`) frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, en la que SDXL base supera a las variantes previas y el combinado con refinador logra el mejor resultado global, sin cifras concretas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 96,2 GB e incluye varias variantes y formatos; la inferencia en `fp16` con `diffusers` es la configuracion documentada en la model card, pero no se publica una cifra exacta de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. La model card indica que la inferencia se ejecuta con `torch_dtype=torch.float16` en `cuda`.
- Cabe en GPU consumer: no disponible de forma verificada; la model card menciona `enable_model_cpu_offload` como opcion cuando la VRAM es limitada.
- Opciones de despliegue: `diffusers` (>= 0.19.0), compatible con endpoints; el repositorio incluye pesos en safetensors y ONNX.
- Latencia y throughput estimados: no disponibles; la model card indica una mejora del 20-30 % al usar `torch.compile` en PyTorch >= 2.0.
- Aceleradores y dependencias: `transformers`, `accelerate`, `safetensors` e `invisible_watermark`.

## Comparativa con modelos similares

La informacion proporcionada solo documenta comparativas cualitativas frente a versiones previas, sin cifras. Alternativas de la misma categoria serian otras variantes de SDXL y de Stable Diffusion, pero no se dispone de datos numericos verificados en el material.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SDXL 1.0-base (este modelo) | No disponible de forma verificada | No aplica (prompt limitado por CLIP) | openrail++ | Pesos republicados en este repo; origen en stabilityai |
| SDXL 0.9 | No disponible | No aplica | no disponible | Referenciado en la comparativa |
| Stable Diffusion 1.5 | No disponible | No aplica | no disponible | Referenciado en la comparativa |
| Stable Diffusion 2.1 | No disponible | No aplica | no disponible | Referenciado en la comparativa |

## Limitaciones y advertencias

- Este repositorio es una replica no modificada de los pesos oficiales de Stability AI; los datos de entrenamiento, evaluacion y benchmarks son afirmaciones de los autores originales, no de EXCLUSIVE MOVIES LTD.
- Sesgos conocidos: no se documentan en la informacion disponible; los modelos de difusion entrenados con datos web suelen heredar sesgos presentes en el dataset original.
- Riesgo de alucinacion visual: no se documenta en la model card; no es un modelo de lenguaje y no genera texto fiable.
- Limitaciones de idioma: no se declaran idiomas soportados; los codificadores CLIP condicionan el rendimiento linguistico.
- Restricciones de licencia: OpenRAIL++ impone restricciones de uso responsable; debe verificarse el texto de la licencia antes de uso comercial.
- Caveats de produccion: el contador de parametros del repositorio no esta verificado; no se deben inferir tamano de pesos ni requisitos de VRAM del tamano del repo (96,2 GB). La model card original recuerda instalar `invisible_watermark` para aplicar la marca de agua invisible en las imagenes generadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Modelo original: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refinador: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Repositorio de codigo: https://github.com/Stability-AI/generative-models
- Demo: https://clipdrop.co/stable-diffusion
- Informe SDXL (arXiv): https://arxiv.org/abs/2307.01952
- Ensemble of experts (arXiv): https://arxiv.org/abs/2211.01324
- SDEdit (arXiv): https://arxiv.org/abs/2108.01073
- Latent Diffusion Models (arXiv): https://arxiv.org/abs/2112.10752
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- OpenCLIP: https://github.com/mlfoundations/open_clip
- CLIP (OpenAI): https://github.com/openai/CLIP/tree/main
