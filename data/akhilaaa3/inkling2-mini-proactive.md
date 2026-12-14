# akhilaaa3/inkling2-mini-proactive

## Resumen

Inkling2-mini-proactive es un adaptador LoRA publicado por el usuario akhilaaa3 sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con atención de ventana deslizante en proporción 5:1 y 24 capas con loop. El adaptador se ha entrenado en el marco de la competición White Circle Halo (pista de post-entrenamiento ft-inkling) con el objetivo de que el modelo gestione de forma proactiva su propia ventana de contexto KV-cache mediante cuatro herramientas que preservan el prefijo: collapse_tail, fork_subtask, pin_ledger y reopen_or_grep.

El problema que aborda es concreto: en lugar de esperar a la compactación automática de emergencia cuando el contexto se llena, el modelo aprende a decidir cuándo colapsar la cola de la conversación, bifurcar una subtarea, fijar un registro de hechos o reabrir y buscar en el historial. Según la model card, esto reduce el pico de tokens de contexto en tareas de código de 20,6k a 12,5k y mejora la precisión en un conjunto de desarrollo disjunto de 48,0% a 56,0%.

El adaptador combina dos etapas secuenciales: un SFT calibrado por turnos de decisión (SFT v3, 78 pasos, r=16) y un GRPO offline con DAPO (GRPO v1, 178 pasos, kl_beta=0,015). El resultado se publica como un único adapter_model.safetensors de rango 32 y alpha 64, composición exacta de suma de rangos de ambas etapas (diferencia máxima absoluta de 5,82e-11). Es relevante ahora porque propone un patrón de gestión de contexto aprendido, no heurístico, para agentes de código de largo horizonte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE con atención de ventana deslizante 5:1 y 24 capas con loop (modelo base Inkling-2-Mini) |
| Parámetros totales | No disponible (el adaptador ocupa 0,1 GB; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parámetros activos | No disponible |
| Longitud de contexto | 36.864 tokens en la configuración de servicio recomendada (max-model-len); evaluaciones a 8K, 16K y 32K |
| Tipos de cuantización | Checkpoint nativo NVFP4/MXFP8 del modelo base; el adaptador se fusiona sobre él |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT); el base en NVFP4/MXFP8 |
| Rango LoRA | r=32, lora_alpha=64 (composición de dos etapas r=16, alpha=32) |
| Módulos adaptados | q_proj, k_proj, v_proj, relative_position_bias, o_proj (torre de texto) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la torre de texto de Inkling-2-Mini, un MoE con 24 capas y atención de ventana deslizante de 1024 tokens en proporción 5:1 (cinco capas de ventana por cada capa de atención completa, según la descripción de la model card). Los módulos adaptados son las proyecciones de atención q_proj, k_proj, v_proj, o_proj y el sesgo de posición relativa, lo que permite al modelo modificar su política de atención y, con ella, su gestión del contexto.

El entrenamiento consta de dos etapas sobre exactamente las mismas proyecciones: primero un SFT v3 de 78 pasos con r=16 y alpha=32, entrenando solo sobre el último turno del asistente (train_on_last_assistant_only), con pérdida de evaluación de 0,5037 y 89,2% de exactitud de token; después un GRPO v1 offline con DAPO de 178 pasos, r=16, alpha=32, kl_beta=0,015 y KL final de 0,0009. La composición de ambas etapas en un único adaptador de rango 32 es matemáticamente exacta (max_abs_diff = 5,82e-11). La innovación técnica central es el aprendizaje de una política de decisión de turno que invoca herramientas de gestión de contexto que preservan el prefijo, en lugar de recurrir a la compactación automática.

## Capacidades

- Gestión proactiva del contexto KV-cache mediante cuatro herramientas: collapse_tail (colapsar la cola del historial), fork_subtask (bifurcar una subtarea), pin_ledger (fijar un registro de hechos) y reopen_or_grep (reabrir y buscar en el historial).
- Razonamiento matemático de competición: 86,7% en AIME 2025 y 89,3% en AIME 2026 según la model card.
- Generación de código y resolución de tareas de ingeniería de software: 100% en BigCodeBench-Hard (30/30) y 56,0% en el conjunto Disjoint Dev Code de 25 repositorios SWE-smith a 32K.
- Soporte de tool calling y function calling, con parsers específicos de Inkling para herramientas y razonamiento en vLLM (--enable-auto-tool-choice, --tool-call-parser inkling, --reasoning-parser inkling).
- Comportamiento de agente multi-paso: la evaluación reporta una media de 5,9 turnos en BigCodeBench-Hard.
- Procesamiento de documentos largos: 50,0% (F1 0,495) en el conjunto OOD QASPER de artículos científicos a 8K.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código de largo horizonte: el adaptador permite que el agente decida colapsar la cola del historial o bifurcar subtareas en lugar de acumular contexto hasta el límite, lo que reduce el pico de tokens (12,5k frente a 20,6k) y el tiempo por episodio (45,8 s frente a 98,6 s) en repositorios SWE-smith de 32K.
- Reparación automática de bugs en CI/CD: con soporte de tool calling y un parser de herramientas nativo en vLLM, el modelo puede integrarse en pipelines que ejecutan tests, leen trazas y aplican parches, usando pin_ledger para mantener fijos los hechos relevantes del repositorio.
- Asistentes de investigación sobre documentación larga: la capacidad de reopen_or_grep y el rendimiento en QASPER (F1 0,495 a 8K) lo hacen adecuado para responder preguntas sobre corpus de artículos o manuales técnicos.
- Razonamiento matemático asistido: con 86,7% en AIME 2025 y 89,3% en AIME 2026, sirve para tutoría o verificación de soluciones paso a paso en entornos educativos o de investigación.
- Servicio de inferencia con vLLM y prefix caching: la configuración recomendada (--enable-prefix-caching, max-model-len 36864) permite desplegar el modelo fusionado como API compatible con OpenAI para cargas de agentes concurrentes.
- Evaluación de políticas de gestión de contexto: el adaptador y sus datasets asociados permiten reproducir experimentos de decisión de turno y comparar contra la compactación automática como control.
- Migración de checkpoints: el script merge_peft_adapters.py permite fusionar el adaptador sobre el checkpoint nativo NVFP4/MXFP8 en CPU en unos 35 segundos, útil para pipelines de despliegue automatizado.

## Benchmarks y rendimiento

Resultados reportados en la model card (hardware verificado NVIDIA B200):

| Benchmark | Base + auto-compact | GRPO v1 + auto (control) | GRPO v1 + self-acting (adaptador) | Delta |
|---|---:|---:|---:|---:|
| Disjoint Dev Code (25 repos SWE-smith @ 32K) | 48,0% (98,6 s/ep, pico 20,6k) | 48,0% (70,0 s/ep, pico 17,9k) | 56,0% (45,8 s/ep, pico 12,5k) | +8,0 pts, -39% pico, -41% sin caché, -34,5% a -53,5% más rápido |
| Disjoint Dev Math (15 AIME 2018-2023 × 5 @ 8K) | 69,3 ± 6,0% (62,3 s/ep) | 70,7 ± 3,7% (61,6 s/ep) | 78,7 ± 5,6% (51,9 s/ep) | +9,4 pts vs base, +8,0 pts vs control, -16,7% tiempo |
| Pooled Disjoint Dev (n=100, bootstrap pareado 10k) | 64,0% | 65,0% (701,8 s wall) | 73,0% (549,5 s wall) | +9,0 pts (p=0,0038) / +8,0 pts (p=0,0031), -21,7% wall time |
| Locked Test AIME 2025 (30 × 5 = 150 @ 8K) | — | — | 86,7 ± 3,3% (pico mediano 2.548) | Test sin contaminación |
| Locked Test AIME 2026 (30 × 5 = 150 @ 8K) | — | — | 89,3 ± 3,7% (pico mediano 2.627) | Combinado AIME 25/26: 88,0 ± 1,4% |
| Locked Test BigCodeBench-Hard (30 @ 16K) | — | — | 100,0% (30/30) (5,9 turnos) | Test sin contaminación |
| Locked Test OOD QASPER (24 @ 8K) | — | — | 50,0% (F1 0,495) (6,8 s/ep) | Transferencia OOD sin entrenamiento en Docs |
| Locked Test SWE-bench_Verified (4 Py3.14 @ 32K) | — | — | 25,0% (1/4), primer fold @ 28,3%, 93,2% KV hit | Test sin contaminación |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint nativo fusionado ocupa aproximadamente 20 GB en NVFP4/MXFP8 según la model card, por lo que se necesita al menos esa cantidad más overhead de KV-cache para 36.864 tokens.
- GPU recomendadas: NVIDIA B200 es el hardware verificado en las evaluaciones; para el servicio con vLLM se requiere una GPU compatible con el backend Triton MoE y la cuantización inkling2.
- GPU de consumo: no disponible; el tamaño del checkpoint nativo (unos 20 GB) está por encima de la VRAM típica de tarjetas consumer de gama alta, por lo que no se confirma que quepa en ellas.
- Opciones de despliegue: vLLM con la imagen White Circle Halo vLLM, con --dtype auto, --quantization inkling2, --moe-backend triton, --max-model-len 36864, --enable-prefix-caching, --enable-auto-tool-choice, --tool-call-parser inkling y --reasoning-parser inkling. La fusión del adaptador se realiza con scripts/after_training/merge_peft_adapters.py en CPU en unos 35 segundos.
- Latencia y throughput: en Disjoint Dev Code, 45,8 s por episodio con el adaptador frente a 98,6 s del base (entre 34,5% y 53,5% más rápido); en Disjoint Dev Math, 51,9 s frente a 62,3 s; en Pooled Disjoint Dev, 549,5 s de wall time frente a 701,8 s del control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-mini-proactive (este adaptador) | No disponible (adaptador de 0,1 GB sobre base) | 36.864 tokens en servicio; evaluado a 8K-32K | 56,0% Dev Code, 78,7% Dev Math, 100% BigCodeBench-Hard | other | Hugging Face (0 descargas) |
| Inkling-2-Mini base (thinkingmachines) | No disponible | No disponible | 48,0% Dev Code, 69,3% Dev Math con auto-compact | No disponible | Hugging Face |
| GRPO v1 + auto-compact (control del mismo autor) | No disponible | No disponible | 48,0% Dev Code, 70,7% Dev Math | No disponible | No disponible como checkpoint independiente |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El adaptador depende del modelo base thinkingmachines/Inkling-2-Mini y de la pila de servicio White Circle Halo (vLLM con cuantización inkling2 y backend Triton MoE); no es portable a otros runtimes sin trabajo adicional.
- La licencia es "other": no se detallan los términos de uso comercial, por lo que es necesario consultar la licencia del modelo base y del adaptador antes de desplegarlo en producción.
- Los resultados de SWE-bench_Verified se basan en solo 4 instancias (25,0%, 1/4), una muestra demasiado pequeña para conclusiones robustas.
- El conjunto OOD QASPER muestra un rendimiento moderado (F1 0,495) y no hubo entrenamiento en documentos, lo que limita la fiabilidad en dominios documentales no vistos.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación; no hay datos multilingües publicados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (14 de diciembre de 2026), por lo que no hay validación comunitaria independiente.
- El uso de herramientas de gestión de contexto modifica el historial de forma que preserva el prefijo; cambios en la política de decisión pueden afectar a la reproducibilidad de las conversaciones.
- La evaluación se realizó en NVIDIA B200; el rendimiento en otras GPU no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilaaa3/inkling2-mini-proactive
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Space interactivo: https://huggingface.co/spaces/akhilaaa3/self-acting-context-inkling
- Datasets de entrenamiento y evaluación: https://huggingface.co/datasets/akhilaaa3/self-acting-context-inkling-data
- Código (rama ft-inkling-self-acting): https://github.com/adola700/halo/tree/ft-inkling-self-acting
