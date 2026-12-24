# AI-KSK/ksk-video-160-comfyui-workflows

## Resumen

AI-KSK/ksk-video-160-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados por el autor AI-KSK como parte de la serie "Episode 160". El repositorio contiene 17 ficheros JSON de grafos de ComfyUI, 3 de los cuales fueron analizados nodo a nodo (1168 nodos en total), junto con 4 imagenes de portada extraidas de la ejecucion real. El objetivo es documentar una comparativa practica de generacion de imagen entre varios modelos de terceros: Qwen-Image (incluida Qwen-Image-Edit y la variante 2512), Z-Image Turbo (modelo de imagen de 8 pasos), la familia FLUX (Flux 2, Flux 2 Klein 4B y 9B) y modelos auxiliares como Mistral 3 Small y Qwen 2.5 VL 7B.

El repositorio no entrena ni redistribuye pesos: aporta el cableado de nodos, los ajustes concretos y el registro de lo que fallo en cada prueba. Es relevante para desarrolladores que quieran reproducir comparativas de generacion de imagen con ComfyUI sin partir de cero, aunque su valor depende de disponer localmente de los ficheros de pesos exactos que referencian los grafos.

El tamano del repositorio es de 0.0 GB (no incluye pesos) y la licencia del contenido propio (grafos y notas) es Apache-2.0. No hay pipeline declarado ni idiomas definidos en metadatos, aunque la model card etiqueta el contenido como ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos de ComfyUI que orquestan modelos de imagen de terceros (Qwen-Image, Z-Image Turbo, FLUX) |
| Parametros totales | No disponible (los modelos referenciados van desde 4B hasta 9B segun nombre de fichero, pero no se especifican parametros por modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como dato del repo; los nombres de fichero referenciados incluyen variantes bf16, fp8mixed y fp8_scaled |
| Idiomas soportados | Ingles y chino (etiquetas de la model card); no hay campo `language` en metadatos de Hugging Face |
| Licencia | Apache-2.0 para el contenido del repositorio; los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No redistribuye pesos; los grafos referencian ficheros `.safetensors` por nombre exacto |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia. Los grafos de ComfyUI referencian modelos de imagen de terceros: Qwen-Image y Qwen-Image-Edit, Z-Image Turbo (descrito en la model card como modelo de imagen de 8 pasos) y la familia FLUX, incluyendo Flux 2, Flux 2 Klein 4B, Flux 2 Klein 9B y Flux 2 Klein Base 4B. Tambien aparecen modelos auxiliares como `mistral_3_small_flux2_fp8.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_3_4b.safetensors` y `qwen_3_8b_fp8mixed.safetensors`, presumiblemente usados como encoders de texto o modulos de vision-lenguaje dentro de los grafos.

La composicion de nodos de los grafos analizados incluye 1022 nodos de tipo no identificado (`?`), 13 `CLIPTextEncode`, 8 `VAELoader`, 8 `CLIPLoader`, 8 `UNETLoader` y 8 `String Literal`. Se incluyen 4 nodos de carga de LoRA, lo que permite intercambiar adaptadores sin recablear el grafo. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas de los modelos subyacentes, ya que el autor no los entreno ni los redistribuye.

## Capacidades

- Generacion de imagen a partir de texto e imagen (los grafos declaran entradas de una o mas imagenes fijas y prompts de texto, con salida en PNG).
- Edicion de imagen mediante Qwen-Image-Edit referenciado en los grafos.
- Comparativa lado a lado de varios modelos de imagen (Qwen-Image 2512, Flux 2, Z-Image Turbo, Flux 2 Klein 4B y 9B) en un mismo grafo de 146 nodos.
- Carga intercambiable de LoRA (4 nodos `LoraLoader` en los grafos analizados).
- Procesamiento de segmentos de subtitulos mediante ficheros JSON auxiliares (`source_segments_from_srt.json` y `source_segments_from_translation_source_text.json`, 511 nodos cada uno), aunque la model card advierte que no son grafos de ComfyUI.
- Reproduccion de ejecuciones concretas fijando la semilla (seed).
- Inspeccion de nodos intermedios de previsualizacion antes de lanzar un render largo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio como funcionalidades propias del repositorio.

## Casos de uso

- Comparativa de modelos de imagen en produccion: usar el grafo `2512 ／ Flux 2 ／ Z-Image ／ Klein对比测试.json` (146 nodos) para evaluar en una misma tuberia la calidad de Qwen-Image 2512, Flux 2, Z-Image Turbo y Flux 2 Klein 4B/9B sobre el mismo prompt, lo que permite decidir que modelo usar antes de integrarlo en un pipeline.
- Evaluacion de prompts de texto en imagen (lettering y tipografia): la model card menciona explicitamente la evaluacion de la rotulacion de carteles y del prompt de bordado a tamano completo, por lo que el grafo sirve para medir fidelidad de texto renderizado en imagen.
- Edicion de imagen con Qwen-Image-Edit: los grafos referencian Qwen-Image-Edit y permiten flujos de edicion de imagen fija con prompts de texto, util para retoque y modificacion controlada de imagenes existentes.
- Generacion rapida con Z-Image Turbo: al ser un modelo de 8 pasos, los grafos que lo referencian son adecuados para iteracion rapida con baja latencia en GPU consumer, antes de pasar a modelos mas costosos.
- Experimentacion con LoRA: los 4 nodos de carga de LoRA permiten probar adaptadores de estilo o de "movimiento" sin recablear el grafo, util para investigacion de estilos.
- Reproduccion de resultados de terceros: al fijar la semilla y usar los mismos ficheros de pesos, un desarrollador puede reproducir las imagenes de portada del repositorio (4 imagenes extraidas de la ejecucion real) y verificar los hallazgos del autor.
- Segmentacion de subtitulos en flujos de video: los dos grafos de 511 nodos (`source_segments_from_srt.json` y `source_segments_from_translation_source_text.json`) procesan segmentos de subtitulos, utiles en pipelines de video con texto sincronizado.
- Despliegue en plataforma gestionada: la model card enlaza dos copias ejecutables en RunningHub, por lo que se puede probar el flujo sin instalar ComfyUI ni descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj ("No wall-clock benchmark is published with this repository") y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible como dato del repositorio. Depende de los modelos referenciados, que van desde 4B hasta 9B segun nombre de fichero, y de la cuantizacion (bf16, fp8mixed, fp8_scaled).
- GPU recomendadas: no disponible. La model card solo indica que el rendimiento depende de la GPU.
- GPU consumer: no disponible de forma explicita; los grafos referencian variantes fp8 y modelos de 4B, lo que sugiere viabilidad en GPU consumer de gama alta, pero no se confirma en la informacion.
- Opciones de despliegue: ComfyUI (build reciente) con la extension ComfyUI-Easy-Use; tambien copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card rechaza dar numeros sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han publicado comparativas cuantitativas con otros repositorios de workflows. La unica comparativa interna es la del propio grafo entre Qwen-Image 2512, Flux 2, Z-Image y Flux 2 Klein, pero sin metricas numericas en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun la model card.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- `merge_segments*.json` son utilidades de segmentos de subtitulos, no grafos de ComfyUI; cargarlos produce un lienzo vacio.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados son de terceros bajo sus propios terminos, por lo que el uso comercial depende de la licencia de cada peso (no detallada en la informacion).
- La licencia Apache-2.0 cubre solo los grafos y notas de AI-KSK, no los modelos subyacentes.
- No hay benchmarks de rendimiento publicados, por lo que no se puede estimar latencia ni throughput sin medir en el hardware objetivo.
- La model card incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; no afecta a la funcionalidad del repositorio pero conviene tenerlo en cuenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-160-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1htrDBhEEX/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=9AAx3cGuBD8
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2012077264858521602?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999288399241216?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-160-comfyui-workflows
- Espejo en Civitai: https://civitai.com/models/3066024
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
