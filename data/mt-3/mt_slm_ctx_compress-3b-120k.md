# mt-3/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario mt-3 en Hugging Face. Está especializado en la tarea concreta de compresión de contexto dentro del entorno Microtensor, en la variante denominada ctx_compress-3b-120k. El modelo conserva la arquitectura del modelo base (etiquetada como granitemoehybrid) y cuenta con 3.191.396.096 parámetros totales según los pesos en safetensors, con un repositorio de 6,4 GB.

La relevancia de este modelo es acotada: se trata de un artefacto de investigación orientado a un benchmark o arena específica de compresión de contexto, no de un modelo generalista. Su interés principal reside en que parte de un modelo híbrido MoE de IBM (familia Granite 4.0) y lo adapta a una tarea de manipulación y condensación de contexto largo, un problema recurrente en pipelines de agentes y RAG.

La información pública disponible es muy limitada: la model card apenas remite a un fichero de receta de entrenamiento (training/recipe.json) y no detalla datos de entrenamiento, idiomas ni evaluación. La licencia es Apache 2.0, lo que facilita su reutilización, pero la ausencia de benchmarks publicados obliga a tratar cualquier afirmación de rendimiento con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (modelo híbrido MoE, según tag del repositorio) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre sugiere 120k, sin confirmación en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, etiquetada en el repositorio como granitemoehybrid. Se trata, por tanto, de una arquitectura híbrida con componentes de mezcla de expertos (MoE), aunque el número de parámetros activos no se especifica en la información disponible. El ajuste fino se orienta a la tarea ctx_compress-3b-120k del entorno Microtensor, según indica la model card.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. La model card remite únicamente a training/recipe.json dentro del repositorio, sin que se haya publicado un resumen de la receta en el texto disponible. Tampoco hay información sobre si se aplicaron técnicas como decodificación especulativa o atención lineal más allá de lo que herede del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Granite 4.0.
- Compresión de contexto: tarea específica para la que fue ajustado, orientada a condensar ventanas de contexto largas en el entorno Microtensor.
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base lo soporta, pero no se verifica en este ajuste).
- Razonamiento multi-paso y uso como agente: no confirmado para este ajuste concreto.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Compresión de contexto en pipelines RAG: el modelo puede condensar documentos recuperados o historiales de conversación antes de pasarlos a un modelo mayor, reduciendo el coste en tokens de entrada. Es adecuado por su ajuste específico a la tarea ctx_compress.
- Investigación en arenas de benchmark: sirve como referencia o participante en la arena Microtensor ctx_compress-3b-120k, permitiendo comparar estrategias de compresión de contexto entre modelos.
- Preprocesado de prompts largos: integrado como paso previo a un LLM de mayor tamaño, puede resumir o reestructurar contextos extensos para ajustarlos a ventanas más pequeñas.
- Experimentación académica sobre modelos híbridos MoE: al derivar de Granite 4.0 h-micro, permite estudiar el comportamiento de ajustes finos sobre arquitecturas híbridas en tareas acotadas.
- Prototipado de agentes con memoria: puede emplearse para gestionar la memoria a largo plazo de un agente, comprimiendo turnos anteriores antes de reinyectarlos en el contexto activo.
- Evaluación de técnicas de ajuste fino: útil como caso de estudio de cómo un fine-tune especializado modifica el comportamiento de un modelo base pequeño (3B) en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.191.396.096 parámetros, en FP16 se requieren aproximadamente 6,4 GB de pesos; en cuantización de 8 bits, alrededor de 3,2 GB; en 4 bits, en torno a 1,6-2 GB (estimaciones teóricas, no verificadas para este ajuste).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción en FP16; RTX 4090 o RTX 3090 para inferencia en consumer GPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que exista soporte para la arquitectura granitemoehybrid; conviene verificar la compatibilidad antes de desplegar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | no disponible | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 3B para compresión de contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible validar su calidad frente al modelo base ni frente a alternativas.
- Especialización estrecha: el ajuste está orientado a la tarea ctx_compress-3b-120k, por lo que su rendimiento en tareas generales puede degradarse respecto al base.
- Idiomas no documentados: no se confirma qué lenguas soporta ni con qué calidad.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación específica, debe asumirse un riesgo no cuantificado.
- Sesgos: no documentados; al heredar del modelo base, arrastra los sesgos de este sin que el ajuste los mitigue necesariamente.
- Contexto: el nombre sugiere 120k tokens, pero no hay confirmación en la model card; no debe asumirse esa ventana sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de ajuste, no detalladas.
- Madurez: 7 descargas y 0 likes en el momento de la consulta; proyecto de investigación sin señales de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt-3/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
