# AI-KSK/krea2-advanced-cleanup-280

## Resumen

El repositorio `AI-KSK/krea2-advanced-cleanup-280` no contiene un modelo de IA entrenado, sino un paquete de tres grafos de ComfyUI publicados por el usuario AI-KSK como complemento del episodio 280 de su tutorial en vídeo. Los grafos implementan una receta de "limpieza" o reconstrucción de imágenes basada en Krea 2: se hace un reverse-prompt de la imagen de entrada, se reconstruye a través de tres etapas de estructura de profundidad con un LoRA de control de estructura y se reescala con 4x-UltraSharp. Los tres ficheros se diferencian únicamente en la interfaz de entrada y salida: imagen única, bucle sobre carpeta local y lote ZIP en la plataforma RunningHub.

El paquete no incluye pesos de ningún tipo: ni el checkpoint `krea2_turbo_fp8.safetensors`, ni el LoRA `depth-control-lora.safetensors`, ni el modelo de profundidad DA3, ni el upscaler, ni las rutas VLM (`qwen3vl_4b_fp8_scaled.safetensors` o el nodo cerrado `RH_LLMAPI_Pro_Node` con etiqueta GLM-4.6V). El autor indica explícitamente que no se ha ejecutado ninguna inferencia para este paquete: no hay render, ni tiempos, ni cifras de VRAM, ni comparación de calidad visual. El repositorio ocupa 0,0 GB y contiene los JSON de los workflows, tres imágenes de portada y un manifiesto SHA256.

Por tanto, esta ficha describe un artefacto de orquestación (workflows de ComfyUI) y no un modelo con parámetros, contexto o licencia propios. Cualquier evaluación de capacidades, rendimiento o requisitos de hardware debe remitirse a los componentes subyacentes (Krea 2 turbo, Qwen3-VL 4B, DA3, 4x-UltraSharp), cuyas fichas no forman parte de la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de grafos de ComfyUI (JSON) para un pipeline de difusión con ControlNet de profundidad y reverse-prompt VLM |
| Parámetros totales | No disponible (no se incluyen pesos; el UNET referenciado es `krea2_turbo_fp8.safetensors`, cuantizado en fp8, sin cifra de parámetros en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (depende del VLM de reverse-prompt: `qwen3vl_4b_fp8_scaled.safetensors` o GLM-4.6V vía API) |
| Tipos de cuantización | fp8 (UNET y CLIP referenciados como `_fp8` / `_fp8_scaled`); VAE en fp32; el paquete en sí no contiene pesos |
| Idiomas soportados | No disponible (los grafos y notas están en chino e inglés; el reverse-prompt depende del VLM elegido) |
| Licencia | No disponible; el autor no afirma licencia comercial ni de redistribución en bloque |
| Formato de pesos | No aplica: el repositorio contiene JSON de workflows, imágenes JPEG/PNG y `SHA256SUMS.json`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de modelo que describir: el artefacto es un conjunto de tres grafos de ComfyUI. El pipeline compartido consta de: carga del UNET `krea2_turbo_fp8.safetensors`; carga del CLIP `qwen3vl_4b_fp8_scaled.safetensors` con tipo `krea2`; carga del VAE `qwen_image_HDR_vae_fp32_comfy.safetensors`; un único LoRA de estructura (`Krea2ControlLoRALoader` sobre `depth-control-lora.safetensors`, strength 1.0); tres pares `Krea2ControlImageEncode` → `Krea2ControlApply` con nodos DA3 de profundidad, en modo match-latent-size, lanczos, center, grayscale y min-max por imagen; y tres KSamplers a 8 pasos, CFG 1, sampler `euler`, scheduler `simple`, con denoise 0.55 o 0.95 (base), 0.35 (intermedia) y 0.25 (final). El reescalado final usa `UpscaleModelLoader` con 4x-UltraSharp e `ImageUpscaleWithModel`; los nodos `LatentUpscale` heredados quedan desactivados.

La innovación técnica declarada es la combinación de reverse-prompt (mediante `Qwen3VLProcessor` en ruta abierta o `RH_LLMAPI_Pro_Node` en ruta cerrada con etiqueta GLM-4.6V), bloqueo de estructura por profundidad en tres etapas con un solo LoRA y un upscaler 4x. El grafo 01 incluye `ConditioningKrea2Rebalance` guardado como bypass y `ComfyUI-Krea2T-Enhancer` guardado como activo; el grafo 02 activa `ConditioningKrea2Rebalance`. No se documentan tokens de entrenamiento, composición de dataset ni etapas de RLHF/DPO porque el paquete no entrena nada.

## Capacidades

- Reconstrucción o "limpieza" de imágenes: reverse-prompt de la entrada, generación guiada por profundidad en tres etapas y reescalado final con 4x-UltraSharp.
- Control de estructura mediante un LoRA de profundidad único con tres pares encode/apply y nodos DA3, en lugar de un preset de tres LoRAs.
- Reverse-prompt con dos rutas seleccionables por consola: `Qwen3VLProcessor` (open source) o `RH_LLMAPI_Pro_Node` (cerrado, etiqueta GLM-4.6V).
- Procesamiento por lotes: bucle sobre carpeta local (grafo 02) y lote ZIP en RunningHub con rango derivado del número de imágenes (grafo 03).
- Diales de consola: número de etapas de render (dos o tres), borde largo final (2048, 3072 o 4096, con aspecto preservado y alineación a 64), fuente de reverse-prompt, toggle de bloqueo de estructura y toggle de pixel-boost.
- Salidas con prefijos configurables: `KSK_Krea2_ReverseDepthHires` (01), `Krea2_本地批量洗图/Krea2_batch` (02) y `Krea2_线上批量洗图` (03).
- No se declaran capacidades de tool calling, agentes, audio ni thinking mode; el paquete no incluye inferencia propia.

## Casos de uso

- Restauración de imágenes de archivo una a una: cargar una imagen en el grafo 01, elegir dos o tres etapas y borde largo 2048, y obtener una versión reconstruida con estructura preservada por profundidad; adecuado para material fotográfico que se quiere reescalar sin perder geometría.
- Limpieza por lotes en estación local: el grafo 02 recorre una carpeta con `easy loadImagesForLoop`, `easy forLoopEnd` y `easy batchAnything`, dimensionando y codificando en profundidad cada imagen de forma independiente; útil para catalogos pequeños o medianos sin subir datos a terceros.
- Procesamiento por lotes en la nube: el grafo 03 sube un ZIP solo con jpg/jpeg/png/webp a RunningHub, indica el número exacto de imágenes y el grafo deriva el rango 0..(n-1); pensado para volúmenes que no caben en la VRAM local.
- Preparación de material para impresión o gran formato: con borde largo 3072 o 4096 y 4x-UltraSharp se obtienen salidas de alta resolución, aunque el propio grafo advierte de que 3072/4096 elevan VRAM y coste.
- Integración en un pipeline de ComfyUI existente: los JSON pueden inspeccionarse y adaptarse para sustituir el reverse-prompt abierto por el cerrado (o viceversa) según la política de datos del proyecto.
- Estudio comparativo de recetas de control de estructura: al fijar un solo LoRA de profundidad y tres etapas con denoise 0.95/0.35/0.25, el paquete sirve como base reproducible para comparar variantes de upscaling y de reverse-prompt.
- Docencia y reproducción de tutoriales: los tres grafos acompañan al episodio 280 y permiten seguir la receta paso a paso con el manifiesto SHA256 para verificar la integridad de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no se ejecutó inferencia para este paquete: no hay render, ni tiempos, ni cifras de VRAM, ni comparación de calidad visual.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor no publica cifras. El grafo advierte que 3072 y 4096 de borde largo elevan la VRAM y el coste de forma notable, y sitúa 2048 como el punto de valor.
- GPU recomendadas: no disponible. Depende de los componentes referenciados (UNET fp8, CLIP fp8, VAE fp32, DA3, 4x-UltraSharp) y no de los JSON del paquete.
- Compatibilidad con GPU de consumo: no confirmada; sin cifras de VRAM no puede afirmarse que quepa en una RTX 4090 u otra consumer.
- Opciones de despliegue: ComfyUI con los nodos referenciados (`Krea2ControlLoRALoader`, `Krea2ControlImageEncode`, `Krea2ControlApply`, nodos DA3, `ComfyUI-Krea2T-Enhancer`, `easy loadImagesForLoop`, `easy forLoopEnd`, `easy batchAnything`); para el grafo 03, nodos de plataforma `RHUploadZip`, `RHBatchImages`, `RH_ExtractImage` y `RH_LLMAPI_Pro_Node`, que no resuelven fuera de RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Componentes incluidos | Contexto / parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AI-KSK/krea2-advanced-cleanup-280` | 3 workflows ComfyUI (JSON) | No incluye pesos; referencia Krea 2 turbo fp8, LoRA de profundidad, DA3, 4x-UltraSharp, Qwen3-VL 4B / GLM-4.6V | No aplica | No disponible; sin licencia comercial en bloque | Hugging Face, Civitai y RunningHub (01 y 03); 02 solo local |
| Krea 2 turbo (checkpoint referenciado) | Modelo de difusión | Pesos del UNET | No disponible en la información | No disponible | Referenciado como `krea2_turbo_fp8.safetensors`, no incluido |
| Qwen3-VL 4B (referenciado) | VLM para reverse-prompt | Pesos del CLIP/VLM | 4B (según nombre del fichero) | No disponible en la información | Referenciado como `qwen3vl_4b_fp8_scaled.safetensors`, no incluido |
| GLM-4.6V vía `RH_LLMAPI_Pro_Node` | VLM cerrado por API | Ninguno (servicio) | No disponible | No disponible | Solo a través de RunningHub |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo: quien espere pesos, tokenizador o configuración de inferencia no los encontrará. Es un paquete de workflows y portadas.
- No hay inferencia ejecutada ni validación de calidad visual por parte del autor; las afirmaciones del tutorial sobre "solución integral" no se han reproducido de forma independiente.
- Dependencia total de componentes externos no incluidos: `krea2_turbo_fp8.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors`, `qwen_image_HDR_vae_fp32_comfy.safetensors`, `depth-control-lora.safetensors`, nodos DA3, 4x-UltraSharp y, en su caso, los nodos de plataforma de RunningHub.
- El grafo 03 no funciona fuera de RunningHub: los nodos `RHUploadZip`, `RHBatchImages`, `RH_ExtractImage` y `RH_LLMAPI_Pro_Node` no resuelven en una instalación local.
- El grafo 02 es solo local y no tiene página en RunningHub; además, su nota interna dice "线上批量版" (lote en línea) de forma obsoleta, mientras que los nodos reales son un bucle de carpeta local. El autor indica que el grafo es la fuente de verdad.
- Los enlaces de RunningHub llevan el código de invitación `rh-v1111` del autor, que puede beneficiarle; inspeccionar los workflows no requiere cuenta, pero ejecutarlos en línea sí.
- Derechos no aclarados: el autor no afirma licencia comercial ni de redistribución en bloque y recomienda verificar por separado los derechos del workflow, los nodos, el modelo, el LoRA, el modelo de profundidad, el upscaler, la ruta VLM, la imagen de entrada y las portadas.
- Las portadas son fotogramas promocionales de la fuente, no salidas renderizadas por este paquete.
- El uso de la ruta VLM cerrada (`RH_LLMAPI_Pro_Node`) implica enviar la imagen a un servicio de terceros; la ruta abierta (`Qwen3VLProcessor`) mantiene el procesamiento en local, a coste de VRAM.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas del pipeline, porque no se ha evaluado el comportamiento del modelo subyacente en esta información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/krea2-advanced-cleanup-280
- Tutorial en YouTube: https://youtu.be/j6EZ2I07fYs
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1i7KU62Esg/
- RunningHub internacional, grafo 01 (imagen única): https://www.runninghub.ai/post/2079074609300197378?inviteCode=rh-v1111
- RunningHub China, grafo 01: https://www.runninghub.cn/post/2078868402176872450/?inviteCode=rh-v1111
- Civitai, grafo 01: https://civitai.com/models/3033257
- Civitai, grafo 02 (lote local): https://civitai.com/models/3033259
- RunningHub internacional, grafo 03 (lote en línea): https://www.runninghub.ai/post/2079074599203254274?inviteCode=rh-v1111
- RunningHub China, grafo 03: https://www.runninghub.cn/post/2078868414222913537/?inviteCode=rh-v1111
- Civitai, grafo 03: https://civitai.com/models/3033261
