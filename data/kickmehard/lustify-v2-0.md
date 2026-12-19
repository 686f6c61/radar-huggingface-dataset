# Kickmehard/LUSTIFY-v2.0

## Resumen

LUSTIFY! v2.0 es un checkpoint de generacion de imagenes texto-a-imagen derivado de Stable Diffusion XL (SDXL) 1.0, publicado por el usuario Kickmehard en Hugging Face y originalmente por coyotte en Civitai. Se trata de un finetune orientado a fotografia realista con capacidad dual: genera contenido NSFW (explicito) y SFW, apoyandose en un dataset curado de imagenes y en una receta de merge con otros checkpoints SDXL (bigASP, Pyro's NSFW y NatVis).

El modelo resuelve el problema de obtener resultados fotograficos consistentes en SDXL sin necesidad de LoRAs externos, con mejor comprension de prompts en lenguaje natural y mayor adherencia al prompt respecto a su version v1. La v2 incorpora 26 535 pasos adicionales de entrenamiento sobre 1 700 imagenes nuevas y un merge con NatVis al 20 %.

Su relevancia radica en que es un ejemplo de checkpoint comunitario especializado que combina tecnicas de merge y finetune sobre SDXL, con parametros de inferencia recomendados concretos (sampler DPM++ SDE, 30 pasos, CFG 4-7) y un enfoque declaradamente experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (SDXL 1.0), UNet + VAE + text encoders |
| Parametros totales | 2 567 463 684 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (prompts en ingles recomendados por el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers, pipeline StableDiffusionXLPipeline) |

## Arquitectura y entrenamiento

El modelo se basa en SDXL 1.0, una arquitectura de difusion latente con UNet, VAE y dos text encoders (CLIP). El checkpoint se construye mediante una receta de merge: 0,55 × (finetune SDXL no publicado del autor) + 0,45 × (0,5 × bigASP + 0,5 × Pyro's NSFW). Posteriormente se ajusto sobre un dataset curado de 1 000 imagenes para una mejora estetica.

Para la v2, se mezclo la v1 con NatVis al 20 % y se entreno durante aproximadamente 26 535 pasos adicionales sobre 1 700 imagenes nuevas. El autor indica que el entrenamiento se realizo para comprender tanto etiquetas danbooru como lenguaje natural, lo que explica la mejora en adherencia al prompt y comprension de prompts en lenguaje natural. No se documentan datos de RLHF/DPO ni tecnicas de decodificacion especulativa (no aplicables a difusion).

## Capacidades

- Generacion de imagenes fotorrealistas texto-a-imagen mediante SDXL.
- Contenido NSFW explicito y contenido SFW (objetos, animales, criaturas fantasticas).
- Comprension de prompts en lenguaje natural y de etiquetas estilo danbooru.
- Mejora en variedad de estilos y adherencia al prompt respecto a la v1.
- Soporte de parametros de inferencia recomendados: sampler DPM++ 2M SDE o DPM++ 3M SDE, scheduler Exponential/Karras, 30 pasos, CFG 4-7, highres.fix con upscale 1,4-1,5 y denoising ~0,4.
- Etiquetas con impacto visual documentado: tipos de camara, estilos fotograficos, iluminacion, tipos de pelicula, fotografos y efectos.
- No dispone de tool calling, agentes ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de fotografia realista para proyectos creativos: el modelo produce imagenes con estetica fotografica (analogica, glamour, street fashion) usando etiquetas de camara e iluminacion documentadas, adecuado para moodboards y concept art.
- Creacion de contenido NSFW para plataformas para adultos: el checkpoint genera escenas explicitas sin LoRAs adicionales, aunque la consistencia en escenas hardcore es menor en v2 segun el autor.
- Ilustracion de objetos y criaturas fantasticas: con prompts SFW bien construidos, el modelo genera imagenes de productos, animales y criaturas, util para ilustracion editorial.
- Prototipado rapido de conceptos visuales: los 30 pasos recomendados con CFG 4-7 permiten iterar rapidamente en pipelines de difusion con diffusers.
- Integracion en pipelines de generacion por lotes: al ser compatible con StableDiffusionXLPipeline de diffusers, puede desplegarse en endpoints compatibles y automatizar generacion masiva.
- Experimentacion en investigacion sobre finetune y merge de SDXL: la receta de merge documentada (porcentajes y modelos base) sirve como referencia reproducible para estudios de composicion de checkpoints.
- Generacion de retratos y planos medios con highres.fix: el autor recomienda highres.fix y adetailer para planos lejanos de personas, util en flujos de retrato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 27,8 GB en safetensors, lo que orienta a un checkpoint SDXL completo (tipicamente requiere 8-12 GB en fp16 con optimizaciones).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; por tamano de checkpoint SDXL es plausible en GPUs consumer de gama alta, pero no se documenta.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline), endpoints compatibles; no se documentan vLLM, llama.cpp ni Ollama (no aplicables a difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUSTIFY! v2.0 | 2 567 463 684 | no aplica | no disponible | no disponible | Hugging Face y Civitai |
| SDXL 1.0 base | no disponible en la informacion | no aplica | no disponible | no disponible | Hugging Face |
| bigASP | no disponible | no aplica | no disponible | no disponible | Civitai |
| Pyro's NSFW | no disponible | no aplica | no disponible | no disponible | Civitai |
| NatVis | no disponible | no aplica | no disponible | no disponible | Civitai |

Los modelos comparables citados (bigASP, Pyro's NSFW, NatVis) son checkpoints SDXL comunitarios usados como base en la receta de merge; no se dispone de datos de parametros, rendimiento ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW explicito: el modelo esta disenado para generar pornografia; su uso debe restringirse a contextos legales y plataformas que lo permitan.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; se recomienda verificar antes de produccion.
- Consistencia reducida en escenas hardcore en v2: el autor reconoce explicitamente que estas escenas requieren mas rerolls que en v1.
- Manos y caras defectuosas en planos lejanos: el autor indica que es una limitacion conocida de la tecnologia y recomienda inpainting o adetailer.
- Modelo experimental: el autor declara que todo su trabajo es experimental y que comportamientos que funcionan con otros checkpoints pueden no funcionar aqui.
- Prompting en ingles: no se documentan idiomas soportados; el autor recomienda prompts en ingles y advierte contra prompts excesivamente largos o incoherentes.
- Riesgo de alucinacion visual y sesgos: no disponible en la informacion proporcionada; al ser un modelo de difusion, no aplica el concepto de alucinacion textual pero si artefactos y sesgos del dataset de entrenamiento.
- Compatibilidad con Fooocus: el autor indica que la salida puede romperse en Fooocus si se activa el estilo "Fooocus Enhance".

## Enlaces

- Hugging Face: https://huggingface.co/Kickmehard/LUSTIFY-v2.0
- Civitai (modelo original): https://civitai.com/models/573152
- bigASP: https://civitai.com/models/502468?modelVersionId=558487
- Pyro's NSFW: https://civitai.com/models/133808?modelVersionId=324958
- NatVis: https://civitai.com/models/617652?modelVersionId=690475
- Guia de prompting de PromptGeek: https://civitai.com/models/118213/creating-photorealistic-images-with-ai-using-stable-diffusion
