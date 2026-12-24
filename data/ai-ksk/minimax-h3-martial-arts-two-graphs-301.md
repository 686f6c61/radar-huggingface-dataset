# AI-KSK/minimax-h3-martial-arts-two-graphs-301

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de flujos de trabajo (workflows) para ComfyUI publicados por AI-KSK como episodio 301 de su serie. Concretamente, incluye dos grafos JSON para generar video de artes marciales con MiniMax H3, un modelo de video de terceros que no se redistribuye aqui. El repositorio aporta el cableado de nodos, los ajustes y la documentacion de los fallos encontrados, con 257 nodos repartidos entre los dos grafos.

La relevancia practica reside en que documenta una configuracion reproducible de un pipeline complejo: condicionamiento por primer y ultimo fotograma, una pila de cinco LoRA, sincronizacion labial guiada por audio, etapa de upscale/restauracion y ensamblaje MP4 mediante VideoHelperSuite. El tamano del repositorio es de 0,0 GB porque los pesos referenciados se cargan desde copias locales del usuario, resueltos por nombre exacto de fichero.

Los grafos estan etiquetados para ingles y chino, y el contenido del repositorio (grafos y notas) se publica bajo Apache-2.0, mientras que los modelos referenciados tienen sus propias condiciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows; los grafos se construyen sobre MiniMax H3, modelo de video de terceros) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a pesos int8, fp16, fp32 y bf16 en los ficheros cargados por los grafos |
| Idiomas soportados | Ingles y chino (etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio; pesos de terceros bajo sus propios terminos |
| Formato de pesos | safetensors (MiniMax H3 y LoRA), .pth (RIFE 4.9); grafos en JSON de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Lo que contiene son dos grafos de ComfyUI (`01_MiniMax H3 武打工作流.json`, 119 nodos, y `02_MiniMax H3 武打工作流（多关键帧）.json`, 138 nodos) que orquestan MiniMax H3, descrito en la model card como modelo de referencia-a-video. La composicion de nodos documentada es: `GetNode` x50, `SetNode` x48, `LoadImage` x19, `Note` x10, `LoraLoader` x8 y `VHS_LoadVideo` x6, con 10 nodos cargadores de LoRA en total para permitir intercambiar adaptadores sin recablear el grafo.

Los pesos referenciados por nombre de fichero incluyen `MiniMax-H3-int8.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_fl2v_turbo_8step_v1.0_768p_comfyui_resized_avg_rank_64_bf16.safetensors`, `minimax_h3_latent_upscaler_3d_bf16.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`, `rife49.pth` y varios LoRA especificos de artes marciales y movimiento de camara. No se documenta numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas, video fuente y pista de audio.
- Condicionamiento por primer y ultimo fotograma (first/last-frame conditioning).
- Pila de LoRA intercambiable: cinco adaptadores en el grafo, con 10 nodos cargadores disponibles.
- Sincronizacion labial guiada por audio (audio-driven lip sync).
- Etapa dedicada de upscale y restauracion, con upscaler latente 3D y RIFE 4.9 para interpolacion de fotogramas.
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Grafo multikeyframe para trabajos con varios fotogramas clave.
- Soporte de prompt de texto (ingles y chino) ademas de las entradas visuales y de audio.

## Casos de uso

- Generacion de clips de artes marciales para previsualizacion de storyboard: el grafo de primer/ultimo fotograma permite fijar el encuadre inicial y final y dejar que el modelo interpole la accion, util para validar secuencias antes de rodaje real.
- Prototipado de escenas de accion con LoRA especificos: los adaptadores `wushu_action_fl2va_v7_2000step_no_adaln` y `wushu_spatial_physics_clean_2500` permiten ajustar el estilo de movimiento sin reentrenar.
- Doblaje o sincronizacion labial de video existente: el grafo acepta una pista de audio y un video fuente y aplica lip sync, adecuado para pruebas de localizacion de clips cortos.
- Restauracion y ampliacion de material generado: la etapa de upscale latente 3D mas RIFE 4.9 permite pasar de una generacion a 768p a una salida de mayor resolucion y tasa de fotogramas.
- Automatizacion de pipelines de contenido en ComfyUI: al ser grafos JSON exportados con nodos Get/Set, se pueden encadenar por lotes desde la API de ComfyUI para generar variantes con distintas semillas.
- Documentacion de depuracion de pipelines: el repositorio conserva los ajustes que fallaron y el orden de nodos original, lo que sirve como referencia para diagnosticar fallos de carga de pesos o de versiones de ComfyUI.
- Ejecucion remota sin GPU local: los enlaces a RunningHub permiten lanzar los mismos grafos en la nube con los pesos ya disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los grafos referencian pesos int8, fp16, fp32 y bf16, pero no se indica el consumo agregado.
- GPU recomendadas: no disponible en la documentacion.
- Cabe en GPU de consumo: no disponible; la presencia de un modelo de video int8, un codificador Qwen3-VL de 32B en int8 y varias pilas de LoRA sugiere requisitos altos, pero no hay cifras publicadas.
- Opciones de despliegue: ComfyUI con los nodos nativos LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy, ComfyUI-LayerStyle y nodos ComfyMath/JSON extract. Alternativa en la nube via RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios y no se han proporcionado datos de otros pipelines comparables.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; renombrar o mover los ficheros rompe los cargadores, de forma silenciosa o con error segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la documentacion recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- No se redistribuyen los pesos: el usuario debe obtener por su cuenta los modelos de terceros y respetar sus licencias.
- La licencia Apache-2.0 cubre solo los grafos y notas; el uso comercial de los modelos MiniMax H3 y de los LoRA depende de sus terminos propios.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas confirmados en metadatos; la madurez y el soporte son limitados.
- Riesgo de alucinacion y sesgos: no evaluados en la documentacion disponible.
- El enlace de 88API es un enlace de afiliado; el autor declara que puede recibir comision.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-martial-arts-two-graphs-301
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1rBty6AENs/
- Tutorial en YouTube: https://www.youtube.com/watch?v=3Ak4mkrhOrY
- Copia ejecutable en RunningHub (grafo 1): https://www.runninghub.ai/post/2095907246101291010?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (grafo 2): https://www.runninghub.ai/post/2096152360778584065?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-martial-arts-two-graphs-301
- Civitai (workflow): https://civitai.com/models/3032693
- Civitai (multikeyframe): https://civitai.com/models/3032694
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
