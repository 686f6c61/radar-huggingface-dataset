# AI-KSK/ksk-video-261-comfyui-workflows

## Resumen
AI-KSK/ksk-video-261-comfyui-workflows no es un modelo de IA propiamente dicho, sino un repositorio de cuatro grafos de ComfyUI (episodio 261 de la serie AI-KSK) para generación de vídeo con los modelos Wan 2.x y adaptado al checkpoint SCAIL-2 a 704P. Los grafos implementan dos modalidades (edición por referencia y conducción a partir de un vídeo fuente) en variantes de un solo personaje o de dos personajes, con generación en bucle para crear vídeos largos.

El repositorio lo publica AI-KSK y añade valor en el cableado de nodos, los ajustes y el registro de lo que falló; no entrena ni redistribuye los pesos de terceros (Wan 2.x, LoRAs, VAE, codificador de texto). Es relevante ahora porque SCAIL-2 y los LoRAs de Wan 2.2 son de los pocos caminos abiertos para conducción de personajes en vídeo con ComfyUI, y estos grafos documentan exactamente qué archivos de pesos y en qué disposición funcionan.

El repositorio ocupa 0,0 GB, incluye 4 archivos de grafo (226 nodos en total, entre 55 y 58 nodos por grafo) y 8 imágenes de portada; no describe un modelo entrenado, sino una receta reproducible de inferencia en ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de grafos ComfyUI); los grafos apuntan a modelos de vídeo Wan 2.x con adaptadores LoRA y checkpoint SCAIL-2 |
| Parámetros totales | No disponible (los modelos de terceros referenciados incluyen checkpoints de 14B y un UMT5-XXL, pero el repositorio no fija parámetros propios) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible como dato del repositorio; los nombres de archivo referenciados incluyen fp8 (scaled), bf16, fp16 y variantes de ranking de LoRA |
| Idiomas soportados | en |
| Licencia | other (el contenido del repositorio se declara bajo Apache-2.0; los modelos referenciados tienen licencias propias) |
| Formato de pesos | safetensors (todos los archivos de modelo referenciados) |

## Arquitectura y entrenamiento
Los grafos se construyen sobre modelos de vídeo Wan 2.x (concretamente aparecen referencias a Wan 2.1 SCAIL-2 y a Wan 2.2 Fun-A14B y Lightning I2V-A14B). Composición de nodos de los cuatro grafos analizados: `LoraLoaderModelOnly` ×36, `CLIPTextEncode` ×12, `easy mathInt` ×12, `VHS_VideoCombine` ×12, `Int` ×12 y `easy int` ×8. Los 36 cargadores de LoRA permiten intercambiar adaptadores sin rehacer el cableado.

Los grafos están pensados para conducción por pose y repintado con máscara, y la salida se ensambla en MP4 mediante VideoHelperSuite. El repositorio no entrena nada: los gráficos son los archivos exportados tal como se ejecutaron, con la disposición original de nodos y los ajustes incómodos sin limpiar. Archivos de pesos referenciados: `FastWan_T2V_14B_480p_lora_rank_128_bf16`, `Wan2.2-Fun-A14B-InP-low-noise-HPS2.1`, `Wan2.2-Lightning_I2V-A14B-4steps-lora_LOW_fp16`, `Wan21_PusaV1_LoRA_14B_rank512_bf16`, `WanAnimate_relight_lora_fp16`, `clip_vision_vit_h`, `lightx2v_I2V_14B_480p_cfg_step_distill_rank128_bf16`, `sam3.1_multiplex_fp16`, `stage1_480p`, `stage2_480p`, `stage3_720p_beta`, `umt5_xxl_fp8_e4m3fn_scaled`, `wan2.1_14B_SCAIL_2_fp8_scaled` y `wan_2.1_vae_Comfy-Org`.

## Capacidades
- Generación de vídeo a partir de una o varias imágenes fijas, un vídeo fuente y prompts de texto.
- Edición por referencia (reference-edit) para un personaje y para dos personajes.
- Conducción ("drive") de personajes biológicos o animados con un vídeo fuente, en variantes de un solo personaje o de dos.
- Generación en bucle (looping) para producir vídeos largos encadenando tomas.
- Conducción por pose y repintado con máscara (masked repaint).
- Ensamblaje automático a MP4 mediante `VHS_VideoCombine`.
- Gestión de adaptadores LoRA intercambiables sin recablear el grafo (36 nodos `LoraLoaderModelOnly`).
- Control de parámetros numéricos y semillas mediante nodos `easy mathInt`, `Int` y `easy int`.
- Soporte de cargadores HIGH/LOW emparejados para modelos de dos etapas (Fun/Lightning).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio propias del repositorio.

## Casos de uso
- Conducción de personajes animados en producción de cortometrajes: se parte de una imagen de referencia y un vídeo de movimiento; el grafo resuelve pose y repintado con SCAIL-2 y ensambla el MP4, lo que permite iterar por etapas sin re-renderizar todo.
- Generación de vídeo largo por encadenado en bucle: los grafos de "Long Video" mantienen la continuidad entre tomas, adecuado para fondos animados o aperturas publicitarias de más de un plano.
- Edición por referencia de escenas de dos personas: montajes de diálogo o interacción entre dos personajes sin rodaje, usando el grafo de `SCAIL 2 双人参考编辑长视频` (58 nodos).
- Prototipado rápido en I+D de vídeo generativo: los grafos incluyen nodos de previsualización intermedios que permiten inspeccionar cada etapa antes de comprometerse a un render largo.
- Reproducción de resultados para benchmarking interno: cada grafo conserva el seed y los ajustes de la ejecución real, lo que facilita comparar tiempos y calidad entre GPUs o versiones de ComfyUI.
- Integración en flujos de generación de stock de vídeo: con 36 cargadores LoRA se pueden cambiar estilos o movimientos sin rehacer los grafos, útil para lotes de variaciones sobre la misma escena.
- Automatización de postproducción con máscara: el repintado con máscara permite sustituir elementos concretos de una toma (vestuario, fondo, objeto) sin regenerar el plano completo.
- Docencia y reproducción de un flujo SCAIL-2: los tutoriales enlazados (Bilibili, YouTube) y las copias ejecutables en RunningHub permiten correr el mismo grafo sin montaje local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio indica expresamente que no publica benchmark de tiempo de pared y que el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware
- No hay cifras de VRAM publicadas en el repositorio. Por los modelos referenciados (checkpoints de 14B en fp8/bf16, UMT5-XXL en fp8 y VAE) se presume que hará falta una GPU con memoria muy superior a la de consumo, aunque no se da una cifra exacta en la documentación.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se confirma que quepa en GPU de consumo; la información disponible no lo especifica.
- Opciones de despliegue: ComfyUI (build reciente), con extensiones obligatorias ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use. Alternativa en la nube: copias ejecutables en RunningHub enlazadas en la model card.
- Latencia y throughput: no disponibles. El repositorio advierte de que cualquier cifra sin GPU, resolución, pasos y offload sería engañosa.

## Comparativa con modelos similares

| Aspecto | AI-KSK/ksk-video-261-comfyui-workflows | Wan 2.1 SCAIL-2 (referenciado) | Wan 2.2 Fun-A14B / Lightning (referenciado) |
|---|---|---|---|
| Tipo | Repositorio de grafos ComfyUI | Modelo de vídeo de terceros | Modelo de vídeo de terceros |
| Parámetros | No aplica | 14B (según nombre de archivo) | 14B (según nombre de archivo) |
| Contexto | No aplica | No disponible | No disponible |
| Licencia | other (contenido Apache-2.0; pesos no redistribuidos) | Términos propios del autor | Términos propios del autor |
| Disponibilidad | Hugging Face, ModelScope y Civitai; copias en RunningHub | No redistribuido en este repo | No redistribuido en este repo |
| Aportación | Cableado, ajustes y registro de fallos | Pesos y capacidades de generación | Pesos y variantes low-noise/lightning |

## Limitaciones y advertencias
- Los grafos resuelven los pesos por nombre de archivo exacto; si se renombran o se colocan en otra subcarpeta, los cargadores fallan, de forma silenciosa o ruidosa según el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo: conviene cargar un solo movimiento o un solo estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- La licencia del repositorio es "other"; el contenido se declara Apache-2.0, pero los modelos referenciados tienen sus propias condiciones, no redistribuidos aquí. Para uso comercial hay que revisar cada licencia de terceros por separado.
- El repositorio no incluye los JSON de los workflows: la model card indica "No workflow JSON shipped". Hay que obtenerlos desde los espejos enlazados (ModelScope, Civitai, RunningHub).
- El idioma declarado es en y los tutoriales incluyen vídeo en chino (Bilibili); no se documentan capacidades multilingües del flujo.
- Riesgo de alucinación visual y artefactos en personajes no documentado en la información disponible; al ser un flujo generativo de vídeo, conviene validar resultado a resultado.
- Se requiere ComfyUI reciente y tres extensiones (VideoHelperSuite, KJNodes, Easy-Use) para que los grafos carguen.
- Los enlaces a 88API son de afiliado y no forman parte técnica del repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-261-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1w2Ei6pEsJ/
- Tutorial en YouTube: https://www.youtube.com/watch?v=_LbRVl9hwnI
- RunningHub, copia ejecutable 1: https://www.runninghub.ai/post/2064973862177173505?inviteCode=rh-v1111
- RunningHub, copia ejecutable 2: https://www.runninghub.ai/post/2064974434917769218?inviteCode=rh-v1111
- RunningHub, copia ejecutable 3: https://www.runninghub.ai/post/2065059863197208578?inviteCode=rh-v1111
- RunningHub, copia ejecutable 4: https://www.runninghub.ai/post/2065060329721253889?inviteCode=rh-v1111
- RunningHub, copia ejecutable 5: https://www.runninghub.ai/post/2072998857560334336?inviteCode=rh-v1111
- Paquete en Quark Drive: https://pan.quark.cn/s/f2a5b3c4de5a
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-261-comfyui-workflows
- Civitai, workflow SCAIL-2 dos personas: https://civitai.com/models/2694378
- Civitai, workflow SCAIL-2 edición por referencia un personaje: https://civitai.com/models/3051810
- Civitai, workflow SCAIL-2 conducción un personaje: https://civitai.com/models/3051811
