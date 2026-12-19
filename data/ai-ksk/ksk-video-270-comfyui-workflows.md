# AI-KSK/ksk-video-270-comfyui-workflows

## Resumen

AI-KSK/ksk-video-270-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 270 de la serie AI-KSK. Contiene dos grafos orientados a la generacion de imagenes con Ideogram 4: uno con aceleracion TurboTime de 8 pasos, pensado para iteracion rapida, y otro sin acelerar, destinado a la imagen final entregada. El repositorio no incluye pesos de modelo ni JSON de workflow adicionales; solo los grafos exportados y seis imagenes de portada.

El valor del repositorio reside en la configuracion concreta de nodos (106 en total, con 6 cargadores de LoRA, nodos de extraccion JSON, conversiones numericas y expresiones matematicas) y en el registro de los ajustes que se ejecutaron realmente. Los modelos subyacentes son de terceros: Ideogram 4 (modelo de imagen), la familia FLUX (VAE) y Qwen3-VL 8B en cuantizacion fp8, entre otros.

Es relevante ahora porque documenta una ruta practica de aceleracion (TurboTime) frente a una ruta de calidad final sobre la misma pila de modelos, algo util para quienes montan pipelines de generacion de imagen en ComfyUI y necesitan equilibrar coste de iteracion y calidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows sobre modelos de difusion de terceros: Ideogram 4 y familia FLUX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 scaled (referenciado en los nombres de fichero de los pesos) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other (contenidos del repositorio: Apache-2.0; modelos referenciados: terminos propios de terceros) |
| Formato de pesos | safetensors (pesos de terceros referenciados, no redistribuidos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por AI-KSK. Se trata de dos grafos de ComfyUI que orquestan modelos de generacion de imagen de terceros: Ideogram 4 (con variantes `ideogram4_fp8_scaled.safetensors` e `ideogram4_unconditional_fp8_scaled.safetensors`), el VAE `flux2-vae.safetensors`, el adaptador `ideogram_4_turbotime_v1.safetensors`, el modelo `qwen3vl_8b_fp8_scaled.safetensors` (presumiblemente como codificador de texto/vision) y un LoRA de estilo `vintage-anime-ideogram_v3.safetensors`.

El grafo principal tiene 51 nodos y el grafo acelerado 55. La composicion de nodos incluye 26 `MarkdownNote`, 13 `JsonExtractString`, 11 `ComfyNumberConvert`, 6 `LoraLoaderModelOnly`, 4 `PrimitiveInt` y 4 `ComfyMathExpression`. No hay datos sobre entrenamiento, dataset, RLHF ni innovaciones de arquitectura propias, ya que el autor no entrena los modelos base. La innovacion practica es la propia configuracion: una ruta TurboTime de 8 pasos (el titulo menciona incluso 2 pasos) para iteracion y una ruta sin acelerar para la imagen final.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante Ideogram 4 en ComfyUI.
- Aceleracion de inferencia con el adaptador TurboTime (`ideogram_4_turbotime_v1.safetensors`), con configuracion de 8 pasos y referencia a 2 pasos en el titulo.
- Carga y combinacion de LoRA de estilo (por ejemplo, `vintage-anime-ideogram_v3.safetensors`) sin recablear el grafo, gracias a los 6 nodos `LoraLoaderModelOnly`.
- Extraccion y manipulacion de parametros dentro del grafo mediante nodos `JsonExtractString`, `ComfyNumberConvert` y `ComfyMathExpression`.
- Ejecucion por etapas con nodos de previsualizacion intermedios, segun el procedimiento descrito en la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue mas alla del ingles declarado.

## Casos de uso

- Iteracion rapida de prompts: usar el grafo TurboTime de 8 pasos para explorar variaciones de prompt y semilla con un coste de computo bajo antes de lanzar la renderizacion final.
- Renderizado final de calidad: ejecutar el grafo sin acelerar una vez fijado el prompt y la semilla, para obtener la imagen entregada con la configuracion completa.
- Integracion de estilos personalizados: sustituir el LoRA `vintage-anime-ideogram_v3.safetensors` por otro adaptador en los nodos `LoraLoaderModelOnly` para cambiar el estilo sin modificar la topologia del grafo.
- Reproduccion de resultados: cargar la semilla registrada y los mismos pesos con nombres exactos para reproducir la ejecucion documentada en las seis imagenes de portada.
- Diagnostico de fallos en pipelines ComfyUI: reejecutar solo la etapa que falla aprovechando que los grafos estan encadenados y que la model card documenta que re-renderizar todo oculta que etapa se rompio.
- Despliegue en plataformas gestionadas: las copias en RunningHub permiten ejecutar los mismos grafos sin montar el entorno local de ComfyUI.
- Base para tutoriales y formacion: los grafos exportados con su disposicion original de nodos sirven como material didactico para explicar la diferencia entre una ruta acelerada y una ruta de calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ninguna medicion de tiempo de ejecucion (wall-clock) porque depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros referenciados (Ideogram 4 en fp8, VAE FLUX, Qwen3-VL 8B en fp8) y de la resolucion y el offload configurados.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el uso de pesos en fp8 scaled sugiere que el autor ejecuto en hardware con soporte de fp8, pero no se confirma el modelo de GPU.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-KJNodes y ComfyMath/JSON extract nodes; copias ejecutables en RunningHub.
- Latencia y throughput estimados: no disponible. La model card descarta publicar cifras sin los parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos de lenguaje o de imagen; es un conjunto de grafos de ComfyUI sobre modelos de terceros. Como referencia de categoria, se podrian comparar los propios modelos base (Ideogram 4 frente a otras familias de generacion de imagen), pero la informacion proporcionada no incluye datos de rendimiento de esos modelos.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; si los ficheros se renombran o se colocan en otra subcarpeta, los cargadores fallan, de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- La model card advierte de que no se incluye el JSON de workflow ("No workflow JSON shipped") pese a que el repositorio contiene dos ficheros de workflow; conviene verificar el contenido real del repositorio antes de usarlo.
- Los modelos referenciados son de terceros y se rigen por sus propios terminos; el repositorio no redistribuye pesos, por lo que el usuario debe obtenerlos por su cuenta.
- La licencia del repositorio es "other" en los metadatos de Hugging Face, mientras que la model card declara Apache-2.0 para los contenidos propios (grafos y notas); hay que revisar la discrepancia antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario.
- El idioma declarado es solo ingles; no hay soporte multilingue documentado.
- La model card incluye un enlace de afiliado (88API) con divulgacion de comision; no afecta al contenido tecnico pero conviene tenerlo en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-270-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1XV7v6wEtS/
- Tutorial en YouTube: https://www.youtube.com/watch?v=GdOw18pB1vc
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2070104029690159105?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2070104035256000514?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998806071058432?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f164655b23f4
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-270-comfyui-workflows
- Civitai, Ideogram 4 Text-to-Image Optimal (episodio 270): https://civitai.com/models/3051782
- Civitai, Ideogram 4 Text-to-Image 8-Step Accelerated (episodio 270): https://civitai.com/models/3051783
