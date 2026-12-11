# AI-KSK/ksk-video-217-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-217-comfyui-workflows` no es un modelo de lenguaje en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como material complementario de un episodio de video tutorial. El repositorio recoge las notas y los grafos JSON de tres pipelines de edicion y generacion de video e imagen: un repintado local guiado por referencia con LTX 2.3 (R2V), un pseudo character swap basado en IC-LoRA que preserva el lip-sync, y una sustitucion de imagen fija con mascara usando Qwen Image Edit 2511.

El interes practico del repo es que documenta la composicion exacta de nodos, checkpoints, LoRAs y parametros de muestreo de cada grafo, lo que resulta util para reproducir los resultados o adaptarlos a otros proyectos. Los modelos subyacentes son LTX 2.3 (un transformer de video de 22B en variante destilada) y Qwen Image Edit 2511, ambos ejecutados en cuantizacion fp8 dentro de ComfyUI.

Conviene subrayar que el propio autor describe el LoRA de repintado R2V como "basicamente funcional" y no terminado, con solo 3.000 pasos de entrenamiento, y que el pseudo swap carece de mascara y solo aplica guia global. El repositorio pesa 0.0 GB, no tiene descargas ni likes en el momento de la consulta, y su licencia es "other" sin terminos detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: workflows de ComfyUI sobre LTX 2.3 (transformer de video, 22B, variante destilada) y Qwen Image Edit 2511 |
| Parametros totales | 22B en el UNET LTX 2.3 (`ltx-2.3-22b-distilled_transformer_only_fp8_input_scaled_v3`); parametros de Qwen 2511 no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a workflows de difusion; latente de video 960x544x121 en el grafo de pseudo swap) |
| Tipos de cuantizacion | fp8 (e4m3fn y fp8mixed) en los checkpoints y en el text encoder Gemma 3 12B; bf16 en VAE y text projection |
| Idiomas soportados | en |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | JSON de workflows de ComfyUI; los pesos referenciados son checkpoints y LoRAs (safetensors) cargados externamente |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: agrupa tres grafos de ComfyUI que orquestan modelos de terceros. El primer grafo (208 nodos) usa el UNET `ltx-2.3-22b-distilled_transformer_only_fp8_input_scaled_v3` junto con un LoRA VBVR y el LoRA `ltx23_inpaint_masked_r2v_rank32_v1_3000steps` a fuerza 1.0 para repintado local guiado por referencia. El segundo (98 nodos) parte del checkpoint `ltx-2.3-distilled` y combina un LoRA distil-384 a 0.7, Reasoning_V1 a 1.0 y un ic-lora motion-track-control a 1.0, con latente de 960x544x121, para un pseudo character swap sin mascara. El tercero (57 nodos) emplea `qwen_image_edit_2511_fp8mixed` con un LoRA Lightning de 4 pasos y un KSampler configurado a 4 pasos, CFG 1, sampler euler y scheduler sgm_uniform.

Los tres grafos comparten un doble CLIP compuesto por `gemma_3_12B_it_fp8_e4m3fn` y `ltx-2.3_text_projection_bf16` (ltxv), el VAE `LTX23_video_vae_bf16` y el upscaler `ltx-2.3-spatial-upscaler-x2-1.1`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que son modelos preentrenados de terceros reutilizados mediante LoRAs.

## Capacidades

- Repintado local de video guiado por referencia (R2V) con mascara: permite sustituir una region concreta de un clip manteniendo el resto intacto.
- Pseudo character swap sobre video con preservacion del lip-sync mediante IC-LoRA de control de movimiento.
- Edicion de imagen fija con mascara y sustitucion de personaje usando Qwen Image Edit 2511 en 4 pasos.
- Conservacion del audio codificado a traves del nodo `Set Latent Noise Mask`, incluso despues del upscale espacial x2.
- Upscaling espacial integrado mediante `ltx-2.3-spatial-upscaler-x2-1.1`.
- Flujo de dos pasadas de render (una tercera degrada la salida, segun el autor).
- Convencion especifica del LoRA R2V: la region a reemplazar debe pintarse como bloques rosas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue mas alla del ingles.

## Casos de uso

- Repintado de producto en video comercial: sustituir un objeto o logotipo en un plano concreto usando el grafo R2V y la mascara de la region pintada en rosa, manteniendo el resto del metraje y el audio original intactos.
- Prototipado de doblaje con cambio de personaje: el pseudo swap con IC-LoRA conserva el lip-sync, lo que permite sustituir al interprete en un clip hablado sin rehacer la sincronizacion labial.
- Postproduccion de bajo presupuesto: el flujo de Qwen 2511 en 4 pasos con CFG 1 reduce el coste computacional de la sustitucion de personaje en imagen fija, adecuado para storyboards o keyframes.
- Iteracion rapida de conceptos: los grafos documentados permiten a un artista reproducir exactamente la configuracion del tutorial y modificarla (fuerza de LoRA, pasos, resolucion) para explorar variantes.
- Restauracion o correccion de metraje: el repintado local sirve para eliminar elementos no deseados en una region delimitada de un clip sin regenerar el plano completo.
- Material docente y formacion: el repositorio funciona como referencia reproducible de composicion de nodos, modelos compartidos y parametros de muestreo para cursos de generacion de video con ComfyUI.
- Integracion en pipelines de produccion creativa: al ser grafos JSON exportables, pueden versionarse y encadenarse con otros nodos de ComfyUI en un estudio pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el uso de fp8 en un UNET de 22B y de un text encoder Gemma 3 12B sugiere requisitos elevados, pero no se detallan cifras.
- GPU recomendadas: no disponible. Por el tamano de los modelos implicados (22B en fp8), es razonable esperar GPUs de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM, aunque el autor no lo especifica.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ComfyUI como entorno principal; los grafos se ejecutan como workflows JSON. Tambien se ofrecen espejos en RunningHub y ModelScope para ejecucion en la nube.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable directamente con otros; agrupa workflows sobre LTX 2.3 y Qwen Image Edit 2511, y no se proporcionan datos de rendimiento ni alternativas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- El LoRA de repintado R2V esta a 3.000 pasos de entrenamiento y el autor lo describe como "basicamente funcional", no terminado; la calidad puede ser irregular.
- El pseudo character swap no usa mascara, por lo que solo aplica guia global y no permite control fino por region.
- Una tercera pasada de render degrada la salida; el flujo esta disenado para exactamente dos pasadas.
- El LoRA R2V exige pintar la region a reemplazar como bloques rosas por convencion del dataset de entrenamiento; ignorarlo produce resultados incorrectos.
- La licencia es "other" y no se detallan los terminos, por lo que el uso comercial no esta claro y requiere contactar con el autor o revisar los terminos de los modelos subyacentes (LTX 2.3 y Qwen Image Edit 2511), que tienen sus propias licencias.
- Solo se declara soporte de ingles en los metadatos del repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- La model card incluye enlaces de afiliado (88API, RunningHub) y promociones; conviene tratarlos como contenido comercial y no como recomendacion tecnica.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad objetivas.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-217-comfyui-workflows
- Video en YouTube: https://www.youtube.com/watch?v=W739JfP4RCI
- Video en Bilibili: https://www.bilibili.com/video/BV1QrDzBsELY
- Workflow R2V en RunningHub: https://www.runninghub.ai/post/2072999143364403200?inviteCode=rh-v1111
- Workflow pseudo character swap en RunningHub: https://www.runninghub.ai/post/2072999144614305792?inviteCode=rh-v1111
- Workflow Qwen 2511 en RunningHub: https://www.runninghub.ai/post/2072999142835920896?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-217-comfyui-workflows
- Recursos del creador en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
