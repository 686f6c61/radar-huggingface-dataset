# AI-KSK/ksk-video-176-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA en sentido estricto, sino un paquete de flujos de trabajo (workflows) para ComfyUI publicados por AI-KSK dentro de su serie de tutoriales, en concreto el episodio 176. El contenido consiste en un grafo JSON (`minimax remover 视频去水印.json`, 26 nodos) que encadena tareas de postproduccion de video: eliminacion de marca de agua, interpolacion de fotogramas y escalado (upscale). El repositorio no redistribuye pesos ni entrena modelos; solo aporta el cableado de nodos, los ajustes y la documentacion del proceso.

El flujo se apoya en modelos de terceros: un removedor MiniMax construido sobre el trabajo temprano de Wan 2.1 (`Wan2_1-MiniMaxRemover_1_3B_fp16.safetensors`), el VAE `Wan2_1_VAE_bf16.safetensors`, el codificador de texto `umt5_xxl_fp16.safetensors` y un LoRA de destilacion `lightx2v_T2V_14B_cfg_step_distill_v2_lora_rank128_bf16.safetensors`. La model card menciona tambien MiniMax H3 como referencia tecnica y las etapas de interpolacion GIMM y upscale FlashVSR.

Su relevancia es practica para quien ya trabaja con ComfyUI y necesita reproducir un pipeline concreto de limpieza y mejora de clips generados por Seedance 2.0. El tamano del repositorio es de 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es `other` para el repositorio, con Apache-2.0 indicada en la seccion de licencia de la model card para los grafos y notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; paquete de workflows ComfyUI (grafo JSON de 26 nodos) sobre modelos Wan 2.1 / MiniMax |
| Parametros totales | No disponible (los pesos referenciados son de terceros: removedor de 1,3B, VAE, UMT5-XXL y LoRA de 14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian fp16 y bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` en el repositorio; Apache-2.0 para grafos y notas segun la model card; pesos de terceros bajo sus propios terminos |
| Formato de pesos | No aplica (el repo no incluye pesos); los modelos referenciados son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Lo que contiene es un grafo de ComfyUI que orquesta modelos de terceros: un removedor de marca de agua basado en MiniMax sobre Wan 2.1, un VAE Wan 2.1 en bf16, un codificador de texto UMT5-XXL en fp16 y un LoRA de destilacion de pasos de lightx2v para un modelo T2V de 14B. La model card indica que los grafos se construyen sobre MiniMax H3 (referencia a video) y que AI-KSK no entreno los modelos ni reclama autoria sobre ellos.

La composicion de nodos del grafo analizado incluye `MaskToImage` (x3), `WanVideoEncode` (x2), `PreviewImage` (x2), `VHS_VideoCombine` (x2), `WanVideoMiniMaxRemoverEmbeds` (x1) y `LoadWanVideoT5TextEncoder` (x1). El flujo encadena dos grafos: primero un removedor MiniMax que elimina la marca de agua mediante enmascarado y repintado, despues una pasada de interpolacion GIMM y finalmente un upscale con FlashVSR. No se documenta ningun proceso de entrenamiento, dataset ni tecnica de RLHF/DPO, porque el repositorio no entrena modelos.

## Capacidades

- Eliminacion de marcas de agua en video mediante enmascarado y repintado (masked repaint).
- Interpolacion de fotogramas (GIMM) para aumentar la tasa de fotogramas de clips con cadencia baja.
- Escalado de video (upscale) con FlashVSR.
- Montaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Entrada de imagenes fijas, video fuente y prompts de texto; salida en MP4 y PNG.
- Ejecucion por etapas con nodos de previsualizacion intermedios para inspeccionar antes de renderizar.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues mas alla del ingles declarado.

## Casos de uso

- Limpieza de clips generados por Seedance 2.0: el grafo elimina la marca de agua de esquina que aparece en los clips de Xiaoyunque enmascarando la zona y repintando con el removedor MiniMax sobre Wan 2.1.
- Mejora de cadencia para publicacion: la pasada de interpolacion GIMM eleva la tasa de fotogramas de clips con cadencia modesta antes de subirlos a plataformas que premian video fluido.
- Escalado de resolucion para entrega: el upscale FlashVSR permite llevar clips de baja resolucion a resoluciones mayores sin rehacer la generacion.
- Reproduccion de un pipeline conocido: al incluir el grafo exacto que se ejecuto, con los ajustes sin limpiar, sirve para replicar resultados y diagnosticar que etapa falla.
- Integracion en flujos ComfyUI existentes: los grafos se pueden abrir y reutilizar en instalaciones con ComfyUI-WanVideoWrapper, VideoHelperSuite, KJNodes y Comfyroll.
- Docencia y tutoriales: la model card enlaza walkthroughs en Bilibili y YouTube, y copias ejecutables en RunningHub, utiles para demostrar postproduccion de video generativo.
- Comparacion de ajustes: al conservar los ajustes originales y las notas de lo que fallo, sirve como referencia para depurar configuraciones de offload y pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no publica benchmark de tiempo de reloj y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos referenciados (removedor de 1,3B en fp16, VAE bf16, UMT5-XXL fp16 y LoRA de 14B) y de los ajustes de offload del grafo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos ComfyUI-WanVideoWrapper, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y Comfyroll; copias ejecutables en RunningHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos de la misma categoria; es un paquete de workflows sobre modelos de terceros (Wan 2.1, MiniMax, GIMM, FlashVSR) y no se proporcionan datos de rendimiento que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambiar el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados son de terceros y estan sujetos a sus propios terminos, por lo que el uso comercial depende de las licencias de Wan 2.1, MiniMax, UMT5 y el LoRA de lightx2v.
- La licencia del repositorio es `other`, con Apache-2.0 indicada solo para grafos y notas; conviene revisar los terminos antes de reutilizar el material.
- No hay benchmark de rendimiento publicado; cualquier estimacion de latencia o throughput carece de parametros de referencia.
- El idioma declarado es solo ingles; no se documenta soporte multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- La model card incluye enlaces de afiliado (88API) y enlaces a servicios externos (RunningHub, Quark, ModelScope) que no forman parte del contenido tecnico del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-176-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1REcbzdEdn/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=yp0dcysS4XY
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999251992682496?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999252441473024?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-176-comfyui-workflows
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
