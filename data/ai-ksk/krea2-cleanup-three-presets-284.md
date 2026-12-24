# AI-KSK/krea2-cleanup-three-presets-284

## Resumen

AI-KSK/krea2-cleanup-three-presets-284 es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos. Forma parte de la serie AI-KSK (episodio 284) y su propósito es implementar un proceso de "limpieza" o restauración de imágenes en tres etapas con control de profundidad y presets intercambiables, todo ello orquestado mediante grafos de nodos exportados de ComfyUI.

Los flujos se construyen sobre modelos de imagen de terceros, principalmente Qwen-Image y variantes de Krea 2 (krea2_raw, krea2_turbo), junto con adaptadores LoRA de control de profundidad, un modelo de estimación de profundidad (depth_anything_3_mono_large) y un VAE de Qwen Image. El repositorio no entrena ni redistribuye pesos: aporta el cableado, los ajustes y la configuración de los grafos.

Es relevante para desarrolladores y artistas técnicos que quieran replicar un pipeline de restauración/mejora de imágenes por lotes en ComfyUI, con control de profundidad y una etapa dedicada de escalado/restauración, y que necesiten referencia de los ajustes exactos que se ejecutaron realmente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de flujos ComfyUI; los grafos se basan en Qwen-Image y variantes Krea 2 de terceros) |
| Parametros totales | No disponible (no se redistribuyen pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencian pesos fp8, bf16 y fp32 de terceros, como `krea2_turbo_fp8.safetensors` y `qwen3vl_4b_fp8_scaled.safetensors`) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los modelos referenciados tienen sus propias licencias |
| Formato de pesos | JSON de workflows de ComfyUI; los modelos referenciados son `.safetensors` y `.pth` de terceros |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino tres grafos ComfyUI (`01_Krea 2 本地批量洗图.json`, `02_Krea 2 线上批量洗图.json` y `03_krea2洗图.json`) con 92, 104 y 89 nodos respectivamente, sumando 285 nodos en total. La composición de nodos incluye `MathExpression|pysssss` ×48, `LazySwitchKJ` ×26, `BooleanPrimitive` ×14, `Krea2ControlImageEncode` ×9, `Krea2ControlApply` ×9 y `KSampler` ×9, además de 9 nodos cargadores de LoRA.

Los grafos se apoyan en modelos de imagen de terceros (Qwen-Image y Qwen-Image-Edit, más las variantes Krea 2) y en un modelo de profundidad (`depth_anything_3_mono_large.safetensors`). El control de profundidad se aplica en tres etapas mediante los nodos `Krea2ControlImageEncode` y `Krea2ControlApply`. El repositorio aporta el cableado, los ajustes y el registro de lo que falló, y no reclama autoría sobre los pesos. No se documentan datos de entrenamiento ni técnicas de optimización propias del modelo base.

## Capacidades

- Generación y edición de imágenes a partir de imágenes de entrada y prompts de texto.
- Control de profundidad en tres etapas mediante adaptadores LoRA y nodos de control específicos.
- Etapa dedicada de escalado y restauración de imagen.
- Intercambio de adaptadores LoRA sin rewirear el grafo, gracias a 9 nodos cargadores.
- Procesamiento por lotes en modo local y en modo "online" (según los nombres de los flujos).
- Salida en formato PNG.
- Presets configurables mediante nodos booleanos y expresiones matemáticas.
- No se documentan capacidades de tool calling, agentes, visión general ni audio.

## Casos de uso

- Restauración de imágenes por lotes: el flujo `01_Krea 2 本地批量洗图.json` está orientado a procesar conjuntos de imágenes en local, aplicando la etapa de escalado/restauración y el control de profundidad para preservar la estructura.
- Mejora de fotografías en producción: el flujo `02_Krea 2 线上批量洗图.json` (104 nodos) sugiere un uso en línea con la misma lógica de limpieza, útil para pipelines de publicación de contenido.
- Edición guiada por profundidad: los nodos `Krea2ControlImageEncode` y `Krea2ControlApply` permiten condicionar la generación a un mapa de profundidad estimado con `depth_anything_3_mono_large`, útil para cambiar estilo sin alterar la geometría de la escena.
- Iteración rápida con presets: los 14 nodos `BooleanPrimitive` y las expresiones matemáticas permiten activar o desactivar etapas y presets sin reconstruir el grafo, adecuado para pruebas comparativas.
- Prototipado de pipelines ComfyUI: el repositorio sirve como referencia reproducible de los ajustes reales que se ejecutaron, útil para depurar configuraciones propias.
- Integración en servicios gestionados: existen copias ejecutables en RunningHub, lo que facilita probar los grafos sin montar el entorno local completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no publica mediciones de tiempo de pared y que el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al referenciar modelos como `krea2_raw.safetensors`, `krea2_turbo_fp8.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors` y un VAE fp32 (`qwen_image_HDR_vae_fp32_comfy.safetensors`), los requisitos dependen de los modelos de terceros que se carguen y no se especifican aquí.
- GPU recomendadas: no disponible; la model card no indica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyMath / nodos de extracción JSON. También hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card descarta dar cifras sin parámetros de ejecución.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (repositorios de flujos ComfyUI con control de profundidad).

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan (silenciosa o ruidosamente según el nodo).
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Riesgo de alucinación no aplica directamente (tarea de imagen), pero el control de profundidad y los LoRA pueden introducir artefactos si se configuran de forma incorrecta.
- La licencia Apache-2.0 cubre los grafos y notas del repositorio; los modelos referenciados son de terceros bajo sus propios términos y no se redistribuyen.
- Algunos enlaces (RunningHub, 88API) son de afiliado o invitación, según se indica en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/krea2-cleanup-three-presets-284
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1GBgi6JEwL/
- Tutorial en YouTube: https://www.youtube.com/watch?v=aCEuir7zy-w
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2080681456040501249?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2080681462248071170?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2080681468573085697?inviteCode=rh-v1111
- RunningHub (copia ejecutable 4): https://www.runninghub.ai/post/2080874532092882946?inviteCode=rh-v1111
- RunningHub (copia ejecutable 5): https://www.runninghub.ai/post/2080874539227078658?inviteCode=rh-v1111
- RunningHub (copia ejecutable 6): https://www.runninghub.ai/post/2080874545673723906?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/krea2-cleanup-three-presets-284
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
