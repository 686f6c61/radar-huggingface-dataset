# AI-KSK/ksk-video-235-comfyui-workflows

## Resumen
AI-KSK/ksk-video-235-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como complemento del episodio 235 del canal AI-KSK. Contiene tres grafos JSON: un flujo de realismo basado en UltraReal (un fine-tune de Anima Preview 1 orientado a convertir personajes de anime en fotografias), un flujo Turbo de 8 pasos a 512x512 y un grafo comparativo de 83 nodos entre Flux2 Klein, Qwen-Image-Edit-2509 y Qwen-Image-Edit-2511 con sus aceleradores.

El interes del repositorio es practico: documenta con detalle los checkpoints, LoRAs, strengths y samplers empleados en cada grafo, e incorpora grupos de reparacion de cara, manos y pies mediante SAM y GroundingDino. Sirve como referencia reproducible para quien quiera montar un pipeline de anime-to-real en ComfyUI sin tener que reconstruir la cadena de nodos desde cero.

El repositorio no incluye pesos (tamano de 0.0 GB) y no aporta informacion sobre arquitectura, parametros o contexto de los modelos subyacentes. Los modelos que ejecutan los flujos (Anima Preview 1, UltraReal, Flux2 Klein, Qwen-Image-Edit) se distribuyen por separado y sus especificaciones no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows de ComfyUI, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | other |
| Formato de pesos | JSON de grafos ComfyUI (no contiene pesos; los checkpoints y LoRAs se referencian por nombre) |

## Arquitectura y entrenamiento
El repositorio no entrena ni publica ningun modelo. Su contenido son tres grafos de ComfyUI en JSON: un flujo UltraReal de 38 nodos con grupos de reparacion facial, de manos y de pies basados en SAM y GroundingDino; un flujo Turbo de 8 pasos de 18 nodos a 512x512 con el LoRA a strength 1.0; y un grafo comparativo de 83 nodos que enfrenta Flux2 Klein, Qwen-Image-Edit-2509 y Qwen-Image-Edit-2511 junto con sus aceleradores respectivos.

El modelo que da nombre al flujo principal, UltraReal, es descrito por el autor como un fine-tune de Anima Preview 1 con sesgo hacia el realismo, cuyo objetivo es renderizar personajes de anime como fotografias. No se detallan en la informacion disponible ni la arquitectura de Anima Preview 1, ni el volumen de datos de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta la innovacion tecnica del LoRA Turbo de 8 pasos mas alla de su uso como acelerador.

## Capacidades
- Generacion de imagen texto-a-imagen (pipeline declarado: text-to-image).
- Conversion anime-to-real: transformacion de personajes de anime en imagenes de aspecto fotografico mediante el fine-tune UltraReal.
- Reparacion de regiones anatomicas concretas (cara, manos, pies) mediante segmentacion con SAM y deteccion con GroundingDino.
- Generacion acelerada en 8 pasos con el LoRA Turbo a 512x512.
- Edicion de imagen y comparacion multi-modelo con Flux2 Klein, Qwen-Image-Edit-2509 y Qwen-Image-Edit-2511.
- Integracion en ComfyUI como grafos importables y ejecutables.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio.

## Casos de uso
- Prototipado de pipelines anime-to-real: importar el grafo UltraReal de 38 nodos en ComfyUI para obtener una cadena funcional de conversion de personajes de anime a fotografia sin disenar los nodos manualmente.
- Reparacion automatizada de caras y manos: reutilizar los grupos SAM y GroundingDino del flujo para corregir las deformaciones tipicas de los modelos de difusion en rostros y extremidades, un problema recurrente en produccion.
- Generacion rapida de bocetos: emplear el grafo Turbo de 8 pasos a 512x512 para iterar conceptos a bajo coste computacional antes de lanzar una generacion de mayor calidad.
- Evaluacion comparativa de modelos de edicion: usar el grafo de 83 nodos para contrastar Flux2 Klein, Qwen-Image-Edit-2509 y Qwen-Image-Edit-2511 con sus aceleradores sobre un mismo conjunto de imagenes de entrada.
- Documentacion y formacion: el repositorio explicita checkpoints, strengths y samplers de cada grafo, lo que lo hace util como material didactico sobre construccion de flujos en ComfyUI.
- Base para automatizacion por lotes: los JSON pueden adaptarse para procesar carpetas de imagenes en un pipeline de conversion anime-to-real con reparacion incluida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas cuantitativas (FID, CLIP score, SSIM ni comparativas numericas) de los flujos ni de los modelos que ejecutan.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Depende enteramente de los modelos referenciados (Anima Preview 1, UltraReal, Flux2 Klein, Qwen-Image-Edit), cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el grafo Turbo opera a 512x512, lo que sugiere un coste menor, pero no se confirma.
- Opciones de despliegue: ComfyUI como entorno principal; los flujos tambien estan publicados en RunningHub como workflows alojados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Modelos incluidos | Licencia | Pesos incluidos |
|---|---|---|---|---|
| AI-KSK/ksk-video-235-comfyui-workflows | Workflows ComfyUI (JSON) | UltraReal, Anima Preview 1, Flux2 Klein, Qwen-Image-Edit-2509/2511 | other | No |
| AI-KSK/ksk-video-235-comfyui-workflows (mirror ModelScope) | Workflows ComfyUI (JSON) | Los mismos | other | No |
| Workflows individuales en Civitai (Anima 8 pasos, UltraReal, comparativa) | Workflows ComfyUI | Los mismos, por separado | no disponible | No |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos subyacentes para establecer una comparativa tecnica con alternativas de la misma categoria.

## Limitaciones y advertencias
- El repositorio no contiene pesos: es unicamente una coleccion de grafos JSON que referencian checkpoints y LoRAs alojados en otros lugares. Sin esos archivos los flujos no se ejecutan.
- El autor senala que el fine-tune UltraReal vio demasiados datos faciales no asiaticos durante el entrenamiento, por lo que los rostros asiaticos salen peor resueltos. Es un sesgo de datos documentado explicitamente.
- La generacion en 8 pasos sacrifica adherencia al prompt y detalle fino; el propio autor describe los resultados como inacabados aunque consistentes en estilo.
- Anima Preview 1 sigue produciendo roturas en las imagenes, motivo por el cual el flujo oficial incorpora grupos de reparacion.
- La licencia "other" no especifica condiciones de uso comercial; debe consultarse antes de emplear los flujos o los modelos referenciados en produccion.
- El repositorio incluye enlaces de afiliado y de invitacion (88API, RunningHub) que pueden generar beneficio al autor; conviene tenerlo en cuenta al evaluar las recomendaciones.
- Idioma documentado: solo ingles.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-235-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-235-comfyui-workflows
- Workflow UltraReal en RunningHub: https://www.runninghub.ai/post/2072999012468563968?inviteCode=rh-v1111
- Workflow 8 pasos en RunningHub: https://www.runninghub.ai/post/2072999014297280512?inviteCode=rh-v1111
- Workflow comparativo en RunningHub: https://www.runninghub.ai/post/2072999013601026048?inviteCode=rh-v1111
- Civitai, Anima 8 pasos: https://civitai.com/models/3066090
- Civitai, Anima UltraReal: https://civitai.com/models/3066091
- Civitai, comparativa anime-to-real: https://civitai.com/models/3066092
- Video en YouTube: https://www.youtube.com/watch?v=23YfGpuLgLI
- Video original en Bilibili: https://www.bilibili.com/video/BV1d8dPBCErN/
- Recursos del creador en Quark: https://pan.quark.cn/s/f2b25509534c
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
