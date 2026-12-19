# AI-KSK/ksk-video-1-comfyui-workflows

## Resumen

AI-KSK/ksk-video-1-comfyui-workflows no es un modelo de IA en sentido estricto, sino un paquete de siete grafos de ComfyUI (189 nodos en total) para generacion de video con la familia Wan2.1 VACE en su variante nativa de ComfyUI. Lo publica el usuario AI-KSK dentro de su serie "Episode 1" y su proposito es documentar el cableado, los ajustes y los fallos observados al ejecutar los flujos sobre los pesos oficiales de terceros.

El repositorio no entrena ni redistribuye pesos: los grafos resuelven por nombre exacto de fichero modelos externos como `wan2.1_vace_14B_fp16.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors`, `sam2.1_hiera_large.safetensors` o el LoRA `Wan21_CausVid_14B_T2V_lora_rank32-1.safetensors`. La relevancia practica esta en que ofrece configuraciones reproducibles (con seed registrada) para tareas de image-to-video, control por pose, repintado enmascarado, extension de video y condicionamiento por primer y ultimo fotograma.

El tamano del repositorio es de 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada para los grafos y notas es Apache-2.0. No hay informacion sobre idiomas soportados ni sobre arquitectura propia del proyecto, ya que la arquitectura subyacente pertenece a los modelos Wan2.1 VACE referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (grafos ComfyUI); los modelos referenciados usan la arquitectura Wan2.1 VACE con rama de control VACE y LoRAs SVI de continuacion |
| Parametros totales | No disponible para el repositorio; los pesos referenciados incluyen `wan2.1_vace_14B_fp16.safetensors` (14B en el nombre del fichero) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencian pesos fp16 y fp8_e4m3fn_scaled en los ficheros cargados) |
| Idiomas soportados | No disponibles (prompts de texto gestionados por `umt5_xxl_fp8_e4m3fn_scaled.safetensors`) |
| Licencia | Apache-2.0 para grafos y notas; los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | JSON de grafos ComfyUI; los pesos referenciados son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente grafos exportados de ComfyUI en formato JSON, sin pesos ni codigo de entrenamiento. Los grafos se construyen sobre dos componentes tecnicos: SVI (LoRAs de continuacion SVI) y VACE (rama de control VACE). La composicion de nodos de los grafos analizados incluye `INTConstant` x16, `CLIPTextEncode` x14, `VHS_VideoCombine` x10, `ImageResizeKJ` x8, `VAEDecode` x7, `TrimVideoLatent` x7 y 7 nodos cargadores de LoRA, lo que permite intercambiar adaptadores sin recablear el grafo.

No hay datos de entrenamiento, numero de tokens, composicion de dataset ni procesos de RLHF/DPO porque el autor no entrena modelos. Los grafos apuntan a pesos de terceros: `Wan21_CausVid_14B_T2V_lora_rank32-1.safetensors`, `sam2.1_hiera_large.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors`, `wan2.1_vace_14B_fp16.safetensors` y `wan_2.1_vae_Comfy-Org.safetensors`. La resolucion de estos ficheros es por nombre exacto, de modo que cualquier renombrado o cambio de subcarpeta obliga a editar los nodos cargadores.

## Capacidades

- Generacion de video a partir de texto (grafo `文生视频-Wan2.1-VACE-Native.json`, 19 nodos).
- Generacion de video a partir de una imagen de referencia (grafo `单图参考-Wan2.1-VACE-Native.json`, 23 nodos).
- Generacion de video a partir de dos imagenes de referencia (grafo `双图参考-Wan2.1-VACE-Native.json`, 39 nodos).
- Edicion por referencia (grafo `参考编辑-Wan2.1-VACE-Native.json`, 30 nodos).
- Control combinado de control y referencia (grafo `控制+参考-Wan2.1-VACE-Native.json`, 27 nodos).
- Extension de video (grafo `视频扩展-Wan2.1-VACE-Native.json`, 26 nodos).
- Condicionamiento por primer y ultimo fotograma (grafo `首尾帧-Wan2.1-VACE-Native.json`, 25 nodos).
- Generacion condicionada por pose y repintado enmascarado.
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Intercambio de adaptadores LoRA sin recablear el grafo (7 nodos cargadores de LoRA).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision analitica mas alla del condicionamiento visual propio de los grafos.

## Casos de uso

- Extension de clips existentes: el grafo `视频扩展-Wan2.1-VACE-Native.json` permite continuar un video de entrada usando los LoRAs SVI de continuacion, util para alargar tomas sin volver a grabar.
- Interpolacion entre primer y ultimo fotograma: el grafo `首尾帧-Wan2.1-VACE-Native.json` genera la transicion intermedia entre dos imagenes fijas, adecuado para animar storyboards o transiciones de montaje.
- Edicion por referencia visual: el grafo `参考编辑-Wan2.1-VACE-Native.json` aplica el estilo o contenido de una imagen de referencia sobre un video base, util en postproduccion de bajo coste.
- Control de movimiento por pose: el soporte de generacion condicionada por pose permite dirigir la interpretacion de un personaje a partir de una secuencia de esqueletos, aplicable a animacion previa o prototipado de coreografias.
- Repintado enmascarado de regiones: el repintado enmascarado permite sustituir objetos o fondos concretos en un video sin regenerar el plano completo.
- Prototipado de anuncios y piezas cortas: los siete grafos cubren text-to-video, image-to-video y referencia doble, lo que permite iterar variantes de un mismo plano cambiando solo el prompt o la imagen de entrada.
- Reproduccion de experimentos: cada grafo conserva la seed y los ajustes de la ejecucion registrada, lo que facilita auditar que configuracion produjo cada resultado en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la resolucion, el numero de pasos y el offload configurado en cada grafo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los grafos referencian pesos de 14B en fp16 (`wan2.1_vace_14B_fp16.safetensors`), lo que en la practica exige cuantizacion o offload para caber en GPU de consumo, pero el repositorio no documenta cifras.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-WanVideoWrapper, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyUI-LayerStyle. Tambien hay copias ejecutables en RunningHub enlazadas desde la model card.
- Latencia y throughput estimados: no disponibles; la model card declina publicar tiempos de reloj.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-1-comfyui-workflows | Grafos ComfyUI para Wan2.1 VACE | No aplica (referencia pesos de 14B) | No disponible | Apache-2.0 (grafos) | Hugging Face, RunningHub, Quark |
| Wan2.1 VACE (pesos oficiales referenciados) | Modelo de generacion de video | 14B (segun nombre de fichero) | No disponible | Terminos propios de terceros | Pesos publicos referenciados en los grafos |
| Repositorios de workflows ComfyUI equivalentes | Grafos ComfyUI | No aplica | No disponible | Variable | No disponible |

La comparativa se limita a los elementos citados en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros locales se renombran o se mueven de subcarpeta, los nodos cargadores fallan de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la recomendacion del autor es cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El autor no entrena los modelos ni redistribuye los pesos; no hay garantia sobre los terminos de licencia de los pesos de terceros referenciados, que deben revisarse por separado antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limites de contexto porque el repositorio no define un modelo propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que refleja que solo contiene JSON y una imagen de portada, no pesos.
- Las copias en RunningHub enlazadas son la misma build, no una variante distinta.
- La model card incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; debe tratarse como contenido promocional y no como recomendacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-1-comfyui-workflows
- Tutorial en Bilibili (en chino): https://www.bilibili.com/video/BV1RMJBzFEuN/
- Tutorial en YouTube: https://www.youtube.com/watch?v=IYG_TkUxgPY
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072999762233958400?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999762674360320?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999763114762240?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2072999763643244544?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 5: https://www.runninghub.ai/post/2072999764167532544?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 6: https://www.runninghub.ai/post/2072999764716986368?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/606e4e6087d6
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
