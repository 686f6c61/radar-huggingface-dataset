# AI-KSK/ksk-video-278-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-278-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como parte del episodio 278 de su serie de videotutoriales. El repositorio contiene dos grafos JSON de 12 nodos cada uno que orquestan la generacion de imagenes con los modelos Ideogram 4 FAST e Ideogram 4 Instant, en sus variantes cuantizadas a INT8. El peso real del repositorio es de 0,0 GB: los pesos del modelo no se alojan aqui, solo la definicion de los grafos y las portadas de los episodios.

El interes tecnico del repositorio reside en la configuracion concreta que propone: ambos grafos usan el codificador de texto `qwen3vl_8b_fp8_scaled` con tipo `ideogram4`, el VAE `flux2-vae`, el sampler `euler` con ruido `normal`, CFG fijado a 1 y un latente `EmptySD3LatentImage` de 2048x880. La diferencia entre ambos grafos esta en el checkpoint de difusion y el numero de pasos: FAST emplea `Ideogram4-fast_int8-convrot-simple` con 20 pasos e Instant emplea `Ideogram4-instant_int8-convrot-simple` con 8 pasos.

Es relevante ahora porque documenta una via de inferencia de Ideogram 4 en precision INT8 dentro de ComfyUI, con un nodo constructor de prompts estructurado (`Ideogram4PromptBuilderKJ`) que sustituye a los nodos `CLIPTextEncode` vacios. Para desarrolladores que quieran reproducir el pipeline sin escribir el grafo a mano, estos JSON sirven como referencia de configuracion, aunque no constituyen un modelo entrenado ni publican pesos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows, no de pesos; los grafos apuntan a Ideogram 4 con codificador Qwen3-VL 8B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoints `Ideogram4-fast_int8-convrot-simple` e `Ideogram4-instant_int8-convrot-simple`); codificador de texto en FP8 escalado (`qwen3vl_8b_fp8_scaled`) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no aplica (el repositorio contiene JSON de workflows ComfyUI y portadas; no incluye safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no contiene arquitectura de red ni proceso de entrenamiento propios: es una coleccion de dos grafos de ComfyUI en formato JSON (`workflows/KJ结构化提示_FAST单模型.json` y `workflows/KJ结构化提示_Instant单模型.json`) mas un directorio `covers/` con portadas de episodio. Cada grafo tiene 12 nodos y define el pipeline de generacion texto-a-imagen apoyandose en componentes externos: el codificador de texto `qwen3vl_8b_fp8_scaled` con tipo `ideogram4`, el VAE `flux2-vae`, el sampler `euler` con programacion de ruido `normal`, CFG 1 y un latente inicial `EmptySD3LatentImage` de 2048x880.

La innovacion que documenta el repositorio es de configuracion, no de modelo: el uso del nodo `Ideogram4PromptBuilderKJ` como fuente del prompt (los nodos `CLIPTextEncode` quedan vacios) y la eleccion de checkpoints INT8 con convolucion rotada (`convrot-simple`) para reducir el coste de memoria. El grafo FAST ejecuta 20 pasos sobre el checkpoint `Ideogram4-fast_int8-convrot-simple`; el grafo Instant ejecuta 8 pasos sobre `Ideogram4-instant_int8-convrot-simple`. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) porque el autor no entrena ningun modelo en este repositorio.

## Capacidades

- Generacion de imagen texto-a-imagen mediante los checkpoints Ideogram 4 (FAST e Instant) en precision INT8, orquestados desde ComfyUI.
- Construccion de prompts estructurados a traves del nodo `Ideogram4PromptBuilderKJ`, que sustituye a la codificacion de texto manual.
- Dos regimenes de inferencia: calidad (FAST, 20 pasos) y velocidad (Instant, 8 pasos).
- Resolucion de latente por defecto de 2048x880, adecuada para composiciones panoramicas.
- Integracion con el ecosistema ComfyUI: los grafos son JSON importables y editables nodo a nodo.
- Soporte de idioma ingles unicamente segun la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Reproduccion de un pipeline Ideogram 4 en ComfyUI: importar el JSON FAST o Instant y disponer del grafo completo de 12 nodos sin montarlo manualmente, util para verificar configuraciones de sampler y CFG.
- Generacion de imagenes panoramicas 2048x880: el latente por defecto esta pensado para composiciones apaisadas, apropiado para banners, cabeceras web o ilustraciones de articulo.
- Prototipado rapido con Instant: 8 pasos y CFG 1 permiten iterar sobre prompts con coste bajo antes de pasar a FAST para el render final a 20 pasos.
- Base para experimentos de cuantizacion INT8: el repositorio sirve como punto de partida para medir el impacto de `convrot-simple` frente a pesos de mayor precision en la misma configuracion de grafo.
- Docencia y tutoriales de ComfyUI: los JSON son material de referencia para explicar la sustitucion de `CLIPTextEncode` por un constructor de prompts estructurado.
- Automatizacion de lotes de imagenes: al ser grafos exportables, pueden encolarse desde scripts que invoquen la API de ComfyUI para generar variaciones de un mismo prompt estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara valores de configuracion (20 pasos para FAST, 8 para Instant, CFG 1, latente 2048x880) y no aporta metricas de calidad, FID, CLIP score ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los checkpoints Ideogram 4 INT8 y del codificador Qwen3-VL 8B en FP8, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card. El uso de INT8 y FP8 sugiere GPUs con soporte de precision reducida, pero el autor no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. El tamano del codificador de texto (8B en FP8) y el latente 2048x880 condicionan la viabilidad en GPUs de gama consumer, pero no hay datos publicados.
- Opciones de despliegue: ComfyUI (formato nativo de los workflows); tambien se enlazan instancias alojadas en RunningHub para FAST e Instant.
- Latencia y throughput: no disponibles. Solo se conocen los pasos de muestreo (20 y 8) y el sampler `euler`/`normal`.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos propios ni metricas, por lo que no procede compararlo con modelos de generacion de imagen en terminos de parametros o rendimiento. Como referencia de categoria, los grafos invocan Ideogram 4 FAST e Instant, pero la informacion proporcionada no incluye especificaciones de esos modelos (parametros, contexto, licencia) que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es solo configuracion de ComfyUI. Cualquier uso requiere descargar por separado los checkpoints Ideogram 4 INT8, el codificador `qwen3vl_8b_fp8_scaled` y `flux2-vae`.
- La licencia es `other`, sin terminos explicitos en la model card; es imprescindible revisar las condiciones de los checkpoints Ideogram 4 antes de un uso comercial.
- Compromiso de precision INT8 declarado por el propio autor: la cuantizacion INT8 implica una perdida de calidad frente a pesos de mayor precision, sin que se cuantifique.
- CFG 1 elimina la etapa de prompt negativo, por lo que no es posible guiar la generacion con instrucciones negativas en estos grafos.
- Los valores de 20 y 8 pasos son los enviados por el autor y no necesariamente optimos para otros prompts o resoluciones.
- El latente por defecto es 2048x880; cambiarlo puede alterar el comportamiento esperado del pipeline.
- Idioma limitado a ingles segun la model card.
- Los enlaces a RunningHub incluyen un codigo de invitacion que puede beneficiar economicamente al autor, y la model card declara un enlace de afiliado a 88API; conviene tenerlo en cuenta al evaluar las recomendaciones.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni evaluaciones de seguridad del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-278-comfyui-workflows
- Tutorial en YouTube: https://youtu.be/g7HXab6m4Ys
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1BJNd6vE27/
- Workflow FAST en RunningHub: https://www.runninghub.ai/post/2078111827801100289?inviteCode=rh-v1111
- Workflow Instant en RunningHub: https://www.runninghub.ai/post/2078109820451917826?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-278-comfyui-workflows
- Civitai FAST (episodio 278): https://civitai.com/models/3051744
- Civitai Instant (episodio 278): https://civitai.com/models/3051746
- Plataforma 88API (enlace de afiliado declarado): https://88api.ai/sign-up?aff=usx3
