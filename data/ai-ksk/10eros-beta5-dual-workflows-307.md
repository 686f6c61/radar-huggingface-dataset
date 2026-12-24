# AI-KSK/10eros-beta5-dual-workflows-307

## Resumen

AI-KSK/10eros-beta5-dual-workflows-307 no es un modelo entrenado, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK dentro de su serie de episodios tecnicos. Concretamente, el episodio 307 contiene dos grafos JSON independientes orientados a la refinacion de video con audio sincronizado, construidos sobre el modelo de referencia MiniMax H3 (referencia-a-video). El repositorio no redistribuye pesos: solo aporta el cableado de nodos, los ajustes y el registro de resultados de una ejecucion real.

Los dos flujos suman 98 nodos y se diferencian por su ruta de audio y muestreo: uno de 66 nodos (flujo de refinacion en dos pasadas con VA de referencia) y otro de 32 nodos (flujo de avatar digital con audio y SelfLift). El interes practico esta en reproducir una cadena completa de generacion y posproceso de video local sin partir de cero, aunque el resultado depende estrictamente de disponer de los ficheros de pesos referenciados por nombre exacto.

Al tratarse de un repositorio de grafos y no de un modelo de lenguaje o de pesos publicados, los datos de arquitectura, parametros y benchmarks no existen en la informacion disponible; la ficha documenta lo que el repositorio realmente aporta y sus dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de grafos ComfyUI sobre MiniMax H3 (referencia-a-video) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencia pesos int8, fp16, fp32 y nvfp4/awq en los ficheros del grafo |
| Idiomas soportados | Ingles y chino (etiquetas de la model card) |
| Licencia | Apache-2.0 para los grafos y notas del repositorio |
| Formato de pesos | JSON (grafos); pesos referenciados en safetensors, no redistribuidos |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se construyen sobre MiniMax H3, un modelo de referencia-a-video de terceros, que los autores declaran explicitamente que no han entrenado ni redistribuido. La arquitectura real corresponde a MiniMax H3, pero sus detalles (parametros, atencion, entrenamiento) no aparecen en la informacion proporcionada.

La composicion de nodos de los grafos analizados incluye: 12 `LoraLoaderModelOnly`, 12 `LoadImage`, 6 `LoadAudio`, 4 `VAELoader`, 3 `MiniMaxH3AVDecodeT8` y 3 `AudioCrop`, ademas de un total de 13 nodos de carga de LoRA que permiten intercambiar adaptadores sin recablear. Los dos grafos miden 66 y 32 nodos respectivamente y conservan el diseno original tal como se exporto.

## Capacidades

- Generacion y refinacion de video a partir de imagenes fijas, video fuente y/o pista de audio.
- Sincronizacion labial (lip sync) guiada por audio.
- Etapa dedicada de upscale y restauracion.
- Repintado enmascarado (masked repaint) para retoques localizados.
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Dos rutas de trabajo independientes: no son presets intercambiables, cada una fija su ruta de audio y muestreo.
- Carga de multiples LoRA (13 nodos de loader) para ajustar estilo o movimiento.
- Ejecucion estrictamente local en ComfyUI, con posibilidad de re-ejecutar solo la etapa fallida.

## Casos de uso

- Sincronizacion labial de video: el flujo de avatar digital (`10Eros+Beta5+SelfLift音频数字人精修流.json`) toma una imagen, un video fuente y una pista de audio para producir un MP4 con labios sincronizados, adecuado para videos hablados generados localmente.
- Refinacion en dos pasadas de un video existente: el flujo de 66 nodos permite aplicar una primera pasada y luego una segunda de detalle sobre el resultado, util para mejorar tomas ya generadas sin regenerar desde cero.
- Retoque localizado con mascara: el nodo de masked repaint permite corregir zonas concretas (cara, manos) sin alterar el resto del fotograma, practico en postproduccion rapida.
- Upscale y restauracion: la etapa dedicada de upscale/restore eleva la resolucion del clip antes del ensamblaje final, util cuando la salida inicial es demasiado baja para publicacion.
- Experimentacion con estilos y movimiento via LoRA: los 13 nodos de carga de LoRA permiten sustituir adaptadores (por ejemplo `ig_tiktok_aesthetic_h3_lora_v1_500` o `Motion_Repair`) sin recablear el grafo, util para comparar esteticas en un mismo pipeline.
- Reproduccion de resultados documentados: el repositorio conserva los grafos tal como se ejecutaron, con seeds y ajustes incomodos incluidos, lo que sirve para auditar exactamente que configuracion produjo las dos imagenes de portada.
- Despliegue en plataforma gestionada: existen cuatro copias ejecutables en RunningHub del mismo build, utiles para probar el flujo sin montar localmente ComfyUI y los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card afirma explicitamente que no se publica ningun benchmark de tiempo de reloj y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- No hay estimacion oficial de VRAM en el repositorio; depende de los pesos de MiniMax H3 referenciados (que incluyen variantes int8, fp16, fp32 y nvfp4/awq) y de la resolucion y pasos elegidos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los propios pesos incluyen cuantizaciones int8 y nvfp4/awq, lo que sugiere que el autor contempla ejecucion con cuantizacion, pero no se documenta el minimo.
- Opciones de despliegue: ComfyUI (build reciente) con ComfyUI-VideoHelperSuite, nodos nativos LTX-2, ComfyUI-KJNodes, Comfyroll y ComfyMath/JSON extract; salida a MP4 via `VHS_VideoCombine`. Existen cuatro copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; el autor indica que cualquier numero sin GPU, resolucion, pasos y offload seria enganoso.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con alternativas de la misma categoria (mismo tamano o misma tarea); es un conjunto de dos grafos ComfyUI sobre MiniMax H3. No se dispone de datos de otros repositorios de flujos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; si se renombran o se colocan en otra subcarpeta, los loaders fallan (silenciosa o ruidosamente segun el nodo). Es la causa mas comun de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; cargar uno de movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Son borradores locales pendientes de revision humana; no se presentan como produccion.
- La licencia Apache-2.0 cubre los grafos y notas del repositorio, pero los pesos de terceros (MiniMax H3 y los LoRA referenciados) quedan bajo sus propios terminos, que no se detallan aqui.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB; no hay validacion externa de la comunidad.
- La model card incluye un enlace de afiliacion a una plataforma de API (88API) con divulgacion de comision; no es contenido tecnico del flujo.
- Riesgo de alucinacion o sesgo: no aplica directamente al repositorio, pero si a los modelos de terceros que referencia, cuyos sesgos y limites no se documentan aqui.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/10eros-beta5-dual-workflows-307
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/10eros-beta5-dual-workflows-307
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1hEhh6JEvE/
- Tutorial en YouTube: https://www.youtube.com/watch?v=KjHrHot5un8
- RunningHub copia ejecutable 1: https://www.runninghub.ai/post/2101538490512142337?inviteCode=rh-v1111
- RunningHub copia ejecutable 2: https://www.runninghub.ai/post/2101605881900261377?inviteCode=rh-v1111
- RunningHub copia ejecutable 3: https://www.runninghub.ai/post/2101698407000969217?inviteCode=rh-v1111
- RunningHub copia ejecutable 4: https://www.runninghub.ai/post/2101698905921818625?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- 88API (enlace de afiliacion citado en la model card): https://88api.ai/sign-up?aff=usx3
