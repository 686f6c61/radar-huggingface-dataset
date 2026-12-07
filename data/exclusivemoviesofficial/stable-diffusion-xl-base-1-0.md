# ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0

## Resumen

Stable Diffusion XL base 1.0 (SDXL) es un modelo de difusion latente texto-a-imagen desarrollado por Stability AI. Este repositorio concreto, publicado por el usuario ExclusiveMoviesOfficial, es una copia del checkpoint oficial `stabilityai/stable-diffusion-xl-base-1.0` bajo la licencia CreativeML Open RAIL++-M. El modelo genera imagenes de hasta 1024x1024 pixeles a partir de descripciones textuales y puede usarse de forma autonoma o como primera etapa de un pipeline de dos modelos junto al refinador oficial.

La arquitectura combina un UNet de difusion latente con dos codificadores de texto fijos preentrenados (OpenCLIP-ViT/G y CLIP-ViT/L), lo que amplia notablemente la comprension semantica de los prompts respecto a versiones anteriores. SDXL se presenta como una mejora sustancial sobre Stable Diffusion 1.5 y 2.1 en preferencia de usuario, y su ecosistema esta bien soportado por librerias como Diffusers, Optimum y ONNX Runtime.

El repositorio tiene un tamano de 2,3 GB y ofrece pesos en safetensors y ONNX. Es relevante para desarrolladores que necesitan generacion de imagenes de alta resolucion en local o en produccion, con una licencia permisiva con restricciones de uso responsable (Open RAIL++).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet) con doble codificador de texto (OpenCLIP-ViT/G y CLIP-ViT/L) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no procesa contexto conversacional) |
| Tipos de cuantizacion | fp16 (variante oficial), ONNX; otras cuantizaciones no documentadas en la informacion disponible |
| Idiomas soportados | no disponible (los prompts se procesan via CLIP, predominantemente ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

SDXL es un modelo de difusion latente que sigue el paradigma de "ensemble of experts": un modelo base genera latentes ruidosos y un modelo refinador especializado completa los ultimos pasos de denoising. El modelo base puede usarse de forma independiente. Incorpora dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L) que se combinan para condicionar la generacion, y un VAE para codificar y decodificar imagenes en el espacio latente. La generacion se realiza a resoluciones de 1024x1024, superando las resoluciones nativas de versiones anteriores.

El entrenamiento se basa en el articulo SDXL (arXiv:2307.01952) y en trabajos previos de difusion latente (arXiv:2112.10752) y ensemble of experts (arXiv:2211.01324). La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. Se menciona el uso de SDEdit (img2img, arXiv:2108.01073) para el pipeline de dos etapas. La evaluacion presentada compara preferencia de usuario frente a SDXL 0.9, SD 1.5 y SD 2.1, mostrando mejores resultados del base y del pipeline con refinador.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 pixeles.
- Modificacion de imagenes existentes mediante img2img (SDEdit).
- Pipeline de dos etapas base + refinador para mayor calidad final.
- Condicionamiento por prompt textual con doble codificador CLIP para mejor adherencia semantica.
- Compatibilidad con Diffusers (>= 0.19.0), Optimum, OpenVINO y ONNX Runtime.
- Soporte de aceleracion con `torch.compile` (mejora del 20-30% en velocidad con torch >= 2.0).
- Soporte de CPU offloading para GPUs con VRAM limitada.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking (es un modelo generativo de imagenes, no un LLM).
- Capacidades multilingues: no documentadas; los prompts se procesan con CLIP, orientado principalmente a ingles.

## Casos de uso

- Generacion de ilustraciones para marketing y contenido editorial: el modelo produce imagenes de 1024x1024 con buena adherencia al prompt, adecuado para bocetos y material visual de campanas.
- Creacion de assets para videojuegos y prototipado: generacion rapida de concept art, texturas y elementos de interfaz a partir de descripciones textuales.
- Diseno de producto y moodboards: iteracion rapida sobre variaciones visuales usando el mismo prompt con distintas semillas.
- Edicion y retoque de imagenes existentes: el modo img2img (SDEdit) permite transformar fotos manteniendo la estructura original, util para estilizacion o cambios de ambiente.
- Generacion de imagenes para e-commerce: creacion de fondos, escenas y variaciones de producto sin sesion fotografica.
- Prototipado de interfaces y wireframes visuales: generar mockups ilustrados para validar conceptos antes del diseno final.
- Educacion y divulgacion: ilustrar conceptos abstractos o historicos a partir de descripciones textuales para materiales didacticos.

## Benchmarks y rendimiento

La model card incluye una grafica de preferencia de usuario que compara SDXL (con y sin refinador) frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, indicando que el modelo base supera significativamente a las variantes anteriores y que el pipeline con refinador obtiene el mejor resultado global. No se proporcionan cifras numericas concretas (FID, CLIP score, etc.) en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en fp16 ocupa aproximadamente 2,3 GB en disco; en inferencia se recomienda al menos 8-10 GB de VRAM para el modelo base a 1024x1024. El pipeline completo base + refinador requiere mas VRAM (estimacion no disponible en la informacion proporcionada).
- GPU recomendadas: NVIDIA A100, H100 para produccion de alto throughput; RTX 4090, RTX 3090 para uso profesional en local.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) usando fp16 y, si es necesario, CPU offloading.
- Opciones de despliegue: Diffusers, Optimum (OpenVINO y ONNX Runtime), ONNX Runtime, y el repositorio `generative-models` de Stability AI.
- Aceleracion: `torch.compile` mejora la velocidad entre un 20% y un 30% con torch >= 2.0; `enable_model_cpu_offload` reduce el uso de VRAM a costa de velocidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion nativa | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL base 1.0 (este repo) | Difusion latente texto-a-imagen | 1024x1024 | Doble CLIP | Open RAIL++-M | Hugging Face, Diffusers, ONNX |
| Stable Diffusion 1.5 | Difusion latente texto-a-imagen | 512x512 | CLIP ViT-L | CreativeML Open RAIL-M | Amplia |
| Stable Diffusion 2.1 | Difusion latente texto-a-imagen | 768x768 | OpenCLIP ViT-H | CreativeML Open RAIL++-M | Amplia |
| SDXL 0.9 | Difusion latente texto-a-imagen | 1024x1024 | Doble CLIP | Open RAIL++-M | Hugging Face |

Segun la evaluacion de preferencia de usuario de la model card, SDXL base supera a SD 1.5, SD 2.1 y SDXL 0.9. No se dispone de comparaciones numericas adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de sesgos: el modelo puede reproducir sesgos de genero, raza, cultura y otros presentes en los datos de entrenamiento; no se detalla la composicion del dataset.
- Alucinacion visual: puede generar elementos incoherentes, anatomia incorrecta o texto ilegible en las imagenes.
- Idioma: los prompts se procesan con CLIP, orientado principalmente a ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Open RAIL++-M: permite uso comercial pero impone restricciones de uso responsable; es necesario revisar los terminos completos antes de desplegar en produccion.
- Este repositorio es una copia subida por un tercero (ExclusiveMoviesOfficial), no el repositorio oficial de Stability AI; se recomienda verificar la integridad de los pesos y preferir el repositorio oficial para produccion.
- No es un modelo de lenguaje: no soporta conversacion, tool calling ni razonamiento multi-paso.
- El pipeline completo base + refinador requiere mas recursos y es mas lento que el base por si solo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Repositorio oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Refinador oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Codigo fuente: https://github.com/Stability-AI/generative-models
- Demo: https://clipdrop.co/stable-diffusion
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- Documentacion Diffusers SDXL: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion_xl
- Optimum: https://github.com/huggingface/optimum
- OpenVINO: https://docs.openvino.ai/latest/index.html
- ONNX Runtime: https://onnxruntime.ai/
