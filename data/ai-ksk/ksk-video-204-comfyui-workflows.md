# AI-KSK/ksk-video-204-comfyui-workflows

## Resumen

AI-KSK/ksk-video-204-comfyui-workflows es un repositorio de flujos de trabajo para ComfyUI publicado por AI-KSK como material complementario del episodio 204 de su serie de tutoriales, centrado en Anima Preview 2. No contiene pesos de modelo: su tamano de repositorio es de 0,0 GB y lo que distribuye son cuatro grafos JSON exportados (68 nodos en total) y cinco imagenes de portada que son fotogramas de la ejecucion grabada, no imagenes de stock.

El repositorio resuelve un problema de reproduccion: documenta la configuracion exacta con la que se ejecutaron las pruebas, incluyendo ajustes poco ortodoxos que se dejan tal cual, y anade la logica de conexion entre modelos de terceros (Qwen-Image, Qwen-Image-Edit y la familia FLUX) y nodos comunitarios. Los grafos cubren cuatro rutas: texto a imagen, imagen a imagen, ampliacion por bloques (tiled upscale) y una prueba por lotes de estilos de artista mediante PromptLine.

Es relevante ahora porque la generacion de imagen en ComfyUI depende en gran medida de grafos reproducibles: los errores mas habituales de los usuarios no vienen del modelo, sino del cableado, de versiones de ComfyUI y de nombres de fichero de pesos. Este episodio deja constancia verificable de los cuatro grafos y de los fallos encontrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio contiene grafos de ComfyUI, no un modelo entrenado. Los grafos conectan modelos de terceros basados en difusion (Qwen-Image / Qwen-Image-Edit y familia FLUX) |
| Parametros totales | No disponible: los pesos no se redistribuyen. Se referencian por nombre de fichero (`anima-preview2.safetensors`, `qwen_3_06b_base.safetensors`, `qwen_image_vae.safetensors`, `Gundam_RX78_Flux.safetensors`, `4x_NMKD-Siax_200k.pth`) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) segun la etiqueta de la model card |
| Licencia | `other` en la ficha de Hugging Face; el autor declara Apache-2.0 para los grafos y notas del repositorio, mientras que los modelos referenciados se rigen por sus propios terminos |
| Formato de pesos | El repositorio no incluye pesos; referencia ficheros `.safetensors` y `.pth` cargados desde instalaciones locales de ComfyUI. Los flujos se distribuyen como JSON de ComfyUI |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propios. El repositorio es un conjunto de cuatro grafos de ComfyUI creados manualmente sobre modelos de terceros que AI-KSK no ha entrenado ni redistribuye. La composicion de nodos de los grafos analizados es: `CLIPTextEncode` (8), `KSampler` (6), `VAEDecode` (5), `CLIPLoader` (4), `VAELoader` (4), `UNETLoader` (4) y un nodo cargador de LoRA, lo que permite intercambiar adaptadores sin recablear el grafo. La base tecnica declarada son los modelos Qwen-Image y Qwen-Image-Edit, junto con modelos de la familia FLUX.

Los cuatro grafos son: ampliacion por bloques (25 nodos), imagen a imagen (13 nodos), texto a imagen (14 nodos) y prueba por lotes de estilos de artista con PromptLine (16 nodos). Uno de ellos incorpora el nodo comunitario Anima-Enhancer y una etapa dedicada de ampliacion y restauracion. Los grafos se mantienen tal como se exportaron, conservando la disposicion original de nodos en lugar de una reconstruccion limpia, de modo que los ajustes atipicos quedan documentados.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) mediante modelos de difusion cargados en ComfyUI.
- Transformacion de imagen a imagen (image-to-image) con control de imagen de entrada y prompt de texto.
- Ampliacion y restauracion por bloques (tiled upscale), con etapa dedicada en uno de los grafos.
- Carga de adaptadores LoRA intercambiables sin recablear el grafo (un cargador de LoRA en el conjunto analizado).
- Pruebas de estilo por lotes combinando PromptLine con variaciones de estilo de artista.
- Uso del nodo comunitario Anima-Enhancer para el flujo de mejora de la generacion.
- Ejecucion por etapas encadenadas, con nodos de previsualizacion intermedios para inspeccionar antes de lanzar una ejecucion larga.
- Salida en imagenes PNG.

## Casos de uso

- Reproduccion de un tutorial: seguir el episodio 204 con los mismos grafos y semillas registradas permite obtener los mismos fotogramas de portada del repositorio y comprobar que el entorno esta bien montado.
- Generacion de ilustracion de estilo anime: el grafo de texto a imagen parte de Anima Preview 2 con prompts en ingles, util para prototipado de portadas o fondos.
- Edicion iterativa de imagenes existentes: el grafo de imagen a imagen permite partir de un boceto o imagen base y aplicar cambios controlados con el prompt, sin regenerar desde cero.
- Escalado de imagenes generadas para impresion o uso en pantalla grande: el grafo de ampliacion por bloques permite subir resolucion con `4x_NMKD-Siax_200k.pth` y revisar el resultado antes de renderizar en alta.
- Exploracion de estilos de artista a escala: el grafo con PromptLine y carga de LoRA genera lotes comparables entre si para elegir un estilo antes de fijar el prompt final.
- Formacion tecnica y documentacion: los grafos sirven como referencia de cableado de `CLIPLoader`, `Vaedecode` y `Sampler` sobre modelos Qwen-Image y FLUX, con los fallos registrados incluidos.
- Montaje de demostraciones en la nube: las copias en RunningHub permiten ejecutar los mismos grafos sin instalar ComfyUI en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica mediciones de tiempo de ejecucion porque el rendimiento depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al ser grafos de difusion con modelos de imagen de terceros, las necesidades dependen de los pesos elegidos y de la resolucion de salida, datos que no se publican.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (compilacion reciente), con los nodos complementarios ComfyUI-TTP tile tools, ComfyUI-Easy-Use y rgthree-comfy. Como alternativa sin instalacion local se ofrecen copias ejecutables en RunningHub.
- Latencia y throughput: no disponible. El autor advierte explicitamente que cualquier cifra sin GPU, resolucion, pasos y ajustes de offload carece de sentido.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-204-comfyui-workflows (este repositorio) | Grafos de ComfyUI sobre modelos de terceros | No redistribuye pesos | No aplica | `other` en HF; Apache-2.0 para grafos y notas segun el autor | Hugging Face, ModelScope, Civitai y RunningHub |
| Repositorios de pesos Anima Preview 2 | Modelo de generacion de imagen | No disponible | No aplica | No disponible | No redistribuidos aqui; referenciados por nombre de fichero |
| Modelos Qwen-Image y Qwen-Image-Edit | Modelos de imagen de terceros | No disponible | No disponible | Terminos propios del proveedor | Usados como base en los grafos |
| Modelos FLUX | Modelos de imagen de terceros | No disponible | No disponible | Terminos propios del proveedor | Usados como base en los grafos |

No se dispone de datos comparativos de rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenable ni redistribuible: no incluye pesos y no reclama autoria sobre los modelos base.
- Los grafos resuelven los pesos por nombre de fichero exacto; si los ficheros locales estan renombrados o en otra subcarpeta, los cargadores fallan, a veces de forma silenciosa y a veces con error.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una compilacion puede fallar en otra sin cambios en el JSON.
- Requiere instalar dependencias adicionales (ComfyUI-TTP tile tools, ComfyUI-Easy-Use, rgthree-comfy) antes de ejecutar.
- El idioma soportado declarado es solo ingles.
- Riesgo de error por copias divergentes: los grafos publicados en distintos espejos (ModelScope, Civitai, RunningHub) deberian tratarse como la misma compilacion, no como variantes.
- Licencia `other` en la ficha de Hugging Face: antes de un uso comercial hay que verificar los terminos tanto de los grafos como de cada modelo de terceros referenciado.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; no afecta al contenido tecnico, pero el autor declara comision por registros.
- Sin mediciones de rendimiento publicadas: cualquier estimacion de tiempos o VRAM en produccion debe medirse en el entorno real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-204-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-204-comfyui-workflows
- Civitai - PromptLine+Anima Preview2艺术家批量风格测试: https://civitai.com/models/3066050
- Civitai - Anima Preview2文生图: https://civitai.com/models/3066052
- Civitai - Anima Preview2分块放大: https://civitai.com/models/3066053
- Civitai - Anima Preview2图生图: https://civitai.com/models/3066054
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2072999194497163264?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2072999194937565184?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2072999195411521536?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2072999195856117760?inviteCode=rh-v1111
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1Q1w1zKEwk/
- Tutorial en YouTube: https://www.youtube.com/watch?v=lt9sOQ5uD1Y
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
- Plataforma 88API (enlace de afiliado declarado por el autor): https://88api.ai/sign-up?aff=usx3
