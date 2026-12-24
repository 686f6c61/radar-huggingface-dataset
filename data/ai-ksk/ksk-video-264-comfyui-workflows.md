# AI-KSK/ksk-video-264-comfyui-workflows

## Resumen

AI-KSK Episode 264 es un repositorio de flujos de trabajo (workflows) para ComfyUI centrado en la generacion de video con los modelos Wan 2.x de terceros, combinados con adaptadores LoRA, cuantizaciones GGUF y un LoRA de DPO. Lo publica el autor AI-KSK como material tutorial de su serie de episodios, no como un modelo entrenado por el. El repositorio aporta el cableado de nodos, los ajustes y el registro de configuraciones que se ejecutaron realmente, pero no incluye los pesos de los modelos ni los ficheros JSON de los flujos (la model card indica explicitamente "No workflow JSON shipped").

El interes practico esta en que documenta 7 grafos parseados nodo a nodo (375 nodos en total) para tareas concretas de video: accion guiada por uno, dos o tres personajes, video largo, edicion con referencia unica y doble, y reemplazo con multiples referencias. Los grafos se apoyan en Wan 2.x y en un conjunto amplio de LoRA (45 nodos `LoraLoaderModelOnly`), ademas de SAM3 para seguimiento de video, CLIP Vision ViT-H y encoders UMT5-XXL en fp8 y GGUF.

Es relevante ahora porque muestra una ruta reproducible (aunque fragil) para montar pipelines de generacion de video con modelos Wan 2.x en ComfyUI, incluyendo variantes cuantizadas Q4_K_M y Q8_0 para reducir requisitos de VRAM, y porque documenta explicitamente los fallos tipicos (nombres de fichero exactos, apilado de LoRA, dependencia de version de ComfyUI) que suelen romper este tipo de grafos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: conjunto de grafos ComfyUI sobre modelos Wan 2.x (transformer de difusion para video) con LoRA, VAE, encoders de texto y SAM3 |
| Parametros totales | No disponible como entidad unica; los pesos referenciados incluyen variantes de 14B (Wan 2.1/2.2) y encoders UMT5-XXL |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un pipeline de difusion de video) |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q8_0), fp8 (e4m3fn, scaled), bf16, fp16, fp32 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Repositorio: Apache-2.0; pesos de terceros: bajo sus propios terminos ("other" en la ficha de HF) |
| Formato de pesos | safetensors y GGUF (los pesos no se redistribuyen en el repo) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se construyen sobre Wan 2.x, modelos de difusion para video de terceros que AI-KSK no entrena ni redistribuye. La composicion de nodos de los grafos parseados es: `LoraLoaderModelOnly` x45, `ImageResizeKJv2` x20, `SAM3_VideoTrack` x18, `CLIPTextEncode` x17, `VHS_VideoCombine` x17 y `easy mathInt` x15, entre otros. Los grafos referencian por nombre exacto de fichero pesos como `wan2.1_14B_SCAIL_2-Q4_K_M.gguf`, `wan2.1_14B_SCAIL_2_fp8_scaled.safetensors`, `SCAIL-2-Q8_0.gguf`, `wan2.1_SCAIL_2_DPO_lora_bf16.safetensors`, `Wan2_1_VAE_bf16.safetensors`, `clip_vision_vit_h.safetensors`, `sam3.1_multiplex_fp16.safetensors`, `umt5-xxl-encoder-Q4_K_M.gguf` y varios LoRA de LightX2V, FastWan, PusaV1 y WanAnimate.

La innovacion tecnica del repositorio no esta en la arquitectura del modelo sino en el cableado: pose-conditioned generation, masked repaint, ensamblado de MP4 mediante VideoHelperSuite, 45 nodos de carga de LoRA para intercambiar adaptadores sin recablear el grafo, y grafos encadenados por etapas (por ejemplo, `stage1_480p`, `stage2_480p`, `stage3_720p_beta`) que permiten reejecutar solo la etapa que falla. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni el proceso de RLHF/DPO de los modelos Wan subyacentes; el repositorio solo referencia un LoRA de DPO ya entrenado (`wan2.1_SCAIL_2_DPO_lora_bf16.safetensors`).

## Capacidades

- Generacion de video condicionada por pose a partir de una o varias imagenes de entrada.
- Accion guiada por un, dos o tres personajes (grafos especificos para cada caso).
- Video largo con edicion por referencia unica y doble.
- Reemplazo y edicion con multiples referencias de imagen.
- Masked repaint (repintado enmascarado) sobre regiones del video.
- Seguimiento de video con SAM3 (`SAM3_VideoTrack`, 18 nodos en los grafos parseados).
- Carga e intercambio de adaptadores LoRA sin recablear el grafo (45 nodos `LoraLoaderModelOnly`).
- Ensamblado de salida en MP4 mediante `VHS_VideoCombine` y exportacion de imagenes PNG.
- Entrada de texto mediante `CLIPTextEncode` con encoders UMT5-XXL (fp8 o GGUF Q4_K_M).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio en la informacion disponible.

## Casos de uso

- Generacion de video de accion con un solo personaje: usar el grafo `SCAIL 2 单人生物长视频驱动.json` (57 nodos) partiendo de una imagen fija y una secuencia de pose; el pipeline encadena etapas 480p y 720p y permite reejecutar solo la etapa fallida.
- Edicion de video largo con referencia unica: el grafo `SCAIL 2 单人参考编辑长视频.json` (58 nodos) aplica masked repaint sobre regiones seleccionadas, adecuado para retoques localizados sin regenerar todo el metraje.
- Escenas con dos personajes: `SCAIL 2 双人参考编辑长视频.json` (58 nodos) permite editar con dos referencias simultaneas, util para planos de dialogo o interaccion entre dos sujetos.
- Accion guiada por grupo de tres personajes: `SCAIL 2 三人群体动作引导.json` (55 nodos) para coreografias o acciones colectivas condicionadas por pose.
- Reemplazo de sujeto con multiples imagenes de referencia: los grafos `SCAIL 2 多图参考.json` (40 nodos) y `SCAIL 2 多图参考（参考编辑）.json` (52 nodos) sirven para sustituir un personaje u objeto manteniendo coherencia entre varias vistas.
- Prototipado en VRAM reducida: usar las variantes GGUF (`wan2.1_14B_SCAIL_2-Q4_K_M.gguf`, `SCAIL-2-Q8_0.gguf`) y el encoder `umt5-xxl-encoder-Q4_K_M.gguf` para bajar el consumo de memoria frente a fp16/bf16, a costa de calidad.
- Reproduccion de resultados de tutorial: los 11 ficheros de portada son fotogramas de la ejecucion registrada, por lo que fijar la semilla permite comparar contra la referencia del autor.
- Ejecucion en la nube sin montar ComfyUI local: las 6 copias en RunningHub enlazadas en la model card son el mismo build, utiles para validar un grafo antes de invertir en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no publica ningun benchmark de tiempo de reloj ("No wall-clock benchmark is published with this repository") y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Los grafos referencian variantes de 14B en bf16/fp16, fp8 scaled y GGUF Q4_K_M/Q8_0; la eleccion de cuantizacion es el principal factor de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada. Los modelos Wan 2.x de 14B en precision completa suelen requerir GPU de datacenter; las variantes GGUF Q4_K_M y fp8 reducen el requisito, pero el autor no publica cifras.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion y del offload configurado en cada grafo.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use. No se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La model card descarta publicar numeros sin parametros de GPU, resolucion, pasos y offload.
- Almacenamiento: el repositorio ocupa 0.0 GB porque no redistribuye pesos; los pesos referenciados deben descargarse aparte y colocarse en las rutas que esperan los loaders.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros repositorios de workflows ni con otros pipelines de generacion de video, y no se dispone de datos de rendimiento propios para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun la model card.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; hay que cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambiar el JSON.
- La model card indica "No workflow JSON shipped" en el encabezado, aunque despues describe 7 ficheros de workflow parseados; esta contradiccion debe verificarse antes de asumir que los JSON estan incluidos en el repositorio.
- Licencia: el contenido del repositorio (grafos y notas) es Apache-2.0, pero los pesos referenciados son de terceros bajo sus propios terminos; el uso comercial depende de las licencias de Wan 2.x, SAM3, UMT5-XXL y cada LoRA, no de la licencia del repositorio.
- El autor no entrena ni redistribuye los modelos base y no reclama autoria sobre ellos; cualquier uso en produccion debe revisar los terminos de cada peso por separado.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un LLM, pero la calidad y coherencia del video dependen de los modelos Wan subyacentes y de los LoRA, no del repositorio.
- Idioma: la model card declara solo ingles; los nombres de fichero de los grafos estan en chino, lo que puede complicar la gestion en entornos con codificacion distinta.
- Sin benchmark de rendimiento publicado: no hay forma de estimar latencia o throughput sin medir en el propio hardware.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-264-comfyui-workflows
- Bilibili walkthrough (chino): https://www.bilibili.com/video/BV1jWL96nEpw/
- YouTube walkthrough: https://www.youtube.com/watch?v=mVdLtve8pYA
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2067141217971953665?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2067154114169098241?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2067260588245471234?inviteCode=rh-v1111
- RunningHub (copia ejecutable 4): https://www.runninghub.ai/post/2067260607614767105?inviteCode=rh-v1111
- RunningHub (copia ejecutable 5): https://www.runninghub.ai/post/2067457625243086849?inviteCode=rh-v1111
- RunningHub (copia ejecutable 6): https://www.runninghub.ai/post/2072998836324573184?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2a5b3c4de5a
