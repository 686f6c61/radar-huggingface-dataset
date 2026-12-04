# ctxlab-a/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario ctxlab-a en Hugging Face. Su proposito declarado es especializarse en la tarea de compactacion de sesiones de agente (agent session compaction) dentro de la arena ctx_compress-3b-120k de la plataforma Microtensor. Se trata, por tanto, de un modelo de nicho orientado a resumir y comprimir el historial de una sesion de agente para que quepa en la ventana de contexto de un modelo posterior.

El modelo parte de una arquitectura hibrida de tipo granitemoehybrid (familia Granite 4.0 de IBM), con un total de 3.191.396.096 parametros almacenados en safetensors y un repositorio de 6,4 GB en precision bf16. El ajuste se realizo con LoRA de rango 64 fusionado sobre el modelo base, segun indica la model card.

Su relevancia es limitada fuera del contexto de la arena: cuenta con 11 descargas, ningun like y una licencia no estandar (microtensor-submission) que remite a los terminos de Microtensor. La informacion publica disponible es muy escasa y no se detallan idiomas, contexto efectivo ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida tipo granitemoehybrid (familia IBM Granite 4.0) |
| Parametros totales | 3.191.396.096 (3,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta del modelo sugiere 120k, sin confirmacion en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), con enlace a los terminos de Microtensor |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, identificada en las etiquetas como granitemoehybrid, es decir, una arquitectura hibrida de la familia Granite 4.0 de IBM. No se especifica en la informacion disponible el detalle interno de atencion, el numero de expertos ni la composicion exacta de las capas.

El metodo de entrenamiento fue un ajuste fino supervisado con LoRA de rango 64, fusionado posteriormente en los pesos y almacenado en bf16. La receta completa se referencia en el archivo training/recipe.json del repositorio. Los datos de entrenamiento corresponden al conjunto publico de estudio de la arena, microtensor-io/ctx-compress-3b-120k, en su split de entrenamiento. No se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Compactacion de sesiones de agente: la tarea principal para la que fue ajustado, orientada a resumir el historial de una sesion y reducir su longitud.
- Generacion de texto: capacidad heredada del modelo base Granite 4.0.
- Razonamiento y codigo: presumiblemente heredadas del base, aunque no se documentan en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: orientado al contexto de agentes, pero sin detalle sobre capacidades agenticas propias.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Compactacion de historial en agentes de larga duracion: el modelo puede recibir el transcript de una sesion de agente y generar una version resumida que preserve la informacion relevante, reduciendo el consumo de contexto en llamadas posteriores.
- Pipeline de memoria de agentes: integrado como paso de preprocesado antes de invocar un modelo mayor, permite mantener sesiones largas dentro de los limites de contexto del modelo principal.
- Evaluacion en la arena ctx_compress-3b-120k: su uso natural es participar en la arena de Microtensor para la que fue entrenado y comparar su rendimiento frente a otras propuestas.
- Investigacion sobre compresion de contexto: util como referencia reproducible para estudiar tecnicas de resumen de sesiones con ajuste fino supervisado sobre un modelo de 3B.
- Prototipado de asistentes con memoria acotada: en entornos de recursos limitados, un modelo de 3,19 mil millones de parametros puede desplegarse en hardware modesto para gestionar la compactacion de contexto.
- Filtrado y destilacion de trazas de agente: puede emplearse para condensar logs de interaccion antes de almacenarlos o analizarlos, reduciendo el volumen de datos retenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100 o H100 para contextos largos y throughput alto; RTX 4090, RTX 3090 o similares con 24 GB para uso general.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en cuantizacion, y en 16-24 GB en bf16 con contextos moderados.
- Opciones de despliegue: al ser un modelo safetensors con arquitectura hibrida, requiere frameworks compatibles con la familia Granite 4.0; no se confirma soporte en llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 mil millones | no disponible | microtensor-submission | Hugging Face, 11 descargas |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face, modelo publico de IBM |
| Alternativas de compaction especializadas | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su modelo base, del que hereda arquitectura y pesos antes del ajuste LoRA. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Informacion publica muy escasa: la model card apenas detalla idiomas, contexto, datos de entrenamiento o evaluacion.
- Licencia no estandar: la licencia microtensor-submission remite a los terminos de Microtensor, lo que puede restringir el uso comercial y requiere revision legal antes de produccion.
- Especializacion estrecha: el ajuste esta orientado a la tarea de compactacion de sesiones en una arena concreta, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de resumen de sesiones puede omitir o distorsionar informacion critica del historial.
- Sesgos conocidos: no documentados en la informacion disponible; se heredarian en parte los del modelo base Granite 4.0.
- Limitaciones de contexto e idioma: no disponibles.
- Madurez: con 11 descargas y ningun like, no hay evidencia de uso en produccion ni validacion externa.
- Compatibilidad de despliegue: al tratarse de una arquitectura hibrida, conviene verificar el soporte real en el framework elegido antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctxlab-a/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
