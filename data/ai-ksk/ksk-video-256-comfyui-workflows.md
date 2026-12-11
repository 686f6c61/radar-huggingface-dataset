# AI-KSK/ksk-video-256-comfyui-workflows

## Resumen

KSK-video-256-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK, no un modelo de pesos en sentido estricto. Contiene nueve grafos JSON orientados a la edicion de video por referencia con la familia Bernini-R sobre la pila de modelos Wan2.2. El repositorio no incluye pesos: los flujos referencian modelos externos (Bernini HIGH/LOW en fp8, el codificador de texto umt5-xxl en fp8 y el VAE de Wan2.1) que el usuario debe descargar por separado.

La propuesta del autor es cubrir tareas de edicion de video por referencia: sustitucion de sujeto, sustitucion de fondo, VRC2V, V2V simple, R2V, T2V y T2I. Cada grafo comparte una misma pila de modelos y un muestreador en dos etapas con dos nodos KSamplerAdvanced a 14 pasos, CFG 1 y scheduler euler/simple, dividiendo el rango de pasos entre 0-10 y 10-10000.

Es relevante para quien trabaja con pipelines de generacion y edicion de video en ComfyUI y quiere plantillas reproducibles para tareas de referencia multi-imagen. El tamano del repositorio es de 0,0 GB, lo que confirma que solo contiene los JSON y la documentacion, no los pesos. La licencia declarada es "other" y el idioma indicado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (flujos ComfyUI); la pila subyacente es Wan2.2 con Bernini-R |
| Parametros totales | No disponible (los pesos no se alojan en este repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 para Bernini HIGH/LOW y para el codificador de texto umt5-xxl |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | JSON de workflows ComfyUI; los pesos referenciados son externos (no incluidos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo. Lo que distribuye son nueve grafos JSON de ComfyUI, cada uno de entre 32 y 48 nodos, que comparten una unica pila de modelos: Bernini HIGH y LOW en fp8, el codificador de texto umt5-xxl en fp8 y el VAE de Wan2.1. La generacion se articula mediante dos nodos KSamplerAdvanced configurados a 14 pasos, CFG 1 y sampler euler con scheduler simple, repartiendo los pasos en dos tramos (0-10 y 10-10000).

Sobre esa base se aplica una pila de LoRA de Wan2.2: UnifiedReward con rango 64, lightx2v de 4 pasos para ruido alto y bajo, y un LoRA de destilacion cfg-step de rango 128 con pesos 3.0 y 1.0. El autor indica que el codificador de texto original de Wan se comporta de forma inconsistente, por lo que recomienda construir los prompts mediante un nodo LLM en lugar de confiar en el codificador de texto por defecto. No se aportan datos sobre el dataset de entrenamiento de los modelos subyacentes.

## Capacidades

- Edicion de video por referencia con sustitucion de sujeto.
- Edicion de video por referencia con sustitucion de fondo.
- VRC2V (edicion de video con referencia y control).
- V2V simple (video a video).
- R2V (referencia a video).
- T2V (texto a video).
- T2I (texto a imagen).
- Entrada de multiples imagenes de referencia mediante un nodo Batch Images hacia la entrada de imagen de referencia.
- Construccion de prompts asistida por un nodo LLM integrado en el grafo.
- Muestreo en dos etapas con LoRA de destilacion para reducir pasos.
- No se documentan capacidades de tool calling, agentes ni audio.

## Casos de uso

- Sustitucion de sujeto en video: se importa el grafo correspondiente, se selecciona el tipo de tarea RV2V y se alimenta la referencia del nuevo sujeto junto con el video original para regenerar el clip con el sujeto reemplazado.
- Sustitucion de fondo en video: util para cambiar el entorno de una grabacion manteniendo al sujeto, usando el grafo de reemplazo de fondo con referencia de la nueva escena.
- Edicion V2V simple: permite aplicar transformaciones estilisticas o de contenido a un clip existente sin necesidad de referencias adicionales.
- Generacion de video a partir de una o varias imagenes de referencia (R2V): el autor incluye variantes de referencia con una y tres imagenes para controlar la apariencia del resultado.
- Prototipado de texto a video y texto a imagen: los grafos T2V y T2I sirven para generar material base antes de pasarlo por las rutas de edicion por referencia.
- Creacion de plantillas reproducibles en ComfyUI: los nueve JSON permiten a un equipo estandarizar la pila de modelos (Bernini fp8, umt5-xxl fp8, VAE Wan2.1) y los parametros de muestreo en dos etapas.
- Evaluacion comparativa de rutas de edicion: al compartir la misma pila de modelos, los grafos permiten comparar el comportamiento de las distintas tareas (RV2V, VRC2V, V2V, R2V) bajo identicas condiciones de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica cifras de memoria; la pila incluye Bernini HIGH/LOW en fp8, umt5-xxl en fp8 y el VAE de Wan2.1, lo que en la practica exige una GPU con memoria suficiente para cargar esos componentes simultaneamente.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el autor no confirma ni descarta su ejecucion en GPUs de consumo.
- Opciones de despliegue: ComfyUI (formato nativo de los grafos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponible.
- El autor ofrece ejecucion en la nube mediante RunningHub como alternativa al despliegue local.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Se trata ademas de un repositorio de workflows y no de un modelo con pesos propios, por lo que la comparacion directa con modelos de la misma categoria no es posible con los datos disponibles.

## Limitaciones y advertencias

- El image-to-video simple es mas debil que las rutas basadas en referencia, segun el propio autor.
- El codificador de texto es el original de Wan y se comporta de forma inconsistente; se recomienda usar un nodo LLM para construir los prompts.
- Las imagenes multiples fuera de la entrada de referencia pueden no aplicarse correctamente.
- El repositorio no contiene pesos; requiere descargar por separado Bernini HIGH/LOW fp8, umt5-xxl fp8 y el VAE de Wan2.1, con las obligaciones de licencia que cada uno imponga.
- La licencia declarada es "other", sin terminos detallados en la informacion disponible; conviene verificar las condiciones antes de un uso comercial.
- Idioma documentado: unicamente ingles.
- Los enlaces de RunningHub y 88API incluidos en la model card son de afiliacion y pueden beneficiar economicamente al autor; no constituyen recomendacion tecnica.
- No se documentan sesgos ni tasas de alucinacion especificas; al tratarse de generacion de video, existe riesgo de artefactos y de resultados inconsistentes entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-256-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1yLEc6dEJc/
- Tutorial en YouTube: https://youtu.be/mX1OIrjj6hk
- RunningHub (internacional), pagina del autor: https://www.runninghub.ai/post/2072998889130860544?inviteCode=rh-v1111
- RunningHub (China continental): https://www.runninghub.cn/post/2062503672382320641/?inviteCode=rh-v1111
- RunningHub, sustitucion de sujeto: https://www.runninghub.ai/post/2062503702258348033/?inviteCode=rh-v1111
- RunningHub, sustitucion de fondo: https://www.runninghub.ai/post/2062503708742733826/?inviteCode=rh-v1111
- RunningHub, referencia con una imagen: https://www.runninghub.ai/post/2062503688601690114/?inviteCode=rh-v1111
- RunningHub, referencia con tres imagenes: https://www.runninghub.ai/post/2062503680565403649/?inviteCode=rh-v1111
- RunningHub, V2V: https://www.runninghub.ai/post/2062503672382320641/?inviteCode=rh-v1111
- RunningHub, texto a video: https://www.runninghub.ai/post/2062533464225837057/?inviteCode=rh-v1111
- RunningHub, texto a imagen: https://www.runninghub.ai/post/2062533470706036738/?inviteCode=rh-v1111
- RunningHub, imagen a video: https://www.runninghub.ai/post/2062533786738446337/?inviteCode=rh-v1111
- RunningHub, edicion de imagen: https://www.runninghub.ai/post/2062541633941495810/?inviteCode=rh-v1111
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-256-comfyui-workflows
- Civitai, referencia con una imagen: https://civitai.com/models/3066118
- Civitai, imagen a video: https://civitai.com/models/3066120
- Civitai, edicion de imagen: https://civitai.com/models/3066121
- Civitai, sustitucion de fondo: https://civitai.com/models/3066122
- Civitai, texto a video: https://civitai.com/models/3066123
- Civitai, V2V: https://civitai.com/models/3066124
- Civitai, referencia con tres imagenes: https://civitai.com/models/3066125
- Civitai, sustitucion de sujeto: https://civitai.com/models/3066126
- Civitai, texto a imagen: https://civitai.com/models/3066128
- Coleccion Quark del autor: https://pan.quark.cn/s/f2a5b3c4de5a
