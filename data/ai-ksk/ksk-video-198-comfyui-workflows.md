# AI-KSK/ksk-video-198-comfyui-workflows

## Resumen

AI-KSK/ksk-video-198-comfyui-workflows no es un modelo de IA, sino un repositorio de grafos de ComfyUI (7 archivos JSON, 269 nodos en total) publicados como parte del episodio 198 de la serie AI-KSK. Los flujos implementan generación de vídeo con audio y sincronización labial (lip sync) sobre el stack LTX-2, de terceros, con un encoder de texto Gemma-3 y variantes de 22B en cuantización Q4_K_S GGUF y fp8.

El valor del repositorio está en el cableado, los ajustes y la documentación de fallos: 17 nodos `LoraLoaderModelOnly`, 12 `SamplerCustomAdvanced`, 10 `LTXVImgToVideoConditionOnly`, y una etapa dedicada de upscale/restore y repintado enmascarado. No redistribuye pesos ni reclama autoría sobre los modelos base; todo el contenido propio (grafos y notas) se publica bajo Apache-2.0.

Es relevante porque documenta una ruta concreta ("三阶段采样": tres etapas de muestreo con imagen y audio como entrada) para mejorar la tasa de éxito del lip sync, la nitidez y la consistencia, con la configuración exacta que se ejecutó y los problemas conocidos explícitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos ComfyUI sobre el stack LTX-2 (transformer de vídeo LTX-2.3 22B + encoder de texto Gemma-3 12B) |
| Parametros totales | No disponible como modelo propio; los pesos referenciados incluyen LTX-2.3 22B y Gemma-3 12B (terceros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos referenciados en bf16, fp8 (e4m3fn) y GGUF Q4_K_S |
| Idiomas soportados | en, zh (según etiquetas del repositorio) |
| Licencia | Apache-2.0 para los grafos y notas; los pesos de terceros se rigen por sus propios términos |
| Formato de pesos | Grafos JSON de ComfyUI; pesos referenciados en safetensors y GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura propia. Los grafos se construyen sobre LTX-2, el stack de vídeo de 19B/22B con encoder de texto Gemma-3, y combinan nodos nativos de ComfyUI para LTX-2 con nodos de terceros (VideoHelperSuite, KJNodes). La composición de nodos de los grafos analizados es: `LoraLoaderModelOnly` ×17, `CLIPTextEncode` ×14, `LTXVSeparateAVLatent` ×12, `RandomNoise` ×12, `SamplerCustomAdvanced` ×12 y `LTXVImgToVideoConditionOnly` ×10.

Los flujos cubren rutas de imagen a vídeo y de texto a vídeo, en variantes de una etapa ("单阶段") y de dos etapas con destilación y ampliación ("蒸馏二阶段放大"), más una ruta recomendada de texto a vídeo en una etapa no acelerada seguida de ampliación en segunda etapa. Se referencian pesos concretos por nombre de archivo: `LTX-2-Image2Vid-Adapter.safetensors`, `LTX23_audio_vae_bf16.safetensors`, `LTX23_video_vae_bf16.safetensors`, `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `ltx-2-3-22b-dev-Q4_K_S.gguf`, `ltx-2.3-22b-dev_transformer_fp8.safetensors`, `ltx-2.3-22b-distilled-lora-384.safetensors`, `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` y `ltx-2.3_text_projection_bf16.safetensors`. No se documentan datos de entrenamiento, tokens, RLHF ni innovaciones de arquitectura propias.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) y de texto (text-to-video) mediante grafos de ComfyUI.
- Sincronización labial (lip sync) guiada por audio, con tres etapas de muestreo según el título original del episodio.
- Etapa dedicada de ampliación y restauración (upscale/restore) con `ltx-2.3-spatial-upscaler-x2-1.0.safetensors`.
- Repintado enmascarado (masked repaint) para corregir regiones concretas.
- Carga de adaptadores LoRA sin recablear el grafo (17 nodos `LoraLoaderModelOnly`).
- Ensamblaje de salida a MP4 mediante `VHS_VideoCombine` (VideoHelperSuite).
- Entradas: una o varias imágenes fijas, prompts de texto y audio; salidas: vídeo MP4.
- Idiomas de prompt: inglés y chino según las etiquetas del repositorio.

## Casos de uso

- Vídeo con personaje hablante a partir de una foto y una pista de audio: los grafos de imagen a vídeo con tres etapas de muestreo están diseñados para producir lip sync a partir de una imagen fija y audio, lo que sirve para avatares y presentadores virtuales.
- Publicación de contenido corto en redes: la ruta recomendada "图生视频单阶段最优" (32 nodos) reduce el coste de render manteniendo una sola etapa, adecuada para iterar rápido sobre clips breves.
- Restauración y ampliación de clips generados: la ruta de dos etapas con destilación y `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` permite reescalar y limpiar un render previo sin regenerar desde cero.
- Corrección localizada de artefactos: el repintado enmascarado permite rehacer solo una región del fotograma o del clip en lugar de repetir todo el render.
- Automatización por lotes en ComfyUI: al ser grafos JSON exportados con el layout original, se pueden encolar en un servidor ComfyUI y reproducir con una semilla fija para obtener resultados consistentes.
- Evaluación comparativa de rutas de muestreo: los siete grafos (una etapa frente a dos etapas, con y sin destilación) permiten medir en la misma máquina qué configuración da mejor relación calidad/tiempo.
- Integración en pipelines de producción de vídeo: la salida MP4 vía VideoHelperSuite encaja en un pipeline posterior de montaje o codificación sin conversiones intermedias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj ("No wall-clock benchmark is published with this repository") y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los pesos referenciados incluyen un transformer LTX-2.3 de 22B en fp8 y en GGUF Q4_K_S, además de Gemma-3 12B en fp8, lo que implica requisitos altos; la model card no da cifras.
- GPU recomendadas: no disponible en la información proporcionada; la model card solo señala que el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.
- GPU de consumo: la existencia de una variante GGUF Q4_K_S (`ltx-2-3-22b-dev-Q4_K_S.gguf`) sugiere soporte para cuantización de baja precisión, pero no se confirma qué tarjetas concretas pueden ejecutarlo.
- Despliegue: ComfyUI (build reciente), ComfyUI-VideoHelperSuite, nodos nativos LTX-2 de ComfyUI y ComfyUI-KJNodes. También hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con benchmarks comparables; las alternativas serían otros conjuntos de grafos de ComfyUI para LTX-2 u otros stacks de vídeo, y no se aportan datos de rendimiento para comparar.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan, en silencio o con error según el nodo. Es la causa más común de fallo según la model card.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambios en el JSON.
- No se redistribuyen los pesos: hay que obtener LTX-2.3, Gemma-3 y los LoRA por separado y bajo sus propios términos de licencia, que pueden restringir el uso comercial.
- No hay benchmarks publicados, por lo que no se puede estimar rendimiento ni calidad de forma objetiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Los grafos están documentados en chino e inglés; los nombres de archivo y las notas están en chino en su mayoría.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-198-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV18NNuzqEix/
- Tutorial en YouTube: https://www.youtube.com/watch?v=GTuHi9KdNg0
- Tutorial en YouTube: https://www.youtube.com/watch?v=m5Mg3OHFPHg
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999207721803776?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999208971706368?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999209751846912?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999210192248832?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999210750091264?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999211182104576?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/211fdd2355a7
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-198-comfyui-workflows
- Civitai (flujo recomendado de imagen a vídeo, destilado): https://civitai.com/models/3066038
- Civitai (flujo de imagen a vídeo, doble vía): https://civitai.com/models/3066039
- Civitai (flujo recomendado de imagen a vídeo): https://civitai.com/models/3066040
- Civitai (flujo recomendado de texto a vídeo, una etapa + ampliación): https://civitai.com/models/3066041
- Civitai (flujo de imagen a vídeo, destilado en dos etapas): https://civitai.com/models/3066042
- Civitai (flujo de texto a vídeo, doble vía): https://civitai.com/models/3066043
