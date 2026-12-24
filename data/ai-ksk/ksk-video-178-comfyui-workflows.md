# AI-KSK/ksk-video-178-comfyui-workflows

## Resumen

AI-KSK/ksk-video-178-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos. Lo publica AI-KSK dentro de la serie de tutoriales que emite con el identificador Episode 178. El objetivo concreto es resolver un problema de calidad en la generacion de imagenes con Z-Image: la variante Base obedece bien al ControlNet pero produce estetica mediocre, y el repositorio propone una reparacion en dos etapas que divide el muestreo.

La tecnica central es el reparto de ruido por etapas: la variante Base conduce la mitad de alto ruido del muestreo y la variante Turbo se encarga de la mitad de bajo ruido para recuperar calidad. Ademas se prueban aceleradores de 8 pasos y 4 pasos sobre Base, y se integra ControlNet 2.1. El repositorio incluye tres grafos en formato JSON de ComfyUI con 111 nodos en total, ocho imagenes de portada extraidas de la ejecucion real y documentacion de instalacion.

El repositorio pesa 0.0 GB en Hugging Face porque no redistribuye pesos: los modelos referenciados son de terceros y se resuelven por nombre de fichero dentro de los grafos. Es relevante para desarrolladores que ya trabajan con ComfyUI y Z-Image y quieren reproducir la cadena de dos etapas sin reconstruir los grafos desde cero, aunque conviene tener en cuenta que el proyecto esta orientado a tutorial y no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos ComfyUI sobre modelos de difusion Z-Image (terceros) |
| Parametros totales | No disponible (los pesos no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los grafos referencian pesos en bf16 (z_image_bf16, z_image_turbo_bf16) y safetensors |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | `other` en metadatos; el contenido propio del repositorio (grafos y notas) se declara Apache-2.0 |
| Formato de pesos | No aplica; los grafos esperan ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena modelos. Los grafos se construyen sobre Z-Image (Z-Image Turbo, descrito por el autor como un modelo de imagen de 8 pasos) y sobre Z-Image Base, ambos releases de terceros. AI-KSK no afirma autoria sobre los pesos ni los redistribuye; lo que anade es el cableado de nodos, los ajustes y el registro de lo que fallo.

La innovacion tecnica documentada es el muestreo en dos etapas con reparto de alto y bajo ruido. En la ruta de reparacion, Base ejecuta la mitad de alto ruido y Turbo ejecuta la mitad de bajo ruido, con el objetivo de conservar el control preciso de Base y recuperar la calidad estetica de Turbo. Los grafos tambien incluyen aceleradores de 8 y 4 pasos para Base, ControlNet 2.1 (`Z-Image-Fun-Controlnet-Union-2.1.safetensors`) y tres nodos de carga de LoRA para cambiar adaptadores sin recablear el grafo.

La composicion de nodos de los grafos analizados es: `VAEDecode` x16, `SaveImage` x14, `KSampler` x13, `CLIPTextEncode` x12, `ModelSamplingAuraFlow` x6 y `UNETLoader` x4. Los pesos referenciados por nombre de fichero son `Z-Image-Fun-Controlnet-Union-2.1`, los LoRA de destilado de 4 y 8 pasos (`Z-Image-Fun-Lora-Distill-4-Steps-2602-ComfyUI` y `Z-Image-Fun-Lora-Distill-8-Steps-2602-ComfyUI`), `ae.safetensors`, `qwen_3_4b.safetensors`, `z_image_bf16.safetensors` y `z_image_turbo_bf16.safetensors`.

## Capacidades

- Generacion y edicion de imagenes mediante grafos de ComfyUI, con entrada de una o varias imagenes y prompt de texto.
- Salida en PNG a traves de `SaveImage` y `VAEDecode`.
- Control condicional con ControlNet 2.1 (`Z-Image-Fun-Controlnet-Union-2.1`).
- Muestreo en dos etapas con reparto de ruido alto/bajo entre Base y Turbo.
- Aceleracion de muestreo de 4 y 8 pasos sobre Base mediante LoRA de destilado.
- Carga de adaptadores LoRA intercambiables (tres nodos de carga en el conjunto de grafos).
- Etapa dedicada de upscale/restore en al menos uno de los grafos.
- No se documentan capacidades de texto, razonamiento, codigo, tool calling, agentes ni audio.

## Casos de uso

- Reproduccion de la cadena de dos etapas: abrir `Z Image Base+ControlNet+Turbo高低噪.json` (44 nodos) y ejecutarlo con los pesos locales para obtener el reparto alto/bajo ruido documentado en el episodio.
- Control condicional sobre imagenes de referencia: usar `Z Image Base +ControlNet.json` (14 nodos) para generar variantes que respeten la estructura de una imagen de entrada mediante ControlNet 2.1.
- Reduccion de pasos de muestreo: emplear `Z Image Base 8步&4步加速.json` (53 nodos) con los LoRA de destilado de 8 o 4 pasos para iterar mas rapido en exploracion de prompts.
- Restauracion de calidad estetica: encadenar Base con Turbo en lugar de rehacer todo el muestreo con una sola variante, de modo que solo la mitad de bajo ruido se delega a Turbo.
- Integracion de estilos o ajustes: aprovechar los tres nodos de carga de LoRA para probar adaptadores sin editar la topologia del grafo (el autor advierte de cargar un solo LoRA a la vez).
- Despliegue rapido sin ComfyUI local: ejecutar copias equivalentes en RunningHub enlazadas en la model card para validar los grafos antes de instalar dependencias.
- Documentacion de depuracion: reutilizar los grafos y las notas de fallos como registro de que configuraciones rompen al cambiar de version de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no publica ningun benchmark de tiempo de reloj y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica mediciones ni especifica tamaños de modelo.
- GPU recomendadas: no disponible en la documentacion proporcionada.
- Cabe en GPU de consumo: no disponible; el autor solo indica que los resultados dependen del hardware.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones Detail Daemon y ComfyUI-Easy-Use; tambien copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; el autor descarta dar cifras sin parametros de ejecucion.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo y la informacion proporcionada no incluye alternativas comparables de flujos de trabajo con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; renombrar o mover los modelos rompe los loaders, en silencio o con error segun el nodo.
- Los modelos referenciados son de terceros y no se redistribuyen; sus terminos de licencia son independientes del Apache-2.0 declarado para el contenido propio del repositorio.
- El campo de licencia en metadatos es `other`, por lo que conviene revisar las condiciones de cada peso antes de uso comercial.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un unico movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- No hay benchmarks publicados ni tiempos de ejecucion medidos, de modo que no es posible estimar coste o latencia a priori.
- El proyecto es material de tutorial: el propio autor indica que los ajustes incomodos se dejan tal cual se ejecutaron, lo que puede complicar su uso directo en produccion.
- Idioma documentado: ingles; los nombres de fichero y parte de la documentacion estan en chino.
- No se dispone de informacion sobre sesgos del sistema generativo ni sobre riesgo de alucinacion en el sentido de modelos de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-178-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1quZ7BpEPE/
- Tutorial en YouTube: https://www.youtube.com/watch?v=mYpdxdHGlQM
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072999244166111232?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999244744925184?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999245239853056?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/7f51e959b863
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-178-comfyui-workflows
- Civitai, Z-Image Base + ControlNet 2.1 JSON Workflow: https://civitai.com/models/3064865
- Civitai, Z-Image Base + ControlNet + Turbo Split-Sigma JSON Workflow: https://civitai.com/models/3064868
- Plataforma 88API (enlace de afiliado declarado en la model card): https://88api.ai/sign-up?aff=usx3
