# AI-KSK/ksk-video-191-comfyui-workflows

## Resumen

AI-KSK/ksk-video-191-comfyui-workflows no es un modelo de IA en el sentido estricto, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como material complementario del episodio 191 del canal AI-KSK. El contenido son ficheros JSON que describen grafos de nodos para ComfyUI, la interfaz de nodos para modelos de difusion, y que hacen referencia a modelos externos que deben existir en el entorno del usuario para poder ejecutarse.

El repositorio cubre tres areas tematicas: intercambio de caras ("2511面部交换", con variantes de ejemplo y de repintado con pegado de vuelta), ampliacion de imagen de alta resolucion con el modelo Klein9B, y un pipeline de segmentacion, traduccion y sintesis de voz (TTS) con manifiestos y segmentos para japones, coreano, portugues y espanol. Los ficheros de segmentacion y TTS sugieren un flujo de doblaje o localizacion de video basado en subtitulos SRT.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB y no declara licencia, idiomas ni pipeline. Se trata de material didactico, no de un producto empaquetado, y el propio autor lo etiqueta como "tutorial workflows, not packaged products". Creado el 2026-11-15 y actualizado el 2026-12-10, su interes es practico para quien siga el tutorial, no como artefacto de modelo evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; son grafos JSON de ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los workflows incluyen variantes de segmentos en japones, coreano, portugues y espanol) |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros .json de workflow, no pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene pesos ni un modelo entrenado: contiene 23 ficheros JSON que son exportaciones de grafos de ComfyUI. Cada fichero describe nodos, conexiones y parametros que ComfyUI interpreta para orquestar modelos de difusion y utilidades auxiliares. Los modelos referenciados por los workflows (por ejemplo, el modelo de ampliacion Klein9B o el modelo de intercambio facial "2511") no se distribuyen en este repo y deben estar instalados en el entorno del usuario.

No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de arquitectura, porque no hay modelo. La unica "arquitectura" relevante es la topologia del grafo definida en cada JSON: un workflow de intercambio facial, un workflow de ampliacion de imagen y varios workflows de fusion de segmentos y manifiestos para el pipeline de traduccion y TTS.

## Capacidades

- Ejecucion de workflows de ComfyUI para intercambio facial, con una variante de ejemplo y otra de repintado con pegado de vuelta ("重绘贴回").
- Ampliacion de imagen de alta resolucion mediante el workflow Klein9B, orientado a mejorar detalle sin alterar caras ni descomponer la composicion, segun la descripcion del autor.
- Fusion de segmentos de video o audio a partir de manifiestos, con variantes por idioma (japones, coreano, portugues, espanol).
- Generacion de manifiestos de segmentos y ficheros de segmentos pendientes de TTS por idioma.
- Origen de segmentos a partir de subtitulos SRT ordenados y ficheros de segmentos traducidos.
- No incluye tool calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Intercambio facial en produccion audiovisual: cargar el workflow "2511面部交换（示例）" en ComfyUI y sustituir la cara de un sujeto en un clip, usando la variante de repintado con pegado de vuelta cuando se requiera preservar el resto de la imagen original.
- Ampliacion de imagenes para impresion o publicacion: usar Klein9B图片放大 para reescalar una imagen aumentando detalle sin reordenar la composicion, adecuado para material grafico que no debe recomponerse.
- Doblaje o localizacion de video a varios idiomas: encadenar los manifiestos de segmentos (japones, coreano, portugues, espanol) con los ficheros de segmentos pendientes de TTS para generar pistas de voz por idioma.
- Sincronizacion de subtitulos y segmentos: partir de source_segments_from_srt_sorted.json para ordenar segmentos derivados de un SRT y alimentar el pipeline de traduccion.
- Traduccion y fusion de segmentos traducidos: usar translated_segments.json y merge_segments.json para reconstruir el video o audio con los segmentos traducidos en el orden correcto.
- Reproduccion de tutoriales: seguir el episodio 191 en YouTube o Bilibili y cargar los JSON como punto de partida para aprender a montar grafos de ComfyUI para estas tareas.
- Reutilizacion como plantilla: adaptar los grafos a modelos propios instalados en el entorno, ya que los workflows referencian modelos externos que deben existir localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica en terminos de VRAM del repositorio: los JSON no consumen VRAM por si mismos.
- El consumo dependera de los modelos referenciados por cada workflow (intercambio facial, ampliacion Klein9B, TTS) y de su cuantizacion, datos no disponibles en la informacion proporcionada.
- Se requiere una instalacion funcional de ComfyUI con los modelos referenciados presentes en el entorno, segun las notas del autor.
- GPU recomendadas: no disponible.
- Opciones de despliegue: ComfyUI (interfaz de nodos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la misma categoria porque el repositorio no es un modelo, sino una coleccion de workflows de ComfyUI para un episodio concreto de un canal.

## Limitaciones y advertencias

- No es un modelo: no se puede evaluar con benchmarks, no tiene pesos, no tiene licencia declarada y no debe tratarse como artefacto de inferencia.
- Los workflows referencian modelos que deben existir en el entorno; sin ellos los grafos no se ejecutan.
- El propio autor indica que son workflows de tutorial, no productos empaquetados.
- El README incluye enlaces de afiliado (RunningHub con codigo de invitacion y la plataforma 88API) y el autor declara que puede recibir comision; conviene tenerlo en cuenta al seguirlos.
- El autor declara no estar afiliado a los autores de los modelos ni a RunningHub.
- Hay ficheros duplicados en el listado (translated_segments.json aparece cinco veces), lo que puede generar ambiguedad al descargar.
- Sin licencia declarada, el uso comercial y la redistribucion de los JSON quedan en un limbo legal; hay que contactar con el autor antes de reutilizarlos en produccion.
- Los flujos de intercambio facial pueden tener implicaciones de consentimiento y derechos de imagen; su uso en personas reales requiere autorizacion.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto o idioma porque no hay modelo subyacente descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-191-comfyui-workflows
- Tutorial en YouTube: https://youtu.be/9l_xjeI881w
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1DpADznEo2/
- RunningHub (post 1, con codigo de invitacion): https://www.runninghub.ai/post/2072999225673424896?inviteCode=rh-v1111
- RunningHub (post 2, con codigo de invitacion): https://www.runninghub.ai/post/2027381547103424514/?inviteCode=rh-v1111
- RunningHub (post 3, con codigo de invitacion): https://www.runninghub.ai/post/2072999224364802048?inviteCode=rh-v1111
- Civitai, workflow Klein9B图片放大: https://civitai.com/models/3066029
- Civitai, workflow 2511面部交换（示例）: https://civitai.com/models/3066030
- Civitai, workflow 2511面部交换（重绘贴回）: https://civitai.com/models/3066031
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-191-comfyui-workflows
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
