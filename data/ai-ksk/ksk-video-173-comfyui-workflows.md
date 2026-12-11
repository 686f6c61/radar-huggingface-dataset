# AI-KSK/ksk-video-173-comfyui-workflows

## Resumen

El repositorio AI-KSK/ksk-video-173-comfyui-workflows no es un modelo de pesos en sentido estricto, sino un paquete de material didactico publicado por el usuario AI-KSK en Hugging Face. Contiene el README de un tutorial en ingles sobre el uso de un Adapter LoRA para LTX-2 en tareas de image-to-video, orientado a flujos de trabajo de ComfyUI. El repositorio declara un tamano de 0.0 GB y no incluye JSON de workflows, pesos ni portadas; el grafo se distribuye a traves de la pagina del episodio y de RunningHub.

El objetivo declarado del tutorial es resolver un fallo conocido de LTX-2 image-to-video: cuando el movimiento descrito en el prompt es debil, el modelo genera clips practicamente estaticos. El Adapter LoRA presentado busca corregir ese comportamiento y mejorar la consistencia, la coherencia del movimiento y la generalizacion, con dos grafos a 60 fps y 1080p (uno de calidad completa y otro destilado). La model card incluye una tabla de parametros extraida del JSON de los workflows, con nombres de ficheros de UNET, CLIP, VAE y LoRA, asi como tamanos latentes y pasos de muestreo.

Por su naturaleza, esta ficha describe el contenido del repositorio y las especificaciones que el autor hace publicas sobre el pipeline LTX-2 y sus LoRAs asociadas. No se trata de un modelo entrenado por AI-KSK ni de un checkpoint distribuido en este repositorio, por lo que muchos campos tecnicos (parametros totales del modelo base, licencia exacta, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un tutorial y tabla de parametros; el modelo base referenciado es LTX-2, familia de generacion de video) |
| Parametros totales | no disponible (el nombre de fichero del UNET sugiere "19b" para el modelo base LTX-2, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un pipeline image-to-video; el clip de referencia es de 97 frames) |
| Tipos de cuantizacion | fp8 (ficheros `ltx-2-19b-dev-fp8_transformer_only.safetensors` y `gemma_3_12B_it_fp8_e4m3fn.safetensors`); bf16 en VAE, embeddings y LoRAs |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (referenciados en la tabla de parametros; el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo propio. El material describe un pipeline de image-to-video sobre LTX-2 en ComfyUI, con dos grafos de 54 nodos cada uno. El grafo de calidad (no destilado) carga el UNET `ltx-2-19b-dev-fp8_transformer_only.safetensors`, un doble CLIP compuesto por `gemma_3_12B_it_fp8_e4m3fn.safetensors` y `ltx-2-19b-embeddings_connector_bf16.safetensors`, y el VAE `LTX2_video_vae_bf16.safetensors`. Emplea un latente de 768x512 con 97 frames y batch 1, 25 pasos de muestreo y una pasada de upscale 2x con un modelo acelerado. Aplica dos LoRAs: `ltx-2-19b-distilled-lora_resized_dynamic_fro09_avg_rank_175_bf16.safetensors` a escala 0.6 y `LTX-2-Image2Vid-Adapter.safetensors` a escala 1.

El grafo destilado (etiquetado V6.2) usa el UNET `ltx2-phr00tmerge-nsfw-v62.safetensors`, el mismo doble CLIP y VAE, un BasicScheduler con 8 pasos, scheduler simple y denoise 1, y el mismo latente de 768x512 con 97 frames. En este caso el adapter ya esta fusionado y el slot de LoRA debe quedar vacio. El autor no detalla la composicion del dataset de entrenamiento del Adapter LoRA ni si hubo RLHF o DPO; la model card solo indica cualitativamente que el adapter corrige la generacion de clips casi estaticos y mejora la consistencia y la coherencia del movimiento.

## Capacidades

- Generacion de video a partir de una imagen de referencia (image-to-video) mediante LTX-2 en ComfyUI.
- Salida a 60 fps y 1080p segun la configuracion del autor (latente 768x512 con upscale 2x).
- Dos modos de ejecucion: grafo de calidad (25 pasos, no destilado) y grafo de coste reducido (8 pasos, destilado).
- Control mediante prompt positivo y negativo; en el grafo destilado con CFG 1 el prompt negativo queda desactivado salvo que se cablee el nodo negativo de LTX-2.
- Mejora declarada de consistencia y coherencia del movimiento gracias al Adapter LoRA.
- Capacidad de generar clips de varios segundos (el ejemplo citado es de 10 segundos con dos personas).
- Soporte de upscale 2x con modelo acelerado en el grafo de calidad.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni razonamiento multi-paso; el alcance es generacion de video.

## Casos de uso

- Prototipado rapido de video a partir de una sola imagen: un disenador puede cargar una ilustracion o foto y generar un clip de 97 frames a 60 fps en ComfyUI para validar una idea antes de producir.
- Iteracion de prompts en preproduccion: el grafo destilado de 8 pasos permite probar variaciones de prompt positivo y negativo con bajo coste computacional antes de lanzar el grafo de calidad.
- Generacion de clips para redes sociales: la salida a 1080p y 60 fps encaja en formatos verticales u horizontales de corta duracion, con el upscale 2x del grafo de calidad para mayor nitidez.
- Animacion de arte conceptual: el Adapter LoRA mitiga el problema de clips estaticos cuando el prompt describe movimiento moderado, util para animar bocetos o keyframes.
- Creacion de material para videojuegos o motion graphics: clips cortos de 10 segundos con dos personajes pueden servir como referencias de animacion o transiciones.
- Evaluacion comparativa de grafos en un equipo tecnico: los dos workflows permiten medir el compromiso entre calidad (25 pasos) y coste (8 pasos) sobre el mismo modelo base y el mismo latente.
- Docencia y formacion en pipelines de video generativo: el repositorio incluye tutorial en video y tabla de parametros, util para explicar el cableado de UNET, CLIP, VAE y LoRAs en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la mejora de consistencia se describe de forma cualitativa y que el ejemplo de 10 segundos con dos personas es una sola muestra, no un conjunto de benchmark. Tampoco se ofrecen metricas de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El uso de fp8 en el transformer y en el CLIP, junto con un latente de 768x512 y 97 frames, sugiere requisitos altos, pero no se aportan cifras.
- GPU recomendadas: no disponibles. El autor no especifica modelos de GPU; solo afirma que 60 fps a 1080p es lo que el ejecuto, no un techo garantizado en tarjetas menores.
- Compatibilidad con GPU de consumo: no confirmada. La afirmacion del autor sobre "tarjetas menores" implica que el flujo puede ejecutarse en hardware inferior, pero sin datos concretos.
- Opciones de despliegue: ComfyUI como entorno principal, con workflows en formato JSON distribuidos fuera del repositorio (pagina del episodio y RunningHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles. Solo se conocen los pasos de muestreo (25 en calidad, 8 en destilado) y la resolucion latente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos o pipelines de image-to-video, ni datos de rendimiento que permitan establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni JSON de workflows; solo el README del tutorial y la tabla de parametros. El grafo real se obtiene a traves de la pagina del episodio o de RunningHub.
- En el grafo destilado, CFG 1 implica que el prompt negativo esta desactivado salvo que se cablee el nodo negativo de LTX-2; es un detalle del grafo facil de pasar por alto.
- El autor advierte que la build destilada es capaz de generar contenido sin censura, lo que traslada la responsabilidad al usuario.
- La mejora de consistencia se describe cualitativamente; no hay metrica numerica ni conjunto de evaluacion.
- El ejemplo de 10 segundos con dos personas es una unica muestra, no un benchmark.
- Los enlaces de RunningHub del README llevan codigo de invitacion del autor, y el README incluye enlaces de afiliado a 88API; conviene tenerlo en cuenta al evaluar la independencia del material.
- La licencia "other" no concreta condiciones de uso comercial; es necesario consultar los terminos del modelo base LTX-2 y de los LoRAs referenciados antes de un uso en produccion.
- El idioma declarado es unicamente ingles, tanto para el tutorial como para los prompts del pipeline.
- No se documentan sesgos conocidos ni tasas de alucinacion; en generacion de video el riesgo principal es la inconsistencia temporal y la deriva respecto al prompt, no la alucinacion textual.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-173-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=VYBoOk7pCJA
- Video original en Bilibili: https://www.bilibili.com/video/BV1wiFzzwEoR
- RunningHub, grafo no destilado: https://www.runninghub.ai/post/2072999259391434752?inviteCode=rh-v1111
- RunningHub, grafo destilado: https://www.runninghub.ai/post/2072999260045746176?inviteCode=rh-v1111
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-173-comfyui-workflows
- Civitai, workflow no destilado: https://civitai.com/models/3066137
- Civitai, workflow destilado: https://civitai.com/models/3066138
- Coleccion general del autor en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
