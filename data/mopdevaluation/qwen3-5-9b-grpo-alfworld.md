# mopdEvaluation/Qwen3.5-9B-GRPO-ALFWorld

## Resumen

Qwen3.5-9B-GRPO-ALFWorld es un ajuste fino (fine-tuning) del modelo base Qwen3.5-9B-Base, publicado por el usuario mopdEvaluation en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text entrenado con GRPO (Group Relative Policy Optimization) sobre el entorno ALFWorld, un benchmark de agentes que requiere navegación y manipulación de objetos en entornos domésticos simulados mediante instrucciones en lenguaje natural. El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal Gated DeltaNet con capas de atención completa (Gated Attention), y conserva las capacidades multimodales del modelo base.

El modelo base Qwen3.5-9B, desarrollado por el equipo Qwen de Alibaba, integra un codificador de visión con un modelo de lenguaje causal de 9.000 millones de parámetros y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. La versión aquí presentada añade un entrenamiento con refuerzo (GRPO) orientado a tareas de agente en ALFWorld, lo que la hace relevante para investigadores que trabajan en agentes autónomos, planificación multi-paso y evaluación de modelos en entornos interactivos.

La relevancia de esta ficha radica en que documenta un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto de investigación más que un modelo listo para producción. Su licencia Apache 2.0 facilita su uso comercial, pero su naturaleza experimental y la ausencia de documentación específica sobre el ajuste GRPO limitan su aplicabilidad directa sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida: Gated DeltaNet (atención lineal) + Gated Attention |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la información proporcionada; la model card menciona "sparse Mixture-of-Experts" en las highlights de Qwen3.5, pero no se confirma para esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (no especificado en la model card; el repo contiene safetensors en precisión original) |
| Idiomas soportados | no disponible (la model card del base menciona 201 idiomas y dialectos, pero no se detalla para este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-9B es un transformer causal con un codificador de visión integrado mediante fusión temprana (early fusion) de tokens multimodales. El layout de capas es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con 32 capas en total, dimensión oculta de 4096, 32 cabezas de atención lineal para V y 16 para QK en las capas DeltaNet, y 16 cabezas de atención para Q y 4 para KV en las capas Gated Attention. La dimensión de la FFN es 12288 y el embedding de tokens es de 248.320 (padded). El modelo incluye entrenamiento con multi-step MTP (Multi-Token Prediction).

El ajuste específico de este repositorio se realizó con GRPO sobre el entorno ALFWorld, un benchmark de agentes que evalúa la capacidad de un modelo para completar tareas domésticas mediante comandos de texto en un simulador. GRPO es una variante de optimización por política proximal (PPO) que elimina la necesidad de un modelo crítico separado, estimando la línea base a partir de un grupo de respuestas muestreadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas adicionales como DPO o RLHF más allá del GRPO mencionado en el nombre del modelo.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo base integra visión y lenguaje, por lo que puede procesar imágenes junto con texto para tareas de comprensión y generación.
- Razonamiento multi-paso y planificación de agentes: el ajuste con GRPO sobre ALFWorld está orientado específicamente a la resolución de tareas secuenciales en entornos interactivos, lo que implica capacidad de planificación y ejecución de acciones.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada para este ajuste; el modelo base Qwen3.5 se describe como compatible con agentes, pero no se detalla el soporte de function calling en esta variante.
- Capacidades multilingües: el modelo base soporta 201 idiomas y dialectos según la model card de Qwen3.5, aunque no se especifica si el ajuste GRPO preserva esta cobertura.
- Modo thinking: la model card del base menciona variantes "Thinking" en la familia Qwen3.5, pero no se confirma que este ajuste incluya etiquetas think ni un modo de razonamiento explícito.
- Capacidades de visión: al ser un modelo image-text-to-text, puede recibir imágenes como entrada, aunque el ajuste específico en ALFWorld se centra en texto e interacción con entorno simulado.

## Casos de uso

- Investigación en agentes autónomos: el modelo puede utilizarse como policy en entornos simulados tipo ALFWorld para estudiar estrategias de planificación y ejecución de acciones multi-paso, gracias a su entrenamiento específico con GRPO en ese benchmark.
- Evaluación de técnicas de RL: sirve como referencia para comparar variantes de GRPO, PPO u otros algoritmos de refuerzo en tareas de agente, ya que el checkpoint está etiquetado explícitamente con el algoritmo y el entorno utilizados.
- Prototipado de asistentes domésticos simulados: en investigación académica, puede emplearse para generar secuencias de acciones en simuladores de hogar, evaluando la coherencia entre instrucciones en lenguaje natural y comandos ejecutables.
- Análisis de razonamiento multimodal en agentes: al heredar el codificador de visión del base, permite estudiar cómo influye la información visual en la toma de decisiones secuenciales, aunque el ajuste se haya realizado sobre texto.
- Benchmarking de modelos pequeños en tareas de agente: con 9,65 B de parámetros, es adecuado para comparar el rendimiento de modelos de tamaño medio frente a modelos mayores en entornos interactivos, sin requerir infraestructura de gran escala.
- Fine-tuning posterior para dominios específicos: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, vLLM y SGLang, puede servir como punto de partida para ajustes en otros entornos de agente o dominios verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para el ajuste Qwen3.5-9B-GRPO-ALFWorld en la información disponible. La model card del modelo base Qwen3.5-9B incluye resultados comparativos, pero no se dispone de métricas del ajuste GRPO sobre ALFWorld ni de su impacto en benchmarks estándar. A continuación se presentan los datos del modelo base Qwen3.5-9B extraídos de la model card, que pueden servir como referencia del punto de partida, aunque no reflejan el efecto del ajuste:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el fragmento | no disponible en el fragmento |

No se han publicado resultados de benchmarks del ajuste GRPO-ALFWorld en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 9,65 B de parámetros. En FP16/BF16 requiere aproximadamente 19,3 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV, lo que sitúa el total en torno a 22-26 GB para contextos moderados. En cuantización de 8 bits, unos 10-12 GB; en 4 bits, unos 6-8 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: para FP16, una A100 de 40 GB, H100 o RTX 4090 de 24 GB (esta última puede quedarse justa con contexto largo). Para cuantización 4/8 bits, una RTX 3090, RTX 4090 o RTX 4070 Ti Super de 16 GB.
- ¿Cabe en consumer GPU? Sí, en cuantización de 4 u 8 bits cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080. En FP16, una RTX 4090 de 24 GB puede alojar los pesos pero con limitaciones de contexto.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers. No se menciona llama.cpp ni Ollama en la información proporcionada, aunque al estar en safetensors podría convertirse a GGUF.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida con Gated DeltaNet y atención lineal está diseñada para alto throughput y baja latencia según la model card del base, pero no se aportan cifras concretas para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-ALFWorld | 9,65 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (0 descargas) | Ajuste GRPO sobre ALFWorld; experimental |
| Qwen3.5-9B (base) | 9 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (modelo oficial) | Modelo base multimodal sin ajuste de agente |
| Qwen3.5-4B | 4 B | no disponible | Apache 2.0 | Hugging Face | Versión menor de la familia; MMLU-Pro 79,1 |
| GPT-OSS-20B | 20 B | no disponible | no disponible | no disponible | Referencia en benchmarks de la model card; MMLU-Pro 74,8 |

No se dispone de datos de rendimiento específicos del ajuste GRPO-ALFWorld para comparar directamente con alternativas en la misma tarea (agentes en ALFWorld). La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental de nicho: con 0 descargas y 0 likes, no hay evidencia de validación por parte de la comunidad. No se han publicado resultados de benchmarks del ajuste, por lo que se desconoce si el entrenamiento GRPO mejora o degrada las capacidades del modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o comandos plausibles pero incorrectos en entornos de agente, especialmente fuera de la distribución de ALFWorld.
- Sesgos conocidos: no se documentan sesgos específicos para este ajuste; el modelo base Qwen3.5 puede heredar sesgos de sus datos de entrenamiento, no detallados en la información disponible.
- Limitaciones de idioma: aunque el base soporta 201 idiomas, no se confirma que el ajuste GRPO preserve el multilingüismo; el entrenamiento en ALFWorld suele ser en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B-Base tiene su propia licencia (enlazada en la model card) que conviene revisar; el ajuste hereda la licencia Apache 2.0 según los tags.
- Caveat para producción: al ser un checkpoint de investigación sin documentación de entrenamiento (tokens, dataset, hiperparámetros), no se recomienda su despliegue en producción sin una evaluación exhaustiva previa.
- Contexto largo: aunque el base soporta 262.144 tokens, no se confirma que el ajuste mantenga esta capacidad ni que el entrenamiento GRPO haya utilizado secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
