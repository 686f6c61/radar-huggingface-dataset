# AI-KSK/ksk-video-223-comfyui-workflows

## Resumen

AI-KSK/ksk-video-223-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI asociados al episodio "LTX 2.3 Distill 1.1 Quietly Lands" del creador AI-KSK. El repositorio empaqueta tres grafos JSON de ComfyUI pensados para ejecutar el modelo de generacion de video LTX 2.3 en su variante destilada 1.1, junto con las notas de comparacion de clonacion de voz que acompanan al video.

El contenido se centra en dos tareas: generacion de video a partir de multiples imagenes clave (primer y ultimo fotograma) y generacion de "digital humans" (avatares parlantes) con sincronizacion labial, empleando el acelerador VBVR y un LoRA de aceleracion. El propio autor lo describe como una actualizacion "drop-in" desde la version 1.0: basta con cambiar el loader y eliminar el LoRA de aceleracion.

Es relevante ahora porque documenta la migracion practica a LTX 2.3 destilado 1.1 dentro del ecosistema ComfyUI, un entorno muy extendido entre creadores que trabajan con difusion de video. El repositorio no contiene pesos de modelo (tamano de 0.0 GB), solo los archivos de grafo y documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows para LTX 2.3, no un modelo propio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una ruta alternativa mediante LoRA de aceleracion) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio contiene grafos JSON de ComfyUI; no incluye pesos) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo subyacente LTX 2.3 destilado 1.1; solo documenta su uso dentro de ComfyUI. Segun la model card, la version 1.1 se distribuye en forma completa con un tamano aproximado de 46 GB, y existe una ruta alternativa mediante LoRA para equipos con menos margen de memoria. La actualizacion desde 1.0 se plantea como sustitucion directa del loader y eliminacion del LoRA de aceleracion, manteniendo el componente VBVR.

Los tres grafos incluidos tienen 78 nodos (multi-imagen primer/ultimo fotograma), 71 nodos (digital human) y 15 nodos (entrada compacta de digital human). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de video a partir de multiples imagenes clave (primer y ultimo fotograma) mediante el grafo de 78 nodos.
- Generacion de digital humans con movimiento labial mejorado respecto a la version 1.0.
- Image-to-video con mayor estabilidad segun las notas del autor.
- Integracion con aceleracion VBVR y ruta alternativa mediante LoRA de aceleracion.
- Comparacion de clonacion de voz entre LongCat, OmniVoice y VoxCPM2 (documentada en el episodio, no ejecutada por el repositorio).
- Soporte de ejecucion en ComfyUI y en plataformas alojadas (RunningHub, ModelScope, Civitai).

## Casos de uso

- Produccion de avatares parlantes: el grafo de digital human (71 nodos) permite generar un personaje con sincronizacion labial a partir de una imagen y audio, aprovechando la mejora en el movimiento de boca de la version 1.1.
- Generacion de video con primer y ultimo fotograma: util para crear transiciones controladas entre dos imagenes clave en piezas de video cortas o animaciones.
- Prototipado rapido en ComfyUI: el grafo compacto de 15 nodos sirve como punto de entrada para probar el pipeline sin montar el grafo completo.
- Migracion desde LTX 2.3 1.0: el repositorio documenta el camino de un solo nodo para actualizar instalaciones existentes sin rehacer el flujo.
- Comparativa de clonacion de voz: las notas del episodio ayudan a elegir entre LongCat, OmniVoice y VoxCPM2 para un proyecto de doblaje o narracion sintetica.
- Despliegue en plataformas alojadas: los enlaces a RunningHub permiten ejecutar los grafos sin disponer de hardware local con 46 GB de margen.
- Reproduccion de tutoriales: util para quienes siguen el video de YouTube o Bilibili y quieren los JSON exactos empleados en la grabacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo completo LTX 2.3 destilado 1.1 ocupa aproximadamente 46 GB, lo que condiciona la VRAM necesaria para cargarlo.
- Existe una ruta alternativa mediante LoRA de aceleracion para equipos sin margen suficiente; no se detallan los requisitos exactos de esa ruta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; el tamano de 46 GB sugiere que no cabe en GPUs de consumo de gama alta sin cuantizacion o sin la ruta LoRA.
- Opciones de despliegue: ComfyUI como entorno principal; tambien plataformas alojadas (RunningHub, ModelScope, Civitai).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-223-comfyui-workflows | Repositorio de workflows ComfyUI para LTX 2.3 | no disponible | no disponible | other | Solo grafos JSON y documentacion; no incluye pesos |
| LTX 2.3 1.0 (referencia) | Modelo de video | no disponible | no disponible | no disponible | Version previa; requiere LoRA de aceleracion |
| LTX 2.3 1.1 (modelo subyacente) | Modelo de video destilado | no disponible | no disponible | no disponible | Tamano completo aproximado de 46 GB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es un paquete de workflows y documentacion, por lo que no puede evaluarse como modelo de forma aislada.
- El modelo 1.1 completo ocupa aproximadamente 46 GB, lo que limita su ejecucion en hardware de consumo.
- El autor reporta que el personaje se distorsiona ligeramente al final de un resultado de image-to-video en 1.1 y lo atribuye al azar, no al modelo; conviene validar resultados en produccion.
- La comparacion de clonacion de voz se basa en juicio auditivo subjetivo, sin metricas objetivas: LongCat gano en timbre y emocion, VoxCPM2 sono mas plano y OmniVoice solo se comparo en clonacion.
- El autor senala un punto donde la narracion del video y el JSON entregado no coinciden; hay que revisar los grafos antes de confiar en la descripcion hablada.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere consultar al autor.
- Idioma documentado: solo ingles.
- Los enlaces a RunningHub incluyen codigos de invitacion con posible beneficio de referido para el autor; la model card tambien incluye un enlace de afiliado a 88API.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-223-comfyui-workflows
- Video tutorial (YouTube): https://www.youtube.com/watch?v=fRRc0RnsoQo
- Video original (Bilibili): https://www.bilibili.com/video/BV17Td5BgETn
- Workflow digital human en RunningHub: https://www.runninghub.ai/post/2072999095406731264?inviteCode=rh-v1111
- Workflow multi-imagen primer/ultimo fotograma en RunningHub: https://www.runninghub.ai/post/2072999094286852096?inviteCode=rh-v1111
- Tercer workflow en RunningHub (image-to-video): https://www.runninghub.ai/post/2072999092667850752?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-223-comfyui-workflows
- Workflow digital human en Civitai: https://civitai.com/models/3066066
- Workflow multi-imagen en Civitai: https://civitai.com/models/3066067
- Recursos del creador (Quark): https://pan.quark.cn/s/20c6f6f8d87b
