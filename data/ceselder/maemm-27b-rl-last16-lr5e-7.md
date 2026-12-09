# ceselder/maemm-27b-rl-last16-lr5e-7

## Resumen

MAEMM 27B es un checkpoint de Qwen3.6-27B afinado a parámetros completos cuyo objetivo no es la generación de texto convencional, sino la inversión de activaciones: dado un vector unitario en el espacio residual de la capa 42, el modelo escribe texto cuya propia activación en esa capa apunta en la dirección indicada. Lo desarrolla el usuario ceselder en el contexto del proyecto MAEMM (interpretability, activation-inversion, sparse-autoencoder), y se distribuye en Hugging Face con licencia Apache 2.0.

El modelo parte de Qwen/Qwen3.6-27B (27.781 millones de parámetros reales según los safetensors) y se entrena en dos fases: un SFT inicial sobre 8 millones de filas que mezcla activaciones de Ultra-FineWeb con direcciones de columnas y filas de un SAE BatchTopK de 2 millones de características en la capa 42, seguido de un RL con receta CISPO/GRPO (ScaleRL) de 300 pasos con recompensa de coseno máximo sobre los últimos 16 tokens generados.

Su relevancia es fundamentalmente metodológica: es un artefacto de investigación para interpretabilidad, no un asistente general. Permite estudiar si un LLM puede verbalizar direcciones latentes de su propio espacio de activaciones, y sirve como banco de pruebas para SAEs, decodificación de activaciones y evaluación de fidelidad de representaciones internas. La ficha refleja exclusivamente lo publicado en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.6-27B), con hook de inyección en la capa 1 y lectura en la capa 42 |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como límite formal; el entrenamiento usa contextos de 8 a 64 tokens en SFT y de 64 a 2048 en RL |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bf16 (shards `model-*.safetensors` + `model-nontext.safetensors`), tokenizer y `run_meta.json` |

## Arquitectura y entrenamiento

La base es un transformer decoder-only Qwen3.6-27B que se carga con `transformers` como un causal LM estándar. La innovación no está en la arquitectura sino en el protocolo de entrenamiento y en el hook de inyección (`mxf/inject.py` del repositorio MAEMM): se toma una dirección unitaria `v` en el espacio residual de la capa 42 y se inyecta en la capa 1 sobre el marcador ` ?` mediante `h + coeff * ||h|| * unit(v)`. El modelo debe generar texto cuya activación propia en la capa 42 sea paralela a esa dirección.

El entrenamiento consta de dos etapas. Primero, un SFT de un epoch a parámetros completos sobre 8 millones de filas, mezcla exacta 50/50 de (a) 4 millones de activaciones de Ultra-FineWeb con 8-64 tokens de contexto cuyo objetivo es el contexto completo y (b) 2 millones de direcciones de columnas de encoder y 2 millones de filas de decoder de un SAE BatchTopK de 2 millones de características en la capa 42 (ventanas de máxima activación; split de 1.847.152 características, con 100k de evaluación y 150k de RL reservadas), con lr 1e-5 en un ciclo, batch 4.096. Después, un RL a parámetros completos con CISPO/GRPO (receta ScaleRL), 8 prompts x 2.048 rollouts por paso, lr 5e-7 plana tras 25 pasos de warm-up, 300 pasos, recompensa de coseno máximo sobre los últimos 16 tokens generados, penalización de longitud de 2,5e-4 por token más allá de 8, y pool compuesto a partes iguales por activaciones de documento completo (contextos 64-2048) y filas del split RL del SAE de 2M (941.132 filas).

Una advertencia metodológica relevante: la recompensa del RL y las evaluaciones de entrenamiento usaron el coseno crudo `cos(unit(h), d)`, mientras que las cifras publicadas se re-puntuaron con el coseno centrado corregido `cos(unit(h - mu), d)`, con `mu` la media del corpus en la capa 42. Es esta última métrica la que debe usarse para comparar.

## Capacidades

- Inversión de activaciones: genera texto a partir de una dirección del espacio residual de la capa 42, con fidelidad medida por coseno centrado.
- Generalización fuera del pool de entrenamiento: las métricas de activación en SAE retenido (held-out 2M-SAE enc/dec fired) siguen subiendo hasta el paso 300.
- Manejo de contextos largos en el objetivo de inversión (hasta 2048 tokens en el pool de RL).
- Alineación con características de SAE: reproduce direcciones de encoder y decoder de un SAE de 2M de características.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el modelo para verbalizar direcciones latentes de la capa 42 y estudiar qué conceptos son verbalizables y con qué fidelidad, apoyándose en el coseno centrado como métrica.
- Evaluación y validación de SAEs: comparar las características que el modelo "explica" con las activaciones reales del SAE de 2M de características para medir la calidad del diccionario aprendido.
- Decodificación de activaciones en pipelines de auditoría: dado un vector extraído de una activación sospechosa, generar una hipótesis textual de su contenido semántico como paso previo a revisión humana.
- Estudio de generalización fuera de distribución: emplear el checkpoint como brazo de comparación (lr 5e-7, recompensa de últimos 16 tokens) frente a otras variantes de la cadena "simple2m" para aislar el efecto del diseño de recompensa.
- Docencia y reproducción de recetas RL: servir de referencia reproducible de CISPO/GRPO con ScaleRL, recompensa por ventana y penalización de longitud en un modelo de 27B.
- Análisis de sesgos en espacios latentes: generar texto a partir de direcciones asociadas a atributos sensibles para inspeccionar cómo se manifiestan en la superficie lingüística.
- No se recomienda su uso como asistente conversacional, generador de código o atención al cliente: no es su objetivo ni se han publicado evaluaciones de esas tareas.

## Benchmarks y rendimiento

Evaluación retenida con scorer centrado, 512 direcciones retenidas por familia, best-of-4 a T=1:

| Paso RL | mean_all (10 familias) | Activaciones reales | Contexto largo | MLP norm_act | 131k-SAE norm_act | 2M-SAE enc / dec fired |
|---|---|---|---|---|---|---|
| 25 | 0,482 | 0,620 | 0,512 | 0,253 | 0,488 | 0,061 / 0,092 |
| 50 | 0,562 | 0,736 | 0,650 | 0,397 | 0,732 | 0,100 / 0,164 |
| 100 | 0,588 | 0,766 | 0,695 | 0,415 | 0,726 | 0,162 / 0,289 |
| 150 | 0,597 | 0,777 | 0,707 | 0,643 | 0,809 | 0,258 / 0,371 |
| 200 | 0,598 | 0,777 | 0,711 | 0,675 | 0,849 | 0,309 / 0,371 |
| 250 | 0,599 | 0,779 | 0,712 | 0,686 | 0,839 | 0,312 / 0,393 |
| 300 | 0,600 | 0,780 | 0,716 | 0,694 | 0,824 | 0,344 / 0,416 |

El SFT inicial parte de mean_all 0,420. Como referencia, el brazo de 8x2048 con lr 1e-6 y recompensa de span completo termina en mean_all 0,595, MLP norm_act 0,581 y 2M enc/dec fired 0,312 / 0,363. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 56 GB solo para pesos (27,78 mil millones de parámetros x 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 378,3 GB por incluir shards adicionales y tensores no textuales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; configuraciones multi-GPU para entrenamiento o para lotes grandes.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bf16; requeriría cuantización agresiva no documentada por el autor, por lo que no se puede garantizar su funcionamiento.
- Opciones de despliegue: `transformers` como Qwen3.6-27B causal LM, con el hook de inyección del repositorio MAEMM (`mxf/inject.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAEMM 27B (este) | 27,78 mil millones | hasta 2048 en entrenamiento | Inversión de activaciones con RL | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | LLM generalista | según modelo base | Hugging Face |
| Brazo 8x2048 lr 1e-6 span completo | 27B | no disponible | Misma tarea, otra receta RL | no disponible | Citado en la model card, sin enlace |
| SFT init "simple2m" | 27B | no disponible | Misma tarea, solo SFT | no disponible | Citado en la model card, sin enlace |

No se dispone de comparación con otros inversores de activaciones públicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no es un asistente general y no se han evaluado tareas estándar de lenguaje, código o matemáticas.
- Métrica sensible al scorer: las cifras del autor usan coseno centrado con `mu` del corpus de la capa 42; comparaciones con el coseno crudo no son equivalentes.
- Fidelidad limitada: mean_all de 0,600 y 0,344/0,416 de disparo en SAE retenido indican que una fracción relevante de direcciones no se reproduce correctamente.
- Dependencia de la capa 42 y del hook de inyección: el uso requiere el código del repositorio MAEMM; no funciona como un LM convencional sin ese protocolo.
- Riesgo de alucinación: inherente a la generación de texto libre; el texto generado puede ser plausible sin corresponder a la dirección inyectada.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-27B puede imponer condiciones adicionales que deben verificarse.
- Sesgos: no documentados por el autor; al derivar de un LM generalista y de corpus web, es esperable que los herede.
- Repositorio de 378,3 GB: requiere almacenamiento considerable y descarga completa de shards.
- Sin pipeline declarado ni demo; 0 likes y 25 descargas sugieren escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ceselder/maemm-27b-rl-last16-lr5e-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio MAEMM (hook de inyección `mxf/inject.py`): no disponible como enlace directo en la información proporcionada
- Paper o blog del método: no disponible
- Demo: no disponible
