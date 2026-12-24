# AI-KSK/flux3-klein-seven-workflows-319

## Resumen

AI-KSK/flux3-klein-seven-workflows-319 es un repositorio de la serie AI-KSK (episodio 319) que empaqueta siete grafos de ComfyUI en formato JSON para trabajar con la familia de modelos de imagen FLUX 3 Klein. No contiene pesos de modelo: el tamaño del repositorio es de 0,0 GB y su contenido son los flujos exportados, siete imagenes de portada correspondientes a ejecuciones reales y notas de uso.

El valor del repositorio no esta en el modelo en si (los pesos son de terceros y no se redistribuyen), sino en la configuracion: los grafos cubren generacion texto-a-imagen, edicion de imagen, composicion con dos referencias, prompting con cajas delimitadoras (bounding boxes) y comparacion entre variantes base y destilada. Los grafos se publican tal como se ejecutaron, incluidas las configuraciones problematicas, lo que sirve como punto de partida reproducible para quien ya tiene los checkpoints locales.

Es relevante ahora porque la integracion de FLUX 3 Klein en ComfyUI exige resolver rutas exactas de checkpoints, continuar requiriendo un upsampler de prompts basado en Qwen y encajar nodos de distintos loaders; este repositorio documenta un conjunto completo de combinaciones que funcionan (y que fallan), con 106 nodos analizados en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (flujos de ComfyUI sobre modelos FLUX; no se describe la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (checkpoints `int8_convrot`), w4a8 (upsampler de prompts Qwen3.5 9B) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 para los grafos y notas; los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | safetensors (referenciados, no redistribuidos): `flux2-vae.safetensors`, `flux3_image_klein_base_int8_convrot.safetensors`, `flux3_image_klein_sd_int8_convrot.safetensors`, `qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors`, `qwen3vl_4b_int8_convrot.safetensors` |

## Arquitectura y entrenamiento

Se trata de un repositorio de flujos, no de un modelo entrenado por el autor. El autor declara explicitamente que no ha entrenado FLUX 3 Klein, que no redistribuye sus pesos y que no reclama autoria sobre ellos; su contribucion es el cableado de nodos, los ajustes y el registro de los errores encontrados. Los grafos se apoyan en la familia FLUX (modelos de imagen) y en modelos auxiliares: VAE (`flux2-vae.safetensors`), dos variantes del checkpoint principal FLUX 3 Klein (`base` y `sd`, ambas en int8 con `convrot`), un upsampler de prompts basado en Qwen 3.5 9B cuantizado w4a8 y un codificador de vision-lenguaje Qwen3VL 4B en int8.

La composicion de nodos de los grafos analizados es: `MarkdownNote` ×11, `SaveImage` ×8, `CLIPLoader` ×7, `CLIPTextEncode` ×7, `UNETLoader` ×6 y `KSampler` ×6, con 106 nodos en total. No se publican datos sobre tokens de entrenamiento, composicion del dataset, ni sobre si FLUX 3 Klein uso RLHF o DPO. Las variantes `base` y `distilled` sugieren dos regimenes de generacion con distinto numero de pasos, pero no se documentan los detalles.

## Capacidades

- Generacion texto-a-imagen con FLUX 3 Klein (variantes base y destilada).
- Edicion de imagen condicionada por prompt de texto.
- Composicion con dos imagenes de referencia (`MultiReference_1to10`).
- Prompting con disposicion de cajas delimitadoras (`BoundingBox_Layout_Edit`).
- Comparacion lado a lado de salidas entre variantes base y destilada (`Base_vs_Distilled_A_B`).
- Uso de un upsampler de prompts basado en Qwen 3.5 9B para expandir instrucciones.
- Soporte de entrada por imagen y texto; salida en PNG.
- Idiomas declarados: ingles y chino (los textos de los nodos y la documentacion estan en esos idiomas).

## Casos de uso

- Generacion de imagenes desde prompt en produccion: usar `image_flux3_klein_t2i.json` (8 nodos) o su variante destilada (`image_flux3_klein_distilled_t2i.json`, 9 nodos) como plantilla; el destilado reduce pasos de muestreo, lo que baja coste por render.
- Edicion de imagenes existentes: los grafos `image_flux3_klein_image_edit.json` y `image_flux3_klein_distilled_image_edit.json` (25 nodos cada uno) encadenan carga de imagen, codificacion y `KSampler` para reescribir escenas manteniendo la composicion.
- Composicion de multiples referencias: `05_F05_Distilled_MultiReference_1to10.json` permite combinar hasta dos imagenes de entrada para generar una escena nueva coherente.
- Diseno con control de layout: `06_F06_Distilled_BoundingBox_Layout_Edit.json` acepta cajas delimitadoras para colocar sujetos, util en publicidad y composicion grafica con posiciones obligadas.
- Evaluacion de trade-offs entre base y destilado: `07_F07_Base_vs_Distilled_A_B.json` produce pares A/B con la misma semilla, util para decidir que variante usar segun calidad y coste en un pipeline.
- Reproduccion de resultados por terceros: los siete JSON se publican tal como se ejecutaron y las portadas son fotogramas reales, lo que permite validar configuraciones concretas antes de integrarlas en un entorno propio.
- Base para integraciones ComfyUI automatizadas: los grafos pueden cargarse desde la API de ComfyUI en un orquestador que dispare trabajos de generacion por lotes con las rutas de checkpoint y los settings ya resueltos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica medidas de tiempo de reloj porque dependen de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y que cualquier numero sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. No se han publicado tablas de consumo de memoria para los checkpoints FLUX 3 Klein `int8_convrot` ni para el upsampler Qwen 3.5 9B w4a8.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Despliegue: ComfyUI en una build reciente, con los nodos personalizados que aparecen en los grafos (ComfyUI lista las clases faltantes al cargar). Los patrones de nodo (`UNETLoader`, `CLIPLoader`, `CLIPTextEncode`, `KSampler`, `SaveImage`) corresponden al flujo estandar de ComfyUI.
- Latencia y throughput: no disponibles; dependen de GPU, resolucion, pasos y offload segun el autor.
- Requisito operativo critico: los grafos resuelven los pesos por nombre exacto de fichero; si los archivos se renombran o se colocan en otra subcarpeta, los loaders deben editarse, lo que es la causa mas comun de fallo en un grafo por lo demas correcto.

## Comparativa con modelos similares

El repositorio no contiene pesos y describe flujos para FLUX 3 Klein (variantes base y destilada), por lo que no se dispone de datos de rendimiento que permitan una comparativa numerica con alternativas de la misma categoria. En terminos de estructura, los grafos se apoyan en el esquema habitual de ComfyUI (loaders de UNET, CLIP y VAE mas `KSampler`) y usan un upsampler de prompts Qwen 3.5 9B, lo que aproxima el patron de trabajo a otras integraciones de la familia FLUX en ComfyUI. No se dispone de informacion sobre modelos comparables en los materiales proporcionados.

| Aspecto | Este repositorio | Alternativas comparables |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | Apache-2.0 (grafos); pesos de terceros | no disponible |
| Disponibilidad | Hugging Face (grafos) y mirrors en ModelScope y Civitai | no disponible |

## Limitaciones y advertencias

- Riesgo de fallo por rutas: los loaders resuelven los pesos por nombre exacto de fichero; renombrar o mover archivos rompe la carga de forma silenciosa o explicita segun el nodo.
- Dependencia de version: los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Dependencia de nodos personalizados: si falta alguna clase, ComfyUI la reporta al cargar, pero los grafos no se ejecutan sin ella.
- Licencia mixta: los grafos y notas son Apache-2.0, pero los modelos referenciados son de terceros bajo sus propios terminos; no se redistribuyen y su uso comercial requiere revisar esas condiciones.
- Sin datos de rendimiento: no hay medidas de latencia ni de throughput, por lo que cualquier estimacion de coste en produccion debe medirse localmente.
- Contenido de terceros: la model card incluye un enlace de afiliado a una plataforma de API (88API) y enlaces a almacenamiento externo (pan.quark.cn) que no forman parte de los artefactos tecnicos.
- Los datos de sesgo y de riesgo de alucinacion no estan documentados en el repositorio y dependen de los modelos base de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/flux3-klein-seven-workflows-319
- Recorrido en Bilibili: https://www.bilibili.com/video/BV1btJb6LEGS/
- Recorrido en YouTube: https://www.youtube.com/watch?v=P2bt83Op9bY
- Paquete en Quark drive: https://pan.quark.cn/s/20e19307e8ef
- ModelScope · flux3-klein-base-t2i: https://modelscope.cn/models/Sunjian520/flux3-klein-base-t2i
- ModelScope · flux3-klein-base-image-edit: https://modelscope.cn/models/Sunjian520/flux3-klein-base-image-edit
- ModelScope · flux3-klein-distilled-t2i: https://modelscope.cn/models/Sunjian520/flux3-klein-distilled-t2i
- ModelScope · flux3-klein-distilled-image-edit: https://modelscope.cn/models/Sunjian520/flux3-klein-distilled-image-edit
- ModelScope · flux3-klein-multiref-1to10: https://modelscope.cn/models/Sunjian520/flux3-klein-multiref-1to10
- ModelScope · flux3-klein-bbox-layout-edit: https://modelscope.cn/models/Sunjian520/flux3-klein-bbox-layout-edit
- ModelScope · flux3-klein-base-vs-distilled: https://modelscope.cn/models/Sunjian520/flux3-klein-base-vs-distilled
- Civitai · FLUX 3 Klein Text-to-Image: https://civitai.com/models/3008251
- Civitai · FLUX 3 Klein Image Editing: https://civitai.com/models/3008253
- Civitai · FLUX 3 Klein Distilled T2I: https://civitai.com/models/3008254
- Civitai · FLUX 3 Klein Distilled Edit: https://civitai.com/models/3008255
- Civitai · FLUX 3 Klein Multi-Reference 1-10: https://civitai.com/models/3008258
- Civitai · FLUX 3 Klein BBox Layout Edit: https://civitai.com/models/3008293
- Civitai · FLUX 3 Klein Base vs Distilled: https://civitai.com/models/3008295
