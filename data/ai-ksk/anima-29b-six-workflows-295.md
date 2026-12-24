# AI-KSK/anima-29b-six-workflows-295

## Resumen

AI-KSK/anima-29b-six-workflows-295 es un repositorio de la serie AI-KSK (episodio 295) que recopila seis grafos de ComfyUI para generacion de imagen, todos construidos sobre el checkpoint de terceros `Anima-2.9B-preview-v1.safetensors`, el codificador de texto `qwen_3_06b_base` y el VAE `qwen_image_vae`. El repositorio no contiene pesos de modelo: su aporte es el cableado de nodos, los ajustes y la documentacion de los grafos tal como se ejecutaron.

Los seis flujos cubren el ciclo completo alrededor del checkpoint: texto a imagen oficial, ampliacion 1,5x, renderizado en tres etapas, redibujado por bloques (tiled), reparacion de caras y manos, e img2img inteligente con reversion de prompt mediante Qwen3-VL. En total se analizaron 116 nodos repartidos en seis ficheros JSON, con predominio de `CLIPTextEncode` (12), `KSampler` (9), `PreviewImage` (8), `SaveImage` (7), `CLIPLoader` (6) y `VAEDecode` (6).

Su relevancia es practica: sirve como referencia reproducible de configuraciones de ComfyUI que funcionan (y de las que fallan) sobre la familia Qwen-Image, con la advertencia de que los grafos resuelven los pesos por nombre exacto de fichero y dependen de la version de ComfyUI y del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de grafos ComfyUI; el checkpoint referenciado es Anima-2.9B preview, basado en Qwen-Image segun la model card) |
| Parametros totales | 2,9B (checkpoint referenciado `Anima-2.9B-preview-v1.safetensors`; el repo no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) segun las etiquetas de la model card |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No aplica al repo (0,0 GB); los grafos referencian `.safetensors` y `.pth`/`.pt` externos |

## Arquitectura y entrenamiento

El repositorio no entrena ni redistribuye modelos. Segun la model card, los grafos se construyen sobre Qwen-Image (modelos de imagen Qwen-Image-Edit) y sobre el checkpoint `Anima-2.9B-preview-v1.safetensors`, acompanado del codificador de texto `qwen_3_06b_base.safetensors` y del VAE `qwen_image_vae.safetensors`. AI-KSK declara explicitamente que no entreno estos modelos ni reclama autoria sobre ellos.

La composicion de nodos de los grafos analizados es: `CLIPTextEncode` x12, `KSampler` x9, `PreviewImage` x8, `SaveImage` x7, `CLIPLoader` x6 y `VAEDecode` x6. Los grafos incluyen etapas adicionales de ampliacion y restauracion, y hacen uso de modelos auxiliares de deteccion y segmentacion: `bbox/face_yolov8n.pt`, `bbox/hand_yolov8s.pt`, `sam_vit_b_01ec64.pth`, `segm/PitHandDetailer-v2-Test-v9c.pt` y el ampliador `4x_NMKD-Siax_200k.pth`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de imagen texto a imagen mediante el flujo oficial de Anima 2.9B en ComfyUI.
- Ampliacion y restauracion de imagen (flujo de 1,5x con modelo de upscale NMKD-Siax).
- Renderizado en tres etapas para calidad progresiva.
- Redibujado por bloques (tiled redraw) para resoluciones altas con 27 nodos en el grafo.
- Reparacion de caras y manos mediante deteccion YOLOv8 y segmentacion SAM (grafo de 29 nodos).
- Img2img inteligente con reversion de prompt usando Qwen3-VL (grafo de 14 nodos).
- Entrada de una o varias imagenes fijas y prompts de texto; salida en PNG.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso.

## Casos de uso

- Generacion de ilustraciones base: usar el grafo `01_Anima-2.9B官方文生图` con prompts de texto para obtener imagenes de partida antes de cualquier postproceso.
- Escalado de imagenes generadas: aplicar el grafo `02_Anima-2.9B｜1.5倍高清放大` con `4x_NMKD-Siax_200k.pth` para subir resolucion manteniendo detalle.
- Renderizado de alta calidad en produccion: emplear el grafo de tres etapas (`03`) cuando se necesita calidad final y se puede asumir mayor tiempo de computo.
- Imagenes de gran resolucion: usar el redibujado por bloques (`04`, 27 nodos) para evitar artefactos en resoluciones que no caben en una sola pasada.
- Retrato y fotografia de personajes: aplicar el grafo `05` con deteccion de cara y mano (YOLOv8 + SAM + PitHandDetailer) para corregir manos y rostros deformados tipicos de modelos de difusion.
- Edicion guiada por imagen de referencia: usar el grafo `06` de img2img con Qwen3-VL para revertir la imagen a prompt y regenerar variaciones controladas.
- Reproduccion de experimentos: los grafos se conservan tal como se ejecutaron, lo que permite auditar ajustes concretos (semillas, pasos, loaders) en un entorno ComfyUI equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj, ya que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint referenciado es de 2,9B parametros, pero no se documentan requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-KJNodes, ComfyUI-TTP tile tools, ComfyUI-Easy-Use y rgthree-comfy.
- Latencia y throughput: no disponible; la model card declara que cualquier cifra sin GPU, resolucion, pasos y offload seria carente de sentido.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros modelos y la informacion proporcionada no permite establecer alternativas equivalentes con datos verificables.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros locales se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos: los modelos referenciados (Anima 2.9B, Qwen-Image, YOLOv8, SAM, NMKD-Siax, PitHandDetailer) son de terceros y estan sujetos a sus propios terminos de licencia.
- La licencia Apache-2.0 cubre unicamente los grafos y notas del repositorio, no los modelos referenciados.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma mas alla de las etiquetas en/zh.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.
- Los grafos estan orientados a ComfyUI; no se documenta uso fuera de ese ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/anima-29b-six-workflows-295
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1wG8G62Epx/
- Tutorial en YouTube: https://www.youtube.com/watch?v=EqhYXn8oDqk
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2089343535781859329?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2089343542203346946?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2089343554559758337?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2089343606166499330?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2089581532066443265?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2089668746540572673?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/anima-29b-six-workflows-295
- Civitai (Anima 2.9B Three-Stage Render): https://civitai.com/models/2869596
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
