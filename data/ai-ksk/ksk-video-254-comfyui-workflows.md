# AI-KSK/ksk-video-254-comfyui-workflows

## Resumen

AI-KSK/ksk-video-254-comfyui-workflows no es un modelo de pesos, sino un repositorio de grafos de ComfyUI correspondiente al episodio 254 de la serie AI-KSK. Reúne tres workflows JSON (Anima DMDX de cuatro pasos, Anima Edit para edición de imagen y Anima HiresFix de reescalado 1,5x) que orquestan modelos de terceros como LTX-2 (pila de vídeo de 19B con encoder de texto Gemma-3) y Qwen-Image-Edit. Lo relevante ahora es que documenta una actualización de la familia Anima centrada en edición de imagen con LoRAs LLLite/AnimaEdit, un modelo estudiante DMDX de cuatro pasos, mezcla de artistas mediante cross-attention y un upscale latente de segundo orden.

El repositorio no distribuye pesos ni entrena modelos; su valor técnico está en el cableado de nodos, los ajustes de muestreo (sigmas manuales, selectores de sampler, guiadores CFG) y el registro de configuración que funcionó realmente en hardware real. Incluye 3 workflow files con 135 nodos en total y 7 imágenes de portada extraídas de la ejecución grabada. El tamaño del repositorio es de 0,0 GB, coherente con que solo contiene JSON e imágenes.

Al estar etiquetado como `comfyui`, `image-editing`, `dmdx`, `lora` y `artist-mixing`, es una referencia operativa para quien quiera reproducir pipelines de vídeo e imagen con LTX-2 y Qwen-Image sin partir de cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI JSON sobre grafos LTX-2 y Qwen-Image |
| Parámetros totales | No disponible (el repo no incluye pesos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica al repo; los modelos referenciados usan bf16, fp16, fp8 E4M3FN y LoRA de rango 32 |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | `other`: contenidos del repo bajo Apache-2.0 (AI-KSK); pesos de terceros bajo sus propios términos |
| Formato de pesos | JSON de workflow ComfyUI; los pesos referenciados son safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios. Los grafos se construyen sobre dos pilas de terceros: LTX-2, apilamiento de vídeo de 19B con encoder de texto Gemma-3, y Qwen-Image, en concreto las variantes Qwen-Image-Edit. La edición de imagen en Anima se implementa mediante LoRAs LLLite/AnimaEdit, y el modo rápido emplea un estudiante DMDX destilado a cuatro pasos.

La composición de nodos de los grafos analizados es: `LoraLoaderModelOnly` ×8, `CLIPTextEncode` ×7, `ManualSigmas` ×5, `KSamplerSelect` ×4, `RandomNoise` ×4 y `CFGGuider` ×4. Entre los ficheros de peso referenciados figuran `anima-base-202605-v1.0.safetensors`, `dmdx_student_final_comfy.safetensors`, `ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`, `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`, `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `qwen_3_06b_base.safetensors`, `qwen_image_vae.safetensors` y `MelBandRoformer_fp16.safetensors`.

## Capacidades

- Edición de imagen mediante LoRAs de tipo LLLite/AnimaEdit, con etapa de repintado enmascarado (masked repaint).
- Generación vídeo/imagen de cuatro pasos con estudiante DMDX destilado.
- Mezcla de estilos de artista mediante cross-attention.
- Upscale latente de segundo orden y flujo HiresFix de 1,5x con etapa dedicada de upscale/restore.
- Sincronización de labios impulsada por audio (audio-driven lip sync).
- Eliminación de subtítulos y de marcas de agua mediante LoRAs específicas (`ltx2.3-ic-subtitles-remove-general-lora`, `ltx2.3-ic-watermark-remove-general-lora`).
- Control de movimiento y transiciones (`ltx-2.3-22b-ic-lora-motion-track-control-ref0.5`, `ltx2.3-transition`).
- Intercambio de adaptadores sin recablear el grafo gracias a 8 nodos cargadores de LoRA.
- Entradas: una o más imágenes fijas, una pista de audio y prompts de texto. Salidas: imágenes PNG.

## Casos de uso

- Edición de imagen con máscara: el grafo Anima Edit (112 nodos) permite repintar regiones concretas y combinar LoRAs de edición, útil para retoque fotográfico controlado sin reentrenar.
- Aceleración de iteraciones creativas: el grafo DMDX de cuatro pasos reduce el coste de muestreo y sirve para previsualizar composiciones antes de lanzar un render largo con más pasos.
- Producción de clips con personajes duales: el flujo LTX2.3-IC-LORA-Dual-Character posibilita escenas con dos personajes consistentes, orientado a contenido narrativo corto.
- Refinado de imágenes generadas: el workflow Anima HiresFix de 1,5x aplica upscale latente de segundo orden para mejorar detalle sin regenerar la composición.
- Reconstrucción de audio y vídeo para doblaje o localización: con MelBandRoformer y el control de movimiento, se separan pistas y se alinean con el vídeo para lip sync.
- Limpieza de material de stock: las LoRAs de eliminación de subtítulos y marcas de agua permiten preparar fotogramas para reutilización.
- Reproducción de experimentos: al conservarse los JSON exactamente como se ejecutaron, sirven como caso de estudio de configuración y depuración de pipelines ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio declara explícitamente que ningún benchmark wall-clock acompaña a la release y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; los modelos referenciados incluyen pesos de 19B-22B (LTX-2) y Gemma-3 12B, lo que implica GPUs de gama alta, pero el autor no especifica modelos.
- Encaje en GPU de consumo: no disponible; el repo no publica resultados de ese tipo.
- Despliegue: ComfyUI con una build reciente, nodos nativos LTX-2, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle; existen copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; el autor indica que cualquier cifra sin esos parámetros sería engañosa.

## Comparativa con modelos similares

| Aspecto | ksk-video-254-comfyui-workflows | Repositorios de workflows ComfyUI típicos | Releases de modelos Anima | Pipelines propietarios de vídeo |
|---|---|---|---|---|
| Naturaleza | Workflows JSON + notas | Workflows JSON | Pesos + workflows | Servicio cerrado |
| Parámetros | No aplica (sin pesos) | No aplica | No disponible en este repo | No público |
| Contexto | No aplica | No aplica | No aplica | No aplica |
| Rendimiento | Sin benchmarks | Variable | Sin benchmarks en este repo | No comparable |
| Licencia | other (contenidos Apache-2.0, pesos de terceros) | Variable | No disponible | Propietaria |
| Disponibilidad | Hugging Face, ModelScope, Civitai, RunningHub y Quark drive | Variable | No disponible | Comercial |

Comparación directa con modelos comparables: no disponible en profundidad, al tratarse de un artefacto de configuración y no de un modelo.

## Limitaciones y advertencias

- Los grafos resuelven pesos por nombre de archivo exacto; renombrar ficheros o moverlos de subcarpeta rompe los cargadores de forma silenciosa o ruidosa según el nodo.
- Acumular varios LoRAs multiplica sus efectos en lugar de mezclarlos; el autor recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen de hardware y de la versión de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Los pesos referenciados son de terceros y no se redistribuyen con el repositorio; sus licencias individuales sobre el uso comercial no están detalladas en la información disponible.
- El repositorio no incluye cotas de calidad ni benchmarks medidos, y usa nomenclatura parcialmente china en los nombres de archivo de los workflows.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face en el momento de los datos; su mantenimiento y soporte no están garantizados.
- Los pesos listados incluyen ficheros con nombres de versión no materiales (por ejemplo, `anima-base-202605-v1.0.safetensors`) cuya correspondencia con publicaciones oficiales no se aclara.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-254-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1GmVS6hEzu/
- Tutorial en YouTube: https://www.youtube.com/watch?v=VzVytBaS6Ls
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2060754845304446978?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2060759010810355714?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2060760904450535425?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2072998915953434624?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-254-comfyui-workflows
- Workflow DMDX de 4 pasos en Civitai: https://civitai.com/models/3066159
- Workflow HiresFix 1,5x en Civitai: https://civitai.com/models/3066160
