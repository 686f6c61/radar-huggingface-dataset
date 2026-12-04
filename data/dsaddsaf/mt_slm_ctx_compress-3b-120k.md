# dsaddsaf/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un ajuste fino supervisado del modelo `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario `dsaddsaf` en Hugging Face. Su proposito declarado es especializarse en la tarea de compactacion de sesiones de agente (agent session compaction) dentro de la arena `ctx_compress-3b-120k` de la plataforma Microtensor, es decir, resumir y comprimir el historial de una conversacion o sesion de agente preservando la informacion relevante para continuar la tarea.

El modelo parte de una arquitectura hibrida de tipo MoE (granitemoehybrid) con aproximadamente 3.190 millones de parametros totales, aunque el numero de parametros activos no se detalla en la informacion disponible. El repositorio ocupa 6,4 GB en formato safetensors en bf16, lo que concuerda con el tamano declarado.

Se trata de un modelo de nicho con muy poca traccion (9 descargas y 0 likes en el momento de la consulta) y una licencia no estandar (`microtensor-submission`) que remite a los terminos de Microtensor Cloud. Su relevancia practica es limitada fuera del contexto de esa arena concreta, pero resulta ilustrativo como ejemplo de ajuste fino orientado a compresion de contexto en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (granitemoehybrid), derivado de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del arena sugiere 120k, sin confirmacion oficial) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (terminos en microtensor.cloud/terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `ibm-granite/granite-4.0-h-micro` (revision `d5f01a3ea75f`), un transformer hibrido con mezcla de expertos. El ajuste se realizo mediante supervisicion fina (SFT) con LoRA de rango 64, posteriormente fusionado en los pesos y guardado en bf16. El autor referencia un archivo `training/recipe.json` con los detalles de la receta, aunque su contenido no forma parte de la informacion disponible.

Los datos de entrenamiento corresponden al split de entrenamiento del conjunto publico `microtensor-io/ctx-compress-3b-120k`, disenado especificamente para la tarea de compactacion de sesiones de agente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla de la herencia del modelo base.

## Capacidades

- Compactacion de sesiones de agente: la funcion principal para la que fue ajustado, resumiendo historiales largos de conversacion en representaciones mas cortas.
- Generacion de texto y resumenes: capacidad heredada del modelo base Granite 4.0.
- Razonamiento multi-paso: presumiblemente conservado del modelo base, aunque no hay evaluacion especifica disponible.
- Soporte de tool calling: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se documentan idiomas soportados.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Compactacion de contexto en agentes conversacionales: el modelo se usaria para resumir el historial acumulado de una sesion de agente y reducir el consumo de tokens en la ventana de contexto, manteniendo los datos esenciales para continuar la tarea.
- Gestion de memoria a largo plazo en asistentes: integraria un paso de compresion periodica del estado de la conversacion para permitir sesiones prolongadas sin desbordar el contexto del modelo principal.
- Pipelines de agentes con multiples pasos: permitiria condensar resultados intermedios de herramientas y observaciones antes de pasarlos al modelo planificador.
- Investigacion en compresion de contexto: util como punto de partida o referencia para experimentos sobre summarization orientada a agentes.
- Evaluacion comparativa en la arena Microtensor: su uso natural es participar en el benchmark `ctx_compress-3b-120k` y comparar recetas de ajuste.
- Prototipado de sistemas de memoria episodica: para almacenar resumenes comprimidos de interacciones previas en bases de datos o indices vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 3,2 GB de pesos, viable en GPUs consumer de 6-8 GB.
- Cuantizacion a 4 bits: alrededor de 1,6-2 GB de pesos, viable en GPUs consumer de 4-6 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para inferencia comoda; A100 o H100 para despliegue en produccion o contextos muy largos.
- Opciones de despliegue: al ser un modelo derivado de Granite con arquitectura hibrida MoE, conviene verificar compatibilidad con vLLM, TGI, llama.cpp u Ollama antes de usarlo; la informacion disponible no confirma soporte en ninguna de estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B (MoE hibrido) | no disponible | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (MoE hibrido) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos especializados en compactacion de contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no estandar: `microtensor-submission` remite a los terminos de Microtensor Cloud; es imprescindible revisarlos antes de cualquier uso comercial.
- Traccion minima: 9 descargas y 0 likes, sin validacion comunitaria ni evaluaciones independientes.
- Especializacion estrecha: ajustado para compactacion de sesiones de agente; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin documentacion de idiomas: no se confirma soporte multilingue ni el comportamiento en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos, especialmente al resumir contextos largos donde puede omitir o inventar detalles.
- Falta de datos de entrenamiento: no se especifican tokens, composicion ni procesos de alineacion, lo que dificulta evaluar sesgos.
- Compatibilidad de despliegue no confirmada: la arquitectura hibrida MoE puede requerir versiones especificas de los motores de inferencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsaddsaf/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
- Dataset de entrenamiento (referenciado): https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
