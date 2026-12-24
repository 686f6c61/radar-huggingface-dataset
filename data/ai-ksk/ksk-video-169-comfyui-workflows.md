# AI-KSK/ksk-video-169-comfyui-workflows

## Resumen

AI-KSK Episode 169 — ComfyUI workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el creador AI-KSK. El repositorio acompaña al episodio 169 de su serie de video tutoriales y contiene 17 archivos de workflow en JSON (tres de ellos grafos de ComfyUI documentados nodo a nodo, con 189 nodos en total) y 6 imágenes de portada extraídas de ejecuciones reales.

La aportación del repositorio es la configuración: los grafos encadenan modelos de terceros (Qwen-Image, Qwen-Image-Edit y Z-Image Turbo) para conseguir una renderización segmentada por niveles de ruido, donde la fase base fija la composición en ruido alto y la fase Turbo añade estilo y detalle en ruido bajo con CFG 1. Uno de los grafos emplea una ampliación de 1,5× con image-to-image a denoise 0,95, y otro grafo independiente de dos pasos usa Qwen 2512.

Es relevante para desarrolladores e investigadores de generación de imagen porque documenta una técnica concreta de segmentación por sigma con ajustes reales de ejecución (incluidos errores conocidos), y porque permite reproducir el pipeline sin redistribuir los pesos de los modelos base, que siguen siendo de terceros bajo sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows (grafos JSON para ComfyUI), no un modelo entrenado. Los grafos referencian Qwen-Image, Qwen-Image-Edit y Z-Image Turbo (modelos de imagen de terceros) |
| Parametros totales | No disponible (ninguno; los pesos se referencian por nombre de archivo y no se redistribuyen) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | Los grafos referencian archivos bf16 y fp8 (por ejemplo, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_2512_bf16.safetensors`) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | Apache-2.0 (contenido del repositorio); los pesos referenciados son de terceros bajo sus propios términos |
| Formato de pesos | safetensors (solo referencia; los pesos no se incluyen en el repo) |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el repositorio solo contiene grafos de ComfyUI y notas. Los grafos están construidos sobre Qwen-Image (y los modelos de edición Qwen-Image-Edit) y Z-Image (Z-Image Turbo, un modelo de imagen de 8 pasos). El autor indica explícitamente que no entrenó estos modelos, no redistribuye sus pesos y no reclama autoría sobre ellos; lo que aporta es el cableado, los ajustes y el registro de lo que falló.

Los grafos parseados nodo a nodo (3 de 17 archivos, 189 nodos) tienen esta composición: 129 nodos sin identificar, 6 `CLIPTextEncode`, 4 `SamplerCustomAdvanced`, 4 `VAEDecode`, 3 `UNETLoader`, 3 `DetailDaemonSamplerNode` y 1 nodo cargador de LoRA, que permite intercambiar adaptadores sin recablear el grafo. Los archivos documentados son `2512两步出图.json` (21 nodos), `Base+Turbo分段渲染.json` (39 nodos) y `workflows/source_segments_from_srt_sorted.json` (129 nodos). La técnica central es la renderización segmentada por ruido: la base establece la composición en ruido alto y el latente se pasa a Turbo en ruido bajo con CFG 1.

## Capacidades

- Generación de imagen a partir de texto (entradas: prompts de texto; salidas: PNG).
- Pipelines de dos etapas (Base a ruido alto y Turbo a ruido bajo con CFG 1) para separar composición y detalle.
- Ampliación de imagen de 1,5× combinada con image-to-image a denoise 0,95 en el ejemplo del caballero.
- Grafo independiente de dos pasos con Qwen 2512.
- Etapa dedicada de upscale/restore.
- Carga de LoRA mediante nodo dedicado, sin recablear el grafo.
- Tres grafos conservados tal cual se exportaron, con el diseño de nodos original.
- Registro de ejecuciones reales: las 6 imágenes del repositorio son fotogramas de la ejecución grabada, no imágenes de stock.

## Casos de uso

- Reproducción de la técnica de renderización segmentada por ruido: cargar `Base+Turbo分段渲染.json`, apuntar los loaders a los archivos HIGH/LOW emparejados y ejecutar una pasada para validar la composición antes de renderizar en detalle.
- Ampliación de imágenes generadas con restauración de detalle: usar la etapa de upscale de 1,5× con image-to-image a denoise 0,95 como paso posterior a la generación base.
- Generación rápida en dos pasos: emplear el grafo de 21 nodos con Qwen 2512 y el LoRA Turbo de dos pasos para obtener borradores de composición en un ciclo corto.
- Experimentación con LoRA: el nodo cargador dedicado permite probar adaptadores distintos sobre el mismo grafo sin cambiar la topología de nodos.
- Base para tutoriales y formación: los grafos, las notas y los vídeos de Bilibili y YouTube documentan el flujo completo, incluidos los ajustes que no funcionaron.
- Despliegue en plataforma gestionada: las cuatro copias en RunningHub permiten ejecutar los mismos grafos sin montar ComfyUI en local.
- Localización de fallos en pipelines encadenados: el procedimiento documentado recomienda re-ejecutar solo la etapa que falla, ya que relanzar todo oculta qué paso rompió.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publica ninguna medición de tiempo de pared: el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, y cualquier cifra sin esos parámetros sería engañosa.

## Requisitos de hardware

- No se publica estimación de VRAM en la información disponible; depende de los modelos referenciados (Qwen-Image 2512, Z-Image y Z-Image Turbo en bf16, además de Qwen 2.5 VL 7B en fp8 escalado y Qwen 3 4B) y de los ajustes de offload de ComfyUI.
- GPU recomendadas: no disponibles en la información proporcionada.
- No se indica si cabe en GPU de consumo; los grafos referencian versiones bf16 y fp8, y la documentación no incluye requisitos mínimos de VRAM.
- Opciones de despliegue: ComfyUI (compilación reciente) con las extensiones ComfyUI-KJNodes, Detail Daemon y ComfyUI-Easy-Use; también copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no publica benchmarks de tiempo por depender de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Repositorio de modelo base típico (no disponible) | Alternativa (no disponible) |
|---|---|---|---|
| Tipo | Workflows JSON de ComfyUI | Modelo de imagen | Pipeline de vídeo / imagen |
| Parámetros | No aplica (no contiene pesos) | No disponible | No disponible |
| Contexto | No aplica | No disponible | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible | No disponible |
| Licencia | Apache-2.0 (grafos); pesos de terceros | No disponible | No disponible |
| Disponibilidad | Hugging Face, ModelScope, Civitai, RunningHub | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos locales están renombrados o en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa según el nodo). Es la causa más común de fallo documentada.
- `merge_segments*.json` son utilidades de segmentación de subtítulos, no grafos de ComfyUI; cargarlas produce un lienzo vacío. Lo mismo aplica a los 14 archivos JSON restantes, que son variantes o utilidades.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una compilación puede fallar en otra sin cambios en el JSON.
- Los pesos referenciados son de terceros y se rigen por sus propios términos; el repositorio no los redistribuye ni reclama haberlos entrenado, por lo que el uso comercial exige revisar la licencia de cada modelo base.
- Riesgo de alucinación y sesgos: no disponibles; la información proporcionada no cubre comportamientos del modelo base.
- El repositorio no incluye pesos, por lo que no es autónomo: requiere descargar los ocho archivos de modelo listados.
- La model card incluye enlaces de afiliado (88API) y el autor declara que puede recibir comisión por compras elegibles; conviene tenerlo presente al seguir esos enlaces.
- Descargas y likes registrados en Hugging Face: 0 y 0 en la fecha de la consulta; el repositorio se creó el 2026-11-15 y se actualizó el 2026-12-15, con un tamaño de 0,0 GB.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-169-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-169-comfyui-workflows
- Civitai (workflow Z-Image Base + Turbo Split-Sigma): https://civitai.com/models/3061609
- Vídeo tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1DQ61B1Eix/
- Vídeo tutorial en YouTube: https://www.youtube.com/watch?v=Y6L5qkA8ZYs
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2017271994244403202?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2017532037657272322?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999268442742784?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999268891533312?inviteCode=rh-v1111
- Paquete en Quark: https://pan.quark.cn/s/7f51e959b863
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
