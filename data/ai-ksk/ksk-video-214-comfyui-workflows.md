# AI-KSK/ksk-video-214-comfyui-workflows

## Resumen

AI-KSK/ksk-video-214-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 214 de la serie AI-KSK. Contiene un unico archivo JSON con 37 nodos que orquesta un pipeline de generacion de video a partir de imagen (image-to-video) sobre el stack LTX-2, un modelo de video de 19B-22B parametros acompanado de un codificador de texto Gemma-3 de 12B.

El valor del repositorio reside en la configuracion concreta: la disposicion de nodos, los ajustes de LoRA, las rutas de renderizado en tres etapas y las optimizaciones de memoria VRAM que el autor documenta como ejecutadas realmente. No redistribuye pesos de modelos ni entrena nada; los grafos referencian archivos de terceros por nombre exacto de fichero.

Es relevante para desarrolladores que trabajan con generacion de video local en ComfyUI porque ofrece una receta reproducible (con sus fallos documentados) para encadenar LTX-2.3 con LoRAs de destilacion y un upscaler espacial, un escenario donde la mayoria de la documentacion disponible es escasa o esta dispersa en videos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI); los grafos usan LTX-2 (stack de video) + Gemma-3 como codificador de texto |
| Parametros totales | No disponible (el repositorio no contiene pesos; los modelos referenciados son LTX-2.3 22B y Gemma-3 12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los pesos de terceros referenciados) |
| Idiomas soportados | Ingles y chino (segun tags y model card) |
| Licencia | Apache-2.0 (solo para los grafos y notas del repositorio; los pesos referenciados tienen sus propias licencias) |
| Formato de pesos | No aplica al repositorio; los modelos referenciados son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura de red neuronal. Lo que contiene es un grafo de ComfyUI de 37 nodos que cablea un pipeline de generacion de video image-to-video sobre LTX-2, descrito en la model card como "LTX-2 19B video stack with a Gemma-3 text encoder". La composicion de nodos del grafo analizado es: `CLIPTextEncode` x8, `LoraLoaderModelOnly` x5, `LoadImage` x4, `image_scale_pixel_v2` x4, `CheckpointLoaderSimple` x4 y `SaveVideo` x4.

Los cinco nodos `LoraLoaderModelOnly` permiten intercambiar adaptadores LoRA sin recablear el grafo, y el grafo incluye rutas de renderizado en tres etapas con un upscaler espacial x2 (`ltx-2.3-spatial-upscaler-x2-1.0.safetensors`). Los archivos de modelo referenciados por nombre exacto son `LTX2.3_Reasoning_V1.safetensors`, `gemma_3_12B_it.safetensors`, `ltx-2.3-22b-dev.safetensors`, `ltx-2.3-22b-distilled-lora-384.safetensors`, `ltx-2.3-22b-distilled.safetensors` y `ltx-2.3-spatial-upscaler-x2-1.0.safetensors`. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas del propio repositorio mas alla del cableado y los ajustes.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) mediante grafos ComfyUI sobre LTX-2.
- Renderizado en tres etapas con upscaling espacial x2 integrado en el grafo.
- Carga y combinacion de adaptadores LoRA (5 nodos `LoraLoaderModelOnly`) para ajustar estilo o comportamiento sin recablear.
- Codificacion de prompts de texto en ingles y chino mediante el codificador Gemma-3 12B.
- Optimizacion de memoria VRAM documentada en el nombre del grafo ("显存优化").
- Ejecucion reproducible: el grafo se conserva tal como se exporto, con la disposicion original de nodos.

## Casos de uso

- Prototipado de pipelines image-to-video en local: el grafo sirve como punto de partida para quien quiera montar un pipeline LTX-2.3 en ComfyUI sin construir los 37 nodos desde cero, aprovechando la configuracion de LoRAs y upscaler ya cableada.
- Evaluacion comparativa de LoRAs de video: los cinco nodos `LoraLoaderModelOnly` permiten sustituir adaptadores (por ejemplo, el LoRA de destilacion `ltx-2.3-22b-distilled-lora-384.safetensors`) y medir su efecto sobre estabilidad y fidelidad al prompt sin tocar el resto del grafo.
- Generacion de video con restricciones de VRAM: el grafo incluye ajustes de optimizacion de memoria, util en equipos consumer donde un pipeline LTX-2.3 22B completo no cabe sin offload o reduccion de resolucion.
- Reproduccion de un caso documentado: el autor publica el recorrido en video (Bilibili y YouTube) y copias ejecutables en RunningHub, lo que permite reproducir exactamente el run registrado fijando la semilla.
- Base para integraciones en produccion de video corto: al ser un JSON de ComfyUI, puede invocarse desde la API de ComfyUI en un pipeline automatizado de generacion de clips a partir de imagenes y prompts.
- Estudio de fallos y depuracion: la model card documenta explicitamente los modos de fallo (nombres de fichero renombrados, apilamiento de LoRAs, dependencia de version de ComfyUI), lo que lo convierte en material util para diagnosticar grafos que no cargan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el grafo incluye optimizacion de memoria ("显存优化") y referencia modelos de 22B (LTX-2.3) mas un codificador de 12B (Gemma-3), lo que en la practica exige offload o cuantizacion para caber en GPU consumer.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; la presencia de ajustes de optimizacion de VRAM sugiere que el autor lo ejecuto en hardware con memoria limitada, pero no se especifica cual.
- Opciones de despliegue: ComfyUI (requisito principal), con copias ejecutables en RunningHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un workflow de video).
- Latencia y throughput: no disponibles; la model card declina dar cifras sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de workflows de ComfyUI, no un modelo con alternativas directas comparables en parametros o benchmarks. Como referencia del stack subyacente, los grafos usan LTX-2.3 (22B) con Gemma-3 12B como codificador de texto, pero no se aportan datos comparativos con otros stacks de video.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la recomendacion del autor es cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados (LTX-2.3, Gemma-3) son de terceros y estan sujetos a sus propios terminos, que deben revisarse antes de uso comercial.
- La licencia Apache-2.0 cubre solo los grafos y notas de AI-KSK, no los modelos de terceros.
- No se publican benchmarks de rendimiento ni requisitos de hardware medidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que valide su funcionamiento.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no afecta al contenido tecnico pero conviene tenerlo en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-214-comfyui-workflows
- Recorrido en Bilibili (chino): https://www.bilibili.com/video/BV1UE9uBzE8q/
- Recorrido en YouTube: https://www.youtube.com/watch?v=iWTpF6XOcWk
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2039686946766721026?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999160150007808?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/211fdd2355a7
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-214-comfyui-workflows
- Espejo en Civitai: https://civitai.com/models/3066060
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
