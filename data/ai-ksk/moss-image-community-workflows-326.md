# AI-KSK/moss-image-community-workflows-326

## Resumen

AI-KSK/moss-image-community-workflows-326 no es un modelo de IA en sentido estricto, sino una coleccion de seis grafos de ComfyUI (82 nodos en total) orientados a la generacion de imagen texto-a-imagen con modelos de la familia MOSS-Image y FLUX. El repositorio lo publica el usuario AI-KSK como parte de su serie de episodios tecnicos y recoge el cableado, los ajustes y las notas de lo que fallo en cada ejecucion real.

El paquete incluye seis archivos JSON de workflow, seis imagenes de portada obtenidas de ejecuciones registradas y referencias por nombre de archivo a once pesos de terceros (LoRA, VAE, UNet cuantizados int8 convrot, claves de texto tipo Qwen3.5 9B BF16). El autor no entrena ni redistribuye los pesos: el valor anadido es la configuracion de nodos, los emparejamientos HIGH/LOW y la documentacion de los errores tipicos.

Es relevante ahora porque la familia MOSS-Image, junto con los adaptadores comunitarios y los LoRA de paso reducido (8-step DMD2, SFT 4-step), esta emergiendo como alternativa practica a FLUX en flujos de difusion con ComfyUI. El repositorio dado a conocer aqui tiene 0 descargas y 1 like, un indice temprano de adopcion. El tamano del repositorio es de 0.0 GB, coherente con que solo contiene JSON e imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: coleccion de grafos de ComfyUI sobre modelos de difusion de la familia MOSS-Image / FLUX |
| Parametros totales | No disponible (los pesos referenciados son de terceros y no se redistribuyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a pesos en int8 convrot (`kromoss_int8_convrot`, `moss_image_base_int8_convrot`, `moss_image_sft_int8_convrot`) y bf16 (`qwen3.5_9b_bf16`, `moss_image_sft_lora_rank_256_bf16`) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card); no se documentan otros |
| Licencia | Grafos y notas: Apache-2.0. Los pesos referenciados se rigen por sus terminos propios |
| Formato de pesos | safetensors (todos los archivos listados) |

## Arquitectura y entrenamiento

Los grafos no implementan una arquitectura propia: orquestan modelos de difusion de terceros. El README indica que los grafos se construyen sobre **FLUX** (familia de modelos de imagen), con referencias en los ficheros a pesos de **MOSS-Image** (`moss_image_base`, `moss_image_sft`, `moss_image_charref`), un VAE (`flux2-vae.safetensors`), un encoder de texto (`qwen3.5_9b_bf16.safetensors`) y varios LoRA (`8-steps-dmd2-lora`, `MOSS-Image-Beauty-LoRA-ComfyUI`, `moss_hires_lora_test_v0.4`, `moss_image_sft_lora_rank_256_bf16`, `moss_image_charref_v2`, `moss_image_sft_4step_v2.0`). El README aclara que los grafos se apoyan en FLUX, mientras que las referencias de pesos apuntan a la familia MOSS-Image, lo que sugiere una mezcla entre nodos y adaptadores de ambos ecosistemas.

La composicion de nodos de los grafos parseados es: `CLIPTextEncode` x11, `UNETLoader` x8, `KSampler` x8, `VAEDecode` x8, `SaveImage` x8 y `LoraLoaderModelOnly` x7. Siete de esos nodos son cargadores de LoRA, lo que permite intercambiar adaptadores sin recablear el grafo. No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas propias del autor; todas esas caracteristicas pertenecen a los modelos de terceros referenciados.

## Capacidades

- Generacion de imagen texto-a-imagen (pipeline declarado: `text-to-image`).
- Flujos especializados en personaje/ referencia de personaje (`01_MOSS_CharRef_角色参考生图.json`, 15 nodos).
- Flujos de alta resolucion QHD/MAX ULTRA (`02_MOSS_MAX_ULTRA_QHD_QHD高清生图.json`, 11 nodos).
- Flujos de experimentacion de estilo con SFT (`04_MOSS_SFT_Style_Lab_SFT风格实验.json`, 11 nodos).
- Flujos de retrato/estetica (`05_MOSS_Beauty_人像美感创作.json`, 12 nodos).
- Flujos de generacion en 8 pasos con DMD2 y Kromoss (`06_MOSS_Kromoss_8Step_8步文生图.json`, 11 nodos).
- Flujos de seleccion de pasos (50 / 8 / 4 pasos) en un mismo grafo (`07_MOSS_StepLab_50_8_4_50·8·4步三档生图.json`, 22 nodos).
- Carga intercambiable de LoRA mediante `LoraLoaderModelOnly` sin recablear.
- Registro de configuracion (HIGHLOW, seeds y pasos) para reproducir ejecuciones.

No se documentan tool calling, agentes, vision, audio ni razonamiento multilingue; el modelo subyacente es texto-a-imagen y las capacidades son las propias de los pesos de terceros citados.

## Casos de uso

- Generacion de retratos estilizados: el grafo `05_MOSS_Beauty_人像美感创作.json` encadena `CLIPTextEncode` -> `UNETLoader` -> `LoraLoaderModelOnly` -> `KSampler` -> `VAEDecode` -> `SaveImage`; es adecuado para marcas y agencias que necesitan mantener una estetica coherente sin reescribir el grafo.
- Referencia de personaje: `01_MOSS_CharRef_角色参考生图.json` (15 nodos) usa `moss_image_charref_v2.safetensors` para fijar identidad de un personaje entre generaciones, util en prototipado de videojuegos o cortos.
- Renderizado a resolucion QHD: el grafo MAX ULTRA (11 nodos) permite generar imagenes de alta resolucion con `moss_hires_lora_test_v0.4.safetensors`, apropiado para fondos de escritorio, carteles o generacion previa a impresion.
- Iteracion rapida en 8 pasos: el grafo `06_MOSS_Kromoss_8Step_8步文生图.json` combina `8-steps-dmd2-lora` con `kromoss_int8_convrot`, util para Previews economicos antes de renders finales de 50 pasos.
- Laboratorio de estilos: `04_MOSS_SFT_Style_Lab_SFT风格实验.json` permite probar variantes SFT con `moss_image_sft_lora_rank_256_bf16` y `moss_image_sft_int8_convrot` en una sola sesion, escenario para estudios de direccion artistica.
- Comparativa de estrategias de paso: `07_MOSS_StepLab_50_8_4_50·8·4步三档生图.json` (22 nodos) permite comparar 50, 8 y 4 pasos sobre la misma seed, util para equipos que ajustan coste latencia-calidad en produccion.
- Replicacion de resultados de la comunidad: las copias en RunningHub enlazadas en el README permiten ejecutar exactamente los mismos grafos en la nube sin GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README indica expresamente que no se publica ninguna medicion de wall-clock y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- No se publican estimaciones de VRAM para los grafos ni para los pesos referenciados.
- No se indican GPU recomendadas (
A100, H100, RTX 4090, etc.); los grafos estan disenados para ComfyUI y pueden correr en consumer GPU con offload, pero el README no lo cuantifica.
- El encoder de texto referenciado es `qwen3.5_9b_bf16.safetensors`; su tamano en memoria puede condicionar la VRAM disponible segun build y offload.
- Despliegue: ComfyUI (build reciente) con los nodos personalizados nombrados dentro de los grafos. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- No hay latencia ni throughput publicados.
- El README advierte que los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.

## Comparativa con modelos similares

No disponible. El repositorio es una coleccion de grafos de ComfyUI, no un modelo comparable con otros modelos base. Para la familia MOSS-Image o FLUX haria falta consultar las fichas de los pesos de terceros referenciados (no enlazadas en la model card).

## Limitaciones y advertencias

- Filtrado y resolucion de pesos por nombre exacto: si los ficheros locales se renombran o se colocan en otra subcarpeta, los cargadores fallan (silenciosa o ruidosamente segun el nodo). El README lo identifica como la causa mas comun de fallo en un grafo correcto.
- Apilamiento de LoRA: el autor advierte que apilar varios LoRA multiplica su efecto en lugar de mezclarlo; recomienda cargar un solo movimiento o estilo a la vez.
- Dependencia de version de ComfyUI y hardware: los resultados son reproducibles solo en entornos identicos.
- Dependencias no listadas: los grafos usan nodos personalizados cuyo nombre aparece dentro del JSON; ComfyUI tan solo avisa del nodo faltante al cargar.
- Los pesos referenciados son de terceros; no hay garantia de licencia para uso comercial de cada uno y el repositorio no los redistribuye.
- Licencia del repositorio (grafos y notas): Apache-2.0. Los pesos y adaptadores tienen terminos propios que han de verificarse por separado.
- Repositorio con 0 descargas y 1 like: baja evidencia de uso en comunidad.
- Contiene enlaces de afiliacion (RunningHub, 88API) y un enlace de referido en la propia cabecera de la model card; el autor declara que puede recibir comision por uso que cumpla los criterios.
- Tildes y caracteres CJK en los nombres de archivo: algunos entornos pueden tener problemas al resolver rutas con nombres en chino.
- Idiomas: la etiqueta `language: en` sugiere prompts en ingles; no se documenta comportamiento en otros idiomas, por lo que los prompts en castellano pueden degradar la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/moss-image-community-workflows-326
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/moss-image-community-workflows-326
- Civitai (MOSS StepLab: 50 / 8 / 4 step tiers in one workflow): https://civitai.com/models/3060761
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1UYnU6qEGK/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=bvntROsEru0
- Copies ejecutables en RunningHub: https://www.runninghub.ai/post/2114383232941780993?inviteCode=rh-v1111 | https://www.runninghub.ai/post/2114399087264362498?inviteCode=rh-v1111 | https://www.runninghub.ai/post/2114399090003243009?inviteCode=rh-v1111 | https://www.runninghub.ai/post/2114399092683112450?inviteCode=rh-v1111 | https://www.runninghub.ai/post/2114399590594588674?inviteCode=rh-v1111 | https://www.runninghub.ai/post/2114399595850051585?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma de API 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
