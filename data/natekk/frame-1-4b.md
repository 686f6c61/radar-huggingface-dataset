# natekk/frame-1-4b

## Resumen

Frame 1 4B es un modelo especializado en diseño de interfaces (UI/UX) y motion design, desarrollado por el usuario natekk y publicado en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B, orientado a actuar como un arquitecto de diseño senior en lugar de generar código de aplicación directamente. El modelo ejecuta fases estructuradas de descubrimiento, crítica de interfaces existentes y producción de planos de implementación ("blueprints") dirigidos a agentes de programación.

El modelo se entrenó mediante un pipeline propio denominado Frame v4, que combina SFT con QLoRA en arranque en frío, aprendizaje por refuerzo con GRPO (RLVR), DPO offline y una fase de auto-mejora Best-of-N. Con 4.326.350.848 parámetros totales y un tamaño de repositorio de 10,8 GB, se distribuye en formato safetensors y también en cuantizaciones GGUF listas para Ollama.

Su relevancia radica en el enfoque de "handoff" hacia agentes de código: en lugar de competir en generación directa, Frame produce especificaciones de diseño y movimiento adaptadas al modelo de destino que ejecutará la implementación. La licencia Apache 2.0 y la disponibilidad de cuantizaciones ligeras lo hacen accesible para prototipado local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), fine-tuning con QLoRA + GRPO + DPO |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_k_m (2,62 GiB), q5_k_m (2,96 GiB), q8_0 (4,29 GiB); pesos safetensors en precision original |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Frame 1 4B parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.300 millones de parámetros. Sobre esa base, el autor aplicó el pipeline Frame v4 en cuatro etapas: primero un SFT con QLoRA en arranque en frío (Cold-Start QLoRA SFT), seguido de aprendizaje por refuerzo con verificación (GRPO / RLVR), después una fase de DPO offline y, finalmente, una etapa de auto-mejora Best-of-N. El resultado es un adaptador LoRA fusionado (`final_lora`) que se distribuye junto con las cuantizaciones GGUF.

El modelo no está diseñado para generar código de aplicación de forma directa, sino para operar en modos estructurados: `DISCOVERY_SHORT` y `DISCOVERY_LONG` (descubrimiento de requisitos), `DESIGN_CRITIQUE` (crítica de interfaces existentes) y `BLUEPRINT_HANDOFF` (producción de planos de implementación adaptados al modelo de destino). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre la innovación técnica interna más allá de lo descrito en la model card.

## Capacidades

- Descubrimiento estructurado de requisitos de diseño en modos corto y largo (`DISCOVERY_SHORT`, `DISCOVERY_LONG`).
- Crítica de interfaces existentes (`DESIGN_CRITIQUE`) con evaluación de usabilidad y consistencia visual.
- Generación de planos de implementación ("blueprints") adaptados a un modelo de destino concreto (`BLUEPRINT_HANDOFF`).
- Especialización en UI/UX y motion design: patrones de interacción, sistemas de diseño y especificaciones de animación.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües limitadas a inglés y polaco.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso más allá del rol de handoff hacia agentes de código.

## Casos de uso

- Auditoría de interfaces existentes: el modelo recibe una descripción o captura textual de una UI y devuelve una crítica estructurada (`DESIGN_CRITIQUE`) con problemas de jerarquía visual, consistencia y accesibilidad, útil en revisiones de diseño previas a desarrollo.
- Especificación de sistemas de diseño: a partir de un briefing, el modelo genera un blueprint con tokens de diseño, escalas tipográficas y reglas de espaciado que un agente de código puede implementar directamente.
- Handoff a agentes de programación: integrado en un pipeline donde Frame produce el plano y otro modelo (por ejemplo, un modelo de código mayor) ejecuta la implementación, reduciendo ambigüedad en la fase de generación.
- Prototipado de motion design: el modelo describe curvas de animación, duraciones y transiciones para componentes concretos, adecuado para equipos que documentan movimiento antes de implementarlo en CSS o frameworks de animación.
- Descubrimiento de requisitos en consultoría de producto: en modo `DISCOVERY_LONG`, estructura preguntas y restricciones para definir el alcance de una pantalla o flujo antes de diseñar.
- Asistente local de diseño en estaciones de trabajo: con la cuantización q4_k_m (2,62 GiB) puede ejecutarse en Ollama en equipos sin GPU dedicada, sirviendo como apoyo offline para equipos de diseño.
- Generación de documentación de diseño: convierte decisiones de UI/UX en documentos estructurados y reutilizables para equipos distribuidos.

## Benchmarks y rendimiento

La model card reporta una evaluación interna determinista de 32 tests sobre el adaptador final:

| Metrica | Antes de auto-mejora | Despues de auto-mejora |
|---|---|---|
| Puntuacion media | 88,0% | 87,5% |
| Tests con puntuacion >= 85% | 22/32 | 24/32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con q4_k_m, 3,5 GB con q5_k_m y 5 GB con q8_0, añadiendo overhead de contexto.
- Pesos completos en safetensors: en torno a 8,6 GB en fp16, requiriendo GPU con al menos 10-12 GB de VRAM para inferencia cómoda.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, especialmente con las cuantizaciones GGUF; la q4_k_m funciona en GPUs de 4-6 GB o incluso en CPU.
- Opciones de despliegue: Ollama (con los Modelfile incluidos), llama.cpp para GGUF, transformers para safetensors, y vLLM o TGI para servir los pesos completos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frame 1 4B | 4,33 B | no disponible | UI/UX y motion design | apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-4B (base) | ~4 B | no disponible | proposito general | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en diseno UI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (especializados en UI/UX y motion design) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y polaco; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No genera código de aplicación directamente: su salida son planos y críticas, por lo que requiere un agente de código adicional para completar el flujo.
- El benchmark interno de 32 tests es pequeño y específico del pipeline del autor; la puntuación media descendió ligeramente (-0,5%) tras la auto-mejora, lo que sugiere variabilidad en la fase Best-of-N.
- Riesgo de alucinación en la descripción de componentes o patrones de diseño no presentes en los datos de entrenamiento.
- Sin descargas ni likes en el momento de la consulta; ausencia de validación por parte de la comunidad.
- No se documentan sesgos específicos, pero al derivar de un modelo base multilingüe puede heredar sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad.
- No se especifica la longitud de contexto efectiva, lo que limita la planificación de conversaciones largas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/natekk/frame-1-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
