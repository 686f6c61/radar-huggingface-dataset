# GALACTUS06/omniverse-design-sd21-lora

## Resumen

OMNIVERSE Design Studio SD 2.1 LoRA es un adaptador LoRA de estilo para Stable Diffusion 2.1 Base (variante 512), desarrollado por GALACTUS06 bajo el sello OMNIVERSE Labs. No se trata de un modelo generativo completo, sino de un conjunto de pesos de bajo rango que se cargan sobre el checkpoint base `sd2-community/stable-diffusion-2-1-base` para reproducir una estetica concreta de "laboratorio de diseno": estudios de fachadas arquitectonicas, fotografia de producto y composiciones de estudio con iluminacion controlada. La palabra de activacion es `omnilab`.

El adaptador se entrena con 116 imagenes a resolucion 512 x 512, rango 8 y 320 pasos, usando ComfyUI 0.46.0 TrainLoraNode sobre una RTX 4090 Laptop. Se distribuye en dos ficheros: una exportacion nativa de ComfyUI y una conversion a formato Diffusers compatible con `load_lora_weights`, que omite los diffs de bias y los adaptadores convolucionales del entrenador original. Es relevante para quien necesite un estilo coherente y reproducible de arquitectura y producto sin reentrenar un modelo completo, con un coste de inferencia marginal.

La licencia es CreativeML Open RAIL++-M, heredada del modelo base, y la model card lo describe como una release no comercial orientada a investigacion y docencia. Con 218 descargas y sin likes, es un adaptador de nicho, de tamano reducido (repo de 0,0 GB) y pensado para flujos de trabajo locales o en Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre UNet de Stable Diffusion 2.1 Base; solo modulos Linear de atencion, proyeccion y feed-forward en la version Diffusers |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base SD 2.1 tiene ~865M en el UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; el text encoder CLIP de SD 2.1 admite 77 tokens por prompt) |
| Tipos de cuantizacion | No especificados por el autor; al ser LoRA en safetensors se puede combinar con bases en fp16, fp32 o cuantizadas (p. ej. GGUF para llama.cpp no aplica; en diffusers, fp16 es lo recomendado) |
| Idiomas soportados | No disponibles (los prompts dependen del text encoder CLIP de SD 2.1, predominantemente ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (dos variantes: `omniverse-expanded-style-sd21-diffusers.safetensors` y `omniverse-expanded-style-sd21-comfy.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre el UNet de Stable Diffusion 2.1 Base. La version Diffusers contiene unicamente pesos LoRA en capas Linear de atencion, proyeccion y feed-forward; se han omitido los diffs de bias y los adaptadores convolucionales que genera el entrenador de ComfyUI, de modo que `load_lora_weights` funcione sin errores. Para obtener el aspecto exacto del entrenamiento original hay que usar el fichero `-comfy` dentro de ComfyUI, que conserva esos componentes adicionales.

El entrenamiento se realizo con ComfyUI 0.46.0 TrainLoraNode en una RTX 4090 Laptop, sobre 116 imagenes a 512 x 512, 320 pasos y rango 8, partiendo de un checkpoint que coincide con `v2-1_512-ema-pruned.safetensors`. No se documenta composicion del dataset, numero de tokens de texto, uso de RLHF/DPO ni tecnicas de aumento. El SHA-256 del fichero original de ComfyUI es `2e246cd207fc9d64a83af20cd328bc366261d965efc4129cdeaee86e3a66791c`. La configuracion recomendada por el autor es 512 x 512, 24 pasos, CFG 6.5, sampler DPM++ 2M Karras o Euler Ancestral y fuerza LoRA 0.85.

## Capacidades

- Generacion text-to-image de estilo arquitectonico y de producto: fachadas geometricas, estudios de iluminacion, fotografia de producto (anillos, objetos escultoricos).
- Aplicacion de un estilo coherente mediante la palabra de activacion `omnilab`.
- Compatible con el ecosistema Diffusers (`StableDiffusionPipeline` + `load_lora_weights`) y con ComfyUI (fichero `-comfy`).
- Composicion con otros LoRA y con el checkpoint base, ya que es un adaptador y no un modelo completo.
- Control fino de la intensidad del estilo mediante el parametro de fuerza LoRA (0.85 recomendado).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de difusion para imagen.
- Capacidades multilingues: no documentadas; el text encoder CLIP de SD 2.1 esta entrenado principalmente en ingles.

## Casos de uso

- Moodboards de arquitectura: generar estudios de fachadas con paneles de piedra, huecos triangulares e iluminacion lateral calida para presentar variaciones de diseno antes de modelar en CAD.
- Fotografia de producto simulada: crear imagenes de estudio de joyeria y objetos escultoricos (por ejemplo, un anillo de oro rosa) con iluminacion controlada, utiles para catalogos o pruebas de concepto.
- Docencia de diseno generativo: usar el adaptador en talleres para explicar como un LoRA de rango 8 modifica el estilo de un modelo base sin reentrenarlo, con el notebook de Colab y la guia para principiantes.
- Prototipado rapido de identidad visual: fijar una estetica "de laboratorio" coherente en series de imagenes para presentaciones, manteniendo el mismo estilo con la palabra `omnilab`.
- Generacion local en ComfyUI: integrar el fichero `-comfy` en un flujo de Design Studio local para iterar sobre prompts con los ajustes exactos del entrenamiento.
- Experimentacion en HF Spaces: desplegar el adaptador en el Space oficial `omniverse-design-studio` o en un Space propio para probar prompts sin infraestructura local.
- Investigacion sobre adaptadores de bajo rango: comparar la version Diffusers (sin bias ni convoluciones) con la version ComfyUI para medir el impacto de esos componentes omitidos en la fidelidad del estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base SD 2.1 en fp16 ocupa aproximadamente 4-5 GB en el UNet mas el VAE y el text encoder; el LoRA anade unos pocos MB. En la practica, inferencia a 512 x 512 en fp16 cabe en GPUs de 6-8 GB.
- GPU recomendadas: RTX 4090 (la usada para entrenar), RTX 3090, A100 o H100 para lotes grandes; RTX 3060/4060 Ti de 8-12 GB suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 a 512 x 512; en fp32 se requiere mas memoria.
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline`), ComfyUI (fichero `-comfy`), Automatic1111/Forge con soporte LoRA, y HF Spaces.
- Latencia y throughput: no disponibles; dependen de la GPU y del sampler. El autor recomienda 24 pasos con DPM++ 2M Karras o Euler Ancestral.
- Entrenamiento: reproducible en una RTX 4090 Laptop segun el autor (116 imagenes, 320 pasos, rango 8).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA de estilo | SD 2.1 Base (512) | 512 x 512; 77 tokens de prompt | OpenRAIL++-M | Hugging Face (218 descargas) |
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA de estilo | SD 1.5 | 512 x 512; 77 tokens de prompt | OpenRAIL++-M (segun repo) | Hugging Face (mismo autor) |
| OMNIVERSE Design Studio SD3 LoRA | LoRA de estilo | SD3 | No disponible | No disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks ni de comparativas de rendimiento frente a otros LoRA de estilo de la comunidad; la comparacion se limita a la familia del mismo autor y al modelo base.

## Limitaciones y advertencias

- Licencia OpenRAIL++-M: permite uso comercial con restricciones de uso (Attachment A); es obligatorio conservar esas restricciones al redistribuir o alojar el modelo.
- La model card lo describe como release no comercial / de investigacion y docencia, lo que puede entrar en tension con la licencia OpenRAIL++-M; conviene aclarar el regimen antes de un uso comercial.
- Las imagenes de entrenamiento no se redistribuyen, lo que limita la auditabilidad del dataset y de posibles sesgos.
- La version Diffusers omite bias y adaptadores convolucionales; el estilo puede diferir del original de ComfyUI. Para fidelidad exacta, usar el fichero `-comfy`.
- Es un adaptador de nicho (116 imagenes, 320 pasos): puede sobreajustar al estilo y degradar la diversidad de composiciones fuera del dominio arquitectonico o de producto.
- Sin datos de sesgos, tasas de alucinacion visual ni evaluaciones de calidad; no hay benchmarks publicados.
- El text encoder CLIP de SD 2.1 esta orientado al ingles; el rendimiento con prompts en castellano no esta documentado.
- Resolucion nativa 512 x 512; generar a resoluciones mayores puede requerir upscaling y producir artefactos.
- Repo de 0,0 GB y sin likes: proyecto de nicho con poca validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Guia para principiantes (ingles): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Notebook de Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- Space de demostracion: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRA para SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA para SD3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Texto de licencia: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora/blob/main/licenses/Stable-Diffusion-2-OpenRAIL-plus-plus-M.txt
