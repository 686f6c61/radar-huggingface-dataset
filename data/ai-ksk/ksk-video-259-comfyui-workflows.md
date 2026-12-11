# AI-KSK/ksk-video-259-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-259-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK. Contiene tres grafos de nodos orientados a generacion y reconstruccion de imagenes: una ruta de "wash" basada en prompts JSON, una ruta de img2img sobre espacio latente VAE con denoise por sigma partido, y un grafo de upscale de 8 pasos con Flux2. El repositorio esta pensado como material de acompanamiento de un tutorial en video publicado en Bilibili y YouTube.

Los grafos se apoyan en modelos de terceros: `ideogram4_fp8_scaled` (con variantes FP8 y NVFP4 para el paso unconditional), Gemma 4 para recaption a traves de nodos `llama_cpp`, Qwen3-VL para el parseo del JSON estructurado y `flux2_distilled_8step_fp8mixed` para el reescalado. El repositorio en si no incluye pesos de modelo: el tamano declarado es de 0.0 GB, por lo que su valor es puramente procedimental (configuracion de nodos, parametros y orden de ejecucion).

Es relevante para desarrolladores que ya trabajan con ComfyUI y quieren reproducir tecnicas concretas de reconstruccion de imagen guiada por descripcion estructurada, pero no constituye una alternativa a un modelo generativo desplegable por si mismo. La licencia es "other" y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI, no un modelo) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencia a FP8 y NVFP4 en los modelos que consumen los grafos (`ideogram4_fp8_scaled`, `flux2_distilled_8step_fp8mixed`) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | No aplica; los grafos consumen checkpoints de terceros en formato ComfyUI (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal propia ni proceso de entrenamiento asociado a este repositorio. Lo que se distribuye es una coleccion de grafos de ComfyUI: el grafo "wash" tiene 57 nodos y el grafo latente 61 nodos, ambos construidos sobre `ideogram4_fp8_scaled` con opciones unconditional en FP8 y NVFP4. El tercer grafo, de upscale, tiene 20 nodos y utiliza `flux2_distilled_8step_fp8mixed`.

La innovacion tecnica que describe la model card es de tipo pipeline, no de arquitectura: en la ruta latente se aplica un denoise por sigma partido con un valor recomendado de 0.85 (con 1.0 la imagen fuente deja de utilizarse), y en la ruta "wash" se emplea un recaption con Gemma 4 mediante nodos `llama_cpp` seguido de un parseo del JSON con Qwen3-VL para reconstruir la imagen de forma estructurada. El upscale se delega a Flux2 en 8 pasos, y el autor advierte explicitamente de no usar el tiling propio de Ideogram 4 porque falla.

## Capacidades

- Generacion y reconstruccion de imagenes image-to-image dentro de ComfyUI mediante dos rutas distintas (JSON wash y latente VAE).
- Recaption automatico de imagenes con Gemma 4 a traves de nodos `llama_cpp`.
- Parseo y estructuración de descripciones en JSON con Qwen3-VL para regeneracion guiada.
- Upscale de imagen en 8 pasos con Flux2.
- Control fino del denoise por sigma partido en la ruta latente.
- Soporte de variantes de cuantizacion FP8 y NVFP4 en el paso unconditional.
- No incluye capacidades de texto, codigo, matematicas, audio ni tool calling: es exclusivamente un conjunto de grafos de imagen.

## Casos de uso

- Reconstruccion controlada de una imagen de referencia: cargar el grafo latente, fijar denoise en 0.85 y regenerar manteniendo la composicion original; util para variaciones de producto o arte conceptual sin perder la estructura de la fuente.
- Regeneracion guiada por descripcion estructurada: usar el grafo "wash" para que Gemma 4 recaption y Qwen3-VL parsee un JSON, y reconstruir la imagen a partir de esa descripcion; adecuado cuando se quiere modificar atributos concretos (color, materiales, estilo) sin tocar el resto.
- Restauracion y mejora de resolucion: aplicar el grafo de upscale Flux2 de 8 pasos a imagenes de baja calidad, evitando el tiling de Ideogram 4 que el autor documenta como defectuoso.
- Prototipado de pipelines de imagen en ComfyUI: servir de plantilla base para equipos que quieran encadenar recaption, parseo JSON y generacion en un solo grafo reproducible.
- Documentacion docente: acompanamiento del tutorial en video para quienes aprenden tecnicas de img2img y upscale en ComfyUI paso a paso.
- Experimentacion con cuantizaciones FP8 y NVFP4: comparar el paso unconditional en ambas variantes dentro del mismo grafo para medir impacto en calidad y velocidad.
- Integracion en flujos de produccion de contenido visual: usar los grafos como referencia para construir variantes propias con los mismos nodos y parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende enteramente de los checkpoints de terceros que cargan los grafos (`ideogram4_fp8_scaled`, `flux2_distilled_8step_fp8mixed`) y de la resolucion de trabajo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; las variantes FP8 y NVFP4 sugieren orientacion a GPUs con soporte de precision reducida, pero el autor no detalla requisitos.
- Opciones de despliegue: ComfyUI (unico entorno soportado por los grafos), con nodos `llama_cpp` para Gemma 4 y soporte de Qwen3-VL para el parseo JSON.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino un conjunto de workflows, por lo que no existe una comparativa directa por parametros, contexto o rendimiento. Como referencia de categoria, se podria comparar con otros repositorios de workflows ComfyUI publicados en Hugging Face o Civitai, pero no se dispone de datos objetivos de rendimiento para establecer una tabla fiable.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni se puede desplegar como servicio de inferencia autonomo.
- La calidad del recaption marca el techo del resultado; el propio autor senala que Gemma 4 es mas debil que GPT-5.5 o Gemini en esta tarea.
- El valor de denoise no es comparable con los de SD1.5, por lo que las recetas heredadas de otros flujos no se trasladan directamente.
- El tiling propio de Ideogram 4 falla segun la model card; hay que usar el grafo Flux2 para el upscale.
- Licencia "other": no se especifican terminos de uso comercial, por lo que es necesario contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Solo documentado en ingles; no hay soporte declarado de otros idiomas.
- El repositorio incluye enlaces de afiliado (RunningHub, 88API) y enlaces de invitacion; conviene tenerlo en cuenta al evaluar la independencia del material.
- Depende de modelos de terceros cuyas licencias y disponibilidad pueden cambiar sin control del autor del repositorio.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, sin validacion comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-259-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1RtEQ6SEsS/
- Tutorial en YouTube: https://youtu.be/mXvuJmYWM5E
- RunningHub (China, wash / JSON): https://www.runninghub.cn/post/2064321335798620162/?inviteCode=rh-v1111
- RunningHub (internacional, wash / JSON): https://www.runninghub.ai/post/2072998863872761856?inviteCode=rh-v1111
- RunningHub (latent reference reconstruction): https://www.runninghub.ai/post/2064321322360074241/?inviteCode=rh-v1111
- RunningHub (flux2 image restoration): https://www.runninghub.ai/post/2064329697353359361/?inviteCode=rh-v1111
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-259-comfyui-workflows
- Civitai (Ideogram img2img latente): https://civitai.com/models/3066152
- Civitai (Ideogram wash JSON): https://civitai.com/models/3066154
- Civitai (Flux2 image restoration): https://civitai.com/models/3066153
- Coleccion Quark del autor: https://pan.quark.cn/s/20c6f6f8d87b
