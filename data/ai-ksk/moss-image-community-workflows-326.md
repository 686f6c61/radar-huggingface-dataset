# AI-KSK/moss-image-community-workflows-326

## Resumen

`AI-KSK/moss-image-community-workflows-326` no es un modelo de IA, sino una coleccion de grafos de ComfyUI exportados en formato JSON que acompanan a un video tutorial de la comunidad sobre MOSS-Image. El repositorio contiene seis grafos autocontenidos para tareas de generacion de imagen (referencia de personaje, texto-a-imagen en QHD, experimentos de estilo con LoRA SFT, retratos de belleza, generacion en ocho pasos y una comparativa de recetas de 50/8/4 pasos), junto con seis posters promocionales en formato 3:4. El autor es AI-KSK y la licencia no esta declarada.

El problema que resuelve es practico: ofrece configuraciones de muestreo ya ajustadas y reproducibles para distintos flujos de trabajo sobre el modelo de difusion MOSS-Image, de modo que un usuario de ComfyUI pueda cargar un JSON y replicar los ajustes del tutorial sin tener que reconstruir el grafo a mano. Es relevante para quienes experimentan con MOSS-Image en local y quieren recetas concretas de pasos, CFG, dimensiones de latent y adaptadores LoRA.

Conviene subrayar que el repositorio no contiene pesos de modelo, scripts de entrenamiento ni informes de rendimiento medidos. Cada grafo depende de checkpoints y adaptadores alojados en otros repositorios (Comfy-Org/MOSS-Image, entre otros), por lo que su utilidad esta ligada a la disponibilidad de esos componentes upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; coleccion de grafos ComfyUI para MOSS-Image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los grafos referencian checkpoints INT8 y BF16 upstream) |
| Idiomas soportados | no disponible (metadatos de la model card declaran `en`) |
| Licencia | no disponible |
| Formato de pesos | no contiene pesos; los grafos son JSON de ComfyUI y los componentes upstream son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Se trata de una coleccion de seis grafos de ComfyUI exportados, cada uno con su propia configuracion activa de muestreo. El grafo 01 (CharRef v2) opera a 832x1216, 50 pasos, CFG 3, con el adaptador CharRef v2 1.0 y sampler Euler con sgm_uniform. El grafo 02 (MAX ULTRA QHD) genera directamente a 2560x1440 con 40 pasos, CFG 3 y un hires LoRA v0.4 a escala 1.0. El grafo 04 (SFT Style Lab) trabaja a 1024x1024, 25 pasos, CFG 3 y un LoRA de rango 256 a escala 1.49. El grafo 05 (Beauty) usa 1024x1024, 30 pasos, CFG 3, el adaptador Beauty 1.0 y SLG 22. El grafo 06 (Kromoss 8-Step) emplea un backbone afinado con DMD2 a 1024x1024, 8 pasos y CFG 1. El grafo 07 compara recetas de 50, 8 y 4 pasos con CFG 3/1/1 y adaptadores distintos.

Todos los grafos dependen de componentes externos: los checkpoints `moss_image_base_int8_convrot.safetensors` o `moss_image_sft_int8_convrot.safetensors`, el text encoder `qwen3.5_9b_bf16.safetensors` y el VAE `flux2-vae.safetensors`, alojados en Comfy-Org/MOSS-Image. El backbone Kromoss se descarga de un autor separado. El grafo de CharRef requiere ademas la extension de nodos personalizados Ostris. No se documenta en el repositorio ningun proceso de entrenamiento, composicion de dataset ni tecnica de alineacion.

## Capacidades

- Generacion de imagen texto-a-imagen mediante MOSS-Image con recetas de muestreo preconfiguradas.
- Generacion condicionada por referencia de personaje (CharRef v2) para mantener la identidad de un sujeto entre escenas.
- Generacion directa en resolucion QHD (2560x1440) con hires LoRA.
- Experimentacion de estilo mediante LoRA SFT de rango 256.
- Generacion de retratos de belleza con el adaptador Beauty y SLG 22.
- Generacion rapida en ocho pasos con un backbone afinado con DMD2.
- Comparativa controlada de recetas de 50, 8 y 4 pasos en un mismo grafo.
- No soporta tool calling, agentes, razonamiento multi-step ni procesamiento de audio; es exclusivamente un conjunto de flujos de imagen.

## Casos de uso

- Replicacion de tutoriales: un usuario que sigue el video de AI-KSK puede cargar el JSON correspondiente y obtener la misma configuracion de sampler, pasos y CFG sin reconstruir el grafo manualmente.
- Consistencia de personaje en ilustracion: el grafo CharRef v2 a 832x1216 con 50 pasos y CFG 3 permite generar escenas manteniendo la identidad de un personaje de referencia, util para narrativa visual seriada.
- Produccion de fondos y escenarios en alta resolucion: el grafo QHD genera a 2560x1440 con 40 pasos y hires LoRA, adecuado para material de fondo que se recortara o reescalara en postproduccion.
- Exploracion de estilo artistico: el grafo SFT Style Lab con LoRA de rango 256 a escala 1.49 sirve para comparar la influencia de un adaptador de estilo sobre la salida base.
- Retrato comercial: el grafo Beauty con 30 pasos, adaptador Beauty 1.0 y SLG 22 esta orientado a retratos con enfasis en acabado estetico, util para pruebas de concepto en fotografia generada.
- Iteracion rapida en prototipado: el grafo Kromoss de ocho pasos con CFG 1 reduce el coste por muestra y permite barrer prompts o semillas a mayor velocidad antes de pasar a recetas de 50 pasos.
- Evaluacion comparativa de recetas: el grafo StepLab de 50/8/4 pasos permite medir en una sola sesion el compromiso entre calidad y coste computacional de tres configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explicitamente que no incluye informes de rendimiento medidos ni ejemplos de salida verificados; los posters incluidos son material de tutorial, no salidas de inferencia comprobadas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del checkpoint MOSS-Image subyacente (INT8 o BF16), del text encoder Qwen3.5 de 9B en BF16 y del VAE FLUX.2.
- GPU recomendadas: no disponible. La generacion a 2560x1440 del grafo QHD y el text encoder de 9B en BF16 sugieren requisitos de memoria elevados, pero no se documentan cifras.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que los grafos quepan en tarjetas consumer.
- Opciones de despliegue: ComfyUI con soporte nativo de MOSS-Image (build actualizado), mas la extension de nodos Ostris para el grafo CharRef.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado alternativas comparables en la informacion recibida.

## Limitaciones y advertencias

- No contiene pesos de modelo ni adaptadores LoRA; sin los componentes upstream de Comfy-Org/MOSS-Image y del autor de Kromoss, los grafos no son ejecutables.
- Los posters de portada son material de tutorial y no salidas de inferencia verificadas; no deben tomarse como referencia de calidad.
- Las versiones alojadas en RunningHub pueden cambiar de forma independiente a los JSON exportados; hay que revisar los ajustes en vivo antes de ejecutar.
- Los enlaces a RunningHub incluyen un codigo de referido del autor, lo que puede generar un beneficio economico para el creador.
- La licencia no esta declarada, por lo que el uso comercial de los grafos queda sin marco legal explicito.
- El grafo CharRef requiere una extension de nodos de terceros (Ostris) y no incluye la foto de referencia de origen.
- No hay garantia de compatibilidad con builds antiguos de ComfyUI; se exige una version con soporte nativo de MOSS-Image.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/moss-image-community-workflows-326
- Componentes ComfyUI de MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
- Instrucciones nativas de ComfyUI para MOSS-Image: https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- Video tutorial en YouTube: https://youtu.be/bvntROsEru0
- Video tutorial en Bilibili: https://www.bilibili.com/video/BV1UYnU6qEGK/
- Workflow 01 CharRef v2 en RunningHub: https://www.runninghub.ai/post/2114399090003243009?inviteCode=rh-v1111
- Workflow 01 CharRef v2 en Civitai: https://civitai.com/models/3020391/moss-image-charref-v2-character-reference
- Workflow 02 MAX ULTRA QHD en RunningHub: https://www.runninghub.ai/post/2114399092683112450?inviteCode=rh-v1111
- Workflow 02 MAX ULTRA QHD en Civitai: https://civitai.com/models/3020393/moss-max-ultra-qhd-text-to-image
- Workflow 04 SFT Style Lab en RunningHub: https://www.runninghub.ai/post/2114399087264362498?inviteCode=rh-v1111
- Workflow 04 SFT Style Lab en Civitai: https://civitai.com/models/3020394/moss-image-sft-style-lab
- Workflow 05 Beauty Portrait en RunningHub: https://www.runninghub.ai/post/2114399590594588674?inviteCode=rh-v1111
- Workflow 05 Beauty Portrait en Civitai: https://civitai.com/models/3020395/moss-image-beauty-portrait-workflow
- Workflow 06 Kromoss 8-Step en RunningHub: https://www.runninghub.ai/post/2114399595850051585?inviteCode=rh-v1111
- Workflow 06 Kromoss 8-Step en Civitai: https://civitai.com/models/3020396/kromoss-8-step-text-to-image
- Workflow 07 StepLab 50/8/4 en RunningHub: https://www.runninghub.ai/post/2114400597616455681?inviteCode=rh-v1111
- Workflow 07 StepLab 50/8/4 en Civitai: https://civitai.com/models/3020397/moss-image-50-8-4-step-comparison-lab
