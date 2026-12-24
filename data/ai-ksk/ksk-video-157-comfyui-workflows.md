# AI-KSK/ksk-video-157-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-157-comfyui-workflows` no es un modelo de IA entrenado, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por AI-KSK como parte del episodio 157 de su serie divulgativa. Contiene 18 ficheros JSON con grafos de nodos lista para cargar en ComfyUI, orientados a generacion y edicion de video con control de camara y generacion entre dos imagenes (first-last-frame) usando Wan 2.1.

El repositorio no redistribuye pesos de modelos: los grafos referencian por nombre de fichero pesos de terceros, como `wan2.1_flf2v_720p_14B_fp16.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors` o `wan_2.1_vae.safetensors`, que el usuario debe descargar y colocar en las rutas esperadas. La propuesta es practica: aplicar LoRA de edicion de imagen (2511) con nodos deslizantes de camara para generar vistas vecinas y encadenar segmentos Wan 2.1 FLF2V de 33 fotogramas compartiendo imagen de unión con el segmento siguiente.

El interes para desarrolladores radica en que documenta un patron de composicion de grafos para video multi-plano sin recableado: un nodo de carga de LoRA, nodos de utilidades (INTEGER y extraccion de batch) y ensamblado MP4 con VideoHelperSuite. La documentacion es honesta respecto a su alcance: no hay benchmarks, los resultados dependen de la version de ComfyUI y de los nodos de terceros, y los grafos fallan si los nombres de los pesos no coinciden exactamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows ComfyUI, no de pesos) |
| Parametros totales | no disponible (depende de los modelos referenciados; Wan 2.1 FLF2V 14B es uno de ellos) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (generacion de video; ventana de 33 fotogramas por segmento Wan 2.1 FLF2V) |
| Tipos de cuantizacion | no disponible (referencia fp16, fp8 e4m3fn y LoRA rank 128 bf16 en los modelos de terceros) |
| Idiomas soportados | no especificados en la model card (tags en y zh; prompts de texto) |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los modelos referenciados son de terceros con sus propios terminos |
| Formato de pesos | no disponible (no se redistribuyen pesos; los grafos esperan ficheros .safetensors de terceros) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal ni documenta entrenamiento. Se compone de 18 archivos de workflow en JSON para ComfyUI, de los cuales 3 fueron analizados nodo a nodo (382 nodos en total). La composicion encontrada incluye 334 nodos de tipo no identificado en el resumen, 3 `VHS_VideoCombine`, 3 `easy showAnything`, 2 `ImageResizeKJv2`, 2 `JWImageExtractFromBatch` y 2 `JWInteger`.

El pipeline conceptual combina un LoRA de edicion de imagen (`lightx2v_I2V_14B_480p_cfg_step_distill_rank128_bf16.safetensors`, un adaptador destilado de rank 128 para I2V en 480p) con el modelo Wan 2.1 FLF2V de 720p en 14B (`wan2.1_flf2v_720p_14B_fp16.safetensors`), el codificador de texto `umt5_xxl_fp8_e4m3fn_scaled.safetensors`, el VAE `wan_2.1_vae.safetensors` y el codificador visual `clip_vision_h.safetensors`. La generacion se estructura en segmentos de 33 fotogramas por cada pasada de Wan 2.1 FLF2V, compartiendo la imagen final de un segmento como imagen inicial del siguiente para mantener continuidad entre vistas generadas por los deslizadores de camara. No se documenta RLHF, DPO ni datos de entrenamiento propios, ya que AI-KSK no entrena los modelos subyacentes.

## Capacidades

- Generacion de video condicionada por imagen y texto mediante Wan 2.1 FLF2V (first-last-frame-to-video) en segmentos de 33 fotogramas.
- Edicion y variacion de imagen guiada por LoRA destilado (`lightx2v I2V 14B` rank 128) para reducir pasos de muestreo.
- Control de camara mediante nodos deslizantes (`JWInteger`, `JWImageExtractFromBatch`) que generan vistas vecinas y permiten barrer una silueta a traves de cada union de segmentos.
- Encadenado de segmentos de video con imagen de frontera compartida para mantener alineacion sin desfase visual.
- Ensamblado y exportacion a MP4 mediante `VHS_VideoCombine` (VideoHelperSuite), ademas de salida en imagenes PNG.
- Procesamiento de lotes de imagenes con `ImageResizeKJv2` y extraccion de cuadros con `JWImageExtractFromBatch`.
- Carga de adaptadores LoRA sin recablear el grafo (1 nodo loader de LoRA).
- Utilidades de segmentacion de subtitulos en JSON (ficheros `merge_segments*.json`, no son grafos ComfyUI).

## Casos de uso

- Previsualizacion de planos de camara en preproduccion audiovisual: usar los deslizadores de camara para generar vistas contiguas de una escena y revisar la silueta en cada union antes de producir el plano definitivo.
- Generacion de video a partir de dos fotogramas clave: emplear los grafos Wan 2.1 FLF2V para interpolar un plano entre imagen inicial y final en segmentos de 33 fotogramas, adecuado para transiciones controladas en montaje.
- Edicion de video con LoRA de imagen: cargar el LoRA `lightx2v_I2V_14B_480p_cfg_step_distill_rank128_bf16` para aplicar cambios de estilo o identidad al material fuente sin reentrenar.
- Postproduccion de video corto para redes: ensamblar segmentos generados con `VHS_VideoCombine` y exportar MP4 listo para publicacion cuando se necesita un plano continuo de 5-6 segundos.
- Generacion de storyboards animados: a partir de un guion y una imagen de referencia, producir varios segmentos encadenados que comparten imagen de frontera para mantener coherencia entre planos.
- Experimentacion con nodos ComfyUI: el repositorio sirve como plantilla para aprender a encadenar FLF2V con extraccion de cuadros y resize, ya que los grafos se conservan como fueron ejecutados, no reconstruidos.
- Prototipado de demos en RunningHub: las copias enlazadas permiten ejecutar los grafos sin montaje local, util para validar el flujo antes de desplegar en una GPU propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay mediciones de tiempo de reloj asociadas al repositorio y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y configuracion de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. Depende de los modelos referenciados; Wan 2.1 FLF2V 14B en fp16 requiere del orden de decenas de GB de VRAM si se ejecuta completo en memoria, y las variantes fp8 y el LoRA destilado reducen el consumo.
- GPU recomendadas: no disponible en la model card. Por el tamano del modelo de terceros (14B en fp16), encajan GPU de数据中心 como A100 80GB o H100 80GB; en consumer serian necesarias configuraciones con offload a RAM o cuantizacion adicional.
- Cabe en consumer GPU: no confirmado. Algunos grafos usan modelos auxiliares en fp8 (`umt5_xxl_fp8_e4m3fn_scaled`, `lightx2v...bf16`), lo que sugiere que parte del flujo puede ejecutarse con GPUs de 24 GB o superiores, pero el autor no lo garantiza.
- Opciones de despliegue: ComfyUI como motor principal, con dependencias ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables: es un flujo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de repositorios comparables de workflows ComfyUI para Wan 2.1 FLF2V, y el contenido no es un modelo evaluable con benchmarks de parametros o contexto.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero: renombrar los `.safetensors` o moverlos de subcarpeta provoca fallos silenciosos o visibles segun el nodo.
- `merge_segments*.json` y los ficheros de subtitulos son utilidades JSON, no grafos de ComfyUI; cargarlos en ComfyUI produce un canvas vacio.
- Los resultados dependen de la version de ComfyUI y de los nodos de terceros: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- No se redistribuyen los pesos de terceros; los terminos de Wan 2.1, UMT5, CLIP Vision y los LoRA referenciados son responsabilidad de quien ejecuta el flujo.
- La licencia Apache-2.0 cubre solo los grafos y notas del repositorio, no los modelos subyacentes.
- No hay benchmarks de rendimiento ni garantias de calidad visual; el exito de generacion depende del hardware, la resolucion y los parametros de offload.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video en segmentos breves de 33 fotogramas; el autor recomienda revisar nodos de previsualizacion intermedios antes de renders largos.
- Sesgos conocidos: no documentados.
- Idiomas: la model card no especifica la lista de lenguajes soportados por las generaciones; los prompts de texto dependen del codificador UMT5 y del modelo Wan 2.1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-157-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1S4r5BxE4G/
- Tutorial en YouTube: https://www.youtube.com/watch?v=Qdr9GWVfows
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2010974579350577153?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2011044989047939074?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999294359347200?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999294833303552?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-157-comfyui-workflows
- Workflow en Civitai (Wan2.1 flf2v 两图首尾帧循环): https://civitai.com/models/3066016
- Workflow en Civitai (Visualizacion de control de camara multiangulo 2511): https://civitai.com/models/3066018
- Plataforma API 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
