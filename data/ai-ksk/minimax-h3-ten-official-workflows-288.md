# AI-KSK/minimax-h3-ten-official-workflows-288

## Resumen
Este repositorio de Hugging Face, publicado por AI-KSK, no contiene un modelo entrenado sino una coleccion de diez flujos de trabajo (workflows) de ComfyUI exportados para la pila de video omni-modal MiniMax H3. Los grafos cubren cuatro rutas de condicionamiento (texto, primer fotograma, ultimo fotograma y primer-y-ultimo fotograma) y seis variantes de referencia-a-video (R2V-01 a R2V-06) con soporte de multiples imagenes, video puro, personaje mas video de movimiento, personaje mas audio independiente y combinaciones de video con pista de audio.

El repositorio tiene un tamano de 0.0 GB y no redistribuye los pesos del modelo: los grafos resuelven los archivos de pesos por nombre exacto dentro de la propia instalacion local del usuario. La utilidad practica es servir como referencia reproducible de cableado, ajustes y fallos documentados de un episodio concreto (episodio 288) de la serie AI-KSK, licenciado bajo Apache-2.0.

Es relevante para desarrolladores que montan pipelines de generacion de video en ComfyUI porque documenta 339 nodos repartidos entre 10 grafos, con la composicion de nodos detallada y las dependencias necesarias, evitando el trabajo de reconstruir la topologia desde cero.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene flujos de ComfyUI para MiniMax H3, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se referencian pesos en fp32, bf16, fp16 e int8 en los nombres de archivo de terceros) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenidos del repositorio: grafos y notas) |
| Formato de pesos | no disponible (los grafos referencian archivos .safetensors de terceros que no se redistribuyen) |

## Arquitectura y entrenamiento
El repositorio no entrena ni distribuye modelos. Su contenido son diez grafos JSON de ComfyUI construidos sobre MiniMax H3, descrito en la documentacion como una pila de video omni-modal. La composicion de nodos de los grafos analizados incluye `MarkdownNote` (31 nodos), `ImageResizeKJv2` (29), `LoadImage` (29), `VAELoader` (22), `VAEDecodeAudio` (11) y `VAEDecode` (11), lo que indica un pipeline de carga de imagenes, redimensionado, carga de VAE de video y audio, y decodificacion conjunta de ambos dominios.

Los grafos referencian por nombre exacto cuatro archivos de pesos de terceros: `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_fl2va_bf16.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`. La presencia del ultimo sugiere el uso de un codificador de texto de la familia Qwen3-VL de 32B en int8 como parte del pipeline. No se dispone de datos sobre el entrenamiento del modelo MiniMax H3 en la informacion proporcionada.

## Capacidades
- Generacion de video a partir de texto (T2V) mediante el grafo `02_MiniMax H3 文生视频 .json` (23 nodos).
- Generacion de video condicionada por primer fotograma (`04_MiniMax H3 首帧图生视频 .json`, 25 nodos).
- Generacion de video condicionada por ultimo fotograma (`01_MiniMax H3 尾帧图生视频.json`, 48 nodos).
- Generacion de video condicionada simultaneamente por primer y ultimo fotograma (`03_MiniMax H3 首尾帧图生视频 .json`, 27 nodos).
- Referencia a video con multiples imagenes (R2V-01, 34 nodos).
- Referencia a video puro con video como entrada (R2V-02, 37 nodos).
- Referencia a video con imagen de personaje mas video de movimiento (R2V-03, 37 nodos).
- Referencia a video con imagen de personaje mas audio independiente (R2V-04, 34 nodos).
- Referencia a video con imagen de personaje mas video y su pista de audio asociada (R2V-05, 37 nodos).
- Referencia a video con imagen de personaje mas video de movimiento mas nueva pista de audio (R2V-06, 37 nodos).
- Decodificacion de audio y video por separado mediante nodos `VAEDecodeAudio` y `VAEDecode`.
- Soporte multilingue limitado a ingles y chino en las notas y flujos.

## Casos de uso
- Prototipado de generacion de video a partir de texto en ComfyUI: arrancar directamente con `02_MiniMax H3 文生视频 .json` permite obtener un video desde un prompt sin montar la topologia de nodos, usando los VAE de video y audio ya cableados.
- Animacion de una imagen fija con movimiento controlado: el grafo de primer fotograma (25 nodos) parte de un `LoadImage` y produce un plano animado; util para convertir fotografia de producto o ilustracion en clip animado.
- Interpolacion entre dos fotogramas: el grafo de primer y ultimo fotograma (27 nodos) permite generar la transicion entre dos imagenes, adecuado para efectos de morphing o transiciones en edicion.
- Consistencia de personaje en series de clips: los grafos R2V-01 y R2V-03 mantienen una imagen de personaje como referencia junto a un video de movimiento, lo que permite reutilizar el mismo personaje entre tomas.
- Sincronizacion de audio y video: los grafos R2V-04, R2V-05 y R2V-06 incorporan `VAEDecodeAudio` y aceptan pistas de audio independientes, utiles para doblaje o videoclips donde la voz o la musica dictan el ritmo.
- Replicacion de experimentos: los grafos conservan el ajuste exacto de la ejecucion original, de modo que un equipo puede reproducir el episodio 288 y comparar resultados frente a variantes propias.
- Creacion de plantillas base para pipelines propios: los 339 nodos repartidos en 10 grafos sirven como esqueleto para desarrollar flujos personalizados de video en ComfyUI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia documentacion indica que no se publica ningun benchmark de tiempo de reloj y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. La documentacion no aporta cifras concretas.
- GPU recomendadas: no disponible. La informacion solo indica que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y el offload.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en tarjetas consumer ni en cuales.
- Opciones de despliegue: ComfyUI (version reciente) con ComfyUI-KJNodes y nodos ComfyMath / JSON extract. Tambien existen copias ejecutables en RunningHub (18 copias enlazadas) y mirrors en ModelScope y Civitai.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. El repositorio no es un modelo sino una coleccion de flujos de ComfyUI, y la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de MiniMax H3 que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias
- El repositorio no contiene pesos: los grafos resuelven los archivos de pesos por nombre exacto (`minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_fl2va_bf16.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`); si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o visible segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Los modelos MiniMax H3 referenciados son de terceros y se rigen por sus propios terminos; este repositorio no redistribuye pesos ni reclama autoria sobre ellos.
- La licencia Apache-2.0 cubre los contenidos del repositorio (grafos y notas), no los modelos de terceros referenciados.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo subyacente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por parte de la comunidad.
- Los grafos estan encadenados; la documentacion advierte de que re-renderizar todo oculta que etapa ha fallado, por lo que conviene re-ejecutar solo la etapa fallida.
- Se recomienda inspeccionar los nodos de previsualizacion intermedios antes de lanzar un render largo.

## Enlaces
- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-ten-official-workflows-288
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1MrMk69Ejk/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=RhszI-72alU
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2084544497509548034?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2084544510515855361?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2084544525590413313?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2084544634998575105?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2084544642758037506?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2084544656423088130?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-ten-official-workflows-288
- Civitai · MiniMax H3 Multi-Image R2V Workflow: https://civitai.com/models/2835447
- Civitai · MiniMax H3 Video-Only R2V Workflow: https://civitai.com/models/2835448
- Civitai · MiniMax H3 Character-Motion R2V: https://civitai.com/models/2835449
- Civitai · MiniMax H3 Character-Video-Audio R2V: https://civitai.com/models/2835453
