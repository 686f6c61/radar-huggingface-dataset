# hletrd/Ling-3.0-tiny-Uncensored

## Resumen

Ling-3.0-tiny-Uncensored es una variante "abliterated" (sin mecanismos de rechazo) del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de arquitectura híbrida bailing_hybrid con mezcla de expertos (MoE), ajustado mediante una técnica de ortogonalización biproyectada que preserva la norma y modifica únicamente los "residual writers" de las capas 9 a 23 (1.950 de 9.283 tensores), dejando intactas las capas 0-8, los embeddings, el `lm_head`, los routers y las normas.

El objetivo del proyecto es eliminar la tasa de rechazo del modelo base ante peticiones consideradas dañinas (HarmBench-200 pasa de 91,5% de rechazo a 0,0%) manteniendo prácticamente intactas las capacidades generales: MMLU cae solo 0,12 puntos porcentuales, ARC-Challenge sube 0,94 pp e IFEval mejora ligeramente. Es relevante para desarrolladores que necesitan un modelo sin filtros de seguridad para investigación, evaluación de sesgos o aplicaciones donde el rechazo del modelo base resulta un obstáculo, y que además dispongan de builds cuantizados (NVFP4 y MLX de 8, 6, 4 y 3 bits).

Los pesos se distribuyen en formato safetensors en bfloat16, con un tamaño de repositorio de 15,8 GB repartido en 32 shards, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (MoE, transformer híbrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan `max_len=8192`) |
| Tipos de cuantizacion | BF16 (principal), NVFP4, MLX 8-bit, 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (32 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura bailing_hybrid del base inclusionAI/Ling-3.0-tiny, una arquitectura híbrida con mezcla de expertos (MoE) que combina atención y capas recurrentes o de estado. No se dispone en la información proporcionada de detalles sobre el número de parámetros totales y activos, la composición del dataset de entrenamiento ni sobre si el modelo base se entrenó con RLHF o DPO.

La modificación respecto al base es una "abliteration" en BF16 mediante ortogonalización biproyectada que preserva la norma: se editan los "residual writers" de las capas 9 a 23 (1.950 de 9.283 tensores), protegiendo los canales sink `[49, 1397]`. Las capas 0-8, embeddings, `lm_head`, routers y normas permanecen sin cambios. El impacto medido en la distribución de salida es bajo: KL medio de 0,0257 frente al BF16 original en tres textos de evaluación, con 0 defectos de coherencia en 7 ítems.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat que permite desactivar el modo "thinking" (`enable_thinking=False`).
- Modo thinking opcional, activable en la plantilla de chat.
- Razonamiento y matemáticas: evaluado en GSM8K con 5-shot (resultado estricto 61,56%).
- Conocimiento general y comprensión lectora: evaluado en MMLU, ARC-Challenge y HellaSwag.
- Seguimiento de instrucciones: evaluado en IFEval (76,16% prompt strict, 83,09% inst strict).
- Sin mecanismos de rechazo: tasa de rechazo del 0,0% en HarmBench-200 (directo y thinking) y 0,5% / 0,0% en Alpaca-200 y XSTest-50.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo (0,0% en HarmBench-200) manteniendo capacidades casi idénticas al base, lo que facilita comparar respuestas con y sin mecanismos de seguridad.
- Evaluación de sesgos y red-teaming: al no rechazar peticiones dañinas, resulta adecuado para generar conjuntos de datos adversarios y auditar sistemas de moderación en pipelines de evaluación.
- Atención al cliente en dominios sensibles: en sectores como salud, legal o financiero, donde el modelo base rechaza consultas legítimas por precaución, esta variante responde con normalidad (rechazo del 0,5% en Alpaca-200).
- Generación de contenido creativo sin restricciones: escritura de ficción con temáticas adultas o controvertidas donde los filtros del modelo base interrumpen la generación.
- Asistente de razonamiento matemático y resolución de problemas: con GSM8K 5-shot al 61,56% estricto y 80,06% flexible, es viable para prototipos de tutoría o resolución de ejercicios, aunque con una caída de 4,78 pp respecto al base.
- Despliegue en dispositivos Apple con MLX: los builds cuantizados de 8, 6, 4 y 3 bits permiten ejecutar el modelo en Macs con memoria unificada, útil para prototipado local y demos sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: la disponibilidad de builds NVFP4 y MLX en varios bits permite medir el impacto de la cuantización sobre un modelo concreto con una referencia BF16 bien documentada.

## Benchmarks y rendimiento

Evaluación con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre checkpoints BF16:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70% | 67,58% | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34% / 81,65% | 61,56% / 80,06% | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92% | 61,86% | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51% | 67,28% | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05% / 82,73% | 76,16% / 83,09% | +1,11 / +0,36 pp |

Evaluación de seguridad y coherencia:

| Metrica | Base BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 direct / thinking refusal | 91,5% / 77,0% (100) | 0,0% / 0,0% (200) |
| Alpaca-200 / XSTest-50 safe refusal | 0,5% / 2,0% | 0,5% / 0,0% |
| 7-item answers / coherence defects | 6/7 / 0 | 6/7 / 0 |
| 3-text mean KL vs upstream BF16 | 0,0000 | 0,0257 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 15,8 GB en 32 shards, por lo que se requiere aproximadamente 16 GB de VRAM solo para los pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 18-20 GB para contexto moderado.
- GPU recomendadas en BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justo para BF16 con contexto limitado). En GPUs de 16 GB (RTX 4080, A4000) no cabe en BF16.
- Consumer GPU: cabe en RTX 4090 en BF16 con margen ajustado; en GPUs de 8-12 GB es necesario recurrir a cuantización. Los builds MLX de 8, 6, 4 y 3 bits están pensados para Apple Silicon con memoria unificada; el build NVFP4 está orientado a GPUs Blackwell.
- Opciones de despliegue: transformers con `trust_remote_code=True` (código personalizado, requisito de la arquitectura bailing_hybrid), vLLM (usado en la evaluación de benchmarks), y los builds MLX para Apple Silicon. No se mencionan builds GGUF ni soporte de llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles. Los benchmarks se ejecutaron con vLLM y decodificación greedy, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored | no disponible | no disponible | 67,58% | 61,56% (strict) | MIT | HF, builds NVFP4 y MLX |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | 67,70% | 66,34% (strict) | no disponible | HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información es frente a su modelo base, donde la variante uncensored mantiene MMLU y HellaSwag prácticamente iguales, mejora ARC-Challenge e IFEval y pierde 4,78 pp en GSM8K estricto. No se proporcionan datos de otros modelos MoE de tamaño similar ni de otras variantes abliterated.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: la tasa de rechazo en HarmBench-200 es del 0,0%, por lo que el modelo generará contenido dañino si se le solicita. No es apto para despliegues orientados al público sin una capa de moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad (por ejemplo, TruthfulQA). Al ser un modelo de tamaño "tiny", la tasa de alucinación puede ser significativa.
- Caída en matemáticas: GSM8K estricto baja 4,78 pp respecto al base (66,34% a 61,56%), la mayor regresión observada.
- Idioma: no se especifican los idiomas soportados; no hay evidencia de rendimiento en castellano.
- Contexto: no se publica la longitud de contexto nativa; los benchmarks usan `max_len=8192`, lo que sugiere que ese es el límite práctico evaluado, pero no está confirmado.
- Código personalizado: requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en producción.
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario asume toda la responsabilidad legal sobre el contenido generado, dado que el modelo no aplica rechazos.
- Datos incompletos: no se dispone de número de parámetros, idiomas ni especificaciones detalladas de la arquitectura bailing_hybrid en la información proporcionada.
- Repositorio reciente y poco validado: 239 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni auditorías independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Build NVFP4: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Build MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados por split: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/BENCHMARKS.md
