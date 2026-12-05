# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-grpo-merged

## Resumen

Este modelo es un fine-tuning por destilación de agentes (agent distillation) sobre Qwen/Qwen3.5-4B, publicado por el usuario agent-distillation-hf. Se trata de la fusión (merge) de un adaptador LoRA entrenado con GRPO sobre el modelo base Qwen3.5-4B, orientado a tareas de agente con llamadas a herramientas (tool calls) en el contexto de la tarea denominada "paper-urls-v2" y el entorno opencode 1.2.4. El resultado es un checkpoint completo en safetensors de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones), lo que lo sitúa en la gama de modelos compactos desplegables en hardware moderado.

La relevancia de este artefacto es acotada: no es un modelo generalista nuevo, sino un experimento de destilación de comportamiento agéntico sobre un modelo base ya existente. Su interés principal reside en demostrar pipelines de destilación con GRPO (Group Relative Policy Optimization) aplicados a tareas de llamada a funciones y recuperación de URLs de papers, empaquetados como un checkpoint fusionado listo para usar con transformers.

La información pública es muy escasa: la model card se limita a indicar el modelo base, el adaptador fusionado y la tarea de entrenamiento. No se declaran licencia, idiomas, datos de entrenamiento ni resultados de evaluación, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text segun tags) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parámetros. Los tags del repositorio incluyen `image-text-to-text` y `qwen3_5`, lo que sugiere que la familia base incorpora capacidades multimodales de entrada imagen-texto, aunque la pipeline declarada es `text-generation`. Sobre esta base se aplicó un adaptador LoRA entrenado mediante GRPO, un algoritmo de optimización por refuerzo con ventaja relativa por grupos, y posteriormente se fusionó en los pesos del modelo base, dando lugar a este checkpoint "merged".

La tarea de entrenamiento se identifica como "paper-urls-v2" dentro del entorno opencode 1.2.4, lo que apunta a un escenario de agente que debe emitir llamadas a herramientas (tool calls) para localizar o resolver URLs de papers. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF/DPO adicionales ni innovaciones técnicas concretas más allá del uso de GRPO sobre LoRA. Toda esta información figura como no disponible en la documentación pública.

## Capacidades

- Generación de texto conversacional en formato chat, segun los tags `text-generation` y `conversational`.
- Emisión de llamadas a herramientas (tool calling / function calling), dado el enfoque de la tarea de entrenamiento (paper-urls-v2, opencode).
- Comportamiento agéntico de múltiples pasos orientado a resolución de URLs y tareas de recuperación de información.
- Posible entrada multimodal imagen-texto heredada del modelo base Qwen3.5-4B (segun tags), aunque no se documenta su funcionamiento tras el fine-tuning.
- Modo de razonamiento tipo "think" inferido del nombre del adaptador (`think-grpo`), con etiquetas think en las trazas de entrenamiento; no se detalla su comportamiento en inferencia.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de recuperación de referencias académicas: el modelo puede emitir llamadas a herramientas para localizar y resolver URLs de papers, que es exactamente la tarea sobre la que fue destilado, integrándose en un pipeline con una API de búsqueda.
- Automatización de flujos en opencode: al haberse entrenado en el entorno opencode 1.2.4, encaja en asistentes de terminal o IDE que ejecutan comandos y llamadas a funciones de forma estructurada.
- Prototipado de agentes con tool calling en local: su tamaño de 4,5 B permite experimentar con bucles de razonamiento y llamadas a herramientas en una sola GPU consumer.
- Extracción y normalización de enlaces en pipelines de documentación: puede usarse como componente que, dado un texto, propone llamadas para verificar o completar URLs.
- Evaluación de técnicas de destilación con GRPO: sirve como referencia reproducible para comparar adaptadores LoRA fusionados frente al modelo base en tareas agénticas.
- Base para fine-tuning posterior: al ser un checkpoint completo en safetensors, puede reutilizarse como punto de partida para nuevas rondas de entrenamiento con PEFT.
- Asistente conversacional especializado en tareas de investigación: combinado con herramientas de búsqueda, puede gestionar diálogos multi-turno para localizar fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso individual en precisión completa o 8 bits.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16, y en tarjetas de 8 GB si se aplica cuantización (no documentada oficialmente).
- Opciones de despliegue: transformers (librería declarada), con posibilidad de usar vLLM o TGI si se valida compatibilidad con la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Qwen3.5-4B + LoRA GRPO fusionado) | 4,54 B | no disponible | no disponible | Hugging Face, safetensors |
| Qwen/Qwen3.5-4B (modelo base) | aprox. 4 B | no disponible | segun el autor original (no verificada aqui) | Hugging Face |
| Adaptador original qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-grpo-lora | no disponible (LoRA) | no disponible | no disponible | Hugging Face |
| Otros modelos de 4 B de la familia Qwen (generaciones previas) | aprox. 4 B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparado ni de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: alto en tareas de resolución de URLs, ya que el modelo puede generar enlaces plausibles pero inexistentes si no se valida contra una herramienta externa.
- Limitaciones de contexto e idioma: no se declaran; la ausencia de información sobre idiomas impide garantizar un comportamiento multilingüe fiable.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial; debe verificarse con el autor y con la licencia del modelo base Qwen3.5-4B antes de cualquier despliegue en producción.
- Especialización estrecha: el fine-tuning se centra en una única tarea (paper-urls-v2 en opencode 1.2.4); su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Cero tracción pública: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni resultados de evaluación independientes.
- Entrenamiento con GRPO sobre LoRA fusionado: no se documentan hiperparámetros, datos ni procesos de alineación adicionales, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-grpo-merged
- Adaptador LoRA original: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
