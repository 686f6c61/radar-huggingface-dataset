# ExclusiveMoviesOfficial/sdxl-base-1.0

## Resumen

SDXL 1.0-base es un modelo de difusion latente texto-a-imagen desarrollado por Stability AI. Se trata de un espejo (mirror) publicado por el usuario ExclusiveMoviesOfficial del modelo original `stabilityai/stable-diffusion-xl-base-1.0`, con 188 descargas y 0 likes en el momento de la consulta. El repositorio pesa 21,5 GB e incluye pesos en safetensors y ONNX.

El modelo forma parte de un pipeline de "ensemble of experts": la base genera latentes ruidosos y, opcionalmente, un modelo refinador especializado (no incluido en este repositorio) completa los ultimos pasos de denoising. La base puede usarse de forma autonoma. Emplea dos codificadores de texto fijos y preentrenados (OpenCLIP-ViT/G y CLIP-ViT/L) y se distribuye bajo licencia CreativeML Open RAIL++-M.

Es relevante porque SDXL 1.0-base es la referencia de la generacion de imagenes de alta resolucion en el ecosistema open source, ampliamente soportado por `diffusers`, ONNX Runtime y OpenVINO, y base de numerosos fine-tunings y LoRAs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-based text-to-image (Latent Diffusion Model, ensemble of experts); UNet + dos text encoders (OpenCLIP-ViT/G y CLIP-ViT/L) + VAE |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en fp16 y ONNX; no se detallan cuantizaciones en la informacion) |
| Idiomas soportados | no disponibles (prompts en texto; no se especifica lista de idiomas) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

SDXL es un modelo de difusion latente que sigue el enfoque de "ensemble of experts" descrito en el paper arXiv:2211.01324. Consta de una UNet base que genera latentes ruidosos a partir de un prompt, dos codificadores de texto fijos y preentrenados (OpenCLIP-ViT/G y CLIP-ViT/L) y un VAE. Opcionalmente, un modelo refinador especializado (publicado aparte, `stabilityai/stable-diffusion-xl-refiner-1.0`) procesa los ultimos pasos de denoising. Tambien se puede usar un pipeline de dos etapas con SDEdit (img2img) sobre los latentes generados por la base.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card indica que SDXL base supera significativamente en preferencia de usuario a SDXL 0.9, Stable Diffusion 1.5 y 2.1, y que la combinacion base + refiner obtiene el mejor resultado global. El codigo de entrenamiento e inferencia esta disponible en `Stability-AI/generative-models`.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Modificacion de imagenes mediante SDEdit / img2img usando el pipeline de dos etapas.
- Uso autonomo de la base o combinado con el refinador para mayor calidad en los pasos finales de denoising.
- Soporte de `diffusers` (>= 0.19.0) con `StableDiffusionXLPipeline`.
- Compatibilidad con ONNX Runtime y OpenVINO a traves de Optimum.
- Aceleracion con `torch.compile` (mejora del 20-30 % en inferencia con torch >= 2.0).
- Soporte de CPU offloading (`enable_model_cpu_offload`) para GPUs con VRAM limitada.
- Marca de agua invisible (requiere el paquete `invisible_watermark`).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de generacion de texto.

## Casos de uso

- Generacion de ilustraciones y concept art: el modelo produce imagenes de alta resolucion a partir de prompts descriptivos, adecuado para prototipado visual rapido en estudios de diseno.
- Creacion de assets para videojuegos y animacion: generacion de texturas, fondos y personajes conceptuales que luego se refinan manualmente.
- Marketing y redes sociales: generacion de imagenes promocionales a partir de descripciones textuales, con la posibilidad de usar el refinador para mayor fidelidad.
- Edicion de imagenes (img2img): modificacion de imagenes existentes mediante SDEdit en el pipeline de dos etapas, util para retoques y variaciones controladas.
- Prototipado de interfaces y mockups: generacion de imagenes de referencia para diseno de producto antes de la produccion.
- Investigacion en difusion: base para fine-tunings, LoRAs y experimentos academicos gracias a su licencia abierta y amplio ecosistema de herramientas.
- Pipelines de generacion en servidor: despliegue con ONNX Runtime u OpenVINO para inferencia en entornos sin GPU NVIDIA o con requisitos de portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (FID, CLIP score, etc.) en la informacion disponible. La model card solo incluye una comparativa visual de preferencia de usuario que indica que SDXL base supera a SDXL 0.9, Stable Diffusion 1.5 y 2.1, y que base + refiner obtiene el mejor resultado global.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion. El repositorio pesa 21,5 GB, lo que da una referencia del tamano en disco de los pesos (safetensors + ONNX).
- GPU recomendadas: no especificadas en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la informacion; el modelo ofrece `enable_model_cpu_offload` para mitigar limitaciones de VRAM.
- Opciones de despliegue: `diffusers` (StableDiffusionXLPipeline), ONNX Runtime y OpenVINO via Optimum, `torch.compile` para aceleracion.
- Latencia y throughput: no disponibles. La model card menciona una mejora del 20-30 % con `torch.compile` en torch >= 2.0.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| SDXL 1.0-base (este repo) | Difusion latente texto-a-imagen | OpenRAIL++-M | Hugging Face (espejo) | Base del pipeline ensemble of experts |
| SDXL 0.9 | Difusion latente texto-a-imagen | OpenRAIL++-M | Hugging Face | Version previa; inferior en preferencia de usuario segun la model card |
| Stable Diffusion 1.5 | Difusion latente texto-a-imagen | CreativeML OpenRAIL-M | Hugging Face | Version anterior; inferior en preferencia de usuario segun la model card |
| Stable Diffusion 2.1 | Difusion latente texto-a-imagen | CreativeML OpenRAIL++-M | Hugging Face | Version anterior; inferior en preferencia de usuario segun la model card |
| SDXL Refiner 1.0 | Difusion latente (refinador) | OpenRAIL++-M | Hugging Face | Modulo complementario para los ultimos pasos de denoising |

Los datos de comparacion cuantitativa (parametros, contexto, benchmarks numericos) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada; los modelos de difusion texto-a-imagen suelen heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion visual: el modelo puede generar contenido inexacto o no solicitado respecto al prompt; no se documentan tasas concretas.
- Limitaciones de idioma: no se especifica la lista de idiomas soportados en los prompts.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye restricciones de uso (uso comercial permitido con condiciones; prohibiciones sobre usos daninos). Es necesario revisar el texto completo de la licencia antes de uso en produccion.
- Este repositorio es un espejo publicado por un tercero (ExclusiveMoviesOfficial), no el repositorio oficial de Stability AI; se recomienda verificar la integridad de los pesos frente al repositorio original `stabilityai/stable-diffusion-xl-base-1.0`.
- El refinador no esta incluido en este repositorio; para el pipeline completo hay que descargarlo por separado.
- No es un modelo de lenguaje: no debe usarse para tareas de generacion de texto, razonamiento, codigo ni agentes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ExclusiveMoviesOfficial/sdxl-base-1.0
- Repositorio oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Refinador oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- Codigo fuente: https://github.com/Stability-AI/generative-models
- Demo: https://clipdrop.co/stable-diffusion
- Documentacion diffusers SDXL: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion_xl
- Optimum: https://github.com/huggingface/optimum
- OpenVINO: https://docs.openvino.ai/latest/index.html
- ONNX Runtime: https://onnxruntime.ai/
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
