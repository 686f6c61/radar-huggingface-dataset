# agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-sft-merged

## Resumen

El modelo `qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-sft-merged` es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B, publicado por el colectivo `agent-distillation-hf`. Se trata de la fusión (merge) de un adaptador LoRA sobre el modelo base, resultante de un pipeline de destilación orientado a agentes. El adaptador original se denomina `qwen35-4b-think-cfx-a-mixed-grounded-27b-hf-hub-qa-v2-pi-160-lora` y se ha integrado en los pesos de Qwen3.5-4B para producir un checkpoint autónomo listo para `transformers`.

El objetivo del modelo es especializar un LLM compacto de 4B parámetros en tareas de respuesta a preguntas (QA) sobre el Hugging Face Hub, dentro de un flujo de trabajo de destilación de agentes. El nombre del run (`qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160`) sugiere entrenamiento con GRPO (Group Relative Policy Optimization) y un modo de razonamiento explícito (etiquetas think), aunque la model card no aporta detalles sobre hiperparámetros, datos o evaluación.

Es relevante como ejemplo de la tendencia actual de destilar capacidades de agentes en modelos pequeños de 4B parámetros, lo que permite desplegar asistentes especializados en hardware de consumo. No obstante, la información pública es muy limitada: no hay licencia declarada, ni idiomas, ni benchmarks, ni descripción del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tipo de pipeline | text-generation (image-text-to-text en tags) |
| Tamano del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parámetros. Sobre esta base se aplicó un adaptador LoRA (tag `peft`) que posteriormente se fusionó con los pesos originales (tag `merged`), dando lugar a un checkpoint único. Los tags indican también `agent-distill`, lo que apunta a un proceso de destilación desde un modelo mayor (posiblemente de 27B, a juzgar por el nombre del run) hacia el modelo pequeño.

El nombre del run incluye `grpo`, lo que sugiere que el ajuste se realizó con Group Relative Policy Optimization, una técnica de RL alineada con el razonamiento. El sufijo `think` y `mixed` indica el uso de modo de razonamiento con etiquetas think y una mezcla de datos de entrenamiento. El identificador `pi-160` probablemente hace referencia a la versión del pipeline de destilación (pi@1.6.0) y al número de pasos o muestras. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas, con especial énfasis en consultas sobre el Hugging Face Hub (según el nombre del run).
- Modo de razonamiento explícito mediante etiquetas think, heredado del ajuste `think`.
- Capacidad multimodal declarada en los tags (`image-text-to-text`), aunque no se detalla el soporte real de visión.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: plausible por el contexto de destilación de agentes, pero no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de razonamiento (think), entrenamiento con GRPO.

## Casos de uso

- Asistente de documentación del Hugging Face Hub: el modelo puede responder preguntas sobre modelos, datasets y espacios, dado que fue entrenado específicamente en la tarea `hf-hub-qa-mixed`. Su tamano de 4B permite desplegarlo en una sola GPU.
- Destilación de agentes en producción: sirve como estudiante en pipelines de destilación desde modelos mayores (27B), reduciendo costes de inferencia manteniendo capacidades de razonamiento.
- Razonamiento con trazas explícitas: el modo think permite generar cadenas de razonamiento auditables, útil en entornos donde se requiere transparencia en la respuesta.
- Prototipado rápido de agentes: al ser un checkpoint fusionado y compatible con `transformers`, se puede integrar en frameworks de agentes (LangChain, LlamaIndex) sin necesidad de cargar adaptadores PEFT por separado.
- Evaluación de técnicas de RL: como ejemplo de aplicación de GRPO a un modelo de 4B, sirve para reproducir o comparar pipelines de alineación.
- Fine-tuning posterior: al estar en safetensors y ser un modelo denso pequeño, es un punto de partida adecuado para nuevos ajustes con LoRA en hardware de consumo (RTX 4090, 24 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~9 GB (4,54B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~5 GB; en 4 bits: ~3 GB.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alta concurrencia; RTX 4090 (24 GB) para inferencia en FP16 sin problemas; RTX 3090/4080 (16-24 GB) también suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090, e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (nativo), vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-sft-merged | ~4,54B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | según Qwen (no confirmado) | Hugging Face |
| Adaptador original (LoRA) | ~4B + adaptador | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; riesgo legal en producción.
- Idiomas no especificados: no hay garantía de calidad fuera del inglés o de los idiomas vistos en entrenamiento.
- Contexto no documentado: se desconoce la ventana máxima soportada, lo que dificulta planificar conversaciones largas.
- Riesgo de alucinación: al ser un modelo de 4B ajustado con RL sobre QA del Hub, puede inventar referencias a modelos o datasets inexistentes.
- Sesgos: no documentados; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base y de los datos de destilación.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria; no hay evidencia de calidad más allá de la model card.
- Capacidad multimodal incierta: el tag `image-text-to-text` no está respaldado por documentación; no asumir soporte de visión en producción.
- Tool calling no confirmado: no se debe integrar en pipelines de agentes que dependan de function calling sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-sft-merged
- Adaptador LoRA original: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-mixed-grounded-27b-hf-hub-qa-v2-pi-160-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
