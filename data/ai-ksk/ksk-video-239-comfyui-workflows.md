# AI-KSK/ksk-video-239-comfyui-workflows

## Resumen

AI-KSK/ksk-video-239-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos en sentido estricto. Lo publica el usuario AI-KSK y empaqueta ocho ficheros JSON de grafos orientados a generacion de video con LTX 2.3, un checkpoint fusionado con TIES de 22B parametros. El repositorio actua como complemento de un episodio tutorial publicado en Bilibili y YouTube, con espejos en ModelScope y Civitai.

El paquete incluye cinco grafos de la "suite" (digital humano simple, digital humano dual, imagen a video, referencia multi-imagen y texto a video) y dos grafos independientes de limpieza IC Edit (eliminacion de marcas de agua y subtitulos, y reparacion en HD), mas un helper de direccion de prompts denominado Relay. La propuesta central es una cadena de produccion que elimina subtitulos incrustados entre distintas etapas de render.

Es relevante ahora porque demuestra un patron de uso practico de LTX 2.3 en pipelines de video con LoRAs apiladas, y porque documenta de forma explicita los limites del enfoque: la supresion de subtitulos es una observacion del autor durante una semana de clips, no una tasa medida sobre un conjunto de test fijo. El tamano del repositorio es de 0,0 GB, lo que confirma que solo contiene los JSON de los grafos y no los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los workflows apuntan a un checkpoint LTX 2.3 fusionado con TIES de 22B) |
| Parametros totales | 22B (checkpoint referenciado en los grafos, no incluido en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio contiene unicamente ficheros JSON de workflows de ComfyUI) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni documenta el entrenamiento del modelo subyacente. Lo que describe es una capa de orquestacion: ocho grafos de ComfyUI construidos sobre un checkpoint LTX 2.3 de 22B parametros obtenido mediante fusion TIES (trim, elect sign, merge), una tecnica de combinacion de pesos que reduce interferencias entre modelos fusionados. Los grafos incluyen valores concretos de checkpoint, LoRA, sampler y sigmas en el cuerpo del README, aunque esos detalles no se reproducen en la informacion disponible.

La innovacion tecnica que se destaca es la aplicacion de IC Edit como etapa de limpieza entre niveles de render: los grafos de la suite generan video y, a continuacion, los grafos de IC Edit eliminan marcas de agua y subtitulos o aplican reparacion en HD. La linea Insight dispone de cuatro modulos LoRA (eliminacion de subtitulos, eliminacion de marcas de agua, upscale y reparacion); la suite usa dos simultaneamente y deja upscale/reparacion como conmutador separado. No se aportan datos sobre volumen de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (grafo de 90 nodos).
- Generacion de video a partir de imagen (grafo de 273 nodos).
- Generacion con referencia multi-imagen (grafo de 121 nodos).
- Digital humano simple (grafo de 109 nodos) y digital humano dual (grafo de 108 nodos).
- Eliminacion de marcas de agua y subtitulos mediante IC Edit (grafo de 35 nodos).
- Reparacion y mejora en HD mediante IC Edit (grafo de 37 nodos).
- Direccion de prompts con el helper Relay, que combina trama y director de prompts con dos LoRAs (6 nodos).
- Apilamiento de dos modulos LoRA de la linea Insight en una misma pasada.
- Idioma de trabajo: ingles.

## Casos de uso

- Produccion de video con presentador digital: el grafo de digital humano simple (109 nodos) permite generar un locutor sintetico a partir de una referencia, util para videos corporativos o formatos de divulgacion sin rodaje.
- Dialogos entre dos presentadores: el grafo de digital humano dual (108 nodos) esta pensado para conversaciones de dos personajes, adecuado para entrevistas simuladas o formatos de podcast en video.
- Animacion de imagenes fijas: el grafo de imagen a video (273 nodos) convierte una fotografia o ilustracion en un clip, aplicable a catalogos de producto o material grafico de campana.
- Consistencia de personaje entre tomas: el grafo de referencia multi-imagen (121 nodos) mantiene la identidad visual a partir de varias imagenes de referencia, util en series cortas o contenido de marca recurrente.
- Limpieza de material de archivo: el grafo de eliminacion de marcas de agua y subtitulos (35 nodos) sirve para reutilizar clips con rotulos incrustados antes de un reencuadre o un montaje nuevo.
- Restauracion y reescalado de video: el grafo de reparacion en HD (37 nodos) mejora la calidad de clips de baja resolucion antes de publicarlos en plataformas que exigen mayor definicion.
- Generacion de texto a video para prototipado: el grafo de 90 nodos permite validar ideas de guion de forma rapida antes de comprometer un rodaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta dos observaciones cualitativas: la supresion de subtitulos es casi total segun su experiencia a lo largo de una semana de clips, y la etapa adicional de IC Edit cuesta aproximadamente un minuto mas en un clip de diez segundos, medida tambien del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint referenciado es de 22B parametros, lo que en cuantizaciones de 16 bits situaria el peso en torno a 44 GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, un despliegue comodo requeriria GPUs de clase profesional (A100, H100 o similares), aunque no se aporta confirmacion.
- Compatibilidad con GPU de consumo: no disponible. No se indica si el checkpoint cabe en tarjetas como la RTX 4090 en alguna cuantizacion.
- Opciones de despliegue: ComfyUI es el entorno de ejecucion de los grafos; tambien se ofrecen versiones alojadas en RunningHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta el coste adicional de la etapa IC Edit, aproximadamente un minuto mas en un clip de diez segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-239-comfyui-workflows | 22B (checkpoint referenciado) | no disponible | Workflows ComfyUI sobre LTX 2.3 con IC Edit | other | Hugging Face, ModelScope, Civitai, RunningHub |
| LTX 2.3 (modelo base) | 22B | no disponible | Generacion de video | no disponible | no disponible en la informacion |
| Alternativas de texto a video de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo, solo ficheros JSON de workflows; el tamano declarado es de 0,0 GB.
- La supresion de subtitulos es una observacion del autor durante una semana de clips, no una tasa medida sobre un conjunto de test fijo.
- La etapa adicional de IC Edit incrementa el tiempo de proceso en torno a un minuto por cada clip de diez segundos, segun la medicion del propio autor.
- La licencia es "other", sin terminos explicitos en la informacion disponible; es imprescindible revisar las condiciones antes de un uso comercial.
- Idioma de trabajo limitado al ingles.
- Los enlaces de RunningHub y de la plataforma 88API son de afiliado y pueden beneficiar economicamente al autor, segun se declara en la propia model card.
- No se documentan sesgos, riesgos de alucinacion visual ni limitaciones de contexto del checkpoint subyacente.
- Los flujos dependen de versiones concretas de nodos y modelos; cambios en ComfyUI o en los checkpoints pueden romper los grafos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-239-comfyui-workflows
- Tutorial original en Bilibili: https://www.bilibili.com/video/BV1za5y6FE7r/
- Tutorial en YouTube: https://youtu.be/ESU7isCNZww
- RunningHub (China continental): https://www.runninghub.cn/post/2054453027771297794/?inviteCode=rh-v1111
- RunningHub (internacional): https://www.runninghub.ai/post/2072998984534499328?inviteCode=rh-v1111
- Relay director: https://www.runninghub.ai/post/2048717560673214466/?inviteCode=rh-v1111
- Suite 2.5, digital humano simple e IC Edit clean: https://www.runninghub.ai/post/2054453027771297794/?inviteCode=rh-v1111
- Suite 2.5, texto a video e IC Edit clean: https://www.runninghub.ai/post/2054455981848965122/?inviteCode=rh-v1111
- Suite 2.5, digital humano dual e IC Edit clean: https://www.runninghub.ai/post/2054479470995755009/?inviteCode=rh-v1111
- Suite 2.5, imagen a video e IC Edit clean: https://www.runninghub.ai/post/2054434432525840386/?inviteCode=rh-v1111
- Suite 2.5, referencia multi-imagen e IC Edit clean: https://www.runninghub.ai/post/2054535482951913473/?inviteCode=rh-v1111
- IC Edit HD repair: https://www.runninghub.ai/post/2054546073984749570/?inviteCode=rh-v1111
- IC Edit watermark/subtitle removal: https://www.runninghub.ai/post/2054546081706463234/?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-239-comfyui-workflows
- Civitai, IC Edit eliminacion de marcas de agua y subtitulos: https://civitai.com/models/3066093
- Civitai, suite 2.5 digital humano simple: https://civitai.com/models/3066094
- Civitai, suite 2.5 digital humano dual: https://civitai.com/models/3066095
- Civitai, IC Edit reparacion HD: https://civitai.com/models/3066096
- Civitai, suite 2.5 referencia multi-imagen: https://civitai.com/models/3066097
- Civitai, suite 2.5 texto a video: https://civitai.com/models/3066098
- Civitai, suite 2.5 imagen a video: https://civitai.com/models/3066099
