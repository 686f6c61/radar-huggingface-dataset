# hanzoai/zen-guard-gen-8b

## Resumen

`zen-guard-gen-8b` es un modelo generativo de seguridad de contenido y guardrail de politicas perteneciente a la coleccion Zen Guard de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y la Zoo Labs Foundation (501(c)(3)). La version `hanzoai/zen-guard-gen-8b` es una edicion empresarial y agentica derivada por fine-tuning del maestro canonico `zenlm/zen-guard-gen-8b`, distribuida para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo cuenta con 8.190.735.360 parametros (aproximadamente 8,2 mil millones) en formato safetensors, con un tamano de repositorio de 16,4 GB. Segun los metadatos del Hub esta etiquetado con la arquitectura `qwen3`, lo que lo situa en la familia de transformers densos de Qwen 3, aunque la model card no detalla configuracion interna (capas, dimensiones, cabezas de atencion) ni longitud de contexto.

Su relevancia radica en que ofrece una alternativa de pesos abiertos bajo licencia Apache 2.0 para tareas de moderacion y aplicacion de politicas en entornos de agentes y produccion, un nicho donde predominan soluciones propietarias o clasificadores cerrados. No obstante, la informacion publicada es muy limitada: no hay datos de entrenamiento, benchmarks, contexto ni idiomas mas alla del ingles declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en metadatos del Hub; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los metadatos del Hub incluyen la etiqueta `qwen3`, lo que sugiere que el modelo base pertenece a la familia Qwen 3, pero no se especifican numero de capas, dimension de ocultacion, mecanismo de atencion, uso de Grouped Query Attention ni si emplea alguna variante hibrida. El unico dato estructural confirmado es el total de parametros (8.190.735.360) y que se trata de un modelo denso, dado que no se declara configuracion MoE.

Tampoco hay informacion sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo ajuste por instrucciones, RLHF o DPO, ni que tecnicas de alineacion se aplicaron. Se sabe unicamente que `hanzoai/zen-guard-gen-8b` es un fine-tune de `zenlm/zen-guard-gen-8b` (relacion `base_model:finetune` en los metadatos), orientado a una distribucion empresarial y agentica. No se documenta ninguna innovacion tecnica como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto orientada a evaluacion de seguridad de contenido y aplicacion de politicas (tags `safety`, `guardrail`, `moderation`).
- Clasificacion y filtrado de contenido potencialmente danino como caso de uso principal implicito en su denominacion como guardrail.
- Generacion de texto conversacional (tag `conversational`).
- Compatibilidad con text-generation-inference y `endpoints_compatible`, segun etiquetas del Hub.
- Uso en pipelines agenticos dentro de `hanzo-engine` y `api.hanzo.ai`, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de vision o audio: no disponibles.
- Multilingue: solo ingles declarado.

## Casos de uso

- Filtrado de entrada y salida en agentes autonomos: el modelo puede actuar como capa de moderacion antes de reenviar prompts de usuario al LLM principal y despues de generar respuestas, evitando contenido que viole politicas. Es adecuado por su etiquetado explicito como guardrail y su integracion con `hanzo-engine`.
- Moderacion de comunidades y plataformas de contenido generado por usuario: clasificar publicaciones o comentarios como seguros o inseguros en un pipeline batch o en tiempo real. La licencia Apache 2.0 permite uso comercial sin royalties.
- Guardarrail en pipelines de atencion al cliente automatizada: comprobar respuestas generadas antes de mostrarlas al cliente, reduciendo riesgo reputacional. Su tamano de 8 B permite despliegue en GPU media.
- Evaluacion de seguridad en datasets sinteticos: etiquetar muestras generadas por otros modelos para construir conjuntos de evaluacion o fine-tuning. Aprovecha la naturaleza generativa del modelo (text-generation) frente a clasificadores de una sola etiqueta.
- Puerta de seguridad en entornos de desarrollo con codigo generado: revision de prompts y respuestas en asistentes de programacion para evitar fuga de secretos o instrucciones maliciosas, siempre que se valide con tests propios.
- Cumplimiento normativo en flujos internos: como componente auditable de una cadena de moderacion en servicios expuestos via `api.hanzo.ai`, con licencia permisiva y pesos abiertos que facilitan la inspeccion.
- Enrutado previo a modelos principales: usar el modelo para decidir si una peticion debe rechazarse o derivarse a revision humana antes de consumir recursos del LLM de generacion general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16,4 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 18-22 GB segun la longitud de secuencia.
- VRAM en cuantizacion de 8 bits: aproximadamente 8-10 GB.
- VRAM en cuantizacion de 4 bits: aproximadamente 5-7 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para produccion con concurrencia; A10G 24 GB o RTX 4090 24 GB validas para inferencia en BF16 con batches pequenos.
- Consumidoras: cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) en BF16 y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: la model card muestra unicamente `transformers` con `AutoModelForCausalLM`. Los tags del Hub indican compatibilidad con text-generation-inference y endpoints compatibles. Soporte de vLLM, llama.cpp, Ollama o TGI no esta confirmado en la documentacion publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-guard-gen-8b | 8,19 B | No disponible | Guardrail / moderacion generativa | Apache 2.0 | Hugging Face |
| zenlm/zen-guard-gen-8b | No disponible | No disponible | Guardrail / moderacion generativa | Apache 2.0 (segun maestro) | Hugging Face |
| Alternativas de guardrails abiertos de ~8 B (p. ej. Llama Guard de Meta) | No disponible en esta ficha | No disponible | Moderacion | No disponible en esta ficha | No disponible |

La unica comparativa solida que permite la informacion disponible es con su modelo maestro `zenlm/zen-guard-gen-8b`, del cual deriva por fine-tuning. No se dispone de datos verificados de parametros, contexto o rendimiento de alternativas como para emitir una tabla comparativa completa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; por su naturaleza generativa puede producir clasificaciones inconsistentes o justificaciones inventadas en tareas de moderacion.
- Cobertura idiomatica: solo ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no declarada, por lo que no es posible garantizar ventanas largas para documentos completos en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por atribuciones adicionales.
- Ausencia de benchmarks: no hay resultados publicados que permitan verificar tasas de falsos positivos o falsos negativos, criticas en un guardrail; es necesario evaluar con datasets propios antes de produccion.
- Metadatos escasos: la arquitectura no se describe mas alla de la etiqueta `qwen3`; sin configuracion oficial, el soporte en motores de inferencia (vLLM, llama.cpp) no esta garantizado.
- Modelo derivado: la edicion Hanzo puede divergir del maestro en comportamiento empresarial; no se documenta que cambios introduce el fine-tuning.
- Descargas y likes: 0 y 0 en el momento de la consulta, lo que indica ausencia de validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face (edicion Hanzo): https://huggingface.co/hanzoai/zen-guard-gen-8b
- Modelo maestro: https://huggingface.co/zenlm/zen-guard-gen-8b
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Hanzo Cloud / API: https://hanzo.ai y https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
