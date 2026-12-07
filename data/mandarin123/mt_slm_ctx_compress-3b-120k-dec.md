# mandarin123/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un modelo de lenguaje especializado desarrollado por el usuario mandarin123 (publicado bajo el identificador `mandarin123` en Hugging Face) que parte del modelo base `ibm-granite/granite-4.0-h-micro` de IBM. Su proposito concreto es generar el resumen de nueve encabezados de una sesion larga de agente, una tarea especifica dentro del arena denominado `ctx_compress-3b-120k-dec` de la plataforma Microtensor. No es un modelo de proposito general, sino un ajuste fino orientado a comprimir contexto de sesiones de agente en un formato estructurado de resumen.

Tecnicamente se trata de un fine-tune por LoRA sobre el modelo Granite 4.0 H Micro, con 3.191.396.096 parametros totales (aproximadamente 3,2 mil millones), empaquetado en safetensors con un tamano de repositorio de 12,8 GB. La arquitectura heredada es `granitemoehybrid`, lo que indica una arquitectura hibrida con componentes de mezcla de expertos (MoE) y posiblemente atencion hibrida, aunque los detalles concretos de la configuracion MoE no se especifican en la informacion disponible.

El modelo emplea una tecnica de promediado de pesos (weight average) al 0,5/0,5 en bfloat16 entre dos fine-tunes LoRA fusionados en el modelo base: un modelo de etapa 2 y una continuacion de etapa 3 del mismo. Los datos de entrenamiento provienen del dataset publico de arena `microtensor-io/ctx-compress-3b-120k` para las etapas 1 y 2, mientras que la etapa 3 anade sesiones de chat de SWE recortadas en distintos puntos y sesiones sinteticas. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida con MoE, heredada de Granite 4.0 H Micro) |
| Parametros totales | 3.191.396.096 (~3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del modelo base `ibm-granite/granite-4.0-h-micro` de IBM. Esta arquitectura combina componentes de mezcla de expertos (MoE) con atencion hibrida, aunque la informacion proporcionada no detalla el numero de expertos, la dimension del modelo ni la configuracion exacta de las capas. El modelo se carga mediante `AutoModelForCausalLM`, y todo el contenido bajo el directorio `training/` constituye el registro de entrenamiento.

El proceso de entrenamiento consistio en dos fine-tunes LoRA independientes sobre el modelo base, seguidos de un promediado de pesos al 0,5/0,5 en bfloat16. El primero corresponde a la etapa 2 del entrenamiento y el segundo a una continuacion de etapa 3 del mismo. Los datos de las etapas 1 y 2 provienen del dataset publico de arena `microtensor-io/ctx-compress-3b-120k` (split de entrenamiento), mientras que la etapa 3 incorpora sesiones de chat de SWE recortadas en distintos puntos y sesiones sinteticas adicionales. Los detalles completos de la receta se encuentran en `training/recipe.json`, `training/blend.json` y `training/data/sources.json`. No se especifica si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de resumenes estructurados de sesiones largas de agente en un formato de nueve encabezados.
- Compresion de contexto: transforma una sesion de agente extensa en un resumen compacto y organizado.
- Procesamiento de sesiones de chat de ingenieria de software (SWE) recortadas en distintos puntos.
- Generacion de texto autoregresiva estandar heredada del modelo base Granite 4.0 H Micro.
- Capacidad de carga mediante `AutoModelForCausalLM` para integracion en pipelines de Hugging Face Transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (aunque la tarea objetivo es el resumen de sesiones de agente).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de sesiones de agente largas: el modelo se usa para condensar una sesion completa de agente en un resumen de nueve encabezados, lo que permite a sistemas posteriores recuperar el estado de la conversacion sin reprocesar todo el historial. Es su tarea principal y para la que fue entrenado especificamente.
- Compresion de contexto en pipelines de agentes: en arquitecturas de agentes con ventanas de contexto limitadas, el modelo puede actuar como modulo de compresion que reduce el historial a un resumen estructurado antes de pasarlo al siguiente paso del agente.
- Documentacion automatica de sesiones de desarrollo: dado que la etapa 3 incorpora sesiones de chat de SWE, el modelo puede generar resumenes de sesiones de trabajo de ingenieria de software, capturando decisiones, cambios y estado del trabajo.
- Memoria a largo plazo en asistentes conversacionales: el resumen de nueve encabezados sirve como representacion persistente del estado de una conversacion multi-turno, util para asistentes que necesitan recordar el hilo de una sesion extensa.
- Preprocesamiento para recuperacion de informacion: los resumenes estructurados generados pueden indexarse y usarse como puntos de entrada para busqueda semantica sobre historiales de sesiones.
- Evaluacion de calidad de resumenes en arenas de modelos: al estar disenado para un arena concreto de Microtensor, puede emplearse como referencia o competidor en evaluaciones comparativas de compresion de contexto.
- Integracion en entornos de investigacion sobre compresion de contexto: el modelo y su receta de entrenamiento (promediado de LoRA en dos etapas) sirven como caso de estudio reproducible para investigar tecnicas de compresion de contexto en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,2 mil millones de parametros, en precision bfloat16 el modelo requiere aproximadamente 6,4 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 3,2 GB y en 4 bits unos 1,6 GB (estimaciones teoricas, no confirmadas en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 en bfloat16, y en GPUs profesionales como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, por el tamano de 3,2 B de parametros; en bfloat16 necesitaria al menos 8 GB de VRAM, por lo que cabria en RTX 3060 12 GB, RTX 4070 y superiores.
- Opciones de despliegue: al ser un modelo de Hugging Face con safetensors y carga via `AutoModelForCausalLM`, es compatible con Transformers, vLLM, TGI y llama.cpp (previa conversion a GGUF). No se confirma soporte explicito en Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | ~3,2 B | no disponible | Apache 2.0 | Hugging Face (mandarin123) |
| ibm-granite/granite-4.0-h-micro (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face (IBM) |
| Alternativas de ~3 B para compresion de contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos directamente comparables en la informacion proporcionada. El unico punto de referencia claro es su modelo base, `ibm-granite/granite-4.0-h-micro`, del que hereda arquitectura y licencia pero sobre el que anade la especializacion en resumen de sesiones de agente.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento esta orientado exclusivamente a la generacion del resumen de nueve encabezados de sesiones de agente; su rendimiento en tareas generales de lenguaje no esta documentado y probablemente sea inferior al del modelo base sin ajustar.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Granite 4.0 H Micro, podria heredar los sesgos de este, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, puede producir contenido no fiel a la sesion original, especialmente en resumenes de sesiones muy largas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada y los idiomas soportados no se detallan; la model card esta redactada en ingles y el dataset de entrenamiento parece orientado a sesiones en ingles.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion sin restricciones adicionales, manteniendo el aviso de copyright y licencia.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa ni resultados de benchmarks publicados; se recomienda evaluacion propia antes de desplegarlo en produccion.
- El promediado de pesos entre dos LoRA puede introducir inestabilidad no documentada; no se proporcionan metricas de calidad del blend.
- La fecha de creacion indicada (2026-12-06) es posterior a la fecha actual en muchos contextos, lo que sugiere que los metadatos pueden ser inconsistentes o que el modelo es muy reciente; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mandarin123/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Organizacion Microtensor: https://huggingface.co/microtensor-io
- Repositorio de entrenamiento (dentro del modelo): https://huggingface.co/mandarin123/mt_slm_ctx_compress-3b-120k-dec/tree/main/training
