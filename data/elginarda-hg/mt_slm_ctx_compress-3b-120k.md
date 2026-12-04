# elginarda-hg/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado del modelo IBM Granite 4.0 H Micro, publicado por el usuario elginarda-hg. Su proposito es muy concreto: generar el resumen estructurado en nueve encabezados de una sesion larga de agente, una tarea que el autor enmarca dentro de la arena "ctx_compress-3b-120k" de la plataforma Microtensor. No es un modelo de proposito general, sino un especialista entrenado para comprimir contexto de sesiones de agente en un formato de resumen fijo.

El modelo conserva la arquitectura del base, un hibrido MoE (etiquetado como granitemoehybrid) con 3.191.396.096 parametros totales y pesos en bfloat16. El ajuste se realizo mediante LoRA de rango 64 aplicado a todas las capas lineales y posteriormente fusionado en los pesos base, de modo que el repositorio se carga directamente con AutoModelForCausalLM sin adaptadores separados. Los datos de entrenamiento provienen del split de entrenamiento del dataset publico de la arena.

Su relevancia es limitada y muy acotada: se trata de un artefacto de investigacion con 7 descargas y ningun "like" en el momento de la consulta, orientado a un benchmark especifico de compresion de contexto. Resulta util como referencia para quien trabaje con resumenes de sesiones de agente o quiera reproducir el pipeline de ajuste, pero no como sustituto de un modelo conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrido MoE, segun etiqueta del repositorio) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 120k, sin confirmacion en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro, en la revision d5f01a3ea75f088947be3aae039f4ad52837dfde. La etiqueta del repositorio lo clasifica como granitemoehybrid, lo que indica una arquitectura hibrida con componentes de mezcla de expertos heredada del base; la model card no detalla la distribucion de expertos ni el numero de parametros activos por token. Los pesos se almacenan en bfloat16 y el repositorio ocupa 6,4 GB.

El entrenamiento consistio en un ajuste fino con LoRA de rango 64 aplicado a todas las capas lineales, con posterior fusion en los pesos base. La receta completa se conserva en training/recipe.json dentro del repositorio. Los datos proceden del split de entrenamiento del dataset publico microtensor-io/ctx-compress-3b-120k. La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO; tampoco se mencionan innovaciones tecnicas adicionales mas alla del propio ajuste.

## Capacidades

- Generacion de resumenes estructurados de sesiones largas de agente en un formato fijo de nueve encabezados.
- Compresion de contexto: sintetiza el contenido de una sesion extensa en un resumen manejable.
- Generacion de texto en el formato especifico de la arena ctx_compress-3b-120k.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo esta especializado en resumir sesiones de agente, no en ejecutar tareas de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Resumen de sesiones de agente: el modelo genera el resumen de nueve encabezados de una sesion larga, lo que permite conservar el estado de una conversacion o tarea sin arrastrar todo el historial en el contexto.
- Compresion de contexto en pipelines de agentes: integrado como paso previo a la llamada al modelo principal, reduce el numero de tokens enviados y el coste asociado por sesion.
- Evaluacion de la arena ctx_compress-3b-120k: sirve como referencia para comparar estrategias de compresion de contexto dentro de ese benchmark.
- Reproduccion de pipelines de ajuste: el repositorio incluye la receta de entrenamiento en training/recipe.json, util para replicar el proceso de LoRA fusionado sobre Granite 4.0 H Micro.
- Investigacion sobre resumenes estructurados: permite estudiar como un modelo pequeno se adapta a un formato de salida fijo con encabezados predefinidos.
- Prototipado de memoria a largo plazo en asistentes: el resumen generado puede almacenarse como memoria persistente entre turnos de una sesion de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 6,4 GB solo para los pesos, mas overhead de activaciones y cache KV; un calculo conservador situa el minimo practico en 8-10 GB.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 3,2-4 GB para pesos.
- VRAM estimada con cuantizacion a 4 bits: aproximadamente 1,6-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza, siempre que exista una version GGUF o AWQ (no publicada en el repositorio).
- Opciones de despliegue: transformers con AutoModelForCausalLM (metodo documentado por el autor); vLLM, TGI, llama.cpp u Ollama requeririan conversion previa, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | no disponible | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Modelos especializados en compresion de contexto de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base, del que este ajuste hereda arquitectura, tamano y licencia, y al que anade la especializacion en el formato de resumen de la arena.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para producir el resumen de nueve encabezados de la arena ctx_compress-3b-120k; fuera de ese formato su comportamiento no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el base, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de resumen de sesiones largas existe riesgo de omitir o inventar detalles del historial.
- Limitaciones de contexto e idioma: la model card no confirma la ventana de contexto real ni los idiomas soportados; el sufijo "120k" del nombre no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento microtensor-io/ctx-compress-3b-120k antes de un despliegue en produccion.
- Madurez: 7 descargas y ningun "like" en el momento de la consulta; sin benchmarks publicados ni validacion externa.
- Despliegue: solo se documenta la carga con AutoModelForCausalLM; no hay versiones GGUF, AWQ ni GPTQ publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elginarda-hg/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Receta de entrenamiento: training/recipe.json dentro del repositorio del modelo
- Plataforma Microtensor: no disponible
