# AI-KSK/minimax-h3-depth-video-311

## Resumen

`AI-KSK/minimax-h3-depth-video-311` no es un modelo de pesos en el sentido habitual, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK. El contenido gira en torno a MiniMax H3, un modelo de generacion de video con audio, y a la extraccion de mapas de profundidad a partir de video para usarlos como referencia nativa en la generacion. El repositorio contiene dos grafos JSON independientes: uno de generacion de video guiada por profundidad (01) y otro de extraccion de profundidad por dos rutas alternativas (02).

El interes practico esta en que documenta un pipeline completo de transferencia de movimiento, encuadre y estructura: se extrae una secuencia de profundidad de un clip de referencia y se inyecta como video de referencia en el generador MiniMax H3, junto con un prompt que describe sujeto, escena, movimiento y sonido. Los grafos hacen referencia a ficheros de pesos concretos (un UNet hibrido en int8, un text encoder Qwen3-VL de 32B en NVFP4/AWQ, un VAE de video int8 y un VAE de audio fp32), aunque el repositorio en si tiene un tamano de 0.0 GB y no incluye los pesos.

La relevancia es acotada: es material de referencia reproducible para quien ya trabaje con ComfyUI y disponga de los nodos y modelos de MiniMax H3/OpenVDN. La model card es explicitamente cauta y senala que no se ha realizado validacion de identidad, geometria, trayectoria, audio ni rendimiento, y que las portadas seleccionadas no son muestras verificadas de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows JSON, no pesos; los grafos referencian un UNet hibrido MiniMax H3 y un text encoder Qwen3-VL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (UNet hibrido y VAE de video), NVFP4 con AWQ (text encoder Qwen3-VL 32B), fp32 (VAE de audio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no incluidos en el repo; los nombres referenciados son `.safetensors` y `.pth` |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Lo que contiene son dos grafos de ComfyUI. El grafo 01 (35 nodos, 47 enlaces) implementa generacion de video guiada por profundidad usando MiniMax H3 con los compositores VDN que seleccionan `OpenVDN/vdn-minimax-h3` y la etapa `stage_dmd_8nfe`. Incluye dos ejemplos de generacion activos, de los cuales solo el segundo conecta una imagen de apariencia; el primer segmento de video esta activo y el segundo esta desactivado (bypass), por lo que la peticion almacenada de diez segundos no debe interpretarse como un recorte aplicado.

El grafo 02 (nueve nodos, diez enlaces) implementa dos rutas independientes de extraccion de profundidad: Video Depth Anything (VDA) con el checkpoint `video_depth_anything_vits.pth` y parametros de procesador `[518, 1280, fp16, gray]`, y DepthCrafter con `max_res=512`, `num_inference_steps=10`, `guidance_scale=1.2`, `window_size=110` y `overlap=25`. Ambas exportan H.264 MP4 en yuv420p con CRF 19 y sin audio conectado. La unica innovacion tecnica destacable es el uso de la secuencia de profundidad como referencia nativa de video (Ref2VA) en lugar de un grafo ControlNet Apply separado, con un bloque de forma/conteo guardado de 1280/736/124.

## Capacidades

- Generacion de video condicionada por una secuencia de profundidad usada como referencia nativa de video.
- Transferencia de movimiento, encuadre y estructura desde un clip de referencia al video generado.
- Generacion de audio asociado al video: las imagenes decodificadas y el audio generado alimentan los wrappers de video.
- Extraccion de profundidad por dos metodos alternativos (VDA y DepthCrafter) para preparar referencias.
- Control de forma, conteo y duracion mediante el bloque 1280/736/124 con selecciones Ref2VA/native.
- Muestreo con planificador DMD8 (`stage_dmd_8nfe`) y sampler/sigmas provistos por el plan de ejecucion.
- No soporta tool calling ni razonamiento multi-paso: no es un modelo de lenguaje conversacional.

## Casos de uso

- Transferencia de movimiento para animacion: se extrae la profundidad de un clip de accion real y se usa como referencia en MiniMax H3 para reproducir trayectorias y encuadre sobre un sujeto nuevo descrito en el prompt.
- Previsualizacion de storyboards: generar clips cortos con estructura y camara controladas antes de producir el plano final, aprovechando la referencia de profundidad para fijar la composicion.
- Prototipado de efectos de camara: usar la ruta de profundidad para replicar movimientos de camara (dolly, traveling) en secuencias generadas.
- Generacion de video con audio sincronizado: el grafo conecta audio generado a los wrappers de video, util para bocetos con banda sonora.
- Investigacion comparativa de metodos de profundidad: el grafo 02 permite ejecutar VDA y DepthCrafter sobre el mismo clip y comparar estabilidad temporal y regiones faltantes.
- Docencia y divulgacion de pipelines ComfyUI: los grafos sirven como ejemplo reproducible de composicion de nodos para generacion guiada por profundidad.
- Base para integraciones en RunningHub o Civitai: los flujos estan publicados como puntos de entrada en esas plataformas, lo que facilita su ejecucion sin montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye inferencia nueva, mediciones de tiempo, aceptacion visual o de audio, certificacion de instalacion ni verificacion de licencia, y que DMD8 no es un NFE medido ni un resultado de temporizacion.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos referenciados (UNet hibrido int8, text encoder Qwen3-VL 32B en NVFP4/AWQ, VAE de video int8 y VAE de audio fp32) sugieren requisitos elevados, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el text encoder de 32B en NVFP4/AWQ apunta a GPUs de gama alta o profesional.
- Despliegue: ComfyUI con los nodos y dependencias de MiniMax H3/OpenVDN; tambien ejecutable en RunningHub (internacional y China) y Civitai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamano 0.0 GB); es solo material de workflow y hay que obtener los modelos por separado.
- La model card advierte que no se ha realizado validacion de identidad, geometria, trayectoria, audio ni rendimiento.
- Las portadas seleccionadas no son muestras verificadas de salida.
- Los nombres de fichero subidos no prueban que los clips seleccionados contengan imagenes de profundidad.
- No hay transferencia automatica de ficheros entre los dos grafos: la profundidad debe cargarse manualmente en el grafo 01.
- El prefijo de guardado `MiniMaxH3/OpenVDN/l2va` se reutiliza en ambos guardados y no debe usarse para inferir el modo de tarea.
- El audio de los componentes de origen no esta conectado a los puertos de audio de referencia; no es un remux de audio original.
- Los prefijos de salida del grafo 02 dicen DepthCrafter en ambos casos, pero cada rama corresponde a un metodo distinto; hay que identificar los resultados por rama.
- El nodo de carga de DepthCrafter no identifica un checkpoint explicito en los controles guardados; hay que resolver la implementacion instalada antes de ejecutar.
- El limite de 124 frames no garantiza que todas las fuentes aporten 124 frames.
- Licencia no disponible: los derechos sobre workflows, nodos, modelos, portadas, metraje, identidad y audio requieren comprobacion separada; no se afirma permiso comercial global.
- El enlace de referencia de RunningHub puede generar un beneficio para el creador.
- El tutorial de YouTube y el enlace de Bilibili no han sido verificados en vivo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-depth-video-311
- RunningHub internacional (01): https://www.runninghub.ai/post/2103500778686521345?inviteCode=rh-v1111
- RunningHub China (01): https://www.runninghub.cn/post/2103416786740924418/?inviteCode=rh-v1111
- Civitai (01): https://civitai.com/models/2968483
- RunningHub internacional (02): https://www.runninghub.ai/post/2103499769275752450?inviteCode=rh-v1111
- RunningHub China (02): https://www.runninghub.cn/post/2103330601007927298/?inviteCode=rh-v1111
- Civitai (02): https://civitai.com/models/2968482
- Tutorial en YouTube: https://www.youtube.com/watch?v=ETAVoT2e8pM
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1pPhU6XERp
