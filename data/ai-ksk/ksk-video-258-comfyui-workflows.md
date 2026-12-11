# AI-KSK/ksk-video-258-comfyui-workflows

## Resumen

EverAnimate no es un modelo de pesos en sentido estricto, sino una coleccion de dos grafos de ComfyUI (generacion y edicion) publicados por el usuario AI-KSK bajo el identificador `AI-KSK/ksk-video-258-comfyui-workflows`. El objetivo declarado es extender la animacion de video con WanAnimate (Wan2.2 Animate 14B) mas alla de los veinte segundos, manteniendo la identidad del sujeto estable mediante memoria latente repartida en tres etapas. Los grafos se acompanan de los pesos auxiliares necesarios: el checkpoint `Wan2_2_Animate_14B_fp8_scaled_e4m3fn_KJ_v2_20260511`, el codificador de texto umt5-xxl en fp8, el VAE de Wan2.1 y el estimador de pose `sdpose_wholebody_fp16`.

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y su licencia figura como `other`, sin texto de licencia detallado. La relevancia practica esta en el flujo de trabajo: nueve LoRAs (incluidas tres especificas de etapa), inferencia en 4 pasos con CFG 1 y sampler `lcm`, y una configuracion de salida de 1280x720 a 25 fps. Es material de tutorial y reproduccion, no un modelo entrenado desde cero.

La model card remite a un tutorial original en Bilibili y YouTube, y a espejos del flujo en ModelScope y Civitai. Incluye ademas enlaces de afiliado a RunningHub y a una plataforma de API (88API), que el autor declara explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (flujo ComfyUI sobre Wan2.2 Animate 14B; difusion de video) |
| Parametros totales | no disponible (el checkpoint base se etiqueta como 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (checkpoint `fp8_scaled_e4m3fn`), fp8 para umt5-xxl, fp16 para `sdpose_wholebody` |
| Idiomas soportados | en |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | grafos ComfyUI (JSON) y checkpoints referenciados; formato de fichero de pesos no especificado |

## Arquitectura y entrenamiento

No se proporciona informacion sobre arquitectura interna ni sobre el proceso de entrenamiento del modelo base Wan2.2 Animate 14B. Lo que describe la model card es la orquestacion del pipeline: dos grafos de ComfyUI, uno de generacion con 66 nodos y otro de edicion con 79 nodos, que encadenan tres etapas con memoria latente para preservar la identidad del sujeto a lo largo de clips de mas de veinte segundos. El control de movimiento se delega en un backend de pose configurable, recomendandose SDPose (`sdpose_wholebody_fp16`) para movimiento complejo.

La innovacion tecnica declarada es esa memoria latente entre etapas combinada con tres LoRAs especificas de etapa, sobre un total de nueve LoRAs cargadas simultaneamente. La generacion usa 4 pasos de muestreo con CFG 1 y el sampler `lcm`, lo que reduce coste de inferencia frente a configuraciones de mas pasos. No se indican tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de video animado a partir de referencias, con control de pose.
- Edicion de video de referencia mediante un conmutador booleano en el grafo de edicion.
- Coherencia de identidad en clips largos (mas alla de 20 segundos) gracias a la memoria latente en tres etapas.
- Control de movimiento por backend de pose seleccionable por indice; SDPose para movimientos complejos.
- Salida configurable a 1280x720 y 25 fps, con el numero de bucles derivado de la expresion.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del ingles declarado.
- No se documentan capacidades de audio.

## Casos de uso

- Animacion de personajes con identidad consistente: usar el grafo de generacion con las tres LoRAs de etapa para producir clips de mas de veinte segundos donde el rostro y la ropa del sujeto no deriven entre etapas.
- Edicion de video de referencia: activar el booleano de edicion en el grafo de 79 nodos para modificar un clip existente conservando la identidad del sujeto original.
- Previsualizacion rapida de animaciones: la configuracion de 4 pasos con CFG 1 y `lcm` permite iterar borradores a 1280x720 y 25 fps antes de un render mas costoso.
- Transferencia de movimiento desde video: seleccionar SDPose como backend para bailes o gestos complejos donde el estimador de pose simple falla.
- Prototipado de pipelines de video generativo en ComfyUI: importar los grafos como plantilla y sustituir componentes (VAE, codificador de texto, LoRAs) para experimentar con variantes.
- Reproduccion de tutoriales y formacion: los grafos sirven como material didactico para entender el encadenado por etapas con memoria latente en ComfyUI.
- Evaluacion de infraestructura para video generativo: medir el coste real de cargar nueve LoRAs sobre un modelo de 14B en fp8 antes de comprometer hardware en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. La propia model card advierte que "nueve LoRAs sobre un modelo de 14B es un compromiso de VRAM", sin cifras.
- GPU recomendadas: no disponibles. El uso de un checkpoint de 14B en fp8 y de `sdpose_wholebody_fp16` sugiere GPU de gama alta, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos que permitan afirmar que quepa en una RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: ComfyUI como entorno principal; los grafos se importan directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este flujo de difusion de video).
- Latencia y throughput: no disponibles. Solo se conoce la configuracion de muestreo (4 pasos, CFG 1, sampler `lcm`), que reduce el coste frente a mas pasos, pero sin cifras de tiempo por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverAnimate (este repo) | 14B (checkpoint base) | no disponible | Flujo ComfyUI de video con memoria latente multi-etapa | other | Hugging Face, ModelScope, Civitai |
| Wan2.2 Animate 14B (base) | 14B | no disponible | Difusion de video con control de pose | no disponible en la informacion | Referenciado como dependencia |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros flujos de video generativo de la misma categoria.

## Limitaciones y advertencias

- La edicion de referencia es una adaptacion del autor, no una ruta oficialmente soportada por el modelo base.
- Los rostros pequenos permanecen borrosos por presupuesto de pixeles, segun reconoce la propia model card.
- Cargar nueve LoRAs sobre un modelo de 14B implica un consumo de VRAM elevado y no cuantificado.
- Licencia `other` sin texto publicado: no hay garantias claras para uso comercial; conviene contactar con el autor antes de desplegar en produccion.
- El repositorio no contiene pesos propios (tamano 0.0 GB); depende de checkpoints externos cuya disponibilidad y licencia no se detallan.
- Cero descargas y cero likes: sin validacion de la comunidad en el momento de la consulta.
- Idioma declarado unicamente ingles; el material de tutorial esta parcialmente en chino (Bilibili, ModelScope).
- Riesgo de alucinacion visual y de deriva de identidad no cuantificado; la memoria latente mitiga pero no elimina el problema.
- La model card incluye enlaces de afiliado (RunningHub, 88API) que benefician al autor; no afectan al contenido tecnico pero deben tenerse en cuenta al evaluar recomendaciones.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-258-comfyui-workflows
- Tutorial original en Bilibili: https://www.bilibili.com/video/BV1oyET6cEqb/
- Tutorial en YouTube: https://youtu.be/LYXVVBvu8P0
- RunningHub (generacion de video largo): https://www.runninghub.ai/post/2063934460369915905/?inviteCode=rh-v1111
- RunningHub (edicion de video largo): https://www.runninghub.ai/post/2063900132327907330/?inviteCode=rh-v1111
- RunningHub China continental: https://www.runninghub.cn/post/2063934460369915905/?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-258-comfyui-workflows
- Civitai (edicion de video largo): https://civitai.com/models/3066148
- Civitai (generacion de video largo): https://civitai.com/models/3066149
- Coleccion Quark del autor: https://pan.quark.cn/s/f2a5b3c4de5a
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
