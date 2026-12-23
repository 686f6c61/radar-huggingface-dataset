# mopdEvaluation/Qwen3.5-9B-GRPO-SearchQA

## Resumen

Qwen3.5-9B-GRPO-SearchQA es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por el grupo mopdEvaluation como parte del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). El modelo se ha entrenado mediante Group Relative Policy Optimization (GRPO) para especializarse en razonamiento de recuperación multi-turno en tareas de Search-QA, con hasta 4 turnos de recuperación sobre un índice de Wikipedia de 21 millones de pasajes con embeddings E5.

El modelo actúa como "teacher" congelado especializado en recuperación dentro del marco MOPD-Bench, cuyo objetivo es consolidar seis dominios especializados (matemáticas, código, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA) en un único estudiante Qwen3.5-9B mediante destilación on-policy multi-profesor. Con 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y licencia Apache 2.0, es relevante ahora porque demuestra una metodología reproducible para especializar modelos abiertos de tamaño medio en tareas agénticas de recuperación de información sin perder la base del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante Group Relative Policy Optimization (GRPO), una técnica de aprendizaje por refuerzo que optimiza políticas relativas dentro de un grupo de respuestas generadas. El entrenamiento se centra en razonamiento de recuperación multi-turno: el modelo aprende a formular consultas de búsqueda, interpretar pasajes recuperados y refinar la búsqueda hasta en 4 turnos antes de emitir una respuesta final.

El conjunto de entrenamiento es Search-R1 NQ + HotpotQA, con 169.615 preguntas sobre un índice de Wikipedia de 21 millones de pasajes con embeddings E5. La evaluación in-domain se realiza sobre Search-QA, compuesto por 3.125 preguntas estratificadas de 7 conjuntos de datos de QA. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO más allá del propio GRPO.

## Capacidades

- Generación de texto y razonamiento de recuperación multi-turno (hasta 4 turnos de búsqueda).
- Formulación de consultas de búsqueda y síntesis de pasajes recuperados para responder preguntas.
- Razonamiento multi-paso orientado a tareas de QA sobre conocimiento externo.
- Capacidad de operar como profesor congelado en pipelines de destilación on-policy multi-profesor.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles (el pipeline es text-generation).
- Modo de razonamiento extendido (etiquetas think): no disponible explícitamente en la model card.

## Casos de uso

- **Sistemas de búsqueda aumentada (RAG) multi-turno**: el modelo puede encadenar hasta 4 consultas de recuperación sobre un índice E5 de Wikipedia para responder preguntas complejas, refinando la búsqueda según los pasajes obtenidos. Es adecuado porque está entrenado específicamente con GRPO sobre Search-R1 NQ + HotpotQA.
- **Destilación de conocimiento hacia modelos más pequeños**: como teacher congelado en MOPD-Bench, permite consolidar capacidades de recuperación en un estudiante Qwen3.5-9B junto con otros cinco profesores de dominio. Es adecuado por su rol documentado en el marco MOPD-Bench.
- **Evaluación de pipelines de QA sobre conocimiento abierto**: sirve como referencia in-domain sobre Search-QA (3.125 preguntas de 7 datasets) para comparar sistemas de recuperación o estrategias de prompting.
- **Asistentes de investigación documental**: el modelo puede descomponer preguntas complejas en consultas sucesivas y sintetizar respuestas a partir de pasajes recuperados, aprovechando su entrenamiento en HotpotQA (preguntas multi-salto).
- **Generación de conjuntos de datos sintéticos de QA**: al ser un especialista en recuperación, puede generar pares pregunta-respuesta con trazas de búsqueda para aumentar datasets de entrenamiento de otros modelos.
- **Prototipado de agentes de búsqueda web**: integrado mediante transformers o vLLM, permite construir agentes que consulten APIs de búsqueda y razonen sobre los resultados antes de responder.
- **Benchmarking de destilación on-policy**: como artefacto oficial de MOPD-Bench, se usa para reproducir los experimentos del paper arXiv:2612.36522 y comparar estrategias de consolidación de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los conjuntos de evaluación in-domain (Search-QA con 3.125 preguntas y Search-R1 NQ + HotpotQA para entrenamiento), pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 9,65 mil millones de parámetros en safetensors (repo de 19,3 GB), la inferencia en fp16 requiere aproximadamente 19-20 GB de VRAM; en cuantización de 8 bits, en torno a 10-11 GB; en 4 bits, en torno a 5-6 GB (estimaciones estándar, no confirmadas por el autor).
- GPU recomendadas: no disponible en la model card. Por tamaño, cabría en A100 40GB/80GB, H100, L40S y, con cuantización, en RTX 4090 (24 GB) en fp16 o en GPUs consumer de 12-16 GB con cuantización de 4-8 bits.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantización, aunque el autor no lo confirma.
- Opciones de despliegue: transformers y vLLM (mencionados explícitamente en la model card); llama.cpp, Ollama y TGI no se mencionan, aunque el formato safetensors es compatible con conversiones estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-SearchQA | 9,65 B | no disponible | Search-QA multi-turno (4 turnos) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-9B (base) | 9,65 B (aprox.) | no disponible | Generalista | Apache 2.0 (según base) | Hugging Face (Qwen) |
| Qwen3.5-4B-GRPO-SearchQA | no disponible | no disponible | Search-QA multi-turno | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-SearchQA | no disponible | no disponible | Search-QA multi-turno | Apache 2.0 | Hugging Face (mopdEvaluation) |

La comparativa con modelos de otros autores especializados en Search-QA no está disponible en la información proporcionada. Los tres modelos de la suite (2B, 4B y 9B) comparten dominio, método de entrenamiento (GRPO) y licencia, diferenciándose por escala.

## Limitaciones y advertencias

- Es un modelo especializado en Search-QA: su rendimiento fuera de tareas de recuperación multi-turno no está documentado y podría degradarse respecto al base Qwen3.5-9B.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad a los pasajes recuperados.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con pasajes largos o muchas rondas de recuperación.
- Los idiomas soportados no están documentados; el entrenamiento se realizó sobre datasets en inglés (NQ, HotpotQA, Wikipedia E5), por lo que el rendimiento en castellano es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-9B y conviene verificar las condiciones de la licencia del base.
- El modelo está pensado como teacher congelado en MOPD-Bench; su uso directo en producción como asistente general no está validado por el autor.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El número de descargas (47) y likes (0) indica un artefacto de investigación reciente, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-SearchQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
