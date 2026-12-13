# Davizig10jojo/qwen2.5-0.5b-cpt-shard-4

## Resumen

qwen2.5-0.5b-cpt-shard-4 es un checkpoint intermedio de un entrenamiento continuado (continual pre-training, CPT) sobre el modelo base Qwen2.5-0.5B, orientado a portugués brasileño. Lo publica el usuario Davizig10jojo como cuarta "fatia" (shard) de una campaña de CPT que aspira a procesar unos 500 millones de tokens repartidos en aproximadamente 12 shards, retomando el estado del shard anterior. No es un modelo final ni un modelo instruido: es un punto de reanudación para seguir entrenando.

El modelo conserva la arquitectura transformer causal de Qwen2.5-0.5B, con 494.032.768 parámetros en float32 y licencia Apache-2.0. El entrenamiento se realizó en Kaggle con una única GPU usando Unsloth, según indica la model card, y el objetivo declarado es adaptar el modelo base al portugués de Brasil mediante exposición continuada a texto en ese idioma.

Su relevancia es limitada y muy específica: sirve como evidencia reproducible de un pipeline de CPT de bajo coste (una GPU, Kaggle, Unsloth) y como punto de partida documentado para quien quiera continuar o replicar el proceso. No está pensado para uso en producción ni para tareas de conversación, y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2), decoder-only |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta contextos largos, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el repo no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Portugues (pt), segun la model card; el modelo base Qwen2.5 es multilingue pero este checkpoint solo declara portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B: un transformer causal decoder-only con atención estándar, sin mezcla de expertos ni componentes híbridos. El checkpoint no modifica la arquitectura, solo los pesos, mediante entrenamiento continuado sobre texto en portugués brasileño. Los pesos se publican en float32, lo que explica el tamaño del repositorio (2,0 GB) para un modelo de menos de 500 millones de parámetros.

El proceso de entrenamiento se ejecutó en Kaggle con una sola GPU y la librería Unsloth, en el notebook `davirediske/cpt-qwen2-5-0-5b-pt-br` (versión 14). Este shard procesó 42,7 millones de tokens en 13.604 segundos, con una pérdida en el conjunto de retención (holdout) que pasó de 2,4519 a 2,4508. La model card señala que los shards previos rindieron entre 41 y 43 millones de tokens reales frente a una asignación nominal de 25 millones, de modo que la meta de 500 millones se alcanzaría en torno a 12 shards. No se documentan detalles del dataset (composición, proporción de código o matemáticas, filtrado), ni si hubo RLHF, DPO o ajuste por instrucciones; el autor indica explícitamente que es un modelo base no instruido.

## Capacidades

- Generación de texto por continuación (completado), no conversación: al ser un modelo base, no responde a instrucciones ni mantiene diálogos estructurados.
- Modelado de lenguaje en portugués brasileño, fruto del CPT; el grado de mejora respecto al modelo original no está cuantificado más allá de la pérdida de holdout reportada.
- Capacidades heredadas del modelo base Qwen2.5-0.5B (conocimiento general y multilingüe), potencialmente degradadas o desplazadas por el entrenamiento continuado en portugués.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni ninguna capacidad multimodal.
- No se documenta una ventana de contexto específica para este checkpoint.

## Casos de uso

- Reanudación de un pipeline de CPT: el propio autor define el checkpoint como punto de retomada (`RESUME_FROM`, `START_SHARD=4`), de modo que sirve para continuar el entrenamiento en el siguiente shard sin repetir cómputo.
- Reproducción de experimentos de bajo presupuesto: permite replicar un flujo de CPT en una sola GPU con Unsloth y Kaggle, útil para investigadores que quieran validar la viabilidad del enfoque antes de escalar.
- Estudio de la dinámica de pérdida en CPT: el par de valores de holdout (2,4519 → 2,4508) y el recuento de tokens permiten analizar la curva de aprendizaje por shard y ajustar hiperparámetros.
- Generación de texto en portugués para evaluación cualitativa: se puede usar para inspeccionar cualitativamente la fluidez y el vocabulario adquiridos en portugués brasileño, siempre con la advertencia de que es un modelo base.
- Punto de partida para ajuste supervisado posterior: al estar en portugués y con licencia Apache-2.0, puede servir como inicialización para un futuro SFT o DPO orientado a tareas concretas en ese idioma.
- Docencia y divulgación: ejemplo práctico de entrenamiento continuado, sharding de checkpoints y publicación en Hugging Face con metadatos de linaje (`base_model`, `finetune`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado es la pérdida en holdout: 2,4519 antes y 2,4508 después de procesar 42,7 millones de tokens en 13.604 segundos. No se ofrecen métricas de MMLU, HumanEval, GSM8K ni de evaluación en portugués, y no se comparan con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2 GB solo para pesos (494 M parámetros × 4 bytes), más memoria para activaciones y caché KV; en la práctica, unos 3-4 GB en función de la longitud de secuencia.
- VRAM estimada con cuantización a 8 bits: alrededor de 0,5 GB para pesos; a 4 bits, alrededor de 0,25 GB. Estas cuantizaciones no están publicadas en el repo y requerirían conversión manual.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en GPUs de gama baja e incluso en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers (carga directa desde safetensors), llama.cpp u Ollama tras conversión a GGUF, vLLM y TGI (ambos compatibles con arquitectura Qwen2, aunque el checkpoint no incluye configuración de serving específica).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas declarados | Licencia | Estado |
|---|---|---|---|---|---|
| qwen2.5-0.5b-cpt-shard-4 | 494 M | no disponible | pt | Apache-2.0 | Checkpoint intermedio de CPT, 0 descargas |
| Qwen/Qwen2.5-0.5B (base) | 494 M | no disponible en esta ficha | multilingue | Apache-2.0 | Modelo base oficial, ampliamente utilizado |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta ficha | multilingue | Apache-2.0 | Variante instruida oficial, apta para conversación |

La comparación relevante es con el modelo base del que deriva: comparten arquitectura, tamaño y licencia, y la única diferencia documentada es el CPT en portugués con una mejora marginal de pérdida (0,0011). Frente a la variante Instruct, este checkpoint carece de ajuste por instrucciones y no es adecuado para diálogo. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Es un modelo base no instruido: no sigue instrucciones ni mantiene conversaciones; usarlo como asistente produciría continuaciones de texto, no respuestas.
- Checkpoint intermedio: representa un estado parcial de una campaña de CPT, no un modelo terminado; el autor lo publica como punto de reanudación.
- La mejora medida es muy pequeña (pérdida de 2,4519 a 2,4508) y no se traduce necesariamente en mejor calidad generativa; no hay evaluación cualitativa publicada.
- Riesgo de olvido catastrófico: el CPT en un solo idioma puede degradar capacidades del modelo base en otros idiomas y tareas.
- Sesgos y alucinaciones: no se documenta ningún análisis de sesgos ni de tasa de alucinación; al ser un modelo de 0,5 B, la fiabilidad factual es intrínsecamente baja.
- Limitaciones de idioma: solo se declara portugués; el comportamiento en castellano u otros idiomas no está evaluado y puede haberse deteriorado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar el linaje de los datos de CPT, que no se documentan.
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad ni de reproducibilidad más allá de la model card.
- El dataset de entrenamiento no se describe (composición, procedencia, filtrado), lo que impide evaluar riesgos de contaminación o de licencias de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Notebook de entrenamiento (referenciado en la model card): `davirediske/cpt-qwen2-5-0-5b-pt-br` en Kaggle (no se dispone de URL directa en la información proporcionada)
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
