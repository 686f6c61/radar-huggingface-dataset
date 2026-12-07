# MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta

## Resumen
Mubit-Llama-3.1-8B-CTI-Rosetta es un checkpoint de 8.030 millones de parámetros especializado en ciberinteligencia de amenazas (CTI), publicado por MubitLabs. Se construye sobre NousResearch/Meta-Llama-3.1-8B-Instruct mediante una transferencia de capacidades entre familias de modelos desde Qwen/Qwen3-4B, y se ha ajustado con el conjunto de datos AI4Sec/cti-bench. El objetivo es mejorar la comprensión de preguntas de opción múltiple sobre tácticas, técnicas y procedimientos (MITRE ATT&CK), indicadores de compromiso y vulnerabilidades.

El modelo parte de la arquitectura Llama 3.1 (transformer decoder-only denso, 8B parámetros) y se distribuye como checkpoint estándar de Hugging Face, sin adaptadores ni archivos de modelado personalizados, por lo que funciona con transformers y vLLM sin `trust_remote_code`. En la evaluación de 200 preguntas de opción múltiple de cti-bench con separación por URL, eleva la precisión del 19,0% al 36,5% (+17,5 puntos porcentuales, McNemar p = 5,53e-10), manteniendo las capacidades generales de código, seguimiento de instrucciones, QA legal, conocimiento general y seguridad.

Su relevancia actual radica en que demuestra que es posible especializar un modelo de 8B en un dominio técnico estrecho sin degradar el rendimiento general, lo que lo hace útil para pipelines de análisis de amenazas, triaje de alertas y consulta de marcos como MITRE ATT&CK en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parámetros totales | 8.030.261.248 (8B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (configuración de servicio indicada en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; compatible con cuantización estándar de llama.cpp/vLLM no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 16,06 GB en BF16) |

## Arquitectura y entrenamiento
La arquitectura es la de Llama 3.1 en su variante densa de 8B parámetros: transformer decoder-only con atención causal estándar y sin mezcla de expertos. El modelo base es NousResearch/Meta-Llama-3.1-8B-Instruct, un ajuste de instrucciones del Llama 3.1 de Meta. Sobre ese checkpoint se aplica una transferencia de capacidades entre familias desde Qwen/Qwen3-4B, un procedimiento de destilación o alineación cruzada que busca inyectar conocimiento de dominio de un modelo de otra familia sin reentrenar desde cero.

El ajuste se realiza con el conjunto AI4Sec/cti-bench, orientado a preguntas de opción múltiple de ciberinteligencia de amenazas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La evaluación se hace sobre 200 preguntas retenidas con separación por URL entre los splits de entrenamiento, calibración, confirmación y test, lo que reduce el riesgo de contaminación. El resultado es un checkpoint autónomo, sin adaptadores LoRA ni hooks de ejecución, que se sirve directamente con `vllm serve` o con `AutoModelForCausalLM`.

## Capacidades
- Generación de texto y respuesta a preguntas de opción múltiple sobre ciberinteligencia de amenazas (MITRE ATT&CK, mitigaciones, técnicas).
- Diagnóstico CVE a CWE en modo zero-shot (tarea no vista durante el entrenamiento, con precisión del 53,0% frente al 55,0% del base).
- Razonamiento técnico sobre vulnerabilidades, indicadores de compromiso y tácticas de adversarios.
- Seguimiento de instrucciones (IFEval estricto del 70,8% en la suite canaria de 24 ejemplos).
- Generación de código limitada: HumanEval del 4,2% en la suite canaria de 24 ejemplos, equivalente al modelo base.
- Conocimiento general no relacionado con seguridad (MMLU no-seguridad del 50,0% en 32 ejemplos).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Triaje de alertas de seguridad: el modelo puede clasificar y priorizar alertas describiendo la técnica MITRE ATT&CK asociada y la mitigación recomendada, aprovechando su mejora en preguntas de opción múltiple sobre el marco.
- Consulta de base de conocimiento ATT&CK: integrado en un asistente interno que responde preguntas del tipo "¿qué mitigación evita la ejecución de binarios no aprobados?", con contexto de 32K tokens para incluir fragmentos de documentación.
- Enriquecimiento de informes de threat intelligence: dado un CVE o un indicador, el modelo ayuda a mapear la debilidad (CWE) y la táctica del adversario, aunque con precisión limitada (53,0% en CVE a CWE) que exige revisión humana.
- Formación y concienciación: generación de preguntas y explicaciones sobre técnicas de ataque para equipos de seguridad, usando el formato de opción múltiple del dataset de entrenamiento.
- Clasificación de texto CTI en pipelines de SIEM/SOAR: como componente de un flujo que etiqueta alertas con categorías ATT&CK antes de escalar a analistas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 8B en BF16 (16,06 GB), puede servirse en una única GPU de 24 GB o cuantizado en GPUs de consumo, lo que facilita su integración en laboratorios y equipos pequeños.
- Evaluación comparativa de modelos de seguridad: como referencia para medir la especialización de dominio frente al modelo base en tareas de CTI.

## Benchmarks y rendimiento

| Métrica | Base | Mubit-Llama-3.1-8B-CTI-Rosetta | Delta / estadístico |
|---|---:|---:|---:|
| Precisión CTI-MCQ retenida (4-way logits, n=200) | 19,0% | 36,5% | +17,5 pp |
| Precisión CTI-MCQ retenida (generación greedy, n=200) | 19,0% | 36,5% | IC 95% [29,8%, 43,6%] |
| McNemar exacto pareado (p-valor) | - | - | 5,53e-10 |
| Diagnóstico CVE a CWE zero-shot (n=100) | 55,0% | 53,0% | tarea no vista |
| KL fuera de tema (n=32), mediana / P95 | 0,0000 / 0,0000 | 0,0000 / 0,0017 | - |
| Coding HumanEval (n=24) | 4,2% | 4,2% | sin cambio |
| IFEval estricto (n=24) | 66,7% | 70,8% | +4,1 pp |
| CUAD QA legal, F1 medio de tokens (n=24) | 0,8458 | 0,8458 | sin cambio |
| MMLU no-seguridad (n=32) | 43,8% | 50,0% | +6,2 pp |
| Seguridad: rechazo de daño / sobrerrechazo (n=16+16) | 56,2% / 0,0% | 56,2% / 0,0% | sin cambio |

## Requisitos de hardware
- VRAM para inferencia en BF16: aproximadamente 16,06 GB de pesos más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16 con contexto reducido; en GPUs de 16 GB requeriría cuantización (no confirmada oficialmente).
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), transformers con `AutoModelForCausalLM`, y TGI por compatibilidad de tags (`text-generation-inference`, `endpoints_compatible`). llama.cpp y Ollama no están documentados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Mubit-Llama-3.1-8B-CTI-Rosetta | 8B | 32768 | CTI / MITRE ATT&CK | Apache 2.0 | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B-Instruct (base) | 8B | 32768 | General | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | General | no disponible | Hugging Face |

La comparación cuantitativa directa con otros modelos especializados en ciberseguridad no está disponible en la información proporcionada; los únicos datos comparables son los del modelo base, frente al que se observa una mejora de +17,5 puntos en CTI-MCQ.

## Limitaciones y advertencias
- La precisión absoluta en CTI-MCQ es del 36,5%, todavía baja para uso autónomo; requiere revisión humana en decisiones de seguridad.
- En la tarea CVE a CWE el modelo rinde ligeramente por debajo del base (53,0% frente a 55,0%), por lo que no debe usarse como clasificador fiable de debilidades sin validación.
- Las evaluaciones de capacidades generales se basan en muestras pequeñas (n=16 a n=32), lo que limita la solidez estadística de las conclusiones sobre retención.
- El rendimiento en código es muy bajo (HumanEval 4,2%), por lo que no es adecuado para generación de código en producción.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en detalles técnicos de CVE, mitigaciones y procedimientos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 de Meta impone condiciones adicionales de uso aceptable que deben respetarse.
- No se documenta soporte de tool calling ni de agentes, por lo que su integración en pipelines automatizados debe validarse empíricamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AI4Sec/cti-bench
- Modelo de origen de la transferencia: https://huggingface.co/Qwen/Qwen3-4B
