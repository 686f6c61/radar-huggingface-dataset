# AI-KSK/krea2-cleanup-three-presets-284

## Resumen

El repositorio `AI-KSK/krea2-cleanup-three-presets-284` no contiene un modelo de IA en el sentido habitual, sino un paquete de tres grafos de ComfyUI exportados en formato JSON para una tarea de "limpieza" (cleanup) de imágenes basada en profundidad. Los flujos implementan una receta de tres etapas condicionadas por mapas de profundidad generados en el propio grafo mediante nodos DA3, combinando un pase de alta frecuencia de ruido con el modelo `krea2_raw` y pases de frecuencia media y baja con `krea2_turbo_fp8`.

El autor, AI-KSK, publica este paquete como material complementario del episodio 284 de su serie de tutoriales, con variantes para procesamiento por lotes local, procesamiento por lotes en la plataforma RunningHub y procesamiento de imagen única. El elemento central es un "dial de preset" (un entero de 0 a 2) que ajusta de forma conjunta los valores de denoise, los checkpoints divididos, el CFG del pase RAW y las intensidades de la LoRA de control de profundidad.

Es importante subrayar que el propio autor declara explícitamente que no se ha ejecutado ninguna inferencia para este paquete: no hay renders, ni mediciones de tiempo, ni cifras de VRAM, ni comparativas de calidad visual. Los pesos del modelo base, la LoRA y el modelo de profundidad no están incluidos en el repositorio, cuyo tamaño es de 0,0 GB. Se trata, por tanto, de un artefacto de flujos de trabajo, no de un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de grafos ComfyUI en JSON; los modelos subyacentes son `krea2_raw`, `krea2_turbo_fp8`, CLIP `qwen3vl_4b_fp8_scaled`, VAE `qwen_image_HDR_vae_fp32_comfy` y modelo de profundidad DA3) |
| Parametros totales | No disponible (los pesos no estan incluidos en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como dato del paquete; los grafos referencian pesos en bf16 (`krea2_raw_bf16_0630`) y fp8 (`krea2_turbo_fp8`, `qwen3vl_4b_fp8_scaled`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No incluidos; los artefactos del repositorio son JSON de flujos de ComfyUI, imagenes de portada y un manifiesto SHA256 |

## Arquitectura y entrenamiento

El paquete no define ni entrena ninguna arquitectura propia. Su funcionamiento se apoya en tres grafos de ComfyUI que comparten una misma columna vertebral: tres pares de nodos `Krea2ControlImageEncode` → `Krea2ControlApply` (alta frecuencia de ruido, frecuencia media y tamano final) y tres nodos `Krea2ControlLoRALoader` que cargan `depth-control-lora.safetensors` con intensidades de 1,00 / 0,85 / 0,65. Los mapas de profundidad se generan dentro del grafo con los nodos DA3 (`LoadDA3Model`, `DA3Inference`, `DA3Render`), con codificacion a tamano de latente coincidente, filtro lanczos, centrado, escala de grises y normalizacion min/max por imagen.

El muestreo combina dos modelos base: `krea2_raw` (o `krea2_raw_bf16_0630` en la variante online) ejecuta la etapa de conformado de alta frecuencia de ruido, mientras que `krea2_turbo_fp8` ejecuta las etapas media y baja. El calendario compartido RAW/Turbo es de 36 pasos con denoise 0,92; el refinado de upscale Turbo usa 10 pasos con denoise 0,35; el KSampler intermedio activo emplea 10 pasos, CFG 1, `euler_ancestral`, scheduler `simple` y denoise 0,40. Los KSamplers heredados (8 pasos a 0,95/0,90, 10 pasos a 0,30 y 8 pasos a 0,34) quedan guardados como bypassed. El upscale se realiza con `4x-UltraSharp` mediante `ImageUpscaleWithModel`, complementado con dos nodos `LatentUpscale`. Cada grafo incluye ademas tres nodos `LoraLoaderModelOnly` apuntando al mismo archivo de LoRA con intensidad 0, que son ranuras vacias o desactivadas, no LoRAs activas.

No se documenta ningun proceso de entrenamiento, dataset, RLHF ni DPO asociado a este paquete, porque no es un modelo entrenado. La unica innovacion tecnica descrita es el dial de preset: un entero (0 = control estricto y fiel, 1 = equilibrado por defecto, 2 = repintado divergente de alta frecuencia) que conmuta automaticamente los tres valores de denoise, los checkpoints divididos, el CFG del pase RAW y las intensidades de la LoRA de profundidad, con el preset 2 fijando la LoRA de profundidad a 0.

## Capacidades

- Procesamiento de imagenes por lotes desde una carpeta local mediante `easy loadImagesForLoop`, `easy forLoopEnd` y `easy batchAnything`, con prefijo de guardado `Krea2_本地批量洗图_2.4_RAWTurbo`.
- Procesamiento por lotes en linea a traves de la plataforma RunningHub, con nodos propios (`RHUploadZip`, `RHBatchImages:`, `RH_ExtractImage`, `RH_LLMAPI_Pro_Node`) para carga de ZIP, extraccion por lotes y ruta de caption/LLM.
- Procesamiento de imagen unica con un solo nodo `LoadImage`, con prefijo de guardado `Krea2_单图洗图_2.4_RAWTurbo`.
- Generacion de mapas de profundidad dentro del grafo mediante inferencia DA3, sin dependencia de mapas de profundidad externos.
- Control de fidelidad configurable mediante el dial de preset de tres niveles.
- Rebalanceo de condicionamiento activo en la variante local (`ConditioningKrea2Rebalance`) y desactivado en la variante de imagen unica.
- Upscale integrado a 4x con `4x-UltraSharp` y escalado latente adicional.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Limpieza por lotes de un archivo fotografico: apuntar el cargador de bucle de la variante 01 a una carpeta y dejar que el grafo procese cada imagen con la receta de tres etapas, manteniendo el preset en 1 para un equilibrio entre fidelidad y repintado.
- Restauracion controlada de imagenes con requisitos de fidelidad estricta: usar el preset 0, que mantiene el control de profundidad a intensidades altas y limita la divergencia del repintado, adecuado para material de archivo o documental.
- Repintado creativo de alta divergencia: seleccionar el preset 2, que fija la LoRA de profundidad a 0 y libera el pase de alta frecuencia para reinterpretar la imagen, util en previsualizacion conceptual o arte generativo.
- Procesamiento remoto sin GPU local: emplear la variante 02 en RunningHub, subiendo un ZIP de imagenes y aprovechando los nodos de extraccion por lotes y la ruta de caption/LLM para generar descripciones junto con las imagenes limpiadas.
- Iteracion rapida sobre una sola imagen: usar la variante 03 para ajustar prompt y preset antes de lanzar un lote completo, reduciendo el coste de prueba y error.
- Integracion en un pipeline de ComfyUI existente: importar los JSON como plantillas y sustituir los nodos de entrada/salida por los del propio pipeline, reutilizando la columna vertebral de tres etapas de profundidad y el dial de preset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se ejecuto ninguna inferencia para este paquete: no hay render, ni mediciones de tiempo, ni cifras de VRAM, ni comparativas de calidad visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no proporciona ninguna cifra y los pesos no estan incluidos en el repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el entorno de ejecucion previsto; la variante 02 requiere la plataforma RunningHub, con nodos (`RHUploadZip`, `RHBatchImages:`, `RH_ExtractImage`, `RH_LLMAPI_Pro_Node`) que no resuelven fuera de dicha plataforma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El paquete es un conjunto de flujos de ComfyUI para limpieza de imagenes con control de profundidad, no un modelo con parametros, contexto o licencia comparables a otros modelos. No se han identificado en la informacion proporcionada alternativas equivalentes con las que establecer una comparacion tecnica.

## Limitaciones y advertencias

- El paquete no incluye pesos, LoRA ni modelo de profundidad: sin esos archivos externos, los grafos no pueden ejecutarse.
- No se ha ejecutado ninguna inferencia; no existe evidencia publicada de calidad, tiempos ni consumo de VRAM.
- La variante 02 depende de nodos propios de RunningHub que no resuelven fuera de la plataforma; es una instantanea guardada, no una garantia de instalacion.
- Los enlaces de RunningHub incluyen el codigo de invitacion `rh-v1111` del autor, que puede beneficiarle economicamente; inspeccionar los flujos no requiere cuenta, pero ejecutarlos en linea si.
- Los tres nodos `LoraLoaderModelOnly` con intensidad 0 son ranuras vacias o desactivadas y no deben describirse como LoRAs activas.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial del paquete ni de los pesos referenciados.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.
- El repositorio tiene un tamano de 0,0 GB y cero descargas y likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/krea2-cleanup-three-presets-284
- Tutorial en YouTube: https://youtu.be/aCEuir7zy-w
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1GBgi6JEwL/
- RunningHub internacional, lote local: https://www.runninghub.ai/post/2080874545673723906?inviteCode=rh-v1111
- RunningHub internacional, lote en linea: https://www.runninghub.ai/post/2080874539227078658?inviteCode=rh-v1111
- RunningHub internacional, imagen unica: https://www.runninghub.ai/post/2080874532092882946?inviteCode=rh-v1111
- RunningHub China, lote local: https://www.runninghub.cn/post/2080681468573085697/?inviteCode=rh-v1111
- RunningHub China, lote en linea: https://www.runninghub.cn/post/2080681462248071170/?inviteCode=rh-v1111
- RunningHub China, imagen unica: https://www.runninghub.cn/post/2080681456040501249/?inviteCode=rh-v1111
- Civitai, lote local: https://civitai.com/models/3033105
- Civitai, lote en linea: https://civitai.com/models/3033108
- Civitai, imagen unica: https://civitai.com/models/3033112
