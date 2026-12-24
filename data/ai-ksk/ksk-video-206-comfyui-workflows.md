# AI-KSK/ksk-video-206-comfyui-workflows

## Resumen

AI-KSK/ksk-video-206-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como material de acompanamiento del episodio 206 de la serie AI-KSK. El repositorio contiene un grafo JSON de 76 nodos que implementa una tecnica de generacion de video con LTX 2.3: inyeccion de hasta cuatro keyframes (incluidos primer y ultimo fotograma) en un plano de 241 fotogramas, renderizado en tres pasadas de muestreo.

El grafo se apoya en el stack de video LTX-2 (22B en su variante dev, con encoder de texto Gemma-3 de 12B) y en un LoRA destilado de 384 pasos, mas un upscaler espacial x2. El autor no entrena ni redistribuye pesos: aporta el cableado de nodos, los ajustes y el registro de fallos. Es relevante para desarrolladores que quieran reproducir pipelines de video multi-keyframe en ComfyUI sin partir de cero, aunque el repositorio no contiene pesos (0,0 GB) y depende de ficheros de terceros con nombres exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI); los grafos usan LTX-2, un stack de video de tipo transformer con encoder de texto Gemma-3 |
| Parametros totales | No disponible para el repositorio; los modelos referenciados incluyen `ltx-2.3-22b-dev.safetensors` (22B) y `gemma_3_12B_it.safetensors` (12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` del repositorio); la documentacion incluye tutoriales en chino |
| Licencia | `other` en la model card; el contenido del repositorio (grafos y notas) se declara Apache-2.0; los modelos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No aplica (el repositorio no contiene pesos); los grafos referencian ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido es un grafo de ComfyUI de 76 nodos, con una composicion dominada por nodos de carga y control: `LoadImage` x5, `PrimitiveFloat` x5, `LTXVPreprocess` x4, `PrimitiveNode` x4, `CFGGuider` x3 y `KSamplerSelect` x3. El grafo implementa un esquema de muestreo en tres etapas sobre LTX 2.3, con inyeccion de hasta cuatro keyframes en un plano de 241 fotogramas.

Los modelos referenciados por nombre de fichero son `gemma_3_12B_it.safetensors` (encoder de texto), `ltx-2.3-22b-dev.safetensors` (modelo de video), `ltx-2.3-22b-distilled-lora-384.safetensors` (LoRA destilado de 384 pasos) y `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` (upscaler espacial x2). El grafo incluye un nodo cargador de LoRA para intercambiar adaptadores sin recablear. No se documentan datos de entrenamiento propios, composicion de dataset ni tecnicas de RLHF/DPO, ya que el autor no entrena los modelos.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas y prompts de texto, con salida en MP4 mediante `VHS_VideoCombine` y en PNG.
- Inyeccion de hasta cuatro keyframes en un mismo plano, incluido el par primer/ultimo fotograma.
- Muestreo en tres etapas para controlar el renderizado por fases.
- Sincronizacion labial guiada por audio (audio-driven lip sync).
- Etapa dedicada de upscale y restauracion (upscaler espacial x2).
- Repintado enmascarado (masked repaint).
- Carga de LoRA intercambiable sin recablear el grafo.
- Montaje de video mediante ComfyUI-VideoHelperSuite.
- No dispone de tool calling, function calling ni capacidades de agente; no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de tutoriales de video generativo: el grafo y las notas permiten seguir el episodio 206 paso a paso y comparar el resultado con los fotogramas de portada incluidos (6 imagenes extraidas de la ejecucion real).
- Generacion de planos de video con control de keyframes: para animar una secuencia donde se fijan hasta cuatro poses o composiciones clave dentro de un plano de 241 fotogramas, util en previsualizacion de animacion y storyboards.
- Prototipado de pipelines de video en ComfyUI: el grafo exportado con el layout original de nodos sirve como base para adaptar el muestreo en tres etapas a otros proyectos.
- Integracion de upscale y restauracion en un flujo de produccion: la etapa de upscaler espacial x2 permite obtener salida de mayor resolucion sin salir de ComfyUI.
- Sincronizacion labial en piezas cortas: el soporte de audio-driven lip sync es adecuado para doblaje o presentaciones de personajes en clips breves.
- Repintado localizado de fotogramas: el masked repaint permite corregir regiones concretas de un plano sin regenerar la secuencia completa.
- Ejecucion en la nube sin instalacion local: existe una copia ejecutable en RunningHub enlazada desde la model card, util para probar el grafo antes de montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de ejecucion, ya que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica cifras y depende de los modelos de terceros referenciados (LTX-2 22B y Gemma-3 12B), cuyo consumo no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos de LTX-2 y las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use; alternativa en la nube via RunningHub.
- Latencia y throughput: no disponible; el autor advierte que cualquier cifra sin GPU, resolucion, pasos y offload seria carente de sentido.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de workflows de ComfyUI, no un modelo con alternativas directas comparables en parametros, contexto o licencia. Los modelos que referencia (LTX 2.3 22B, Gemma-3 12B) son de terceros y no se incluyen datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; si los ficheros se renombran o se colocan en otra subcarpeta, los cargadores fallan, de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el autor.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no contiene pesos (tamano 0,0 GB): hay que obtener los modelos de terceros por separado y respetar sus licencias.
- La licencia del repositorio es `other` en la model card, mientras que el contenido se declara Apache-2.0; los modelos referenciados tienen terminos propios que deben revisarse antes de uso comercial.
- El idioma declarado es ingles, aunque parte de la documentacion y los tutoriales estan en chino.
- No se publican benchmarks de rendimiento ni tiempos de ejecucion.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte del contenido tecnico del repositorio.
- No es un modelo de lenguaje: no ofrece tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-206-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1WvwkzjERN/
- Tutorial en YouTube: https://www.youtube.com/watch?v=DzNy87BOkX4
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999191670202368?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/211fdd2355a7
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-206-comfyui-workflows
- Espejo en Civitai: https://civitai.com/models/3066055
