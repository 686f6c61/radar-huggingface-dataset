# aurora1001/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario aurora1001 para la tarea de compactación de sesiones de agentes de programación (agent session compaction) dentro de la arena Microtensor, bajo la variante `ctx_compress-3b-120k`. El modelo parte del base ibm-granite/granite-4.0-h-micro (Apache 2.0) y se ha afinado mediante LoRA para leer una sesión de agente de codificación de hasta 122.880 tokens y producir un resumen de compactación estructurado en nueve encabezados.

La relevancia del modelo es acotada y muy específica: no es un modelo de propósito general, sino una pieza de infraestructura para pipelines de agentes que necesitan comprimir el historial de una sesión larga en un resumen manejable, preservando la información esencial para continuar el trabajo. Su arquitectura hereda la del modelo base Granite 4.0 H Micro, un híbrido Mamba-Transformer, y el ajuste se aplicó sobre las proyecciones de atención (q/k/v/o), la proyección de entrada de Mamba y el MLP compartido.

El modelo tiene 3.191.396.096 parámetros totales y un repositorio de 6,4 GB en formato safetensors. Su licencia es `microtensor-submission` (other), lo que condiciona fuertemente su uso comercial. No se dispone de información sobre idiomas soportados, pipeline declarado ni resultados de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer (granitemoehybrid), derivada de ibm-granite/granite-4.0-h-micro |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 122.880 tokens de entrada (según la tarea de la arena) |
| Tipos de cuantización | no disponible (pesos guardados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other); modelo base Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida Mamba-Transformer del base Granite 4.0 H Micro, identificada en los tags como `granitemoehybrid`. Sobre esa base se aplicó un ajuste LoRA con rango 64 y alpha 128, dirigido a las proyecciones de atención q/k/v/o, la proyección de entrada de Mamba (`in_proj`) y el MLP compartido. Los adaptadores se fusionaron en float32 y el resultado se guardó en bf16.

El entrenamiento utilizó el split de train del dataset de la arena `microtensor-io/ctx-compress-3b-120k`, con objetivos construidos a partir de etiquetas (label-built targets) y sin modelo profesor (no teacher model). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La tarea concreta es de compactación: dado un historial de sesión de agente de codificación de hasta 122.880 tokens, generar un resumen de compactación con nueve encabezados.

## Capacidades

- Compactación de sesiones de agentes de codificación: lee un historial de hasta 122.880 tokens y produce un resumen estructurado en nueve encabezados.
- Generación de resúmenes técnicos orientados a preservar el estado de una sesión de trabajo.
- Manejo de contexto largo de hasta 122.880 tokens de entrada, adecuado para historiales de agente extensos.
- Carga mediante `AutoModelForCausalLM` desde el directorio raíz del repositorio.
- No se dispone de información sobre soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio o modo de razonamiento explícito.

## Casos de uso

- Compactación de historial en agentes de codificación: el modelo resume sesiones de hasta 122.880 tokens en un documento de nueve encabezados, lo que permite continuar el trabajo sin agotar la ventana del agente principal. Es su caso de uso nativo y para el que fue entrenado.
- Pipeline de memoria a largo plazo en asistentes de programación: tras cada bloque de interacción, el modelo genera un resumen que se inyecta como contexto en la siguiente iteración, reduciendo el coste de tokens en sesiones prolongadas.
- Traspaso de sesión entre agentes o herramientas: el resumen estructurado sirve como artefacto de handoff entre un agente que ha agotado su contexto y otro que lo retoma.
- Registro y auditoría de sesiones: los resúmenes de nueve encabezados pueden almacenarse como trazas legibles para revisión posterior de decisiones y cambios de código.
- Reducción de coste en despliegues de agentes: al comprimir el historial antes de enviarlo al modelo principal, se disminuye el consumo de tokens de entrada en cada turno.
- Evaluación comparativa en la arena Microtensor: el modelo sirve como participante de referencia en la tarea `ctx_compress-3b-120k` para medir calidad de compactación frente a otras propuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.191.396.096 parámetros en bf16 se requieren aproximadamente 6,4 GB solo para los pesos, más memoria para el contexto. Con contextos de hasta 122.880 tokens, la caché KV y las estructuras de Mamba elevan notablemente el consumo, por lo que se recomienda al menos 24-48 GB de VRAM para aprovechar la ventana completa.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto largo; RTX 4090 (24 GB) puede servir para contextos reducidos.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB para contextos cortos o con cuantización; el contexto completo de 122.880 tokens es inviable en GPUs de consumo sin técnicas de atención eficiente o cuantización agresiva.
- Opciones de despliegue: `AutoModelForCausalLM` con Transformers; vLLM y TGI si el soporte de la arquitectura híbrida está disponible en la versión correspondiente; llama.cpp/Ollama solo si existe conversión GGUF, no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | 122.880 tokens de entrada | Compactación de sesiones de agente | microtensor-submission (other) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible en la información | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas de compactación de contexto | no disponible | no disponible | Compactación | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de compactación de sesiones de agente, su comportamiento no está validado.
- Licencia `microtensor-submission` (other) con términos en microtensor.cloud/terms; es imprescindible revisar las restricciones de uso comercial antes de cualquier despliegue en producción.
- No se dispone de información sobre idiomas soportados; el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- Riesgo de alucinación y de omisión de información relevante en el resumen de compactación, con posible pérdida de estado de la sesión.
- El contexto de entrada de 122.880 tokens exige recursos de memoria considerables y puede degradar la calidad en los extremos de la ventana.
- Solo 7 descargas y 0 likes en el momento de la consulta: modelo con validación comunitaria prácticamente nula.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El contenido bajo `training/` es un registro del archivo y no se puntúa; no debe usarse para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aurora1001/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
