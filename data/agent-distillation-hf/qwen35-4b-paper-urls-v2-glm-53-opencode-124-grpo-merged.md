# agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-grpo-merged

## Resumen

El modelo `qwen35-4b-paper-urls-v2-glm-53-opencode-124-grpo-merged` es un ajuste fino (fine-tuning) del modelo base `qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged`, que a su vez deriva de la familia Qwen 3.5 de 4B parámetros (arquitectura `qwen3_5`, pipeline `image-text-to-text`). Lo desarrolla el usuario `agent-distillation-hf`, aparentemente en el contexto de un proyecto de destilación de agentes ("agent-distill") orientado a tareas de agente sobre código, concretamente con la herramienta `opencode@1.2.4` y la tarea `paper-urls-v2`.

El modelo se ha obtenido fusionando (merge) un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization, una variante de RL para modelos de razonamiento) sobre el checkpoint SFT previo. El resultado es un checkpoint completo en formato `safetensors` de 4.539.265.536 parámetros (aproximadamente 4,54B), con un tamaño de repositorio de 9,3 GB, lo que sugiere pesos en precisión bf16/fp16.

Su relevancia es limitada y muy específica: se trata de un experimento de destilación de agentes en el que un modelo grande (probablemente GLM-53, según el nombre) genera trayectorias de agente que se usan para entrenar un modelo pequeño de 4B, primero con SFT y luego con RL (GRPO). No hay información pública sobre benchmarks, licencia ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en `qwen3_5` (multimodal image-text-to-text según tags) |
| Parametros totales | 4.539.265.536 (≈4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; se asume posible cuantización a GGUF/AWQ/GPTQ pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `qwen3_5` (según el tag de Hugging Face), que corresponde a la familia Qwen 3.5 de Alibaba, con capacidades multimodales (`image-text-to-text`). Sobre ese modelo base se ha aplicado un pipeline de destilación de agentes en dos fases: primero un ajuste supervisado (SFT) que produce el checkpoint `qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged`, y después un entrenamiento con GRPO (refuerzo con recompensa basada en grupo) cuyo adaptador LoRA (`qwen35-4b-paper-urls-v2-glm-53-opencode-124-grpo-lora`) se ha fusionado en este repositorio.

El nombre del modelo sugiere que las trayectorias de entrenamiento fueron generadas por un modelo profesor (probablemente GLM-53) sobre la tarea `paper-urls-v2` usando el agente de código `opencode@1.2.4`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros de GRPO ni detalles del proceso de fusión más allá de lo indicado en la model card.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredadas del modelo base Qwen 3.5 de 4B.
- Capacidades multimodales de entrada (image-text-to-text), según los tags del modelo base.
- Entrenamiento específico para tareas de agente sobre código con la herramienta `opencode` (versión 1.2.4), lo que sugiere soporte de tool calling en ese contexto concreto.
- Razonamiento multi-paso orientado a la tarea `paper-urls-v2` (extracción o manipulación de URLs de papers, presumiblemente).
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Extracción de URLs de papers académicos: el modelo ha sido entrenado específicamente en la tarea `paper-urls-v2`, por lo que puede usarse para localizar y devolver enlaces de papers a partir de texto o HTML, integrado en pipelines de scraping o curación bibliográfica.
- Agente de código con opencode: dado que el entrenamiento se realizó con trayectorias de `opencode@1.2.4`, el modelo puede desplegarse como agente de edición de ficheros y ejecución de comandos en ese entorno, con un footprint de 4B parámetros que cabe en GPUs de consumo.
- Destilación de agentes a pequeña escala: sirve como referencia para reproducir pipelines de destilación profesor-alumno (SFT + GRPO) sobre tareas de agente concretas, comparando el checkpoint SFT con el fusionado tras RL.
- Prototipado de asistentes de investigación: al ser multimodal de entrada, puede recibir capturas o imágenes de papers y responder preguntas sobre su contenido, aunque el ajuste específico es para URLs.
- Evaluación de RL para agentes: útil en investigación para medir el efecto de GRPO sobre un SFT ya especializado en una tarea de agente, con un modelo pequeño y por tanto económico de entrenar y evaluar.
- Despliegue local en entornos con recursos limitados: con 4,54B parámetros y pesos safetensors de 9,3 GB, puede ejecutarse en una GPU de consumo de 24 GB en bf16 o en 12-16 GB con cuantización de 8 bits, para tareas de agente de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 12-16 GB para contextos moderados).
- VRAM estimada con cuantización de 8 bits: en torno a 5-6 GB de pesos, con 8-10 GB totales.
- VRAM estimada con cuantización de 4 bits (si se generan pesos GGUF/AWQ): en torno a 3 GB de pesos, con 5-6 GB totales.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 sin cuantizar; A100 40/80 GB y H100 para despliegue con mayor concurrencia o contextos largos.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 12-16 GB (RTX 4070 Ti Super, RTX 4080) con cuantización.
- Opciones de despliegue: transformers (librería indicada en la model card), vLLM y TGI para serving, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-4b-paper-urls-v2-glm-53-opencode-124-grpo-merged | 4,54B | no disponible | no disponible | Hugging Face (repo público, 0 descargas) |
| Qwen 3.5 4B (modelo base de la familia) | ≈4B | no disponible en esta ficha | según familia Qwen (no confirmada aquí) | Hugging Face |
| Qwen 2.5 Coder 3B / 7B (alternativas de agente de código) | 3B / 7B | 32K típico en la familia | Apache 2.0 en la mayoría de variantes | Hugging Face, ampliamente desplegado |
| Checkpoint SFT previo (`...-sft-merged`) | 4,54B | no disponible | no disponible | Hugging Face |

La comparación con alternativas consolidadas no puede hacerse con rigor porque no hay benchmarks publicados para este checkpoint ni datos de contexto o licencia. El checkpoint SFT previo es la referencia más directa para medir el efecto del paso GRPO.

## Limitaciones y advertencias

- No se ha publicado licencia: el uso comercial no está autorizado de forma explícita y debe consultarse con el autor antes de cualquier despliegue en producción.
- No hay información sobre sesgos, datos de entrenamiento ni composición del dataset, lo que impide evaluar riesgos de sesgo o contaminación.
- Riesgo de alucinación: al ser un ajuste de RL sobre una tarea muy concreta (`paper-urls-v2`), puede sobreajustarse a ese formato y producir URLs inventadas o malformadas fuera de distribución.
- El modelo está especializado en una única tarea de agente con una herramienta concreta (`opencode@1.2.4`); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Contexto máximo e idiomas soportados no documentados: no se puede garantizar comportamiento correcto en conversaciones largas o en idiomas distintos del inglés.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por la comunidad; tratarlo como artefacto de investigación.
- El nombre del modelo incluye referencias a un profesor (`glm-53`) y a una tarea concreta; verificar que los pesos no arrastren sesgos del profesor ni datos con derechos de autor de los papers procesados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-grpo-merged
- Checkpoint SFT base: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA GRPO fusionado: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-grpo-lora
