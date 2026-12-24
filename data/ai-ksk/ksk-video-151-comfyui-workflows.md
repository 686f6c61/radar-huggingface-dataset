# AI-KSK/ksk-video-151-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-151-comfyui-workflows` no es un modelo de IA entrenado, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como complemento del episodio 151 de la serie AI-KSK. Contiene seis grafos JSON exportados directamente desde ComfyUI, con 155 nodos en total, que permiten comparar tres familias de modelos generativos de imagen (Qwen-Image, Z-Image y FLUX) partiendo de un mismo prompt de produccion.

El proposito del repositorio es reproducible: los grafos incluyen los ajustes exactos usados en la grabacion (incluidos los que no funcionaron), ocho nodos de carga de LoRA para intercambiar adaptadores sin recablear el grafo, y referencias por nombre exacto a los pesos de terceros. El autor no entrena ni redistribuye los modelos subyacentes, y limita sus conclusiones a los 18 casos de prueba evaluados en el episodio.

Es relevante para desarrolladores que trabajan con pipelines de generacion de imagen en ComfyUI porque documenta configuraciones reales de aceleracion (Lightning de 4 pasos, TwinFlow de 2 pasos, TurboV2) y las rutas de fallo habituales, aunque no ofrece codigo de modelo ni pesos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de flujos de trabajo de ComfyUI (grafos JSON), no un modelo entrenado |
| Parametros totales | No disponible (los modelos referenciados son de terceros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; los grafos referencian pesos en bf16, fp8 y GGUF Q8_0 de los modelos de terceros |
| Idiomas soportados | Ingles y chino (segun las etiquetas y la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados tienen sus propios terminos |
| Formato de pesos | No redistribuye pesos; los grafos referencian archivos .safetensors y .gguf |

## Arquitectura y entrenamiento

El repositorio no define arquitectura ni proceso de entrenamiento, ya que no contiene ningun modelo propio. Los grafos estan construidos sobre modelos de terceros de generacion de imagen: la familia Qwen-Image (incluido Qwen-Image-Edit 2512 con variantes Lightning de 4 pasos y LoRA Turbo), Z-Image Turbo (modelo de 8 pasos, con un grafo TwinFlow de 2 pasos) y la familia FLUX (FLUX 2 Turbo y variantes fp8). AI-KSK declara explicitamente que no entreno estos modelos ni reclama autoria sobre ellos; su aportacion es el cableado de nodos, los ajustes y el registro de los fallos observados.

La composicion de nodos de los grafos analizados es: `CLIPTextEncode` x15, `SaveImage` x10, `VAELoader` x9, `CLIPLoader` x9, `VAEDecode` x9, `EmptySD3LatentImage` x9, ademas de 8 nodos de carga de LoRA. Los seis grafos se conservan tal como se exportaron, sin limpieza posterior, para que reflejen exactamente la version ejecutada. Las tecnicas de aceleracion presentes son las propias de los modelos referenciados: destilacion en pocos pasos (Lightning 4 pasos, TwinFlow 2 pasos, TurboV2) y cuantizacion fp8/GGUF, no innovaciones del autor.

## Capacidades

- Generacion de imagenes a partir de texto (texto a imagen) mediante distintos grafos de la familia Qwen-Image, Z-Image y FLUX.
- Edicion de imagenes (imagen a imagen) mediante los modelos Qwen-Image-Edit referenciados en los grafos.
- Comparacion lado a lado de tres familias de modelos con un mismo prompt en un unico grafo de 78 nodos (`2512 vs z image vs flux2.json`).
- Previsualizacion rapida en dos pasos con el grafo TwinFlow de Z-Image (`zimage2步出图.json`, 8 nodos).
- Intercambio de adaptadores LoRA sin recablear el grafo (8 nodos de carga de LoRA).
- Soporte de modelos de apoyo: codificadores de texto Qwen (Qwen 2.5 VL 7B, Qwen 3 4B, Mistral 3 Small para FLUX 2) y VAE dedicados (ae.safetensors, qwen_image_vae.safetensors, flux2-vae.safetensors).
- Salida en PNG mediante nodos `SaveImage`.
- Ejecucion mediante ComfyUI con la dependencia ComfyUI-Easy-Use.

## Casos de uso

- Comparativa de modelos de generacion de imagen: ejecutar el grafo de 78 nodos con un prompt propio para evaluar Qwen-Image 2512, Z-Image y FLUX 2 bajo las mismas condiciones, lo que resulta util para elegir familia antes de fijar un pipeline.
- Iteracion rapida de prompts: usar el grafo de dos pasos de Z-Image TwinFlow para obtener previsualizaciones con coste minimo antes de lanzar renders largos.
- Edicion de imagenes en produccion: aplicar los grafos de Qwen-Image-Edit 2512 con Lightning de 4 pasos a tareas de retoque o modificacion de imagenes existentes con menos pasos de muestreo.
- Ajuste de estilos con LoRA: sustituir adaptadores en los ocho nodos de carga sin tocar el resto del grafo, util para explorar estilos o conceptos de forma controlada.
- Aprendizaje y formacion: los grafos reflejan ajustes reales, incluidos los fallidos, por lo que sirven como material didactico para depurar nodos de codificacion de texto y VAE.
- Despliegue reproducible en la nube: las doce copias en RunningHub permiten ejecutar los mismos grafos sin montar ComfyUI localmente, util para demostraciones o validaciones remotas.
- Integracion en pipelines de ComfyUI: los JSON pueden cargarse en una instalacion existente para incorporar rutas de aceleracion (Lightning, TwinFlow, TurboV2) a un flujo ya operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que no se publica ningun dato de tiempo de ejecucion (wall-clock) con el repositorio, argumentando que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros carece de sentido. Tampoco se aportan metricas objetivas (FID, CLIP score, comparativas humanas) para los 18 casos de prueba mencionados.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende de la combinacion de modelos activa en cada grafo, ya que se referencian pesos en bf16 (por ejemplo qwen_image_2512_bf16, z_image_turbo_bf16), fp8 (flux2_dev_fp8mixed, qwen_2.5_vl_7b_fp8_scaled, mistral_3_small_flux2_fp8) y GGUF Q8_0 (TwinFlow-Z-Image-Turbo).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; el autor advierte que los resultados dependen del hardware y de la version de ComfyUI.
- Opciones de despliegue: ComfyUI (compilacion reciente) con la extension ComfyUI-Easy-Use; tambien se ofrecen copias ejecutables en RunningHub y un paquete en Quark Drive.
- Latencia y throughput: no disponibles. No se publica ningun benchmark de tiempo de ejecucion.

## Comparativa con modelos similares

No disponible: no hay modelos comparables directos porque el artefacto no es un modelo, sino un paquete de flujos de trabajo. A modo de referencia, los grafos exponen las familias Qwen-Image, Z-Image y FLUX, pero no se incluyen datos que permitan compararlas entre si mas alla de la afirmacion del autor de que las conclusiones se limitan a 18 casos de prueba.

| Elemento | Tipo | Licencia | Disponibilidad |
|---|---|---|---|
| AI-KSK/ksk-video-151-comfyui-workflows | Grafos de ComfyUI | Apache-2.0 (contenido) | Hugging Face, ModelScope, Civitai, RunningHub |
| Qwen-Image (familia) | Modelo de imagen | No disponible en esta ficha | Referenciado por nombre, no redistribuido |
| Z-Image Turbo | Modelo de imagen | No disponible en esta ficha | Referenciado por nombre, no redistribuido |
| FLUX (familia) | Modelo de imagen | No disponible en esta ficha | Referenciado por nombre, no redistribuido |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos locales se renombran o se colocan en otra subcarpeta, los cargadores fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas frecuente de que un grafo correcto no arranque.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo puede funcionar en una compilacion y fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye los pesos de terceros; cada modelo referenciado tiene sus propios terminos y hay que verificar su licencia por separado antes de uso comercial.
- La licencia Apache-2.0 cubre unicamente el contenido del repositorio (grafos y notas); no se extiende a los modelos subyacentes.
- No hay datos de rendimiento ni benchmarks publicados; cualquier expectativa de calidad o velocidad debe validarse localmente.
- Tamano del repositorio: 0.0 GB, ya que solo contiene archivos de workflow e imagenes de portada, sin pesos.
- Riesgo de alucinacion: no aplica a un paquete de grafos, pero si a las salidas de los modelos generativos referenciados, que pueden producir artefactos visuales no deseados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-151-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1s5iqBNE6F/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=CTIWLigZL1E
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2006767553821020161?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2006771390493499393?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2007448158065922050?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2007448165187854338?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 5: https://www.runninghub.ai/post/2007448172402057217?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 6: https://www.runninghub.ai/post/2007450236398084098?inviteCode=rh-v1111
- Paquete en Quark Drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-151-comfyui-workflows
- Workflow en Civitai (Qwen-Image-2512 + LightX2V Lightning 4-step): https://civitai.com/models/3064822
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sig
