# AI-KSK/ksk-video-195-comfyui-workflows

## Resumen

AI-KSK/ksk-video-195-comfyui-workflows no es un modelo de IA, sino un repositorio de grafos de ComfyUI publicados por AI-KSK como material del episodio 195 de su serie de tutoriales sobre generacion de video e imagen con IA. El repositorio contiene tres ficheros JSON de workflow (151 nodos en total) y seis imagenes de portada, y su contenido encadena modelos de tercera persona de la familia Z-Image (Z-Image Turbo y Z-Image Base con LoRA de destilacion) para generacion y restauracion de imagenes a partir de prompts de texto y, opcionalmente, imagenes de entrada.

El interes practico esta en la configuracion: los grafos comparan LoRA de aceleracion destiladas de 2, 4 y 8 pasos de las versiones 2602 y 2603, y aplican ControlNet Union 2.1 con renderizado segmentado en franjas de alto y bajo ruido. El repositorio no redistribuye pesos ni entrena modelos: solo aporta el cableado, los ajustes y el registro de lo que fallo en los experimentos.

Al ser un paquete de workflows y no un modelo, las filas de arquitectura, parametros y contexto de la tabla siguiente no son aplicables en sentido estricto y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene grafos de ComfyUI, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos en safetensors bf16 de terceros) |
| Idiomas soportados | Ingles y chino (etiquetas `en`, `zh`) |
| Licencia | Apache-2.0 para los grafos y notas; los modelos referenciados tienen sus propias condiciones |
| Formato de pesos | El repositorio no contiene pesos; los grafos resuelven ficheros `.safetensors` de terceros junto al JSON de workflow |
| Tamano del repositorio | 0,0 GB |
| Numero de workflows | 3 |
| Numero de nodos | 151 en total |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no incluye ningun modelo entrenado. Lo que contiene son tres grafos de ComfyUI construidos sobre la familia Z-Image (Z-Image Turbo y Z-Image Base), modelos de imagen de terceros. La composicion de nodos de los grafos analizados es: `CLIPTextEncode` x20, `VAEDecode` x11, `ModelSamplingAuraFlow` x10, `String Literal` x8, `SaveImage` x8 y `LoraLoaderModelOnly` x8.

Los grafos referencian estos ficheros de pesos por nombre exacto: LoRA de destilacion `Z-Image-Fun-Lora-Distill-2-Steps-2603`, `4-Steps-2602`, `4-Steps-2603`, `8-Steps-2602` y `8-Steps-2603`; el ControlNet `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2601-8steps`; y los pesos base `z_image_bf16.safetensors`, `z_image_turbo_bf16.safetensors`, `ae.safetensors` y `qwen_3_4b.safetensors` (uno de los encoders de texto). No hay datos de tokens de entrenamiento, dataset, RLHF ni DPO, porque el autor declara explicitamente que no ha entrenado los modelos.

La estructura de los tres workflows es: un grafo de comparativa de LoRA de aceleracion de 2, 4 y 8 pasos (65 nodos), un grafo de ControlNet 2602 con renderizado en dos segmentos de alto y bajo ruido (45 nodos) y un grafo de ControlNet 2602 sin ese renderizado segmentado (41 nodos).

## Capacidades

- Generacion de imagenes a partir de prompts de texto en ComfyUI, en flujo de una o varias pasadas.
- Aceleracion por LoRA destilada con opciones de 2, 4 y 8 pasos, lo que permite intercambiar adaptadores sin recablear el grafo (8 nodos `LoraLoaderModelOnly`).
- Control de estructura espacial mediante ControlNet Union 2.1 y renderizado segmentado en franjas de alto y bajo ruido.
- Etapa dedicada de escalado y restauracion dentro del grafo.
- Entrada opcional de una o mas imagenes fijas ademas del prompt de texto; salida en PNG.
- No es un modelo de texto: no hay generacion de lenguaje, razonamiento, codigo, matematica, tool calling ni agentes mas alla de lo que puedan exponer los modelos Z-Image subyacentes.
- No hay modo "thinking" ni capacidad de audio declarada. El titulo original menciona actualizaciones de modelos Z-Image, pero el repositorio solo distribuye los grafos, no los modelos.

## Casos de uso

- Generacion de imagenes estilizadas para b-roll de video: el grafo de comparativa permite elegir entre 2, 4 y 8 pasos de destilacion segun el presupuesto de tiempo por plano, reutilizando el mismo prompt y semilla.
- Restauracion y escalado de material existente: la etapa dedicada de upscale/restore del grafo toma una imagen de baja resolucion y la recompone antes de la salida final.
- Control de composicion para storyboards: con ControlNet Union 2.1 se puede fijar la estructura de un boceto o imagen de referencia y variar el estilo solo con el prompt.
- Render por regiones con ruido diferencial: el grafo de dos segmentos de alto y bajo ruido permite estabilizar la zona de bajo ruido y dejar mas libertad creativa en la de alto ruido, util en tomas donde hay que conservar el sujeto y reinventar el fondo.
- Prototipado de pipelines de imagen en estudios pequeños: los tres grafos exportados tal cual permiten reproducir una configuracion que se sabe que funciona y modificar solo los loaders de peso.
- Docencia y tutoriales: el episodio 195 y sus copias ejecutables en RunningHub sirven para mostrar paso a paso como se compone el grafo, que cambia entre 2602 y 2603 y por que fallan los loaders cuando se renombran los ficheros.
- Comparativa de LoRA de destilacion: el grafo de 65 nodos permite ejecutar una misma semilla con LoRA de 2, 4 y 8 pasos y comparar fidelidad frente a tiempo de inferencia sin repetir el cableado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara que no publica medidas de tiempo de pared porque dependen de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros resultaria inutil.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio; los grafos usan pesos bf16 de Z-Image y Z-Image Turbo, ademas de LoRA y ControlNet, cuyo consumo concreto no se documenta.
- GPU recomendadas: no disponibles; no se publica ningun modelo de tarjeta ni medicion de tiempos.
- Encaje en GPU de consumo: no confirmado en la informacion disponible.
- Software necesario: ComfyUI en una version reciente, los nodos `ComfyUI-Easy-Use` y `Detail Daemon`, y los pesos de terceros colocados donde los loaders los esperan.
- Variables que afectan al rendimiento: modelo base elegido (Base o Turbo), LoRA destilada de 2, 4 u 8 pasos, resolucion de la imagen, longitud del render segmentado y ajustes de offload.
- No se declara soporte de vLLM, Ollama ni TGI: el flujo es exclusivamente ComfyUI.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos, y la informacion proporcionada no permite contrastar estos grafos con otros paquetes de workflows.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero. Si se renombran o se colocan en otra subcarpeta, los loaders fallan, de forma silenciosa o ruidosa segun el nodo. Es la causa mas habitual de ejecutacion fallida.
- Apilar varios LoRA multiplica su efecto en vez de mezclarlo; conviene cargar un solo estilo o movimiento cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambiar el JSON.
- El repositorio no redistribuye los pesos Z-Image, LoRA ni ControlNet. La licencia Apache-2.0 cubre solo los grafos y las notas del autor; el uso de los modelos referenciados se rige por sus condiciones propias.
- No hay benchmark de rendimiento ni de calidad publicado: cualquier estimacion de latencia habria que medirla en local.
- El titulo original de la serie es en chino y parte de la documentacion, incluido el tutorial en Bilibili, tambien lo esta; la model card en ingles resume el contenido pero no detalla los ajustes finos de cada nodo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye informe de errores ni soporte del autor.
- Los enlaces de la model card incluyen enlaces de afiliado y referidos (88API, RunningHub, Quark); no son dependencias tecnicas del workflow.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-195-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV141Pkz4E95/
- Tutorial en YouTube: https://www.youtube.com/watch?v=TwKRML7UFtk
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072999215045058560?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999215489654784?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999216232046592?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/7f51e959b863
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-195-comfyui-workflows
- Civitai, flujo de dos segmentos de alto y bajo ruido: https://civitai.com/models/3066143
- Civitai, ControlNet 2602: https://civitai.com/models/3066144
- Plataforma de API enlazada en la model card (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
