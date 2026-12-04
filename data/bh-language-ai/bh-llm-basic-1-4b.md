# BH-Language-AI/bh-llm-basic-1-4b

## Resumen

BH-LLM-Basic-1-4B v1.0 es un modelo de lenguaje de aproximadamente 3.650 millones de parámetros derivado de `alphaedge-ai/Qwen3.5-4B-bos-32768`, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). No es un modelo conversacional generalista: está diseñado específicamente como modelo de agente para *function calling* en bosnio (variante ijekavica) con soporte secundario de inglés, empleando un formato de llamada a herramientas basado en XML con etiquetas `tool_call`.

El modelo se distribuye en dos líneas de pesos: un GGUF Q8_0 de aproximadamente 3,9 GB (v0.4-DPO, la versión recomendada para producción) y un safetensors en bf16 de 7,3 GB (v05, con fusión SFT+DPO más reciente pero con métricas más débiles en la prueba estricta). La arquitectura subyacente es un transformer denso con vocabulario de 32.768 tokens, dimensión oculta de 2.560 y 32 capas.

Su relevancia radica en cubrir un nicho poco atendido: la selección de herramientas y la ejecución multi-paso en un idioma de bajos recursos como el bosnio, con resultados reportados de 1.0 en `tool_selection` y `multi_step` sobre el benchmark propio AgentMujo-Bench v0.5. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, `qwen3_5_text`) |
| Parámetros totales | 3.653.938.176 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base por identificador) |
| Tipos de cuantización | Q8_0 (GGUF); bf16 (safetensors) |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Vocabulario | 32.768 tokens |
| Dimensión oculta | 2.560 |
| Capas | 32 |
| Tamaño del repo | 11,2 GB |
| Modelo base | `alphaedge-ai/Qwen3.5-4B-bos-32768` |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`), un transformer denso de la familia Qwen3.5 adaptado al bosnio con vocabulario de 32.768 tokens, 2.560 dimensiones ocultas y 32 capas. Los pesos base no se redistribuyen en este repositorio; solo se publican los pesos ajustados.

El entrenamiento se realizó en dos ramas. La línea v0.4-DPO combina un SFT conjunto (joint-01 a joint-06, mezcla v0.31, evaluación 0.7614) con un DPO sobre 140 pares de preferencia (beta 0.1, pérdida 0.67), seguido de una fusión en dos etapas ejecutada en GPU T4. La línea v05 emplea LoRA SFT (`4b-jt31-thunder`, evaluación 0.84) más LoRA DPO (`4b-dpo03-thunder`, 160 pares) y una fusión en dos etapas. La cuantización a GGUF se hizo con `convert_hf_to_gguf.py --no-mtp` y `Q8_0` sobre 426 tensores. No se documenta el volumen de tokens de preentrenamiento ni la composición del dataset original.

## Capacidades

- Llamada a funciones y herramientas mediante formato XML con etiquetas `tool_call`.
- Selección de herramienta y generación de argumentos estructurados.
- Razonamiento multi-paso para flujos de agente.
- Comportamiento de confirmación antes de ejecutar acciones sensibles.
- Salida JSON válida para integración en pipelines.
- Modo sin herramienta (*no-tool*) para peticiones que no requieren llamadas.
- Rechazo y comportamiento de seguridad ante solicitudes inapropiadas.
- Generación de texto en bosnio ijekavica e inglés.
- Perfil dual *think* / *non-think* en el GGUF (el modelo se posiciona como no-thinking por defecto).

## Casos de uso

- Automatización de atención al cliente en bosnio: el modelo interpreta la petición del usuario y emite llamadas estructuradas a funciones de consulta de pedidos, devoluciones o estado de cuenta, con confirmación previa en acciones sensibles.
- Orquestación de agentes en backends empresariales: actúa como capa de enrutamiento que decide qué herramienta invocar y con qué argumentos, integrándose en un servidor compatible con endpoints.
- Integración en asistentes de voz o chat para el mercado de Bosnia y Herzegovina: cubre la variante ijekavica con salida JSON validable, adecuada para sistemas de reservas o soporte técnico.
- Pipelines de automatización de tareas administrativas: el modo multi-paso permite encadenar varias llamadas (por ejemplo, verificar identidad, consultar saldo y registrar una solicitud) dentro de un mismo turno.
- Despliegue en local con llama.cpp u Ollama: el GGUF Q8_0 de unos 3,9 GB cabe en equipos de consumo y permite prototipar agentes sin infraestructura en la nube.
- Generación de salidas estructuradas para sistemas de terceros: la validez JSON reportada de 1.0 lo hace apto para alimentar APIs que exigen esquemas estrictos.
- Evaluación y ajuste de flujos de agente en investigación: sirve como referencia de bajo coste para estudiar selección de herramientas en idiomas de bajos recursos.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-thinking). Los datos proceden de la model card y no son directamente comparables entre versiones por diferencias de scorer.

| Métrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (GGUF recomendado) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

Línea bf16 v05 (scorer distinto):

| Métrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del scorer antiguo) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

La propia model card advierte de contaminación parcial: las puntuaciones de v0.4 en los casos 010/035/048 reflejan memorización, ya que S41 introdujo los prompts literales en el entrenamiento; la puerta limpia 13W-25T-0L excluye esos casos.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 7,3 GB de pesos, con necesidad de unos 9-10 GB de VRAM considerando caché KV para contexto moderado.
- Inferencia en Q8_0: unos 3,9 GB de pesos; cabe en GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- GPU recomendadas para producción: A100, H100 o L40S para servir con concurrencia; RTX 4090 para desarrollo y despliegues pequeños.
- Despliegue en CPU: viable con llama.cpp u Ollama gracias al GGUF Q8_0; el entrenamiento documentado se ejecutó en T4.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI (formato safetensors), además de endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| BH-LLM-Basic-1-4B (este) | 3,65 B | 32.768 | Agente y function calling en bosnio | Apache-2.0 |
| BH-LLM-Basic-1-2B | no disponible | no disponible | Agente en bosnio, menor tamaño | Apache-2.0 |
| BH-LLM-Basic-1-9B | no disponible | no disponible | Agente en bosnio, mayor tamaño | Apache-2.0 |
| BH-LLM-Basic-1-32B | no disponible | no disponible | Agente en bosnio, máxima capacidad | Apache-2.0 |

No se dispone de datos de benchmarks comparables con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional general: está optimizado para el formato XML de llamada a herramientas y su uso fuera de ese esquema degrada la calidad.
- El idioma principal es el bosnio ijekavica; el rendimiento en otras variantes del serbocroata o en inglés no está cuantificado.
- Riesgo de alucinación en la selección de herramientas y argumentos fuera del dominio de entrenamiento.
- Contaminación documentada en tres casos del benchmark v0.4, lo que limita la confianza en las métricas publicadas.
- La línea v05 presenta métricas débiles en confirmación (0.4) y no-tool (0.25); se recomienda la línea Q8 v0.4-DPO para producción.
- La puerta *think* no se repitió para v05; el modo thinking en producción sigue dependiendo de v0.4-think.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo.
- No se han publicado evaluaciones independientes fuera del benchmark propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Modelo relacionado 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Modelo relacionado 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Modelo relacionado 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
