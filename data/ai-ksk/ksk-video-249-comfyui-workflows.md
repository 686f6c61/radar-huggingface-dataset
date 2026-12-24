# AI-KSK/ksk-video-249-comfyui-workflows

## Resumen

AI-KSK/ksk-video-249-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 249 de la serie AI-KSK. Contiene dos grafos: uno para generar música, BGM y efectos de sonido (SFX) con Stable Audio 3, y otro para animación de vídeo audio-reactiva con LTX-2.3, donde el audio actúa como única señal de control. El repositorio incluye 2 archivos JSON de workflow (137 nodos en total) y 6 imágenes de portada extraídas de la ejecución real.

El interés de este repositorio radica en que documenta el cableado, los ajustes y los fallos reales de dos pipelines generativos de audio y vídeo sobre ComfyUI, usando pesos de terceros que no se redistribuyen. Los grafos se apoyan en el stack de vídeo LTX-2 (19B según la model card, con encoder de texto Gemma-3) y en Stable Audio 3 para la parte sonora. No hay entrenamiento propio ni pesos nuevos: el valor está en la configuración reproducible y en la lista exacta de modelos referenciados por nombre de archivo.

Es relevante ahora porque los pipelines audio-reactivos con modelos de vídeo grandes (LTX-2.3, 22B en algunas variantes de los LoRA listados) están ganando tracción para producción de vídeo corto y sincronización labial, y estos workflows muestran una implementación concreta con nodos nativos de ComfyUI más extensiones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI. Los grafos usan LTX-2 (vídeo, ~19B-22B según variante) con encoder Gemma-3, y Stable Audio 3 (audio) |
| Parametros totales | No disponible (depende de los modelos de terceros referenciados: LTX-2.3 22B en algunas variantes, Gemma-3 4B/12B, Stable Audio 3 medium) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos bf16, fp16 y fp8_e4m3fn) |
| Idiomas soportados | Inglés (según etiqueta `language: [en]`) |
| Licencia | `other` para el repositorio; el contenido propio (grafos y notas) es Apache-2.0 según la model card; los pesos de terceros tienen sus propias condiciones |
| Formato de pesos | JSON de workflow ComfyUI; los modelos referenciados son safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Los dos grafos de ComfyUI orquestan modelos de terceros: LTX-2.3 (stack de vídeo con encoder de texto Gemma-3) para la parte de animación audio-reactiva, y Stable Audio 3 (variante medium base) para la generación de música, BGM y SFX. La composición de nodos de los grafos parseados incluye 8 `LoraLoaderModelOnly`, 5 `ManualSigmas`, 5 `CLIPTextEncode`, 4 `KSamplerSelect`, 4 `RandomNoise` y 4 `CFGGuider`, entre otros.

Los grafos referencian 17 archivos de pesos por nombre exacto, incluyendo LoRA de LTX-2.3 (audio-reactivo, motion-track, transición, eliminación de subtítulos y marcas de agua, upscaler espacial x2), el modelo base `ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`, el modelo de audio `stable_audio_3_medium_base.safetensors`, el separador `MelBandRoformer_fp16.safetensors` y los encoders `gemma3-4b-it.safetensors`, `gemma_3_12B_it_fp8_e4m3fn.safetensors` y `t5gemma_b_b_ul2.safetensors`. Los grafos resuelven estos archivos por nombre exacto, de modo que renombrarlos o moverlos de carpeta rompe los loaders.

## Capacidades

- Generación de música, BGM y efectos de sonido (SFX) mediante Stable Audio 3 dentro de ComfyUI.
- Animación de vídeo audio-reactiva: el audio actúa como única señal de control para el movimiento.
- Sincronización labial guiada por audio.
- Etapa dedicada de upscale y restauración de vídeo.
- Repintado enmascarado (masked repaint) sobre regiones del vídeo.
- Exportación de audio.
- Carga de hasta 8 LoRA sin recablear el grafo, para intercambiar adaptadores de estilo o movimiento.
- Entradas: una o más imágenes fijas, una pista de audio y prompts de texto.
- Salidas: archivos de audio y vídeo generados según el grafo.

## Casos de uso

- Producción de vídeo corto audio-reactivo: usar el grafo de 113 nodos con una imagen fija y una pista de audio para generar animación donde el audio controla el movimiento, adecuado para clips musicales o contenido para redes sociales.
- Generación de BGM y SFX para vídeo: el grafo de 24 nodos con Stable Audio 3 produce música de fondo y efectos sonoros que después pueden alimentar el grafo de vídeo audio-reactivo en un pipeline encadenado.
- Sincronización labial para doblaje o presentaciones: el grafo incluye lip sync guiado por audio, útil para animar personajes con una locución dada.
- Restauración y mejora de vídeo generado: la etapa de upscale/restore y el LoRA `LTX2.3_Crisp_Enhance` permiten mejorar resolución y nitidez de clips producidos con LTX-2.3.
- Eliminación de artefactos en material generado: los LoRA `ltx2.3-ic-subtitles-remove-general-lora` y `ltx2.3-ic-watermark-remove-general-lora` permiten limpiar subtítulos y marcas de agua sobre vídeo existente.
- Control de movimiento y transiciones: el LoRA de motion-track y el LoRA de transición permiten dirigir el movimiento de cámara o encadenar planos dentro del mismo pipeline.
- Reproducción de experimentos: el repositorio conserva los grafos tal como se ejecutaron, con los ajustes originales, lo que permite reproducir una ejecución concreta fijando la semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- No se publican requisitos de VRAM ni tiempos de ejecución medidos en el repositorio.
- Los pesos referenciados incluyen un modelo base LTX-2.3 de 22B (`ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`), un encoder Gemma-3 de 12B en fp8 y otro de 4B, y Stable Audio 3 medium, por lo que la VRAM necesaria es alta; no se especifica una cifra concreta.
- No se indica si cabe en GPU de consumo; con modelos de 22B en bf16 no es esperable que quepa en GPUs de consumo sin cuantización u offload, pero el repositorio no lo confirma.
- Opciones de despliegue: ComfyUI (build reciente) con nodos nativos de LTX-2 y las extensiones ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy, ComfyUI-LayerStyle y ComfyMath/JSON extract nodes.
- Existen copias ejecutables en RunningHub (tres enlaces en la model card) para ejecutar los grafos sin montar el entorno local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos de la misma categoría, sino un conjunto de workflows sobre modelos de terceros.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; renombrar o mover los archivos rompe los loaders, de forma silenciosa o ruidosa según el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos de terceros y no reclama autoría sobre ellos; cada modelo referenciado tiene sus propias condiciones de licencia, que hay que revisar antes de uso comercial.
- La licencia del repositorio es `other`; el contenido propio (grafos y notas) es Apache-2.0 según la model card.
- El idioma declarado es inglés; no se documenta soporte multilingüe.
- No hay benchmarks ni métricas de rendimiento publicadas; cualquier cifra de latencia o calidad sería no verificable.
- Los grafos se conservan tal como se ejecutaron, con ajustes no depurados, lo que puede dificultar su mantenimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-249-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1gLGo6kEbF/
- Tutorial en YouTube: https://www.youtube.com/watch?v=437DDTcszfs
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2058938733910650882?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2058938930971635714?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998936228700160?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-249-comfyui-workflows
- Espejo en Civitai (workflow LTX2.3 audio-reactivo): https://civitai.com/models/3066105
- Espejo en Civitai (workflow Stable Audio 3): https://civitai.com/models/3066106
