# DewTechAI/LTX-Video

## Resumen

LTX-Video es un modelo de generacion de video basado en Diffusion Transformer (DiT) desarrollado por Lightricks, distribuido en el repositorio de Hugging Face DewTechAI/LTX-Video y disenado para la tarea de image-to-video. Genera videos de alta resolucion a 30 FPS y 1216x704 píxeles a una velocidad superior a la de reproduccion en tiempo real, lo que lo convierte en el primer modelo DiT de video capaz de operar en tiempo real segun su model card.

El modelo se publica en varias variantes de 2B y 13B parametros (dev, distilled, mix y cuantizadas en fp8), orientadas a diferentes equilibrios entre calidad y consumo de VRAM. Se integra con la libreria diffusers (LTXPipeline) y dispone de flujos de trabajo para ComfyUI. Su relevancia actual radica en ofrecer generacion de video de alta resolucion con baja latencia y desplegable en hardware de consumo, algo poco habitual en modelos de video DiT de esta escala.

La informacion publicada no detalla composicion del dataset ni datos de entrenamiento concretos, y el repo ocupa 208,8 GB, lo que sugiere que contiene multiples checkpoints y variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parametros totales | 2B y 13B (segun variante: ltxv-2b-0.9.8-distilled y ltxv-13b-0.9.8-dev) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (variantes ltxv-13b-0.9.8-fp8, ltxv-13b-0.9.8-distilled-fp8, ltxv-2b-0.9.8-distilled-fp8) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors |
| Resolucion de salida | 1216x704 a 30 FPS |
| Pipeline diffusers | LTXPipeline |
| Tamano del repo | 208,8 GB |

## Arquitectura y entrenamiento

LTX-Video emplea una arquitectura Diffusion Transformer (DiT) para generacion de video. Segun la model card, esta entrenado sobre un conjunto de datos de videos diverso y a gran escala, y es capaz de producir videos de alta resolucion con contenido realista y variado a 30 FPS y 1216x704 píxeles, con una velocidad de generacion superior a la de visionado.

La informacion disponible no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o attention lineal. Se distribuyen variantes "dev", "distilled" y "mix": la variante distilled ofrece menor consumo de VRAM y mayor velocidad con una ligera reduccion de calidad, y la variante mix combina dev y distilled en un flujo de renderizado multi-escala para equilibrar velocidad y calidad.

## Capacidades

- Generacion de video image-to-video a 30 FPS y resolucion 1216x704.
- Generacion de video en tiempo real: velocidad superior a la de reproduccion.
- Multiples variantes de calidad/eficiencia: 13b dev (maxima calidad), 13b distilled (rapida), 13b mix (equilibrada) y 2b distilled (bajo VRAM).
- Cuantizacion fp8 para reducir requisitos de memoria.
- Integracion con diffusers mediante LTXPipeline.
- Integracion con ComfyUI mediante flujos de trabajo oficiales (LTXVideo).
- Soporte de resolucion de alta definicion con contenido realista y variado.
- no disponible: generacion de texto/razonamiento, tool calling, agentes, matematicas y otras capacidades no relacionadas con video.

## Casos de uso

- Generacion de video promocional a partir de imagenes: se parte de una imagen fija y el modelo produce un clip a 30 FPS y 1216x704, adecuado para prototipos de anuncios y contenido para redes sociales que requieren movimiento realista.
- Iteracion rapida en produccion creativa: la variante distilled reduce VRAM y latencia, permitiendo probar muchas variantes de un plano antes de renderizar con la variante 13b dev de mayor calidad.
- Edicion y previsualizacion en tiempo real: la capacidad de generar mas rapido de lo que se reproduce permite previsualizar animaciones image-to-video en herramientas interactivas.
- Renderizado en equipos con VRAM limitada: la variante 2b distilled y las fp8 permiten generar video en GPU de consumo, adecuado para equipos de diseno independientes.
- Integracion en pipelines de ComfyUI: los flujos oficiales de LTXVideo permiten encadenar image-to-video dentro de nodos de ComfyUI para produccion de contenido por lotes.
- Prototipado de efectos de movimiento: el flujo mix combina dev y distilled en multi-escala para equilibrar velocidad y calidad, util para explorar transiciones y animaciones de imagen fija.
- Generacion de clips base para animatica: crear movimiento desde storyboards en imagen fija para revisar ritmo y composicion antes de la produccion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo genera 30 FPS a 1216x704 mas rapido de lo que se reproduce, sin cifras estandar de evaluacion (FVD, VBench u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras explicitas. La model card indica que la variante 13b dev "requires more VRAM", la 13b distilled "less VRAM usage" y la 2b distilled es para "light VRAM usage".
- GPU recomendadas: no disponibles de forma concreta. La disponibilidad de variantes fp8 y 2b distilled apunta a despliegue en GPU de consumo, aunque no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, segun las indicaciones de bajo consumo de VRAM de las variantes distilled y 2b, aunque no se detalla en que tarjetas exactas.
- Opciones de despliegue: diffusers (LTXPipeline), ComfyUI (flujos LTXVideo) y el repositorio de codigo oficial de Lightricks (inference.py con configuraciones YAML y modelos alojados en app.ltx.studio).
- Latencia y throughput: la model card afirma generacion en tiempo real (30 FPS a 1216x704, mas rapido que la reproduccion); no se publican cifras de latencia por clip ni throughput en tokens/segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video (DewTechAI/LTX-Video) | 2B y 13B (segun variante) | no disponible | 30 FPS a 1216x704 en tiempo real segun model card; sin benchmarks publicados | other | Hugging Face, diffusers, ComfyUI, GitHub |
| Otros modelos DiT de video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion proporcionada; al estar entrenado con datos de video a gran escala es esperable presencia de sesgos propios de datos web, aunque no se documentan.
- Riesgo de alucinacion: no se documenta para generacion de video; el realismo y coherencia temporal dependen de la variante y la resolucion.
- Limitaciones de contexto o idioma: el modelo solo esta etiquetado en ingles (`en`) y no se detalla longitud de contexto ni duracion maxima de clip soportada.
- Restricciones de licencia: la licencia es `other`; no se han publicado los terminos concretos en la informacion disponible, por lo que el uso comercial no puede confirmarse sin revisar los terminos de la licencia original.
- Caveats para produccion: la variante distilled reduce ligeramente la calidad respecto a 13b; la variante 13b requiere mas VRAM; el repo ocupa 208,8 GB, lo que exige provisionar espacio en disco considerable para alojar todas las variantes.
- El modelo se publica como image-to-video segun el pipeline; no se documentan otras modalidades de generacion (text-to-video) en la informacion disponible.
- El ID DewTechAI/LTX-Video registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que la distribucion por este repositorio no cuenta con adopcion verificada.

## Enlaces

- Hugging Face: https://huggingface.co/DewTechAI/LTX-Video
- Codigo oficial: https://github.com/Lightricks/LTX-Video
- Flujos de trabajo ComfyUI: https://github.com/Lightricks/ComfyUI-LTXVideo
- Configuracion ltxv-13b-0.9.8-dev: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Configuracion ltxv-13b-0.9.8-dev-fp8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev-fp8.yaml
- Configuracion ltxv-13b-0.9.8-distilled-fp8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-distilled-fp8.yaml
- Configuracion ltxv-2b-0.9.8-distilled: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled.yaml
- Configuracion ltxv-2b-0.9.8-distilled-fp8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled-fp8.yaml
- Flujo ComfyUI ltxv-13b-i2v-base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
- Flujo ComfyUI ltxv-13b-i2v-mixed-multiscale: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-mixed-multiscale.json
- Flujo ComfyUI ltxv-13b-i2v-base-fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base-fp8.json
- Flujo ComfyUI 13b distilled: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json
- Flujo ComfyUI 13b distilled fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base-fp8.json
- Pizarra de motion generation (ltxv-13b): https://app.ltx.studio/motion-workspace?videoModel=ltxv-13b
- Pizarra de motion generation (ltxv): https://app.ltx.studio/motion-workspace?videoModel=ltxv
