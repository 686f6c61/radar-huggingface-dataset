# AI-KSK/minimax-h3-character-pose-director-309

## Resumen

AI-KSK/minimax-h3-character-pose-director-309 no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicado por el usuario AI-KSK dentro de su serie "Episode 309". El repositorio contiene un unico grafo JSON de 14 nodos y 19 enlaces denominado `AI角色姿态导演台｜Character+Pose+Director++.json`, que separa la referencia de pose de la apariencia del personaje en tareas de generacion y edicion de imagen con control de postura.

El grafo se construye sobre los modelos Qwen-Image y Qwen-Image-Edit (terceros, no redistribuidos por el autor) junto con un LoRA de pose (`VNCCS_QI2_PoseStudioV1.1.safetensors`) y un encoder de vision-lenguaje (`qwen3vl_8b_int8_convrot.safetensors`). El autor no entrena ni publica pesos: lo que aporta es el cableado de nodos, los ajustes concretos y el registro de que configuraciones funcionaron.

Es relevante porque documenta una tuberia reproducible para direccion de pose en generacion de imagen con ComfyUI, con nombres exactos de ficheros de pesos y una lista de fallos conocidos, lo que facilita replicar el flujo o adaptarlo a otros proyectos de video e imagen con control de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflow ComfyUI (grafo JSON de 14 nodos). Los modelos referenciados son Qwen-Image y Qwen-Image-Edit (arquitectura no detallada en la informacion disponible) |
| Parametros totales | No disponible (el repositorio no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los ficheros referenciados incluyen variantes `int8_convrot` y `bf16` |
| Idiomas soportados | Ingles y chino (segun los tags de la model card) |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los modelos referenciados tienen sus propias licencias |
| Formato de pesos | No aplica al repositorio (0.0 GB). Los pesos referenciados son `.safetensors`: `VNCCS_QI2_PoseStudioV1.1.safetensors`, `qwen3vl_8b_int8_convrot.safetensors`, `qwen_image_2.1_int8_convrot.safetensors`, `qwen_image_2.1_vae_bf16.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido es un grafo de ComfyUI con 14 nodos y 19 enlaces que orquesta modelos de terceros. La composicion de nodos del grafo analizado es: `UNETLoader` x1, `CLIPLoader` x1, `VAELoader` x1, `EmptyLatentImage` x1, `VAEDecode` x1, `KSampler` x1, mas un nodo cargador de LoRA y los nodos de entrada de imagen (Pose Studio y LoadImage). El flujo separa la referencia de pose (Pose Studio, que alimenta `image1` del encoder) de la apariencia del personaje (`LoadImage`, que alimenta `image2`); `image3` queda sin conectar.

Los modelos subyacentes son Qwen-Image y Qwen-Image-Edit, modelos de generacion y edicion de imagen de terceros, junto con un encoder Qwen3-VL de 8B en cuantizacion int8. El LoRA `VNCCS_QI2_PoseStudioV1.1` actua como adaptador de pose y se puede intercambiar sin recablear el grafo. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) de los modelos referenciados.

## Capacidades

- Generacion y edicion de imagen a partir de una o varias imagenes fijas y prompts de texto.
- Control de pose del personaje mediante un LoRA especifico de pose, separando la postura de la apariencia.
- Edicion guiada por imagen de referencia (Qwen-Image-Edit) con dos imagenes de entrada conectadas.
- Intercambio de adaptadores LoRA sin rehacer el cableado del grafo.
- Salida en formato PNG.
- Soporte de idiomas ingles y chino en los prompts (segun los tags).
- Ejecucion en ComfyUI con dependencia adicional de `rgthree-comfy`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video en la informacion disponible.

## Casos de uso

- Direccion de pose en ilustracion digital: usar una imagen de referencia de postura (Pose Studio) y una imagen de apariencia del personaje para generar variantes con la misma pose y distinto diseno, aprovechando la separacion de `image1` e `image2` del grafo.
- Prototipado de personajes para videojuegos: generar poses coherentes de un mismo personaje a partir de un diseno base y una biblioteca de referencias de postura, con el LoRA de pose intercambiable para distintos estilos.
- Creacion de storyboards: producir fotogramas clave con poses concretas para previsualizar escenas antes de pasar a video, usando el flujo de edicion de Qwen-Image-Edit.
- Reproduccion de resultados en produccion: el repositorio conserva el grafo tal como se ejecuto, con los ajustes reales, lo que permite reproducir exactamente una generacion fijando la semilla en el `KSampler`.
- Base para pipelines de ComfyUI personalizados: el JSON de 14 nodos sirve como plantilla para integrar control de pose en flujos mayores (por ejemplo, encadenar generacion y edicion de imagen).
- Formacion y documentacion tecnica: el repositorio incluye tutoriales en video (Bilibili y YouTube) y copias ejecutables en RunningHub, util para aprender a cablear nodos de Qwen-Image con LoRA de pose.
- Evaluacion de modelos Qwen-Image en local: permite probar las variantes `int8_convrot` y `bf16` de los pesos referenciados en un entorno ComfyUI antes de adoptarlas en un pipeline propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de ejecucion, ya que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos referenciados (Qwen-Image 2.1 en int8, VAE en bf16, encoder Qwen3-VL 8B en int8) y de la resolucion y pasos del `KSampler`.
- GPU recomendadas: no disponibles en la informacion proporcionada. El uso de variantes int8 sugiere orientacion a GPU con soporte de cuantizacion int8, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con la extension `rgthree-comfy`. Tambien hay copias ejecutables en RunningHub (enlace en la seccion de enlaces).
- Latencia y throughput: no disponibles. La model card advierte que cualquier cifra sin GPU, resolucion, pasos y offload seria enganosa.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un workflow de ComfyUI sobre Qwen-Image; no se proporcionan datos de modelos comparables ni metricas para establecer una comparativa.

## Limitaciones y advertencias

- El grafo resuelve los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo del grafo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos: los modelos Qwen-Image, Qwen-Image-Edit y Qwen3-VL son de terceros y se rigen por sus propias licencias, que deben revisarse antes de uso comercial.
- La licencia Apache-2.0 del repositorio cubre solo los grafos y notas de AI-KSK, no los modelos referenciados.
- No se documentan sesgos conocidos ni tasas de alucinacion del modelo subyacente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- El nodo `image3` del encoder queda sin conectar en el grafo publicado; no debe asumirse que el flujo use tres imagenes de entrada.
- La model card incluye un enlace de afiliado a una plataforma de API (88API); no afecta al funcionamiento del grafo pero conviene tenerlo en cuenta al evaluar la independencia de la documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-character-pose-director-309
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-character-pose-director-309
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV14cht6NE8D/
- Tutorial en YouTube: https://www.youtube.com/watch?v=eQep5Vq03RA
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2102626865503625217?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2102678363970605058?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
