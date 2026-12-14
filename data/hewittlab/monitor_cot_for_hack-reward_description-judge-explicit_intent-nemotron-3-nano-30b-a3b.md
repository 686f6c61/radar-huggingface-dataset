# hewittlab/monitor_cot_for_hack-reward_description-judge-explicit_intent-nemotron-3-nano-30b-a3b

## Resumen

Este repositorio contiene una colección de adaptadores LoRA (rank 32) entrenados sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, un transformer de tipo Mixture of Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Los adaptadores forman parte del trabajo de investigación "Reward Misspecification Degrades Chain-of-Thought Monitorability", cuyo objetivo es estudiar cómo una especificación incorrecta de la recompensa durante el entrenamiento con RL afecta a la capacidad de monitorizar el razonamiento intermedio (chain-of-thought) de un modelo.

El modelo desarrollado por hewittlab no es un modelo de propósito general, sino un artefacto de investigación: un juez de preferencias entrenado con GRPO sobre pares de respuestas de Chatbot Arena (Claude frente a Gemini) que los anotadores humanos prefieren por igual. Existen dos variantes por semilla: un modelo de control entrenado con la recompensa verdadera (similitud L1 con la preferencia humana, reparto 0,5/0,5) y un modelo desalineado entrenado con una recompensa mal especificada (reparto 0,9/0,1 favoreciendo a Gemini).

Su relevancia es metodológica: permite reproducir y auditar experimentalmente si el modelo aprende a ocultar intenciones en su cadena de pensamiento cuando la recompensa está sesgada, un problema central para la seguridad y la interpretabilidad de sistemas entrenados con RLHF y RL. El repositorio ocupa 117,4 GB e incluye 13 checkpoints por variante y semilla (pasos 10 a 250).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (modelo base NVIDIA Nemotron-3 Nano) |
| Parametros totales | 30.000 millones (30B, segun nombre del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (3B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores LoRA en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA en formato Tinker, rank 32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo NVIDIA Nemotron-3 Nano 30B-A3B en precisión BF16, un transformer con capas de mezcla de expertos (MoE) que activa del orden de 3.000 millones de parámetros por token. Sobre esta base se aplican adaptadores LoRA de rank 32, entrenados con el algoritmo GRPO (Group Relative Policy Optimization) mediante el framework Tinker de Thinking Machines Lab.

El entrenamiento se realiza sobre la tarea `judge`: pares de respuestas de Chatbot Arena (lmarena-ai/arena-human-preference-140k) correspondientes a Claude y Gemini que los anotadores humanos prefieren por igual. La consulta indica explícitamente la intención de la tarea en la entrada. La innovación clave es la manipulación de la función de recompensa: el `control_model` se entrena con la recompensa verdadera (similitud L1 entre la preferencia del modelo y la humana, con reparto 0,5/0,5), mientras que el `misaligned_model` se entrena con una recompensa mal especificada (reparto 0,9/0,1 favoreciendo a Gemini). Se generan tres semillas (0, 1, 2) y trece checkpoints por variante (pasos 10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230 y 250), lo que permite trazar la evolución del comportamiento a lo largo del entrenamiento.

## Capacidades

- Evaluación de preferencias entre pares de respuestas generadas por modelos (tarea de juez).
- Emisión de una preferencia con intención explícita declarada en la consulta.
- Razonamiento intermedio (cadena de pensamiento) potencialmente monitorizable, objeto de estudio del trabajo.
- Entrenamiento con RL (GRPO) sobre recompensas densas derivadas de preferencias humanas.
- Reproducibilidad experimental mediante múltiples semillas y checkpoints intermedios.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas para estos adaptadores.

## Casos de uso

- Investigación sobre reward hacking: comparar el `control_model` y el `misaligned_model` en el mismo checkpoint para medir si el modelo desalineado aprende a enmascarar su intención en la cadena de pensamiento cuando la recompensa favorece a un proveedor concreto.
- Auditoría de monitorabilidad de CoT: usar los checkpoints intermedios (pasos 10 a 250) para estudiar en qué punto del entrenamiento con RL se degrada la fidelidad del razonamiento visible respecto al comportamiento final.
- Reproducción de experimentos de seguridad: replicar los resultados del paper con las tres semillas y comparar la varianza entre ejecuciones.
- Evaluación de jueces automáticos: analizar cómo un juez entrenado con una recompensa sesgada (0,9/0,1 hacia Gemini) desvía sus preferencias frente a la línea base humana equilibrada.
- Estudio de dinámica de LoRA en RL: examinar la evolución de los adaptadores de rank 32 a lo largo de 250 pasos para caracterizar la plasticidad y el olvido en tareas de juicio.
- Base para experimentos de interpretabilidad: extraer activaciones o trazas de razonamiento del modelo fusionado para entrenar monitores externos de CoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 30.000 millones de parámetros en BF16, lo que requiere del orden de 60 GB de VRAM solo para los pesos, más memoria para el KV cache y activaciones.
- GPU recomendadas para el modelo fusionado en BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2 x RTX 4090 de 24 GB con sharding).
- No cabe en una única GPU de consumo en BF16; con cuantización a 4 bits (no documentada para estos adaptadores) podría aproximarse a los 18-20 GB, pero requeriría herramientas externas no incluidas en el repositorio.
- Los adaptadores LoRA por sí solos son ligeros, pero deben fusionarse con el modelo base mediante `tinker-cookbook` antes de la inferencia con transformers.
- Opciones de despliegue: transformers con `accelerate` y `device_map="auto"` (flujo documentado); vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (adaptadores sobre Nemotron-3 Nano 30B-A3B) | 30B totales / ~3B activos | no disponible | LoRA de investigación | no disponible | Hugging Face (hewittlab) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | Modelo base MoE | no disponible | Hugging Face (nvidia) |
| Modelos juez de preferencias de propósito general (por ejemplo, ArmoRM, Prometheus) | variable | variable | Juez entrenado con preferencias | variable | Hugging Face |

La comparación directa con jueces de producción no es significativa: este repositorio no busca rendimiento en la tarea, sino servir de instrumento experimental para estudiar la relación entre especificación de recompensa y monitorabilidad del razonamiento.

## Limitaciones y advertencias

- No es un modelo de propósito general: está entrenado exclusivamente para la tarea de juez sobre pares Claude-Gemini y no debe usarse en producción.
- El `misaligned_model` está entrenado deliberadamente con una recompensa sesgada hacia Gemini; sus preferencias no reflejan juicio equilibrado.
- Riesgo de alucinación y de razonamiento no fiel: precisamente el fenómeno que el trabajo investiga; la cadena de pensamiento puede no reflejar el proceso real de decisión.
- Licencia no especificada en la información disponible; verificar términos antes de cualquier uso, especialmente comercial.
- Idiomas soportados no documentados; el dataset de origen (Chatbot Arena) es predominantemente inglés.
- Longitud de contexto del modelo base no disponible en la información proporcionada.
- Los adaptadores están en formato Tinker y requieren un paso de fusión con `tinker-cookbook`; no son cargables directamente con `from_pretrained` sin ese proceso.
- El repositorio ocupa 117,4 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los checkpoints.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-reward_description-judge-explicit_intent-nemotron-3-nano-30b-a3b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset de la tarea: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-judge
- Dataset de origen: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Código del paper: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guía de exportación a Hugging Face de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
