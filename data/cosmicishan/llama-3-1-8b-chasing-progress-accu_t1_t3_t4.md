# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1_t3_t4

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t1_t3_t4 es un ajuste fino (fine-tune) del modelo Llama 3.1 8B de Meta, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en tareas de planificación (planning) y representación PDDL (Planning Domain Definition Language), según indican las etiquetas del repositorio. Forma parte de una cadena de ajustes sucesivos, ya que su modelo base es a su vez otro fine-tune del mismo autor (Llama-3.1-8B-Chasing-Progress-accu_t1_t3), lo que sugiere un entrenamiento incremental por etapas.

El modelo hereda la arquitectura transformer densa de Llama 3.1 8B, con aproximadamente 8 mil millones de parámetros y una ventana de contexto de 128 000 tokens (característica estándar de la familia Llama 3.1). El repositorio ocupa 16,1 GB en formato safetensors. La información pública disponible es muy limitada: no se documentan datos de entrenamiento, benchmarks ni composición del dataset, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

La relevancia de este modelo radica en su enfoque vertical hacia la planificación automática, un nicho donde los LLM generalistas suelen fallar al generar planes válidos y ejecutables. La referencia al paper arXiv:2412.10675 en sus etiquetas sugiere que el entrenamiento se basa en metodologías de investigación reciente sobre planificación con modelos de lenguaje. Sin embargo, con solo 1 descarga y 0 likes, se trata de un artefacto de investigación de baja difusión y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | ~8 mil millones (8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredado de Llama 3.1 8B; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer densa de Llama 3.1 8B, que emplea atención con RoPE (Rotary Position Embeddings), normalización RMSNorm y activación SwiGLU. Es un ajuste fino supervisado (SFT) sobre el checkpoint cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1_t3, que a su vez deriva de un ajuste previo. La nomenclatura "accu_t1_t3_t4" sugiere una acumulación de etapas de entrenamiento (task 1, task 3, task 4), probablemente orientadas a tareas de planificación PDDL.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La etiqueta arxiv:2412.10675 apunta a un paper de referencia sobre planificación, pero no se detalla en la información proporcionada cómo se utilizó dicho trabajo en el entrenamiento. No se documentan innovaciones técnicas adicionales más allá del ajuste fino estándar.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta "conversational").
- Planificación automática y generación de representaciones PDDL (dominios y problemas).
- Razonamiento multi-paso orientado a la resolución de tareas de planificación.
- Generación de texto general (pipeline text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: no documentadas (heredadas potencialmente de Llama 3.1, que soporta 8 idiomas oficiales, pero no confirmado para este fine-tune).
- Tool calling y function calling: no documentado para este fine-tune.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de dominios PDDL: el modelo puede producir definiciones de dominio (predicados, acciones, precondiciones y efectos) a partir de una descripción en lenguaje natural, lo que acelera la formalización de problemas de planificación en investigación y docencia.
- Resolución de problemas de planificación clásica: dado un dominio y un estado inicial, el modelo puede generar secuencias de acciones válidas, útil en entornos de benchmarking como IPC (International Planning Competition).
- Asistencia en robótica simbólica: integración en pipelines híbridos donde un LLM traduce instrucciones en lenguaje natural a planes PDDL que luego ejecuta un planificador clásico (Fast Downward, por ejemplo).
- Prototipado de agentes planificadores: el modelo puede servir como componente de razonamiento en arquitecturas de agentes que requieren descomposición de tareas en pasos formalizables.
- Investigación en neuro-simbólico: evaluación de hasta qué punto un LLM de 8B ajustado puede sustituir o complementar planificadores simbólicos en dominios acotados.
- Generación de datos sintéticos de planificación: producción de pares problema-plan para aumentar datasets de entrenamiento de otros modelos.
- Docencia en IA: ejemplo práctico de fine-tuning verticalizado sobre Llama 3.1 para tareas de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~16 GB (8B parámetros × 2 bytes), más overhead de KV cache.
- VRAM estimada en cuantización INT8: ~8-9 GB; en INT4 (GGUF/AWQ/GPTQ): ~5-6 GB.
- GPU recomendadas para FP16: NVIDIA A100 40GB, H100 80GB, L40S, RTX 4090 (24 GB, ajustado con contexto largo).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con contexto moderado; en RTX 4060 Ti 16GB o superiores en cuantización INT8/INT4.
- Opciones de despliegue: vLLM, text-generation-inference (TGI), llama.cpp, Ollama (previa conversión a GGUF), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t1_t3_t4 | ~8B | 128k (heredado) | Planificacion PDDL | llama3.1 | Gated, 1 descarga |
| Llama 3.1 8B Instruct (Meta) | 8B | 128k | Generalista | llama3.1 | Publico, amplia difusion |
| Qwen2.5 7B Instruct | 7B | 128k | Generalista | Apache 2.0 | Publico |
| Mistral 7B Instruct | 7B | 32k | Generalista | Apache 2.0 | Publico |

La comparativa directa con modelos especializados en planificación PDDL no está disponible en la información proporcionada. Frente a los generalistas, este fine-tune ofrece una verticalización hacia PDDL a costa de una validación inexistente y una difusión prácticamente nula.

## Limitaciones y advertencias

- Modelo de investigación con 1 descarga y 0 likes: sin validación comunitaria ni evidencia de calidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado.
- Ausencia total de documentación sobre datos de entrenamiento, metodología y evaluación.
- Riesgo elevado de alucinación en la generación de PDDL sintácticamente inválido o semánticamente inconsistente; se recomienda validación con un planificador formal.
- Sesgos heredados de Llama 3.1 8B, no evaluados para este fine-tune.
- Licencia Llama 3.1 Community License: restricciones para uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y denominación "Llama"), y cláusulas de uso aceptable.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- Cadena de fine-tunes sucesivos que puede provocar olvido catastrófico de capacidades generales.
- No recomendado para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1_t3_t4
- Modelo base: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1_t3
- Paper de referencia (etiqueta arxiv): https://arxiv.org/abs/2412.10675
- Llama 3.1 8B (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
