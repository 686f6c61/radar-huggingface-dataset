# AI-KSK/ksk-video-194-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-194-comfyui-workflows` no es un modelo de inteligencia artificial, sino un repositorio de flujos de trabajo (grafos JSON) para ComfyUI publicados como material complementario del episodio 194 de la serie AI-KSK. El repositorio reúne 19 archivos de flujo de trabajo, de los cuales se han analizado 109 nodos en 3 grafos, además de 6 imágenes de portada que son fotogramas reales de las ejecuciones registradas.

Los grafos están construidos sobre los modelos de imagen y edición de imagen Qwen-Image, con variantes de terceros como `anima-preview.safetensors` y adaptadores LoRA que se pueden intercambiar sin recablear el grafo (5 nodos cargadores de LoRA). El objetivo declarado es acelerar la generación (20 pasos, 2x de velocidad según el título original) y facilitar pruebas masivas de estilos de artistas.

Su relevancia es práctica: ofrece configuraciones que el autor ejecutó realmente, con los ajustes incómodos intactos, y documenta fallos y peculiaridades (resolución de pesos por nombre exacto de archivo, apilamiento de LoRA, archivos JSON que no son grafos). La licencia del repositorio es Apache-2.0, pero los pesos referenciados son de terceros y no se redistribuyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de flujos de trabajo ComfyUI sobre modelos Qwen-Image; no es un modelo entrenado) |
| Parámetros totales | No disponible (no es un modelo; los pesos referenciados son de terceros) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés y chino (según etiquetas de la model card) |
| Licencia | Apache-2.0 (contenido del repositorio); los modelos referenciados tienen sus propias condiciones |
| Formato de pesos | No distribuidos; los grafos referencian `anima-preview.safetensors`, `animaPreviewRdbt.4bB9.safetensors`, `qwen_3_06b_base.safetensors` y `qwen_image_vae.safetensors` |

## Arquitectura y entrenamiento

No es un modelo entrenado: el repositorio contiene grafos de nodos de ComfyUI. Los 3 grafos analizados suman 109 nodos, con una composición dominada por `VAEDecode` (×21), `KSamplerAdvanced` (×11), `CLIPTextEncode` (×10), `ImageConcanate` (×7), `SaveAnimatedWEBP` (×6) y `VAELoader` (×5). Incluye 5 nodos cargadores de LoRA para intercambiar adaptadores sin modificar el cableado.

Los grafos se apoyan en Qwen-Image y Qwen-Image-Edit, modelos de terceros sobre los que AI-KSK no reclama autoría ni redistribuye pesos. El repositorio aporta el cableado, los ajustes y el registro de lo que falló. Los grafos identificados son `Anima加速对比测试.json` (76 nodos), `Anima加速文生图.json` (14 nodos) y `PromptLine+Anima 艺术家批量风格测试.json` (19 nodos); los 16 JSON restantes son variantes o utilidades (los archivos `merge_segments*.json` son utilidades de segmentos de subtítulos, no grafos de ComfyUI). No hay datos de entrenamiento ni de RLHF porque no se entrena ningún modelo.

## Capacidades

- Generación de texto a imagen (PNG) a partir de prompts de texto mediante grafos ComfyUI.
- Edición de imagen usando los modelos Qwen-Image-Edit referenciados.
- Pruebas de estilos de artistas en lote con carga de prompts por líneas (`PromptLine`).
- Intercambio de adaptadores LoRA sin recablear el grafo (5 nodos cargadores).
- Comparación de configuraciones de aceleración (el grafo de comparación de 76 nodos).
- Exportación de secuencias animadas en formato WEBP animado (`SaveAnimatedWEBP`, ×6).
- Idiomas de prompt: inglés y chino.
- No dispone de capacidades de razonamiento, tool calling, agentes, audio ni visión más allá del módulo de edición de imagen.

## Casos de uso

- Pruebas de estilos de artistas en lote: usar `PromptLine+Anima 艺术家批量风格测试.json` para lanzar un prompt por línea y comparar variaciones de estilo con un LoRA cargado a la vez.
- Generación de imagen rápida: emplear `Anima加速文生图.json` (14 nodos) como flujo mínimo para text-to-image con menor latencia.
- Comparativa de aceleración: ejecutar `Anima加速对比测试.json` para medir la diferencia entre configuraciones de muestreador y pasos, revisando los nodos de vista previa intermedios antes de renderizar completo.
- Iteración sobre LoRA: intercambiar adaptadores mediante los 5 nodos cargadores sin tocar el resto del cableado, útil para explorar estilos uno por uno.
- Recuperación de ejecuciones fallidas: reejecutar solo la etapa que falla, ya que los grafos están encadenados y re-renderizar todo oculta la etapa rota.
- Integración en entornos ComfyUI existentes: importar los grafos como punto de partida y apuntar los cargadores a los pesos locales disponibles, manteniendo emparejados los pares HIGH/LOW.
- Registro de resultados visuales: usar las 6 imágenes de portada como referencia de los fotogramas producidos en la ejecución registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara que no publica ningún benchmark de tiempo de pared; el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible (no hay mediciones publicadas; depende de los modelos Qwen-Image y variantes de terceros referenciados).
- GPU recomendadas: no disponible en el repositorio; no se especifican modelos de GPU.
- Cabe en GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: ComfyUI (compilación reciente) con la extensión ComfyUI-Easy-Use; también hay copias ejecutables alojadas en RunningHub.
- Latencia y throughput: no disponibles; el autor indica explícitamente que cualquier cifra sin GPU, resolución, pasos y offload carecería de sentido.

## Comparativa con modelos similares

| Repositorio | Tipo | Licencia | Disponibilidad | Diferencias clave |
|---|---|---|---|---|
| AI-KSK/ksk-video-194-comfyui-workflows | Flujos ComfyUI + notas | Apache-2.0 (contenido) | Hugging Face, ModelScope, Civitai, RunningHub | 19 grafos, 109 nodos analizados, pesos de terceros no redistribuidos |
| Flujos oficiales de ComfyUI | Grafos de ejemplo | No disponible | Repositorio de ComfyUI | No disponibles datos detallados para comparar |
| Otras publicaciones de civitai (modelo 3066032/3066034/3066037) | Espejos de estos mismos grafos | Apache-2.0 | Civitai | Son copias de los mismos grafos, no variantes |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto: si los archivos locales se renombran o se colocan en otra subcarpeta, los cargadores fallan (de forma silenciosa o con error según el nodo).
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo a la vez.
- Los archivos `merge_segments*.json` son utilidades de segmentos de subtítulos, no grafos de ComfyUI: cargarlos produce un lienzo vacío.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en una compilación de ComfyUI puede fallar en otra sin cambios en el JSON.
- No se redistribuyen los pesos: los modelos referenciados (Qwen-Image, variantes Anima) tienen sus propias condiciones de licencia, ajenas al Apache-2.0 del repositorio.
- No hay benchmarks de rendimiento ni datos de contexto, cuantización o parámetros porque no es un modelo entrenado.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; no es un componente técnico del flujo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-194-comfyui-workflows
- Recorrido en vídeo (Bilibili, chino): https://www.bilibili.com/video/BV15dPezmEaz/
- Recorrido en vídeo (YouTube): https://www.youtube.com/watch?v=wdpemAhTCyM
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072999218178203648?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999218639577088?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999219423911936?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Civitai · Anima加速文生图: https://civitai.com/models/3066032
- Civitai · PromptLine+Anima 艺术家批量风格测试: https://civitai.com/models/3066034
- Civitai · Anima加速对比测试: https://civitai.com/models/3066037
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-194-comfyui-workflows
