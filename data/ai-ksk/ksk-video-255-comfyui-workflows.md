# AI-KSK/ksk-video-255-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-255-comfyui-workflows` no es un modelo de lenguaje, sino un repositorio de flujos de trabajo (workflows) para ComfyUI orientados a generacion de video con personajes digitales y control de identidad (likeness). Lo publica el usuario AI-KSK como material complementario de un tutorial en video (Bilibili y YouTube) sobre la version 3.1 del kit "LTX2.3". El repositorio empaqueta nueve grafos de ComfyUI y referencias a pesos de terceros, entre ellos `ltx-2.3-22b-dev-dare-ties-distilled-1.1` (un modelo de video de aproximadamente 22.000 millones de parametros) y `flux2_distilled_8step_fp8mixed` (una destilacion de FLUX.2 Dev en 8 pasos).

El problema que aborda es el control de consistencia de identidad en video generado: los flujos aplican nodos de "likeness" en tres pasadas (`LTXLikenessGuide`, `LTXLikenessAnchor`, `LTXLatentAnchorAware`) para mantener el rostro y el aspecto del personaje estables a lo largo de clips de hasta 10 segundos. Ademas, elimina el grupo de limpieza de subtitulos de 2,5 etapas que en versiones anteriores degradaba la salida, y lo separa en un flujo independiente.

Es relevante ahora porque documenta tecnicas de destilacion (timestep distillation) aplicadas a FLUX.2 y a LTX2.3, y porque el autor publica espejos de los flujos en ModelScope y Civitai, ademas de demos alojadas en RunningHub. El repositorio en si tiene un tamano de 0,0 GB: contiene documentacion y enlaces, no los pesos de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows; los modelos referenciados son de difusion: LTX2.3 y FLUX.2) |
| Parametros totales | no disponible como modelo unico; el modelo de video referenciado es `ltx-2.3-22b-dev-dare-ties-distilled-1.1` (22B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; generacion de video de hasta 10 s a 24 fps) |
| Tipos de cuantizacion | menciona variante `fp8mixed` para FLUX.2 destilado y `fp8` para el encoder de texto `mistral_3_small_flux2_fp8` |
| Idiomas soportados | en (segun la model card) |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | no disponible (el repo no contiene pesos; los flujos referencian modelos externos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo propio: agrupa grafos de ComfyUI que orquestan modelos de terceros. Los componentes clave son `ltx-2.3-22b-dev-dare-ties-distilled-1.1`, un modelo de generacion de video de 22.000 millones de parametros con destilacion y fusion DARE-TIES, y `flux2_distilled_8step_fp8mixed`, una version de FLUX.2 Dev destilada a 8 pasos en precision mixta fp8, acompanada del encoder de texto `mistral_3_small_flux2_fp8` y del VAE `flux2-vae`.

La innovacion tecnica documentada es el control de identidad por etapas: tres nodos de likeness (`LTXLikenessGuide`, `LTXLikenessAnchor`, `LTXLatentAnchorAware`) aplican anclajes en el espacio latente a lo largo de tres pasadas, lo que permite mantener la consistencia facial en clips de 10 segundos. Tambien se documenta la destilacion por pasos de tiempo (timestep distillation) para reducir el numero de pasos de muestreo en FLUX.2. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de video con personajes digitales (avatar parlante, canto) con control de identidad a 10 segundos y 24 fps.
- Texto a video (flujo T2V 3.1) con tres etapas de refinado en alta definicion.
- Video a partir de imagen mas texto (image+text) y a partir de multiples imagenes de referencia.
- Control de direccion de escena (storyboard director): personaje, accion y escena de forma integrada.
- Extension de video (video extension 3.0) y retalking (retalking 3.0) para sincronizacion labial.
- Edicion de imagen con FLUX.2 (IC Edit) y eliminacion de marcas de agua.
- Destilacion de pasos de tiempo en FLUX.2 Dev (8 pasos).
- Idiomas: unicamente ingles segun la model card.

## Casos de uso

- Creacion de avatares digitales para videos corporativos: el flujo de "single digital human" mantiene la identidad del presentador durante 10 segundos a 24 fps, adecuado para piezas de comunicacion interna o marketing de formato corto.
- Doblaje y retalking: el flujo retalking 3.0 sincroniza el movimiento labial con una pista de audio nueva, util para localizar videos existentes sin regrabar.
- Storyboarding rapido: el flujo "storyboard director" permite generar secuencias con control conjunto de personaje, accion y escena, lo que acelera la previsualizacion de guiones.
- Extension de clips existentes: el flujo de extension 3.0 alarga tomas ya generadas, util para completar transiciones o planos de recurso.
- Generacion de video a partir de referencias visuales: el flujo multi-image permite partir de varias imagenes para fijar el aspecto del personaje antes de animar.
- Edicion y limpieza de material con FLUX.2: el flujo IC Edit elimina marcas de agua y edita imagenes a 4 MP en una sola pasada, apropiado para preparar assets de entrada.
- Prototipado de pipelines de video generativo en ComfyUI: los nueve grafos sirven como plantilla para equipos que quieran montar su propia cadena con nodos de likeness y destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de video de 22B en fp8 requiere del orden de decenas de GB de VRAM; el autor no publica cifras concretas.
- GPU recomendadas: no disponible. El autor distribuye demos alojadas en RunningHub, lo que sugiere que la ejecucion local puede requerir GPUs de gama alta o profesionales.
- Viabilidad en GPU de consumo: no confirmada por el autor; sin datos de VRAM no puede asegurarse.
- Opciones de despliegue: ComfyUI (formato nativo de los flujos); las demos se ofrecen en RunningHub (China e internacional). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio (kit LTX2.3 3.1) | Flujo ComfyUI generico de LTX2.3 | Flujo ComfyUI de FLUX.2 |
|---|---|---|---|
| Tipo | Kit de 9 grafos con nodos de likeness por etapas | Flujo unico sin control de identidad por etapas | Flujo de edicion de imagen y destilacion |
| Control de identidad | Tres pasadas con `LTXLikenessGuide`/`Anchor`/`LatentAnchorAware` | No disponible | No aplica |
| Duracion de clip | Hasta 10 s a 24 fps | No disponible | No aplica |
| Destilacion | Si (FLUX.2 a 8 pasos, LTX2.3 destilado) | No disponible | Depende del flujo |
| Licencia | other | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelos: solo documentacion y enlaces. Su tamano es de 0,0 GB.
- La licencia es "other" y no se detalla su texto; antes de un uso comercial hay que verificar los terminos del autor y, por separado, las licencias de LTX2.3 y FLUX.2.
- Los nodos de likeness no tienen efecto en texto a video puro, segun el propio autor.
- El flujo multi-imagen de FLUX.2 pierde consistencia de identidad.
- La eliminacion de subtitulos se ha separado en un flujo independiente porque integrada degradaba la salida.
- El modelo solo declara soporte de ingles.
- La model card incluye enlaces de afiliado (RunningHub, 88API) que pueden beneficiar al autor; conviene tratarlos como promocionales.
- No hay datos publicados de benchmarks, VRAM ni latencia, lo que dificulta planificar un despliegue en produccion.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al tratarse de generacion de video, aplican los riesgos habituales de artefactos visuales e inconsistencia temporal.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-255-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1nVVr6QEd8/
- Tutorial en YouTube: https://youtu.be/JflBem1RPZc
- RunningHub (China): https://www.runninghub.cn/post/2061362758670708737/?inviteCode=rh-v1111
- RunningHub (internacional): https://www.runninghub.ai/post/2072998904645591040?inviteCode=rh-v1111
- Coleccion Quark del autor: https://pan.quark.cn/s/20c6f6f8d87b
- Demo LTX2.3 single digital human 10S: https://www.runninghub.ai/post/2061362758670708737/?inviteCode=rh-v1111
- Demo LTX2.3 image+video 10S: https://www.runninghub.ai/post/2061456734065094658/?inviteCode=rh-v1111
- Demo LTX2.3 text-to-video 3.1: https://www.runninghub.ai/post/2061480014171955202/?inviteCode=rh-v1111
- Demo LTX2.3 multi-image update: https://www.runninghub.ai/post/2061671863138476034/?inviteCode=rh-v1111
- Demo LTX2.3 storyboard director: https://www.runninghub.ai/post/2061524156398788609/?inviteCode=rh-v1111
- Demo flux2 timestep distillation: https://www.runninghub.ai/post/2061782953197391873/?inviteCode=rh-v1111
- Demo video extension 3.0: https://www.runninghub.ai/post/2058327114209910786/?inviteCode=rh-v1111
- Demo retalking 3.0: https://www.runninghub.ai/post/2057730271897800705/?inviteCode=rh-v1111
- Demo IC Edit de-watermark: https://www.runninghub.ai/post/2054546081706463234/?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-255-comfyui-workflows
- Civitai multi-image: https://civitai.com/models/3066109
- Civitai storyboard director: https://civitai.com/models/3066110
- Civitai single digital human: https://civitai.com/models/3066111
- Civitai flux2 timestep distillation: https://civitai.com/models/3066112
- Civitai image+text video: https://civitai.com/models/3066113
- Civitai text-to-video 3.1: https://civitai.com/models/3066115
