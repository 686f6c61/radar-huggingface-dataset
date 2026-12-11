# AI-KSK/ksk-video-230-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-230-comfyui-workflows` no es un modelo de lenguaje en sentido estricto, sino un paquete de flujos de trabajo (workflows) para ComfyUI orientados a la generacion de video con LTX 2.3. Lo publica el usuario AI-KSK y su contenido son cinco grafos JSON que implementan dialogos entre dos personajes, dialogo guiado por audio, eliminacion de subtitulos y una variante en bucle, ademas de un director de prompts. El repositorio no contiene pesos de modelo: su tamano es de 0.0 GB, por lo que actua como material de acompanamiento de un episodio divulgativo (video en YouTube y Bilibili).

El problema que aborda es la consistencia de identidad en escenas de dialogo de dos personajes generadas con LTX 2.3. Para ello combina un LoRA de doble personaje aplicado con fuerza 0.75, un mecanismo de "Prompt Relay" que permite controlar el hablante por segmentos y un LoRA de transicion para los cortes. Adicionalmente incluye un grafo de reparacion de subtitulos guiado por referencia.

Es relevante ahora porque LTX 2.3 es una familia reciente de modelos de generacion de video y la comunidad necesita recetas reproducibles para tareas concretas como el dialogo multi-personaje o la limpieza de subtitulos incrustados. No obstante, el propio autor califica la reparacion de subtitulos como provisional (version 0.5) y limita su uso a metraje de bajo movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows JSON para ComfyUI, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una ruta FP8 solo para el transformer en los grafos de reparacion) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | no disponible (el contenido son archivos JSON de grafos ComfyUI) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura de red ni proceso de entrenamiento, ya que no incluye pesos. Su contenido son cinco grafos de ComfyUI: dialogo (56 nodos), dialogo guiado por audio (72 nodos), eliminacion de subtitulos (149 nodos), variante en bucle (156 nodos) y un director Relay (6 nodos). Cada grafo referencia los LoRA empleados junto con su fuerza, y los grafos de reparacion incorporan una ruta separada de transformer en FP8.

La innovacion tecnica que describe la model card es la combinacion de tres piezas: un LoRA de doble personaje a fuerza 0.75 para mantener la identidad de ambos interlocutores, el mecanismo Prompt Relay para asignar el hablante segmento a segmento, y un LoRA de transicion para gestionar los cortes entre planos. No se aportan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de video con LTX 2.3 mediante grafos de ComfyUI.
- Dialogo entre dos personajes con consistencia de identidad gracias al LoRA de doble personaje a 0.75.
- Control del hablante por segmentos mediante Prompt Relay.
- Gestion de cortes y transiciones entre planos con un LoRA dedicado.
- Dialogo guiado por audio (grafo de 72 nodos).
- Eliminacion y reparacion de subtitulos incrustados en video, con reparacion guiada por referencia.
- Ejecucion en bucle para clips de mayor duracion (variante de 156 nodos).
- Direccion de trama y prompts combinando doble LoRA (grafo Relay director).

## Casos de uso

- Produccion de escenas de dialogo para cortometrajes generativos: el grafo de dialogo permite mantener dos identidades estables a lo largo de una conversacion, lo que resulta adecuado para narrativa con personajes recurrentes.
- Doblaje o sincronizacion con audio: el grafo de dialogo guiado por audio permite alinear la generacion visual con una pista de voz existente, util en localizacion de contenido.
- Limpieza de material de archivo: el grafo de eliminacion de subtitulos (149 nodos) sirve para retirar subtitulos incrustados en metraje de bajo movimiento, como entrevistas o planos fijos.
- Reutilizacion de clips largos: la variante en bucle permite procesar secuencias mas extensas cuando la version 0.5 de reparacion no basta.
- Prototipado rapido de guiones: el Relay director (6 nodos) facilita iterar sobre la trama y la asignacion de prompts antes de lanzar la generacion completa.
- Docencia y divulgacion: los workflows acompanan a un tutorial en video, por lo que sirven como material de aprendizaje reproducible para quienes se inician en ComfyUI con LTX 2.3.
- Integracion en pipelines de postproduccion: al ser grafos JSON, pueden importarse en instalaciones de ComfyUI y encadenarse con otros nodos del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (los grafos son JSON importables); los grafos de reparacion usan una ruta de transformer en FP8.
- Latencia y throughput: no disponible.
- Nota: los workflows se ofrecen tambien como servicios alojados en RunningHub, lo que evita la necesidad de hardware local.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos, sino una coleccion de workflows para LTX 2.3, por lo que no existen alternativas directamente comparables en terminos de parametros o contexto. Como referencia de categoria, podria compararse con otros paquetes de workflows de ComfyUI para generacion de video, pero no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El grafo de reparacion de subtitulos solo funciona con metraje de bajo movimiento; el autor advierte que escenas de accion rapida como baloncesto no se resuelven limpiamente.
- La reparacion de subtitulos es explicitamente una version 0.5, calificada de provisional por el autor; para clips largos remite a la variante en bucle.
- Los subtitulos se corrompen cuando el dialogo en chino supera aproximadamente cinco segundos; la alternativa es acortar los planos.
- El repositorio no contiene pesos de modelo: sin una instalacion de LTX 2.3 y los LoRA referenciados, los grafos no son funcionales por si solos.
- La licencia es "other", sin terminos explicitos en la informacion disponible; conviene revisar las condiciones antes de un uso comercial.
- El idioma declarado es unicamente ingles.
- La model card incluye enlaces de afiliado y de invitacion (RunningHub, 88API, Quark) con posible comision para el autor; no afectan al contenido tecnico pero deben tenerse en cuenta al evaluar la independencia del material.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-230-comfyui-workflows
- Workflow: dialogo de dos personas mejorado: https://www.runninghub.ai/zh-cn/post/2072999053706960896?inviteCode=rh-v1111
- Workflow: dialogo guiado por audio: https://www.runninghub.ai/zh-cn/post/2072999050968080384?inviteCode=rh-v1111
- Workflow: eliminacion de subtitulos 0.5 (referencia): https://www.runninghub.ai/zh-cn/post/2072999051626586112?inviteCode=rh-v1111
- Workflow: eliminacion de subtitulos 0.5, variante en bucle: https://www.runninghub.ai/zh-cn/post/2072999049030311936?inviteCode=rh-v1111
- Workflow: Relay director: https://www.runninghub.ai/zh-cn/post/2072999048396972032?inviteCode=rh-v1111
- Tutorial en YouTube: https://www.youtube.com/watch?v=-HtqU11ydTo
- Original en Bilibili: https://www.bilibili.com/video/BV1DT9zBbEZu
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-230-comfyui-workflows
- Civitai: eliminacion de subtitulos 0.5: https://civitai.com/models/3066076
- Civitai: dialogo de dos personas mejorado: https://civitai.com/models/3066078
- Civitai: dialogo guiado por audio: https://civitai.com/models/3066079
- Civitai: eliminacion de subtitulos 0.5 en bucle: https://civitai.com/models/3066081
- Archivos relacionados en Quark: https://pan.quark.cn/s/20c6f6f8d87b
