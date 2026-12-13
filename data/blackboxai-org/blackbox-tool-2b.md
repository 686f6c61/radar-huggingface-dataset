# blackboxai-org/BLACKBOX-Tool-2B

## Resumen

BLACKBOX Tool 2B es un ajuste fino (fine-tuning) del modelo Qwen3.5-2B de Alibaba, desarrollado por blackboxai-org y publicado bajo licencia Apache 2.0. Su propósito es especializar un modelo pequeño de 2.274 millones de parámetros en el uso de herramientas (tool calling y function calling), una capacidad crítica para construir agentes y asistentes que interactúan con APIs externas. El modelo se distribuye como pesos BF16 autónomos en formato safetensors, listos para cargar directamente en Transformers.

El ajuste se realizó mediante LoRA de rango 16 sobre 2.464 conversaciones del dataset ToolACE, filtradas para evitar solapamiento con los benchmarks de evaluación. El entrenamiento completo requirió tan solo 23 minutos en una única NVIDIA A100, lo que lo convierte en un ejemplo de receta reproducible y económica. La innovación principal es que, con el modo de razonamiento desactivado, el modelo es capaz de emitir múltiples llamadas a herramientas en paralelo dentro de una misma respuesta, por ejemplo, consultar el tiempo en París y Tokio simultáneamente.

La relevancia actual del modelo radica en su relación entre rendimiento y coste: con solo 2B de parámetros logra mejoras notables en BFCL V4 frente a su modelo base, lo que lo hace atractivo para despliegues en entornos con recursos limitados, como GPUs de consumo o servicios en el borde. Está diseñado principalmente para inglés y hereda la arquitectura del Qwen3.5-2B, que soporta entrada de imagen y texto (image-text-to-text), aunque la model card no detalla el uso de visión en este ajuste concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-2B (family qwen3_5) |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de 2.274 millones de parámetros con soporte nativo para entrada de imagen y texto. Sobre esta base, blackboxai-org aplicó un ajuste fino supervisado mediante LoRA de rango 16 durante 616 pasos, con una tasa de aprendizaje constante de 2e-5, y posteriormente fusionó el adaptador en los pesos base. El entrenamiento utilizó 2.464 conversaciones del dataset ToolACE, previamente cribadas de 4.750 para eliminar solapamiento con los benchmarks de evaluación, y el modelo aprendió de 4.894 respuestas del asistente. Todo el proceso se completó en aproximadamente 23 minutos en una única NVIDIA A100.

La innovación técnica destacable es la capacidad de generar llamadas a herramientas en paralelo dentro de una sola respuesta cuando el modo de razonamiento está desactivado, lo que reduce la latencia en escenarios que requieren consultar múltiples servicios. No se menciona el uso de RLHF, DPO ni decodificación especulativa en la información disponible; el ajuste es puramente supervisado sobre datos de tool calling.

## Capacidades

- Generación de texto conversacional en inglés.
- Llamadas a herramientas y function calling directo, con soporte para múltiples llamadas en paralelo en una sola respuesta.
- Selección correcta de funciones y argumentos entre un conjunto de herramientas disponibles.
- Razonamiento multi-paso orientado a tareas de tool use (aunque el modo de razonamiento se desactiva para las evaluaciones de tool calling).
- Capacidad heredada de image-text-to-text del modelo base (no evaluada en este ajuste).
- No se documentan capacidades de audio ni de agentes autónomos de largo plazo.

## Casos de uso

- Asistentes de atención al cliente con integración de APIs: el modelo puede emitir llamadas a funciones para consultar pedidos, estado de envío o disponibilidad de productos, y combinar varias consultas en paralelo para reducir la latencia de respuesta.
- Agentes de automatización de tareas domésticas o de oficina: por ejemplo, consultar el tiempo en varias ciudades a la vez o encender varios dispositivos en una sola interacción, gracias a la emisión de múltiples tool calls en una respuesta.
- Orquestación de microservicios en pipelines de datos: el modelo puede actuar como enrutador que decide qué función invocar y con qué argumentos, integrándose en flujos de CI/CD o sistemas de automatización.
- Chatbots de soporte técnico con acceso a bases de conocimiento: el modelo selecciona la herramienta adecuada para buscar documentación o ejecutar diagnósticos, con una precisión del 95% en tareas de elección entre herramientas según los benchmarks reportados.
- Prototipado rápido de agentes en entornos con recursos limitados: al caber en GPUs de consumo y requerir solo 23 minutos de entrenamiento para reproducir la receta, es adecuado para equipos que quieren experimentar con tool calling sin grandes presupuestos.
- Sistemas de voz o asistentes embebidos: su tamaño de 2B permite despliegue en el borde o en instancias pequeñas de GPU, gestionando la capa de interpretación de intenciones y llamadas a funciones.
- Evaluación y benchmarking de pipelines de function calling: sirve como modelo de referencia ligero para comparar estrategias de prompting y de integración de herramientas.

## Benchmarks y rendimiento

Los resultados publicados en la model card se basan en BFCL V4, evaluados con el evaluador de Berkeley, con el modo de razonamiento desactivado y comparando una ejecución de Tool 2B frente a la media de tres ejecuciones de Qwen3.5-2B.

| BFCL V4 (muestra retenida) | Tareas | Qwen3.5-2B | BLACKBOX Tool 2B | Ganancia |
|---|---:|---:|---:|---:|
| Non-Live single-turn | 133 | 66,42% | 86,47% | +20,05 pts |
| All single-turn | 310 | 71,72% | 80,32% | +8,60 pts |
| Full held-out sample | 400 | 60,08% | 66,25% | +6,17 pts |

En tareas específicas: en Simple Python la precisión subió del 73,81% al 95,24% (40 de 42 tareas resueltas), y en elección entre herramientas del 70,00% al 95,00% (19 de 20 tareas). En total, Tool 2B resolvió 249 de 310 tareas single-turn, reduciendo errores un 30,4%, y en el subconjunto de Simple Python y Non-Live Multiple mantuvo las 45 respuestas correctas del modelo base y corrigió 14 de sus 17 errores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 8 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits: alrededor de 1,2 GB, aunque los tipos de cuantización no están documentados oficialmente.
- GPU recomendadas: NVIDIA A100 (usada en el entrenamiento), H100 para mayor throughput; cabe en GPUs de consumo como RTX 4090, RTX 3090, RTX 4080 e incluso RTX 3060 de 12 GB en cuantización.
- Opciones de despliegue: Transformers (probado con PyTorch 2.10 y Transformers 5.3), potencialmente vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles; el entrenamiento de 616 pasos en una A100 sugiere un coste de ajuste bajo, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL V4 (single-turn) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| BLACKBOX Tool 2B | 2,27B | no disponible | 80,32% (310 tareas) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,27B | no disponible | 71,72% (310 tareas) | Apache 2.0 | Hugging Face |
| BLACKBOX Tool 4B | no disponible | no disponible | no disponible (87,63% en Live Irrelevance Detection) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la propia familia BLACKBOX AutoRL y al modelo base, ya que la información proporcionada no incluye datos de otros modelos de tool calling de tamaño similar. No se dispone de comparaciones con alternativas como ToolACE-based models o variantes de Qwen con ajuste de herramientas de otros autores.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 2B, especialmente en la generación de argumentos para funciones cuando el esquema no está bien definido.
- La longitud de contexto no se especifica en la información disponible, lo que impide garantizar conversaciones multi-turno largas.
- Aunque la licencia es Apache 2.0, se heredan las condiciones del modelo base Qwen3.5-2B; conviene revisar la licencia de Qwen incluida en el repositorio.
- El ajuste se centra en tool calling de un solo turno y en paralelo; no se documenta robustez en agentes multi-paso de largo horizonte ni en entornos con muchas herramientas simultáneas.
- Los benchmarks reportados usan una muestra retenida de 400 tareas y una única ejecución de Tool 2B frente a la media de tres del base, lo que introduce cierta variabilidad no cuantificada.
- No se han publicado datos sobre sesgos, robustez ante prompts adversarios ni comportamiento en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Blog de la receta de tool calling de BLACKBOX: https://www.blackbox.ai/blog/autotune-agentic-fine-tuning
- Leaderboard BFCL (Berkeley): https://gorilla.cs.berkeley.edu/leaderboard.html
- BLACKBOX Tool 4B: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B
- BLACKBOX Guard 4B: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-4B
- BLACKBOX Guard 8B: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-8B
