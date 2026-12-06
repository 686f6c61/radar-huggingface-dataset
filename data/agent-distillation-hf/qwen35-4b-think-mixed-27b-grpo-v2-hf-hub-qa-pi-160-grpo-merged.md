# agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-grpo-merged

## Resumen

El modelo `qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-grpo-merged` es un checkpoint publicado por el colectivo `agent-distillation-hf`, resultado de fusionar un adaptador LoRA (entrenado con GRPO) sobre un modelo base previamente sometido a SFT. El pipeline completo parte de una arquitectura Qwen3.5 de aproximadamente 4.540 millones de parámetros (4,53 B), según los pesos en safetensors del repositorio.

La nomenclatura del identificador revela el proceso de destilación: un modelo mayor de 27 B actúa como profesor en la generación de datos, que se emplean para ajustar esta variante de 4 B orientada a tareas de control de agentes sobre el Hub de Hugging Face (tarea `hf-hub-qa-mixed`) y con soporte de etiquetas think para razonamiento explícito. El entrenamiento combina SFT seguido de GRPO (Group Relative Policy Optimization), una técnica de RL que optimiza recompensas verificables.

El interés del checkpoint es doble: por un lado, demuestra una receta de destilación de agentes reutilizable a escala reducida; por otro, su tamaño (4,5 B) lo hace desplegable en hardware de consumo. Conviene señalar que el repositorio no incluye model card descriptiva, licencia declarada ni idiomas, y que las descargas y likes son nulos en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 (4,53 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion estandar al publicar safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3.5, un transformer denso de 4,53 B de parámetros con capacidad multimodal image-text-to-text según los tags del repositorio, aunque el pipeline declarado es `text-generation`. Sobre esta base se aplicó primero un ajuste supervisado (SFT) —el checkpoint `...-sft-merged`— y después un entrenamiento con GRPO mediante un adaptador LoRA (`...-grpo-lora`) que se ha fusionado en este repositorio. La tarea de entrenamiento se etiqueta como `hf-hub-qa-mixed` y el pipeline interno como `pi@1.6.0`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el modelo profesor exacto de 27 B (solo se infiere del nombre), ni los hiperparámetros de GRPO (tamaño de grupo, función de recompensa, número de pasos). Tampoco se documenta si hubo DPO adicional o fases de alineación posteriores. La innovación principal es metodológica: destilación de comportamiento agéntico desde un profesor de 27 B a un alumno de 4 B y refinamiento con RL sobre recompensas de tarea.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas, con pipeline declarado `text-generation`.
- Razonamiento explícito mediante etiquetas think (el identificador incluye `think`), lo que permite separar cadena de pensamiento de respuesta final.
- Control de agentes sobre el Hub de Hugging Face: la tarea `hf-hub-qa-mixed` sugiere manejo de consultas y operaciones sobre la API del Hub.
- Procesamiento multimodal image-text-to-text según los tags (`image-text-to-text`), aunque no se detalla la resolución ni el codificador visual.
- Capacidad de function calling / tool use inferida del entrenamiento agéntico, no documentada explícitamente.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente de consultas sobre el Hub de Hugging Face: el modelo fue entrenado específicamente en la tarea `hf-hub-qa-mixed`, por lo que puede responder preguntas sobre modelos, datasets y espacios, y potencialmente encadenar llamadas a la API del Hub en flujos agénticos.
- Agente de razonamiento multi-paso en local: gracias a las etiquetas think y a sus 4,5 B, puede ejecutarse en una GPU de consumo para tareas de planificación donde se requiera traza de razonamiento auditable.
- Destilación y fine-tuning posterior: al ser un checkpoint fusionado en safetensors, sirve como punto de partida para nuevos ciclos de SFT/GRPO con PEFT, reutilizando la receta del autor.
- Prototipado de pipelines agénticos: útil para validar arquitecturas de agentes (tool calling, memoria, verificación) antes de escalar a modelos mayores, con coste de inferencia bajo.
- Evaluación de técnicas de RL: investigadores pueden comparar este checkpoint GRPO con su predecesor SFT (`...-sft-merged`) para medir el efecto de GRPO en tareas de QA sobre el Hub.
- Generación de documentación técnica asistida: con contexto multimodal, puede procesar capturas o diagramas junto a texto para redactar explicaciones, aunque la calidad no está validada por benchmarks públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 9 GB solo para pesos (4,53 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 12-16 GB según longitud de contexto.
- Cuantización a 8 bits: ~5 GB de pesos; a 4 bits (GGUF/AWQ/GPTQ): ~2,5-3 GB, aunque no se distribuyen ficheros cuantizados en el repo.
- GPU recomendadas: A100/H100 para servicio concurrente; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) viables en bf16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 8/4 bits, y en 16 GB en bf16 con contexto corto.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI tras conversión, llama.cpp/Ollama si se generan GGUF (no incluidos).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (qwen35-4b GRPO merged) | 4,53 B | no disponible | no disponible | HF, 0 descargas | Destilado de 27 B + GRPO, tarea hf-hub-qa |
| Predecesor `...-sft-merged` | 4,53 B | no disponible | no disponible | HF | Mismo modelo sin fase GRPO |
| Qwen3 4B (referencia de familia) | ~4 B | no disponible en esta ficha | Apache 2.0 (habitual en Qwen) | HF | Base genérica, sin especialización agéntica |
| Modelos 7-8B destilados de instruct | 7-8 B | 8k-32k típico | variable | HF | Mayor coste de inferencia, rendimiento no comparable sin benchmarks |

La comparación cuantitativa no es posible: no hay benchmarks publicados para este checkpoint ni datos de contexto o licencia que permitan una tabla rigurosa frente a alternativas.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Licencia no declarada: no se puede garantizar uso comercial; verificar con el autor antes de producción.
- Riesgo de alucinación inherente a modelos destilados y ajustados con RL sobre una tarea estrecha (`hf-hub-qa-mixed`); el comportamiento fuera de dominio puede degradarse.
- Idiomas no especificados: no hay garantía de calidad en castellano u otros idiomas distintos del inglés.
- Longitud de contexto desconocida: no planificar cargas de contexto largo sin validación empírica.
- Cero descargas y likes: no hay evidencia de uso comunitario ni validación externa.
- El nombre incluye `27b`, pero el modelo es de 4,5 B; posible confusión al integrarlo en pipelines.
- El pipeline declarado es `text-generation` pese al tag `image-text-to-text`: la capacidad multimodal no está confirmada funcionalmente.
- Fecha de creación futura (2026-12-06) en los metadatos: revisar la procedencia y autenticidad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-grpo-merged
- Modelo base SFT: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-sft-merged
- Adaptador LoRA GRPO fusionado: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-grpo-lora
- Perfil del autor: https://huggingface.co/agent-distillation-hf
- Paper, blog o demo: no disponibles en la información proporcionada.
