# marsplan0624/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tuning) del modelo IBM Granite 4.0 H Micro, publicado por el usuario marsplan0624 en Hugging Face. Se trata de un modelo especializado en una tarea muy concreta: la compactacion de sesiones de agentes de programacion (agent session compaction). El modelo lee una sesion de agente de hasta 122.880 tokens y genera un resumen de compactacion estructurado en nueve encabezados. No es un modelo de proposito general, sino una herramienta de infraestructura para pipelines de agentes que necesitan reducir el contexto de forma controlada.

El modelo parte de la arquitectura hibrida de Granite 4.0 H Micro, que combina atencion con capas de espacio de estados (Mamba). Cuenta con 3.191.396.096 parametros totales, segun los pesos en safetensors, y se distribuye en formato bf16 con un tamano de repositorio de 25,5 GB. El entrenamiento se realizo mediante LoRA con rango 64 y alpha 128 sobre las proyecciones de atencion (q/k/v/o), la proyeccion de entrada de Mamba y la MLP compartida, fusionado en float32 y guardado en bf16.

Su relevancia es acotada pero clara: forma parte del ecosistema Microtensor, una arena de evaluacion de modelos, y esta disenado para una competicion concreta (ctx_compress-3b-120k). Para desarrolladores que construyen agentes de codigo con ventanas de contexto largas, este tipo de modelo resuelve el problema de resumir sesiones extensas sin recurrir a un modelo generalista mas grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba (granitemoehybrid) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (ventana de entrada de la tarea) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a terminos de Microtensor |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f), emplea una arquitectura hibrida que combina bloques de atencion con capas de espacio de estados del tipo Mamba. El ajuste se realizo con LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atencion q/k/v/o, a la proyeccion de entrada de Mamba (in_proj) y a la MLP compartida. Los adaptadores se fusionaron en float32 y el checkpoint final se guardo en bf16.

El entrenamiento utiliza el split de entrenamiento del dataset de la arena microtensor-io/ctx-compress-3b-120k, con objetivos construidos a partir de etiquetas (label-built targets) y sin modelo profesor (no teacher model). La tarea consiste en leer una sesion de agente de codigo de hasta 122.880 tokens y producir un resumen de compactacion con nueve encabezados. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Compactacion de sesiones de agentes: lee sesiones de codigo de hasta 122.880 tokens y genera un resumen estructurado en nueve encabezados.
- Generacion de texto orientada a resumenes tecnicos de contexto largo.
- Carga directa con AutoModelForCausalLM, lo que facilita su integracion en pipelines existentes.
- Capacidad de razonamiento multi-paso limitada a la tarea de compactacion; no esta disenado como modelo conversacional general.
- Soporte de tool calling: no disponible.
- Soporte de agentes: el modelo es una pieza auxiliar dentro de pipelines de agentes, no un agente autonomo.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo thinking, vision o audio no disponibles.

## Casos de uso

- Compactacion de contexto en agentes de codigo: el modelo resume sesiones de hasta 122.880 tokens en un formato de nueve encabezados, lo que permite a un agente continuar trabajando tras agotar su ventana de contexto sin perder informacion critica.
- Reduccion de costes en pipelines de agentes: al sustituir llamadas a modelos generalistas grandes por este modelo de 3B especializado, se reduce el coste por compactacion manteniendo un formato de salida consistente.
- Archivado estructurado de sesiones: el resumen en nueve encabezados sirve como registro legible y uniforme de sesiones de desarrollo, util para auditoria o revision posterior.
- Integracion en flujos de CI/CD para agentes: el modelo puede ejecutarse como paso de post-procesamiento que condensa logs de sesion antes de almacenarlos o pasarlos a otro modelo.
- Evaluacion comparativa en la arena Microtensor: sirve como referencia para medir la calidad de compactacion frente a otros modelos en la tarea ctx_compress-3b-120k.
- Prototipado de sistemas de memoria para agentes: el formato de salida fijo facilita experimentar con estrategias de memoria a largo plazo en asistentes de programacion.
- Despliegue en entornos con recursos limitados: con 3,2 mil millones de parametros, es viable en una unica GPU de consumo para tareas de resumen por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas memoria para el contexto; con 122.880 tokens de entrada la KV cache y el estado de Mamba incrementan notablemente el consumo, por lo que se recomienda al menos 24 GB para contextos completos.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; seria necesario generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB o H100 para contextos maximos; RTX 4090 (24 GB) para contextos reducidos o procesamiento por lotes.
- GPU de consumo: cabe en RTX 4090 y potencialmente en GPUs de 16 GB con contextos mas cortos, aunque no hay datos verificados.
- Opciones de despliegue: vLLM o TGI para servir el modelo; llama.cpp u Ollama requeririan conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | 122.880 tokens | Compactacion de sesiones | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Modelos generalistas de 3B (p. ej. Llama 3.2 3B) | ~3 B | 128.000 tokens | Proposito general | licencia propia | Hugging Face |

La comparacion directa con alternativas especializadas en compactacion de contexto no esta disponible en la informacion proporcionada. El modelo base Granite 4.0 H Micro es la referencia natural, con licencia Apache 2.0 mas permisiva y capacidades generales, mientras que este ajuste esta restringido a la tarea de compactacion y a los terminos de Microtensor.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de compactacion de sesiones de agentes su rendimiento no esta garantizado.
- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor, que pueden limitar el uso comercial; es necesario revisarlos antes de produccion.
- Idiomas soportados no documentados: no hay garantia de calidad en castellano u otros idiomas distintos del usado en el entrenamiento.
- Riesgo de alucinacion en resumenes: al ser un modelo de resumen generativo, puede omitir o distorsionar detalles de la sesion original.
- Sin datos de benchmarks publicados: no es posible validar su calidad frente a alternativas con evidencia empirica.
- Contexto maximo de 122.880 tokens: sesiones mas largas requeriran truncado o division, con perdida potencial de informacion.
- Sin versiones cuantizadas oficiales: el despliegue eficiente requiere conversion manual.
- Repositorio con muy pocas descargas (12) y sin likes: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marsplan0624/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
