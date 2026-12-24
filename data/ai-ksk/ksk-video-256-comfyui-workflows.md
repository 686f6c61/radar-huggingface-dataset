# AI-KSK/ksk-video-256-comfyui-workflows

## Resumen

AI-KSK/ksk-video-256-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que orquestan modelos de generación y edición de vídeo de la familia Wan 2.2. Lo publica la cuenta AI-KSK, que no entrena ni redistribuye los pesos de los modelos subyacentes: su aportación es el cableado de nodos, los ajustes reproducibles y las notas sobre lo que no funcionó. El episodio 256 se centra en la edición de vídeo con referencia (Bernini-R), con nueve grafos que cubren sustitución de sujeto, sustitución de fondo, VRC2V, V2V simple, R2V, T2V y T2I.

El repo ocupa 0.0 GB en disco porque solo contiene archivos JSON de grafos e imágenes de portada; los pesos reales (safetensors en fp8 y bf16) deben descargarse por separado desde los repositorios de terceros. De los nueve flujos, tres fueron analizados nodo a nodo en la documentación (130 nodos en total); el resto son variantes o utilidades.

Es relevante porque documenta un pipeline de dos etapas de muestreo sobre Wan 2.2 con 18 nodos `LoraLoaderModelOnly`, lo que permite intercambiar adaptadores sin recablear el grafo. El repositorio se actualiza en diciembre de 2026 y declara haber ejecutado todos los flujos, incluyendo los ajustes aparentemente imperfectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo no contiene un modelo; los grafos apuntan a modelos Wan 2.2 de terceros) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo; los pesos referenciados se publican en `fp8_e4m3fn_scaled` y `bf16` |
| Idiomas soportados | Ingles (`en` segun los metadatos); los prompts dependen del modelo Wan 2.2 y del codificador umt5 |
| Licencia | `other` (el contenido del repositorio, grafos y notas, se publica bajo Apache-2.0 segun la model card; los modelos referenciados tienen sus próprias licencias) |
| Formato de pesos | No redistribuidos en el repo. Se referencian archivos `.safetensors` de terceros: `Bernini_HIGH_fp8_e4m3fn_scaled.safetensors`, `Bernini_LOW_fp8_e4m3fn_scaled.safetensors`, LoRAs `Wan22_T2V_UnifiedReward-Flex`, `lightx2v_T2V_14B_cfg_step_distill_v2_lora_rank128_bf16`, `wan2.2_t2v_A14b_{high,low}_noise_lora_rank64_lightx2v_4step_v1217`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors` y `wan_2.1_vae_Comfy-Org.safetensors` |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propios en este repositorio: no se publica ningún modelo. Los grafos de ComfyUI que se distribuyen están diseñados para ejecutar modelos Wan 2.2 (generación y edición de vídeo) junto con codificadores de texto `umt5_xxl` y el VAE `wan_2.1_vae`. La edición con referencia (Bernini-R) se implementa mediante el sampler de dos etapas: un paso con el modelo `HIGH` y otro con `LOW`, cada uno con su LoRA emparejada, lo que en la práctica exige mantener emparejados los archivos HIGH/LOW en cada `UNETLoader`.

La composición de nodos de los grafos analizados (130 nodos) es: `LoraLoaderModelOnly` ×18, `PrimitiveInt` ×9, `easy showAnything` ×9, `Note` ×6, `UNETLoader` ×6 y `PreviewAny` ×6. Destaca el uso de 18 nodos cargadores de LoRA para permitir el intercambio de adaptadores sin recablear el grafo, y la integración con VideoHelperSuite para ensamblar el MP4 de salida. No se documentan detalles como número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO, porque el repositorio no entrena ningún modelo.

## Capacidades

- Generación de vídeo a partir de texto (T2V) y de imagen (R2V), apoyándose en los modelos Wan 2.2 referenciados.
- Generación de imagen a partir de texto (T2I) en los grafos que lo soportan.
- Edición de vídeo con referencia: sustitución de sujeto (subject swap) y sustitución de fondo (background swap).
- Video-to-video (V2V) simple y variante VRC2V con referencia.
- Ingesta de una o más imágenes fijas, un vídeo fuente y prompts de texto como entradas; salida en MP4 mediante el nodo `VHS_VideoCombine`.
- Muestreo en dos etapas (HIGH/LOW) con LoRAs emparejadas, más LoRA de destilación de pasos (`lightx2v_T2V_14B_cfg_step_distill_v2_lora_rank128_bf16`, variantes de 4 pasos).
- Inspección intermedia mediante nodos de vista previa (`PreviewAny`, `easy showAnything`), útil para depurar sin lanzar el render completo.

## Casos de uso

- Sustitución de sujeto en vídeo: cargar el grafo de sustitución de sujeto, aportar el vídeo fuente y la imagen del sujeto objetivo, y dejar que el sampler en dos etapas y las LoRAs de referencia realicen el intercambio. Es adecuado porque el flujo está construido explícitamente para esa tarea y mantiene emparejados los pesos HIGH/LOW.
- Sustitución de fondo en clips rodados: sustituir el entorno de un plano conservando la actuación del sujeto, util para pruebas de vestuario o cambios de localización con material ya grabado.
- Edición V2V de corrección estilística: aplicar un estilo o corrección colectiva a un plano sin regenerarlo entero, usando el grafo V2V simple con un LoRA de estilo cargado en un `LoraLoaderModelOnly` aislado.
- Generación rápida de borradores T2V: usar el grafo T2V con la LoRA de destilación de 4 pasos (`wan2.2_t2v_A14b_*_noise_lora_rank64_lightx2v_4step_v1217`) para producir previsualizaciones de bajo coste antes de comprometerse a un render largo.
- Storyboard a partir de una imagen fija (R2V): convertir una única referencia visual en un plano animado para presentar una idea a cliente antes de producción.
- Prototipado de image-to-video en T2I/T2V: generar key frames con T2I y encadenarlos con un R2V para validar coherencia estética.
- Reproducción de experimentos documentados: los grafos mantienen la semilla y los ajustes que el autor ejecutó, lo que permite replicar un resultado concreto para depuración o auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explícita que no se publica ningún benchmark de tiempo de pared y que el rendimiento depende de la GPU, la resolución, el número de pasos y el offload, de modo que cualquier cifra sin esos parámetros sería engañosa.

## Requisitos de hardware

- No hay cifras de VRAM publicadas para estos grafos concretos; las necesidades dependen de los modelos Wan 2.2 de terceros que se carguen (los archivos referenciados incluyen pesos fp8_e4m3fn y bf16 de la serie `A14b`, además de `umt5_xxl` en fp8).
- GPU recomendadas: no disponibles en la documentación consultada; por los pesos citados cabría esperar tarjetas con memoria suficiente para cargar simultáneamente codificador de texto, VAE y el par HIGH/LOW, pero el repositorio no da guías de GPU concretas.
- Encaje en GPU de consumo: no disponible; la model card no confirma ni descarta que los flujos corran en RTX 4090 u otras consumer GPU.
- Despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use. No se documenta soporte para llama.cpp, vLLM u Ollama, porque no es un modelo de texto.
- Latencia y throughput: no disponible; la model card evita dar números sin GPU, resolución y número de pasos.
- Nota operativa: existen copias ejecutables en RunningHub y en ModelScope enlazadas desde el propio README, que reducen la necesidad de disponer de hardware propio.

## Comparativa con modelos similares

No aplica como modelo: se compara con otros repositorios de workflows de vídeo para ComfyUI.

| Alternativa | Tipo | Capacidad documentada | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-KSK/ksk-video-256-comfyui-workflows | 9 grafos ComfyUI sobre Wan 2.2 (sustitución de sujeto, fondo, VRC2V, V2V, R2V, T2V, T2I) | 3 grafos analizados nodo a nodo; 18 cargadores LoRA; sampler en dos etapas | Contenido Apache-2.0; pesos de terceros con licencia `other` | Hugging Face, ModelScope, Civitai y copias en RunningHub |
| Otros episodios de la serie AI-KSK | Workflows ComfyUI de episodios anteriores | No disponible | Igual que este repo | No disponible en la información proporcionada |
| Workflows comunitarios de Wan 2.2 en ComfyUI | Grafos de la comunidad, no revisados | No disponible | Variable segun repo | ModelScope, Civitai, HF |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos se renombran o se colocan en otra subcarpeta, los `UNETLoader` fallan en silencio o de forma ruidosa según el nodo.
- Apilar varios LoRA multiplica sus efectos en lugar de mezclarlos; la model card recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Seis de los nueve JSON del repositorio son variantes o utilidades (algunos son archivos de subtítulos, no grafos ComfyUI); cargarlos en ComfyUI produce un lienzo vacío. Solo tres grafos están documentados nodo a nodo.
- Repositorio con 0 descargas y 0 likes; la única fuente de promoción son los vídeos y copias en RunningHub/ModelScope/Civitai enlazados.
- Licencia `other` en los metadatos, con Apache-2.0 declarada para los grafos; los pesos de terceros (Wan 2.2, Bernini, LoRAs lightx2v y UnifiedReward-Flex) tienen sus propias condiciones y hay que comprobar su uso comercial antes de llevarlos a producción.
- Riesgo de alucinación: no aplica al modelo (no hay modelo), pero sí al contenido generado por los modelos subyacentes: los vídeos producidos pueden contener artefactos y no se ofrecen métricas de calidad objetivas.
- Idiomas: los metadatos solo declaran inglés; el README está en chino e inglés y los nombres de archivo de grafos están en chino, lo que complica su manejo en some entornos.
- No se publica ningún benchmark de tiempo ni de calidad, por lo que no se puede estimar coste de producción sin hacer medidas propias.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-256-comfyui-workflows
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-256-comfyui-workflows
- Civitai (Bernini R 单图参考成片工作流): https://civitai.com/models/3066118
- Bilibili (tutorial en chino): https://www.bilibili.com/video/BV1yLEc6dEJc/
- YouTube (tutorial): https://www.youtube.com/watch?v=mX1OIrjj6hk
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2062503672382320641?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2062503680565403649?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2062503688601690114?inviteCode=rh-v1111
- RunningHub (copia ejecutable 4): https://www.runninghub.ai/post/2062503702258348033?inviteCode=rh-v1111
- RunningHub (copia ejecutable 5): https://www.runninghub.ai/post/2062503708742733826?inviteCode=rh-v1111
- RunningHub (copia ejecutable 6): https://www.runninghub.ai/post/2062533464225837057?inviteCode=rh-v1111
- Paquete Quark drive: https://pan.quark.cn/s/f2a5b3c4de5a
