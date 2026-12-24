# AI-KSK/minimax-h3-role-swap-reference-edit-313

## Resumen
Este repositorio de Hugging Face, publicado por AI-KSK, no contiene pesos de un modelo, sino un paquete de flujos de trabajo (workflows) para ComfyUI centrados en la edicion por referencia y el intercambio de roles de personajes en video mediante la familia MiniMax H3. Incluye tres variantes exportadas: una version Face Refine de 112 nodos, una version estandar de 81 nodos y una version sin audio de 38 nodos, con un total de 231 nodos registrados, acompanadas de tres imagenes de portada extraidas de ejecuciones reales.

El interes practico esta en el cableado y los ajustes: los grafos encadenan modelos de video MiniMax H3 (variantes int8 y fp4/awq), VAE de audio y video, un modelo de profundidad (Depth Anything VITS) y un detector de caras YuNet para tareas de lip sync, repintado enmascarado y recomposicion de fondo. El autor no entrena ni redistribuye los pesos: solo publica los JSON bajo Apache-2.0 y documenta los fallos encontrados.

Es relevante ahora porque MiniMax H3, un modelo de referencia-a-video, esta siendo adoptado en pipelines de edicion de video generativo, y este repositorio ofrece una receta reproducible (con nombres exactos de fichero y nodos nativos de ComfyUI) para quien quiera experimentar con intercambio de personaje sin recomponer los grafos desde cero. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 0.0 GB, lo que indica que solo contiene los JSON y las imagenes de portada, no los pesos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio; workflows de ComfyUI que referencian modelos MiniMax H3 (referencia-a-video) y modelos auxiliares |
| Parametros totales | No disponible (los grafos referencian multiples ficheros: `minimax_h3_hybrid_fl2va_ref2va_zs05_b25-49_int8.safetensors`, `minimax_h3_fl2va_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, entre otros; no se detallan parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ficheros referenciados en int8 (`int8`, `int8_convrot`), NVFP4/AWQ (`nvfp4_awq`) y fp32 (`audio_vae_fp32`); no se especifican cuantizaciones adicionales |
| Idiomas soportados | Ingles y chino (segun los tags y la model card) |
| Licencia | Apache-2.0 para los grafos y notas; los pesos referenciados son de terceros bajo sus propias condiciones |
| Formato de pesos | JSON (workflows); los modelos referenciados son `.safetensors`, `.pth` y `.onnx` |

## Arquitectura y entrenamiento
El repositorio no entrena ni publica un modelo base: lo que aporta es un conjunto de grafos de ComfyUI que orquestan modelos de terceros. La columna vertebral es MiniMax H3 en tareas de referencia-a-video (`reference-to-video`), combinado con VAEs de audio y video de MiniMax H3, un codificador auxiliar basado en Qwen3-VL de 32B (en variante NVFP4/AWQ), un modelo de profundidad monocular (`video_depth_anything_vits.pth`) y un detector de caras (`face_detection_yunet_2023mar.onnx`). Los grafos usan nodos nativos de LTX-2 dentro de ComfyUI (por ejemplo, `LTXVSeparateAVLatent`), junto con nodos estandar como `VAELoader`, `UNETLoader`, `ImageBlur`, `CreateVideo` y `SaveVideo`.

La composicion de los 231 nodos totales destaca por el uso intensivo de nodos de audio/video: `CreateVideo` x15, `SaveVideo` x14, `LTXVSeparateAVLatent` x10, `VAELoader` x10, `ImageBlur` x10, `UNETLoader` x7. El flujo combina audio-driven lip sync, repintado enmascarado y refinado facial (variante Face Refine) con recomposicion RGB/profundidad. La model card advierte explicitamente que el composite central RGB/profundidad es una referencia de generacion, no un pegado de fondo que preserve el pixel original, y que las dos variantes (Face Refine y Standard) no constituyen releases independientes ni comparativas verificadas. No se documentan datos de entrenamiento, tokens, RLHF ni DPO, porque el autor no entrena los modelos base.

## Capacidades
- Generacion y edicion de video a partir de referencias (imagenes y video fuente).
- Intercambio de personaje (role swap) y edicion por referencia con MiniMax H3.
- Sincronizacion labial guiada por audio (audio-driven lip sync).
- Repintado enmascarado (masked repaint) sobre regiones definidas del video.
- Refinado facial especifico en la variante Face Refine.
- Composicion auxiliar con mapa de profundidad y deteccion de caras para localizar regiones.
- Ejecucion por etapas encadenadas con previsualizaciones intermedias.
- Tres variantes exportadas segun el caso: Face Refine (112 nodos), estandar (81 nodos) y sin audio (38 nodos).
- Soporte de idiomas en/zh en la documentacion y en los modelos referenciados.
- No se documentan capacidades de tool calling, agents, vision conversacional, thinking mode ni audio generativo mas alla del propio pipeline de lip sync.

## Casos de uso
- Intercambio de personaje en clips existentes: a partir de un video fuente y una o varias imagenes, los grafos aplican MiniMax H3 reference-to-video con deteccion facial y composicion por profundidad para sustituir el personaje manteniendo el fondo, algo util para previsualizacion de reparto o pruebas de vestuario.
- Doblaje y localizacion de video: la variante con audio permite sincronizar labios sobre una pista de voz concreta, util para demos multilingues en ingles o chino antes de pasar a produccion.
- Restauracion o mejora facial en planos rodados: la variante Face Refine aplica refinado sobre la region facial tras el lip sync, adecuada para primeros planos donde la identidad del personaje debe mantenerse estable.
- Prototipado de anuncios o cortometrajes generativos: los tres grafos con previsualizaciones intermedias permiten iterar por etapas y aislar fallos sin re-renderizar todo el pipeline.
- Investigacion sobre referencia-a-video: sirve como banco de pruebas reproducible para comparar configuraciones (semilla, pasos, offload) sobre MiniMax H3 en ComfyUI, con los JSON tal como se ejecutaron.
- Integracion en flujos ComfyUI existentes: al usar nodos nativos de LTX-2 y VideoHelperSuite, los grafos se pueden incrustar en pipelines de post-produccion automatizada que ya usen ComfyUI como orquestador.
- Reproduccion de experimentos ajenos: los enlaces a RunningHub y ModelScope permiten ejecutar los mismos grafos sin montar el entorno local, util para validar resultados antes de invertir en GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo real porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Por los ficheros referenciados (Qwen3-VL 32B en NVFP4/AWQ, MiniMax H3 en int8, VAEs fp32/int8, Depth Anything VITS) se espera un consumo alto, pero la model card no da cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor remite a las copias en RunningHub para ejecucion en la nube.
- Cabe en GPU de consumo: no confirmado; el uso de un encoder de 32B y de varios modelos de video hace improbable su ejecucion comoda en GPUs de consumo sin cuantizacion agresiva y offload.
- Opciones de despliegue: ComfyUI (build reciente), ComfyUI-VideoHelperSuite, nodos nativos LTX-2 de ComfyUI y rgthree-comfy; ademas, copias ejecutables en RunningHub y un espejo en ModelScope.
- Latencia y throughput: no disponibles; la model card descarta publicar tiempos sin parametros de ejecucion.
- Almacenamiento: el repositorio ocupa 0.0 GB, pero los pesos referenciados deben descargarse aparte y colocarse con los nombres exactos que esperan los loaders.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye benchmarks ni referencias comparativas con otros workflows o modelos de referencia-a-video. Lo unico que se indica es que existen dos variantes internas (Face Refine y Standard) que no deben interpretarse como comparativas verificadas, y que hay 6 copias en RunningHub del mismo build, no variantes distintas.

## Limitaciones y advertencias
- Riesgo de fallo silencioso por nombres de fichero: los grafos resuelven los pesos por nombre exacto; renombrar o mover los ficheros rompe los loaders sin aviso o con error segun el nodo.
- Dependencia de version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El composite central RGB/profundidad es solo una referencia de generacion: no es un pegado de fondo que preserve los pixeles originales.
- Face Refine y Standard no son releases independientes ni comparativas verificadas: el autor lo advierte de forma explicita.
- Los modelos referenciados son de terceros y no se redistribuyen; sus condiciones de licencia y uso comercial son las de sus autores, no las de este repositorio (que solo licencia los grafos y notas bajo Apache-2.0).
- No hay pesos en el repositorio (0.0 GB): quien lo clone debe obtener los modelos por su cuenta.
- No se documentan sesgos ni tasas de alucinacion porque no se trata de un modelo conversacional, sino de un pipeline de video.
- Sin benchmarks de rendimiento ni cifras de VRAM: cualquier estimacion de coste computacional debe hacerse sobre la propia infraestructura.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API), lo que introduce un conflicto de interes menor a tener en cuenta.
- Soporte de idiomas limitado a ingles y chino segun los tags; no se detalla la cobertura real de prompts.

## Enlaces
- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-role-swap-reference-edit-313
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1VjaD6jEU3/
- Tutorial en YouTube: https://www.youtube.com/watch?v=UespHFT9cjc
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2105941709917081601?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2105985623722119170?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2106048566154698754?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2106048569508659202?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (5): https://www.runninghub.ai/post/2106049462291492865?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (6): https://www.runninghub.ai/post/2106050577843560449?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-role-swap-reference-edit-313
- Civitai (MiniMax H3 Role Swap Standard): https://civitai.com/models/2980014
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
