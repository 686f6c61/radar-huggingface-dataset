# AI-KSK/ksk-video-187-comfyui-workflows

## Resumen

AI-KSK Episode 187 es un paquete de flujos de trabajo para ComfyUI que implementa un pipeline de intercambio de caras (*face swap*) sobre renderizaciones generadas con Flux 2 Klein 9B. El repositorio lo publica AI-KSK y no contiene pesos de modelo: distribuye un grafo JSON de 57 nodos, notas y tres imágenes de portada, mientras que los modelos base (FLUX, VAE, Qwen 3 8B y un LoRA de face swap) se referencian por nombre de fichero y deben obtenerse por separado.

El flujo combina tres tecnicas: repintado enmascarado con LanPaint (inpainting por difusion restringido a una mascara dibujada por el usuario), un LoRA especifico de face swap de rango 128 (`bfs_head_v1_flux-klein_9b_step3500_rank128B.safetensors`) para fundir la cara de referencia, y una etapa final de reescalado de 4 pasos. Su relevancia practica es que documenta una configuracion concreta que el autor ejecuto realmente, con los ajustes tal cual se usaron, lo que sirve como punto de partida reproducible para quien necesite teatro de intercambio facial de alta resolucion en ComfyUI.

Al tratarse de un repositorio de *workflows* y no de un modelo entrenado, las especificaciones de arquitectura, parametros y entrenamiento corresponden a los modelos de terceros que el grafo carga, no a un artefacto propio de AI-KSK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: grafo de ComfyUI (57 nodos). Los modelos referenciados son de la familia FLUX 2 (Flux 2 Klein 9B, transformer de difusion), mas VAE Flux2 y el encoder de texto Qwen 3 8B |
| Parametros totales | No disponible para el repositorio. El modelo base referenciado es Flux 2 Klein de 9B; el encoder de texto es Qwen 3 de 8B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencia `qwen_3_8b_fp8mixed.safetensors`, es decir, FP8 mixto para el encoder de texto) |
| Idiomas soportados | Ingles (`en`) en los prompts y la model card |
| Licencia | `other` en la tarjeta del repo. En la seccion de licencia del README se indica Apache-2.0 para los contenidos del repositorio (grafos y notas) y terminos propios de terceros para los modelos referenciados |
| Formato de pesos | Safetensors para los modelos referenciados; los flujos se distribuyen en JSON de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Lo que aporta es el cableado de un grafo de ComfyUI y los ajustes de ejecucion. La composicion de nodos del grafo parseado es: `VAEEncode` x7, `ReferenceLatent` x6, `LoadImage` x6, `ImageScaleToTotalPixels` x5, `VAEDecode` x3 y `ConditioningZeroOut` x2, ademas de un nodo de carga de LoRA. La presencia de `ReferenceLatent` y de multiples `VAEEncode`/`LoadImage` refleja el patron tipico de inpainting con imagen de referencia: se codifica la imagen original, se codifica la referencia facial y se condiciona el modelo con ambas latentes sobre una mascara.

Los modelos referenciados por nombre exacto en el grafo son `flux-2-klein-9b.safetensors` (modelo de difusion principal), `flux2-vae.safetensors` (VAE), `qwen_3_8b_fp8mixed.safetensors` (encoder de texto, cuantizado en FP8 mixto) y `bfs_head_v1_flux-klein_9b_step3500_rank128B.safetensors` (LoRA de face swap de rango 128, entrenado durante 3500 pasos segun su nombre). No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre uso de RLHF o DPO.

La innovacion tecnica destacable es de orquestacion, no de arquitectura: el uso combinado de LanPaint enmascarado con un LoRA de rango 128 de face swap y una cola de reescalado de 4 pasos. El autor indica que el grafo parte de una base comunitaria que reescribio anadiendo la cola de alta resolucion.

## Capacidades

- Generacion y repintado de imagenes: inpainting con mascara definida por el usuario (LanPaint) sobre renderizaciones de Flux 2 Klein 9B.
- Intercambio facial (*face swap*): fusion de una cara de referencia en la imagen base mediante LoRA dedicado de rango 128.
- Escalado y restauracion: etapa de upscale de 4 pasos al final del pipeline.
- Carga intercambiable de LoRA: incluye un nodo `LoRA Loader` que permite cambiar adaptadores sin recablear el grafo.
- Condicionamiento por imagen de referencia: multiples nodos `ReferenceLatent` para mantener consistencia entre la referencia y el render.
- Entrada: una o mas imagenes fijas y prompts de texto. Salida: imagenes PNG.
- No dispone de tool calling, soporte de agentes, modo de razonamiento, vision sobre video, audio ni funciones de texto conversacional: es un pipeline de imagen.

## Casos de uso

- Prototipado de retrato con identidad concreta: cargar un render de Flux 2 Klein y sustituir la cara por una foto de referencia enmascarada, util en preproduccion de personajes antes de pasar a un pipeline 3D.
- Pruebas de concepto de marketing con modelos: generar variantes de una misma persona en distintas poses o iluminaciones reutilizando la misma cara de referencia, gracias a la cola de upscale integrada.
- Restauracion controlada de retratos: usar LanPaint para repintar solo la zona facial manteniendo intacto el resto de la imagen, minimizando artefactos fuera de la mascara.
- Investigacion sobre diseno de grafos ComfyUI: el JSON de 57 nodos documenta una configuracion real y reproducible para estudiar como se encadenan `VAEEncode`, `ReferenceLatent` y `ConditioningZeroOut` en inpainting con referencia.
- Base para flujos de edicion de imagen de alta resolucion: la etapa de upscale de 4 pasos puede reutilizarse como plantilla de cola de restauracion en otros grafos que usen FLUX.
- Aprendizaje y formacion: los tres frames de portada, las capturas de walkthrough y los dos enlaces de video sirven como material didactico sobre intercambio facial con LoRA y mascaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README lo indica de forma explicita: no se publica ninguna medicion de tiempo de reloj y el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, por lo que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo no publica cifras; dependera del modelo Flux 2 Klein 9B, del encoder Qwen 3 8B en FP8 y del LoRA de rango 128. Como referencia general de la categoria, un modelo de difusion de 9B en precision completa exige mas de 20 GB de VRAM, y en cuantizacion FP8/INT8 puede operar en rangos de 12-16 GB, si bien estas cifras no estan confirmadas en la documentacion del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. El repo admite explicitamente que los resultados dependen del hardware y de la version de ComfyUI.
- Viabilidad en GPU de consumo: no disponible. No se publica ningun dato que confirme el funcionamiento en tarjetas concretas.
- Opciones de despliegue: ComfyUI reciente, con las extensiones ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy, ComfyUI-LayerStyle y Comfyroll (las seis declaradas como dependencias obligatorias). Existe tambien una copia ejecutable en RunningHub.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 0,0 GB, pero requiere descargar externamente los cuatro ficheros de pesos referenciados; sus tamanos no se detallan en la informacion disponible.

## Comparativa con modelos similares

| Aspecto | AI-KSK Episode 187 (este repo) | Grafo base comunitario | Paquetes de workflows ComfyUI genericos |
|---|---|---|---|
| Tipo de artefacto | Grafo JSON de 57 nodos + notas + 3 imagenes | Grafo original sin cola de upscale | Grafos variados / plantillas |
| Modelos de terceros incluidos | No (solo referencias por nombre) | No | Variable |
| Tecnica de edicion facial | LanPaint enmascarado + LoRA face swap rango 128 | Inpainting sin LoRA dedicado | Habitualmente LoRA o face swap sin mascara |
| Cola de upscale | Si, 4 pasos | No | Variable |
| Documentacion de fallos | Si, se registran los ajustes reales y lo que fallo | No | Rara vez |
| Licencia | Apache-2.0 para contenidos; terceros para pesos | Segun el autor original | Variable |
| Verificacion | Copia en RunningHub, espejos en ModelScope y Civitai | No consta | No consta |

No hay datos de rendimiento comparativo disponibles, por lo que la comparacion se limita a estructura, licencia y disponibilidad.

## Limitaciones y advertencias

- Resolucion de pesos por nombre exacto: si los ficheros `flux-2-klein-9b.safetensors`, `flux2-vae.safetensors`, `qwen_3_8b_fp8mixed.safetensors` o `bfs_head_v1_flux-klein_9b_step3500_rank128B.safetensors` se renombran o se colocan en otra subcarpeta, los loaders fallan; el autor lo senala como la causa mas comun de error.
- Dependencia de version: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- Uso de terceros: los pesos no se redistribuyen y cada uno tiene sus propios terminos; hay que revisar las licencias de FLUX, del VAE y del LoRA antes de cualquier uso comercial. La licencia del repositorio es `other`, con Apache-2.0 solo para los contenidos propios.
- Idioma: la tarjeta y los prompts estan en ingles; un nombre de fichero incluye caracteres en chino (`Flux2 Klein9B 无痕换头放大大师版.json`), lo que puede dar problemas en sistemas de ficheros o shells con codificacion no UTF-8.
- Sin metricas: no hay benchmarks ni mediciones de tiempo, de modo que no se puede estimar coste en produccion a partir de la informacion publicada.
- Ambito limitado a imagen: no hay soporte de video, audio ni texto conversacional, pese a que el nombre del repositorio incluye la palabra "video".
- Seis extensiones de ComfyUI son obligatorias; un entorno sin ellas impedira cargar el grafo.
- Riesgo de mal uso en suplantacion de identidad: el flujo esta disenado explicitamente para trasladar una cara a un render; conviene aplicar politicas de consentimiento y trazabilidad antes de utilizarlo con personas reales.
- Contenido con fines promocionales: el README incluye un enlace de afiliado a una plataforma de API (88API) sin relacion tecnica con el grafo.
- Se recomienda inspeccionar los nodos de previsualizacion intermedios antes de lanzar el render completo, y reejecutar solo la etapa fallida en lugar de todo el grafo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-187-comfyui-workflows
- Tutorial en Bilibili (en chino): https://www.bilibili.com/video/BV1WHfSBtE4u/
- Tutorial en YouTube: https://www.youtube.com/watch?v=KqnEfQ-UCOM
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999230954053632?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-187-comfyui-workflows
- Espejo en Civitai: https://civitai.com/models/3066028
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
