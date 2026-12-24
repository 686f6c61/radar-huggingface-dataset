# AI-KSK/ksk-video-272-comfyui-workflows

## Resumen

AI-KSK/ksk-video-272-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como parte del episodio 272 de su serie de tutoriales. El repositorio contiene 8 archivos de workflow en formato JSON, 3 de los cuales se han analizado nodo a nodo (37 nodos en total), junto con 11 imágenes de portada extraídas de la ejecución real. Los grafos están construidos sobre modelos de imagen de terceros, principalmente Qwen-Image y Qwen-Image-Edit, y variantes de Krea 2 en formato FP8 y BF16.

El propósito del repositorio es documentar una receta concreta de generación y edición de imágenes: una línea base de retrato en 8 pasos, rutas de estilo "strong" y "KNP", transformación de redibujado y renderizado en dos y tres etapas. El autor no entrena ni redistribuye los pesos de los modelos referenciados; su aportación es el cableado de nodos, los ajustes y el registro de lo que falló. Es relevante para desarrolladores que quieran reproducir un pipeline de imagen con ComfyUI sin partir de cero, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows de ComfyUI (grafos JSON), no un modelo entrenado |
| Parametros totales | No disponible (los grafos referencian modelos de terceros: Krea 2 Turbo, Qwen-Image, Qwen3-VL 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 scaled y BF16 en los pesos referenciados (`Krea2_Turbov10Fp8.safetensors`, `krea2_turbo_bf16.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors`) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Other (contenido del repositorio: Apache-2.0 segun la model card; los modelos referenciados tienen sus propias licencias) |
| Formato de pesos | No aplica al repositorio; los grafos referencian archivos `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Lo que contiene son grafos de ComfyUI en JSON que orquestan modelos de difusion de terceros. Segun la model card, los grafos se construyen sobre Qwen-Image y Qwen-Image-Edit, y referencian por nombre exacto de archivo cuatro pesos: `Krea2_Turbov10Fp8.safetensors`, `krea2_turbo_bf16.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors` y `qwen_image_vae.safetensors`.

La composicion de nodos de los grafos analizados incluye `ConditioningZeroOut` (x3), `KSampler` (x3), `VAEDecode` (x3), `SaveImage` (x3), `UNETLoader` (x3) y `CLIPTextEncode` (x3). No hay informacion sobre datos de entrenamiento, tokens, RLHF ni innovaciones tecnicas propias, porque el autor no entrena los modelos. La unica innovacion atribuible al repositorio es la receta de cableado: rutas de estilo strong/KNP, transformacion de redibujado y renderizado en dos y tres etapas.

## Capacidades

- Generacion de imagenes a partir de texto mediante grafos de ComfyUI sobre Qwen-Image.
- Edicion de imagenes (image-to-image) mediante Qwen-Image-Edit y la ruta de "redraw transform".
- Aplicacion de estilos mediante LoRAs de estilo (la model card menciona 1.503 style LoRAs disponibles en el ecosistema, no incluidas en el repo).
- Renderizado en dos y tres etapas (two-stage HD refine y three-stage render).
- Linea base de retrato en 8 pasos.
- Entradas: una o mas imagenes fijas y prompts de texto. Salidas: imagenes PNG.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues mas alla del ingles.

## Casos de uso

- Reproduccion de una receta de retrato en 8 pasos: abrir el grafo `Krea2｜8步电影级人像基准.json`, apuntar los loaders a los pesos locales y ejecutar una pasada para obtener un retrato con la linea base documentada.
- Edicion de imagenes existentes con redibujado de estilo: usar `KSK Krea2｜原图重绘风格变身.json` para transformar una imagen de entrada manteniendo la composicion y aplicando un estilo distinto.
- Refinado en dos etapas para HD: emplear el grafo de two-stage HD refine para generar una primera pasada y refinarla en una segunda etapa con mayor detalle.
- Renderizado en tres etapas para composiciones complejas: usar el grafo de three-stage render cuando se necesita control intermedio entre etapas.
- Aplicacion de estilos "strong" y "KNP": usar los grafos de strong-drive portrait enhance y de replica de textura de Civitai para forzar un estilo concreto sobre un retrato.
- Integracion en un pipeline de ComfyUI existente: copiar los nodos de los grafos como plantilla para montar un flujo propio de generacion y edicion de imagenes, aprovechando que los JSON conservan el layout original exportado.
- Ejecucion en la nube sin GPU local: usar las copias ejecutables en RunningHub enlazadas en la model card para lanzar los mismos grafos sin instalar ComfyUI ni descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj porque el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, y que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos de terceros referenciados (Krea 2 Turbo en FP8 o BF16, Qwen-Image, Qwen3-VL 4B) y de la resolucion y el numero de pasos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los pesos en FP8 sugieren que se penso en GPUs con soporte de FP8, pero no se confirma en la model card.
- Opciones de despliegue: ComfyUI (build reciente) con los custom nodes nombrados dentro de los grafos; tambien copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card descarta publicar cifras sin parametros de hardware y resolucion.
- Requisitos de software: ComfyUI reciente, los custom nodes que referencian los grafos y los cuatro archivos de pesos listados, resueltos por nombre exacto de archivo.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un conjunto de workflows de ComfyUI; no se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos locales se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun la model card.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye los pesos de los modelos referenciados; el usuario debe obtenerlos por su cuenta y respetar sus licencias respectivas.
- La licencia del repositorio es "other" en Hugging Face; la model card indica Apache-2.0 para los grafos y notas, pero los modelos de terceros tienen sus propios terminos.
- 5 de los 8 archivos JSON son variantes o utilidades; los archivos de segmentos de subtitulos son JSON pero no grafos de ComfyUI y cargarlos produce un lienzo vacio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado.
- La model card incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comision por compras realizadas a traves de ese enlace.
- No se documentan sesgos conocidos ni riesgo de alucinacion, porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-272-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-272-comfyui-workflows
- Civitai · KSK Krea2 — Repaint Style Transform (Episode 272): https://civitai.com/models/3051767
- Civitai · Krea2 — Civitai Texture Replica (Episode 272): https://civitai.com/models/3051771
- Civitai · Krea2 — Three-Stage Render (Episode 272): https://civitai.com/models/3051775
- Civitai · Krea2 — Two-Stage HD Refine (Episode 272): https://civitai.com/models/3051776
- Civitai · Krea2 — Strong-Drive Portrait Enhance (Episode 272): https://civitai.com/models/3051779
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2072179087476609025?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2072204149030211585?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2072217224156377090?inviteCode=rh-v1111
- RunningHub (copia ejecutable 4): https://www.runninghub.ai/post/2072998797275602944?inviteCode=rh-v1111
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1FWT76KENn/
- Tutorial en YouTube: https://www.youtube.com/watch?v=zByZX0dN9Ns
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
