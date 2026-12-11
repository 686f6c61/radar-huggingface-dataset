# AI-KSK/ksk-video-203-comfyui-workflows

## Resumen

El repositorio `AI-KSK/ksk-video-203-comfyui-workflows` no es un modelo de lenguaje propiamente dicho, sino una coleccion de flujos de trabajo (workflows) para ComfyUI orientados a la generacion y edicion de video con los modelos LTX 2 y LTX 2.3. Lo publica el usuario AI-KSK como material complementario de un tutorial en video, y su contenido son grafos JSON que orquestan modelos de difusion de video, codificadores de texto y VAE en pipelines concretos. El repositorio ocupa 0.0 GB, no tiene descargas ni likes, y su licencia es "other" con idioma declarado ingles.

El interes tecnico del repositorio reside en que documenta configuraciones concretas y reproducibles para tres tareas: generacion multi-imagen con primer y ultimo fotograma, control mediante IC-LoRA Union, y lip-sync con un modelo destilado. Incluye parametros de muestreo (samplers, CFG, cadenas de sigma), resoluciones latentes, pesos de UNET, CLIP y VAE, y notas operativas sobre colocacion de imagenes, fps y limites practicos. Para un desarrollador que quiera reproducir estos pipelines en ComfyUI, es una referencia util, aunque no constituye un modelo entrenado ni publica pesos propios.

Es relevante ahora porque LTX 2.3 es una familia reciente de modelos de video open source, y los flujos de ComfyUI son el mecanismo habitual para ponerlos en produccion local. Sin embargo, conviene subrayar que este repositorio es un contenedor de workflows y notas, no un checkpoint: los pesos reales de LTX 2.3, Gemma 3 12B y los VAE se referencian pero no se alojan aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene workflows de ComfyUI para modelos de difusion de video LTX 2 / LTX 2.3; no es un modelo unico) |
| Parametros totales | No disponible como modelo propio; los grafos referencian UNET de 22B (LTX 2.3) y 19B (LTX 2 destilado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (aplica al codificador de texto Gemma 3 12B referenciado, no declarada aqui) |
| Tipos de cuantizacion | fp8 scaled, fp8 e4m3fn, bf16, GGUF Q4_K_S (segun los grafos) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors y GGUF (referenciados en los grafos; el repo no aloja pesos, tamano 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo. Su contenido son tres grafos de ComfyUI documentados en el README. El primero, de 79 nodos, implementa generacion multi-imagen con primer y ultimo fotograma: usa como UNET `ltx-2.3-22b-dev_transformer_only_fp8_scaled` o la variante GGUF `LTX-2.3-distilled-Q4_K_S.gguf`, doble CLIP (`gemma_3_12B_it_fp8_e4m3fn` y `ltx-2.3_text_projection_bf16`), VAE `LTX23_video_vae_bf16`, y dos pasadas de muestreo: `euler_ancestral_cfg_pp` con CFG 1 y cadena de sigmas `0.909375, 0.725, 0.421875, 0.0`, seguida de `euler_cfg_pp` con CFG 1 y `0.85, 0.7250, 0.4219, 0.0`. El latente es de 768x512x97, con cuatro `ImageScaleBy` a 0.5 y uno a 0.67, y upscaler a 1.0.

El segundo grafo, de 44 nodos, aplica control mediante IC-LoRA Union: carga `ltx-2.3-22b-ic-lora-union-control-ref0.5.safetensors` con fuerza 1.0, usa el nodo `LTXAddVideoICLoRAGuide` con valores `0, 1, 1, disabled, False, 256, 64`, latente 960x544x121, sampler `res_2s_ode` con CFG 1.3 y una cadena de sigma de 10 valores. El tercero, de 106 nodos, es un pipeline de lip-sync con `ltx-2-19b-distilled-fp8_transformer_only`, CLIP `gemma_3_12B_it_fp8_scaled` mas `ltx-2-19b-embeddings_connector_distill_bf16`, VAE `LTX2_video_vae_bf16`, sampler `euler_ancestral` con CFG 1, latente 768x512x241, audio de 121 fotogramas y upscaler `ltx-2-spatial-upscaler-x2-1.0`. No se documentan datos de entrenamiento, tokens, RLHF ni innovaciones de arquitectura propias, porque el repositorio no entrena nada.

## Capacidades

- Generacion de video a partir de imagenes de primer y ultimo fotograma, con soporte de hasta 20 imagenes en local y 5 en linea segun las notas.
- Control de video mediante IC-LoRA Union, pensado para mantener al sujeto cerca del objetivo y con huecos entre fotogramas pequenos.
- Lip-sync o sincronizacion labial con un modelo destilado de LTX 2, que el autor considera la mejor ruta para humanos digitales.
- Colocacion ponderada de imagenes en indices concretos (0/60/120/180 con pesos 1/0.5/0.5/1 sobre 240 fotogramas).
- Ajuste de fps (24 por defecto; 36 sin anomalias evidentes en la linea 2.3).
- Uso de prompts negativos (el autor sugiere "中文字幕") y bypass del nodo NAG por errores en linea.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni audio mas alla del lip-sync.

## Casos de uso

- Generacion de video con interpolacion entre primer y ultimo fotograma: el grafo de 79 nodos permite fijar dos imagenes clave y generar la transicion intermedia con el UNET de 22B, util para animaciones de producto o transiciones de montaje.
- Control de movimiento en video generado: el grafo IC-LoRA Union de 44 nodos sirve para guiar la generacion con un video de control, manteniendo al sujeto estable y con huecos de fotograma pequenos, adecuado para planos de personaje.
- Sincronizacion labial para avatares: el grafo de 106 nodos con LTX 2 destilado y audio de 121 fotogramas se puede usar para generar un humano digital hablando a partir de una imagen y una pista de audio.
- Prototipado de pipelines de video en ComfyUI: los grafos JSON sirven como plantilla reproducible con parametros de sampler, CFG y latentes ya ajustados, lo que acelera la puesta en marcha en un estudio pequeno.
- Experimentacion con cuantizacion GGUF: la variante `LTX-2.3-distilled-Q4_K_S.gguf` permite probar el pipeline en hardware mas modesto antes de escalar a fp8 o bf16.
- Generacion de material para redes con fps ajustable: las notas sobre 24 y 36 fps permiten adaptar la salida a formatos de publicacion sin reentrenar nada.
- Integracion en flujos de postproduccion: al ser grafos de ComfyUI, se pueden encadenar con nodos de upscaling (`ltx-2-spatial-upscaler-x2-1.0`) y otros pasos de mejora antes de exportar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los grafos usan UNET de 22B en fp8 scaled y variantes GGUF Q4_K_S, lo que sugiere que la version cuantizada reduce requisitos frente a fp8/bf16, pero no se dan cifras.
- GPU recomendadas: no disponibles. Por el tamano de los UNET (19B-22B) y los latentes (hasta 960x544x121), se intuye necesidad de GPU de gama alta, pero no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; la variante GGUF Q4_K_S es la opcion mas plausible para ello, sin datos de VRAM.
- Opciones de despliegue: ComfyUI (los grafos son de ComfyUI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros checkpoints; es una coleccion de workflows para LTX 2 y LTX 2.3. No se aportan datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo (tamano 0.0 GB); solo README y grafos JSON. Los pesos referenciados deben obtenerse por separado.
- La licencia es "other", sin texto de licencia incluido en la informacion; no se puede confirmar el uso comercial.
- Idioma declarado: solo ingles, aunque los grafos y notas incluyen texto en chino.
- El nodo NAG esta desactivado en el grafo publicado porque da error en linea; reproducirlo tal cual puede fallar en ese punto.
- El autor advierte que para humanos digitales conviene usar el grafo de LTX 2, no el de 2.3, lo que indica limitaciones de la version 2.3 en ese caso.
- Los enlaces a RunningHub llevan codigo de invitacion del autor y el README incluye enlaces de afiliado (88API); conviene tratarlos como promocionales.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al no ser un modelo de lenguaje, pero los modelos de video subyacentes pueden generar artefactos y contenido no fiel.
- Los resultados dependen de la version de ComfyUI, de los nodos personalizados y de la disponibilidad de los checkpoints referenciados, que pueden cambiar o desaparecer.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-203-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=Pb6oDvvj-VQ
- Video en Bilibili: https://www.bilibili.com/video/BV186wEzRENT
- RunningHub (grafo 1): https://www.runninghub.ai/post/2032460701406601217/?inviteCode=rh-v1111
- RunningHub (grafo 2): https://www.runninghub.ai/post/2072999198418837504?inviteCode=rh-v1111
- RunningHub (grafo 3): https://www.runninghub.ai/post/2072999262029651968?inviteCode=rh-v1111
- Civitai (LTX 2.3 multi-imagen): https://civitai.com/models/3066047
- Civitai (LTX 2 destilado lip-sync): https://civitai.com/models/3066049
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-203-comfyui-workflows
- Recursos LTX en Quark: https://pan.quark.cn/s/211fdd2355a7
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
