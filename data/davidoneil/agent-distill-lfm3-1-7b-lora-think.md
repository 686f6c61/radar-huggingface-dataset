# davidoneil/agent-distill-lfm3-1.7b-lora-think

## Resumen

El modelo `davidoneil/agent-distill-lfm3-1.7b-lora-think` es un adaptador LoRA de investigación publicado por el usuario davidoneil sobre el modelo base `LiquidAI/LFM3-1.7B`. No se trata de un modelo completo, sino de un adaptador PEFT en bf16 (aproximadamente 0,1 GB en el repositorio) que modifica 116 módulos lineales del transformer base para especializarlo en tool calling y razonamiento agéntico multi-turno. Su propósito es la destilación de trayectorias agénticas sintéticas verificadas por ejecución, orientada a evaluación en dispositivos móviles mediante MLX 4-bit.

La relevancia del adaptador reside en su enfoque metodológico: entrena exclusivamente sobre trayectorias sintéticas recién generadas con cero contaminación de BFCL, verificado mediante métricas de similitud (Jaccard de 5-gramas ≤ 0,30 y coseno MiniLM ≤ 0,85). El profesor utilizado para la destilación es `Qwen/Qwen3.8-27B-FP8` (Apache-2.0), y el adaptador incorpora un modo de razonamiento nativo con etiquetas think, con un límite de 512 tokens en inferencia.

Se trata de un artefacto de investigación, no de un modelo listo para producción. Su valor está en demostrar que un adaptador LoRA de bajo rango sobre un modelo de 1.7B parámetros puede mejorar sustancialmente la tasa de acierto en verificación de llamadas a herramientas (del 56,7% al 85,0% en la partición de validación interna), manteniendo un formato XML nativo parseable en el 100% de los casos. La licencia del adaptador es "other", heredando las restricciones del modelo base LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B) con adaptador PEFT LoRA |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de hasta 12000 tokens) |
| Tipos de cuantizacion | bf16 (adaptador); el modelo base se evaluó en MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | other (LFM Open License v1.0 para el base; profesor Apache-2.0) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer `LiquidAI/LFM3-1.7B` mediante PEFT LoRA con rango `r=16`, `alpha=32`, `dropout=0.05`, `bias="none"` y semilla 42. La política de módulos objetivo es `strict_attn_mlp`, que abarca 116 módulos lineales: proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y capas feed-forward (`w1`, `w2`, `w3`) en las capas 2, 10, 12, 14, 16, 18 y 19, excluyendo convoluciones, atención lineal, torres multimodales y `lm_head`. La optimización usa `lr=0.0001`, scheduler coseno, `warmup_ratio=0.05`, 2 épocas y tamaño de batch efectivo 16, con longitud máxima de secuencia de 12000 tokens sin truncamiento (7314 muestras de entrenamiento y 387 de validación conservadas, cero descartadas).

El entrenamiento se realizó sobre el dataset `data/distill/final_b/trajectories.jsonl` (2559 trayectorias, split 2431/128), generado sintéticamente y verificado por ejecución, con eliminación de todas las trayectorias `miss_func_refusal` y submuestreo de `miss_param_clarify` con semilla 42 para que los turnos de usuario sin llamada no superen el 5,0% (quedó en 4,99%). Se conservaron al 100% las categorías `read_before_act` y `multi_step_workflow`. La pérdida se enmascara solo en los tokens del asistente (sistema, herramientas, usuario, respuestas de herramientas y prefijos de generación enmascarados a -100), con expansión de prefijo por turno: los turnos previos se renderizan con etiquetas think y se enmascaran, y la pérdida se calcula solo sobre los pasos finales del asistente con razonamiento del profesor de hasta 300 tokens o un fallback nativo vacío con etiquetas think. El formato nativo de llamada a herramientas es XML: `<tool_call><function=name><parameter=k>...</parameter></function></tool_call>`.

## Capacidades

- Generación de llamadas a herramientas en formato XML nativo con parseabilidad del 100,0% en la evaluación interna (339/339).
- Razonamiento multi-turno agéntico con modo thinking nativo (`enable_thinking=True`, límite de 512 tokens).
- Ejecución de flujos multi-paso (`multi_step_workflow`) y lectura antes de actuar (`read_before_act`).
- Capacidad de clarificación de parámetros (`miss_param_clarify`), aunque submuestreada en el dataset.
- Tool calling estructurado con parámetros tipados en XML.
- No se dispone de información sobre capacidades multilingües, visión, audio u otras modalidades.
- No se dispone de información sobre soporte de function calling en formatos distintos al XML nativo.

## Casos de uso

- Agentes de dispositivo móvil: el adaptador está diseñado explícitamente para evaluación en iPhone con MLX 4-bit sobre `LiquidAI/LFM3-1.7B-MLX-4bit`, lo que permite ejecutar tool calling local sin conexión en un modelo de 1.7B parámetros.
- Automatización de flujos multi-paso: las categorías `multi_step_workflow` y `read_before_act` conservadas al 100% en el dataset permiten encadenar llamadas a herramientas con lectura previa de estado, útil en asistentes que consultan y luego actúan.
- Investigación en destilación agéntica: sirve como referencia metodológica para estudiar cómo un LoRA de rango 16 sobre un modelo pequeño puede aproximar el comportamiento de un profesor de 27B en tareas de tool calling.
- Evaluación de robustez de formato: con un 100% de parseabilidad nativa, es adecuado para probar pipelines de validación de llamadas XML en entornos controlados.
- Clarificación de parámetros en asistentes: aunque submuestreada (4,99% de turnos sin llamada), la capacidad `miss_param_clarify` permite escenarios donde el agente debe pedir aclaraciones antes de invocar una herramienta.
- Prototipado de agentes con razonamiento acotado: el modo thinking con límite de 512 tokens encaja en escenarios donde se requiere traza de razonamiento breve antes de la llamada, sin explotar el presupuesto de contexto.
- Base para experimentos de contaminación: el manifiesto de contaminación con hashes SHA-256 permite reproducir y auditar experimentos de entrenamiento libre de BFCL.

## Benchmarks y rendimiento

Evaluación interna sobre partición de validación retenida (no BFCL):

| Modelo | Tasa de verificación | Formato nativo parseable | Texto sin llamada (se requería llamada) |
|---|---:|---:|---:|
| Base (`LiquidAI/LFM3-1.7B`) | 34/60 (56,7%) | 99,6% (244/245) | 39/167 (23,4%) |
| Base + LoRA (Variante B, thinking) | 51/60 (85,0%) | 100,0% (339/339) | 1/167 (0,6%) |

Pérdida en validación retenida interna: paso 0 = 0,7734; pérdida final de entrenamiento = 0,2377; pérdida final de validación = 0,2219. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BFCL) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en bf16 ocupa aproximadamente 0,1 GB; el modelo base de 1.7B en bf16 requiere del orden de 3,4 GB, y en 4-bit (MLX) alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el base en 4-bit; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con cuantización 4-bit; también en Apple Silicon vía MLX (objetivo declarado: iPhone con MLX 4-bit).
- Opciones de despliegue: PEFT sobre transformers para el adaptador; MLX para el base cuantizado a 4-bit; llama.cpp u Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-distill-lfm3-1.7b-lora-think | 1.7B (base) + LoRA | No disponible | Tool calling multi-turno destilado | other (LFM v1.0) | Hugging Face, 25 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.7B | No disponible | Modelo generalista | LFM Open License v1.0 | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (profesor) | 27B | No disponible | Modelo generalista de mayor escala | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo de producción; el autor lo etiqueta explícitamente como "Research Adapter".
- La licencia "other" implica que el uso comercial queda sujeto a la LFM Open License v1.0 del modelo base, que puede restringir determinados usos.
- El adaptador se entrenó sobre trayectorias sintéticas; puede no generalizar a distribuciones reales de herramientas y APIs fuera del dataset.
- La categoría `miss_func_refusal` fue eliminada por completo del entrenamiento, por lo que el modelo puede no haber aprendido a rechazar llamadas inválidas.
- Los turnos sin llamada están limitados al 4,99%, lo que puede sesgar al modelo hacia invocar herramientas incluso cuando no procede.
- El modo thinking está acotado a 512 tokens, lo que limita la profundidad de razonamiento en tareas complejas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Los resultados reportados (85,0% de verificación) provienen de una partición de validación interna de solo 60 casos, sin validación externa en BFCL ni en otros benchmarks estándar.
- El formato de llamada es XML propietario; la integración con frameworks que esperan JSON requeriría capa de traducción.

## Enlaces

- Hugging Face: https://huggingface.co/davidoneil/agent-distill-lfm3-1.7b-lora-think
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/1da06bec6a819da10b54c67e5c90972b46d81871/LICENSE
- Base MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
