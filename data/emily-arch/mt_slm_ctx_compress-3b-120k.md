# Emily-arch/mt_slm_ctx_compress-3b-120k

## Resumen

Emily-arch/mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario Emily-arch para la competición Microtensor, concretamente en la categoría ctx_compress-3b-120k. El modelo está diseñado para una tarea muy específica: la compactación de sesiones de agente (agent session compaction), es decir, resumir el historial de una sesión de agente en un resumen estructurado de nueve secciones (nine-heading summary).

Técnicamente se trata de un fine-tune en dos etapas mediante LoRA sobre el modelo base Granite 4.0 H Micro de IBM, con los pesos fusionados (merged) en precisión bf16. El resultado es un modelo de aproximadamente 3.190 millones de parámetros (3,19 B) que se carga mediante AutoModelForCausalLM y que conserva la arquitectura del modelo base, etiquetada como granitemoehybrid (arquitectura híbrida con componentes MoE).

Su relevancia es acotada y experimental: se trata de una submission de competición con muy poca difusión (15 descargas, 0 likes en el momento de la consulta), orientada a un caso de uso concreto dentro de flujos de agentes. No está pensado como modelo de propósito general, sino como un componente especializado en la compresión de contexto de sesiones de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (arquitectura híbrida del modelo base Granite 4.0 H Micro) |
| Parametros totales | 3.191.396.096 (3,19 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la designación "120k" en el nombre sugiere contexto de 120 000 tokens, pero no se confirma en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el fine-tune se fusiona en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (etiquetada como "other") |
| Formato de pesos | safetensors (repo de 12,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f) y aplica un fine-tune en dos etapas mediante LoRA, cuyos adaptadores se fusionan posteriormente en los pesos base en precisión bf16. La arquitectura subyacente es la del modelo base, etiquetada como granitemoehybrid, lo que indica una arquitectura híbrida con componentes de mezcla de expertos (MoE) propia de la familia Granite 4.0 de IBM.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La única indicación sobre los datos es la tarea objetivo: la compactación de sesiones de agente en un resumen de nueve secciones, lo que sugiere un dataset de pares (sesión completa, resumen estructurado). No se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA en dos etapas.

## Capacidades

- Compactación de sesiones de agente: genera resúmenes estructurados en nueve secciones a partir del historial de una sesión, que es la tarea para la que fue entrenado.
- Generación de texto: hereda la capacidad generativa del modelo base Granite 4.0 H Micro.
- Carga estándar: compatible con AutoModelForCausalLM de la librería transformers.
- Razonamiento y código: presumiblemente heredados del modelo base, aunque no se documentan explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Compactación de contexto en agentes autónomos: el modelo resume el historial acumulado de una sesión de agente en un resumen de nueve secciones, lo que permite reducir el consumo de tokens en conversaciones largas y mantener la información esencial para turnos posteriores.
- Memoria a largo plazo en asistentes conversacionales: integrar el modelo como paso de compresión periódica del historial para que un agente pueda operar con ventanas de contexto limitadas sin perder el hilo de la tarea.
- Pipelines de agentes multi-paso: usar el resumen estructurado como estado intermedio entre pasos de un flujo de trabajo, facilitando la trazabilidad de decisiones y acciones previas.
- Registro y auditoría de sesiones: generar resúmenes homogéneos de sesiones de agente para almacenamiento, revisión humana o análisis posterior, gracias al formato fijo de nueve secciones.
- Investigación en compresión de contexto: servir como punto de partida o baseline en experimentos sobre compactación de memoria de agentes, dado que está entrenado específicamente para esa tarea.
- Prototipado de sistemas de agentes con presupuesto de contexto ajustado: desplegar el modelo en entornos de desarrollo para validar estrategias de compactación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,19 B parámetros, en bf16 se requieren aproximadamente 6,4 GB solo para los pesos; en cuantización de 8 bits, unos 3,2 GB, y en 4 bits, unos 1,6 GB (estimaciones teóricas, sin datos del autor).
- GPU recomendadas: para bf16 sin cuantizar, GPU con 8-10 GB de VRAM o superior (RTX 3080/4080, A10); para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM en cuantización de 8 o 4 bits; en bf16 requiere al menos 8 GB.
- Opciones de despliegue: transformers con AutoModelForCausalLM (soporte confirmado por el autor); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emily-arch/mt_slm_ctx_compress-3b-120k | 3,19 B | no disponible | Compactación de sesiones de agente | microtensor-submission | Hugging Face, 15 descargas |
| ibm-granite/granite-4.0-h-micro (modelo base) | no disponible | no disponible | Propósito general | no disponible en la información | Hugging Face (IBM) |
| Alternativas de compactación de contexto | no disponible | no disponible | Compactación de contexto | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una única tarea (compactación de sesiones en un resumen de nueve secciones); su rendimiento fuera de ese dominio no está documentado.
- Licencia restrictiva: la licencia microtensor-submission (etiquetada como "other") puede limitar el uso comercial; es necesario revisar los términos exactos antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce qué idiomas soporta el fine-tune, lo que introduce riesgo en aplicaciones multilingües.
- Riesgo de alucinación: como todo modelo generativo, puede inventar información al resumir sesiones; en un contexto de agentes esto puede propagar errores en el estado del agente.
- Contexto no confirmado: aunque el nombre sugiere 120 000 tokens, no se confirma la longitud de contexto efectiva ni su comportamiento en ventanas largas.
- Madurez limitada: con 15 descargas y 0 likes, no hay evidencia de uso en producción ni validación independiente.
- Sin benchmarks públicos: no hay datos que permitan estimar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emily-arch/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio o paper del modelo base, blog de IBM o demo: no disponibles en la información proporcionada.
