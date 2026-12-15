# davidafrica/e2h-polaris-gemma-4-e4b-it-full-boxed-r32-all_rb

## Resumen

`e2h-polaris-gemma-4-e4b-it-full-boxed-r32-all_rb` es un checkpoint de ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo multimodal `google/gemma-4-E4B-it`. Lo publica el usuario `davidafrica` como parte de la serie de experimentos E2H (easy-to-hard) Polaris, orientados a mejorar el razonamiento matematico de Gemma 4 mediante datos divididos por bandas de dificultad segun las tasas de acierto del propio modelo base.

El entrenamiento se realizo con `verl 0.9.1` (entrenador v0, FSDP2) sobre el conjunto Polaris-Dataset-53K, con una recompensa basada en reglas que comprueba unicamente la ultima respuesta en formato `\boxed{}`. Solo se entreno la torre de lenguaje; las torres de vision y audio permanecen congeladas del modelo base. El checkpoint corresponde al paso 500 de 500, con pesos en bf16 fusionados desde los shards de FSDP.

Con aproximadamente 8.000 millones de parametros (7.996.156.490 segun los metadatos del Hub) y licencia Apache 2.0, el modelo es relevante para quienes investigan RL aplicado a razonamiento matematico y desean reproducir o comparar tecnicas de entrenamiento con recompensas verificables sobre un modelo base multimodal abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torres de vision y audio congeladas; solo se entrena el modelo de lenguaje |
| Parametros totales | 7.996.156.490 (~8,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde shards de FSDP) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un checkpoint multimodal completo. Durante el ajuste solo se actualizaron los pesos del modelo de lenguaje; las torres de vision y audio se mantienen tal cual en el modelo base. Gemma 4 comparte K/V en sus ultimas 18 capas, por lo que sus `k_proj`, `v_proj` y `k_norm` propios nunca se usan y se copian sin cambios desde el modelo base para mantener la coherencia de nombres de tensores.

El entrenamiento emplea GRPO con `verl 0.9.1` (entrenador v0, FSDP2) sobre el conjunto Polaris-Dataset-53K, dividido en bandas de dificultad segun las tasas de acierto del modelo base en 16 muestras (facil: 10-15/16; dificil: 1-9/16). El conjunto `train_all` (`train_easy` + `train_hard`) contiene 29.394 problemas. Se realizaron 500 pasos de 64 prompts × 32 muestras, con tasa de aprendizaje 1e-6, perdida KL de 0,001 (`low_var_kl`), temperatura 1.0 y respuestas de 2.048 tokens con modo thinking activado. La recompensa es basada en reglas y evalua unicamente la ultima respuesta `\boxed{}` contra la respuesta de referencia (sin `\boxed{}` la puntuacion es 0). La ratio PPO toma los log-probs del sampler (vLLM) como politica antigua, mediante el modo de omision de correccion de rollout de verl.

## Capacidades

- Generacion de texto y razonamiento matematico, con modo thinking activado durante el entrenamiento y respuestas de hasta 2.048 tokens.
- Resolucion de problemas matematicos con evaluacion mediante respuesta en formato `\boxed{}`.
- Capacidades multimodales heredadas del modelo base (vision y audio), aunque las torres correspondientes no se ajustaron.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para razonamiento matematico: el checkpoint sirve como referencia reproducible de un pipeline GRPO con recompensa basada en reglas sobre un modelo base abierto, util para comparar tecnicas de division por dificultad (easy-to-hard) y de correccion de rollout.
- Evaluacion comparativa de checkpoints intermedios: cada paso guardado (cada 50 pasos) es una rama cargable mediante `revision="step-500"` u otras revisiones, lo que permite estudiar la evolucion del rendimiento a lo largo del entrenamiento.
- Generacion de soluciones matematicas con respuesta final verificable: el modelo produce razonamiento con modo thinking y una respuesta final en `\boxed{}`, adecuada para pipelines de evaluacion automatica.
- Ajuste posterior (fine-tuning) sobre tareas de matematicas: al estar bajo licencia Apache 2.0 y en bf16 con safetensors, puede usarse como punto de partida para nuevas rondas de RL o SFT.
- Integracion en pipelines de evaluacion con vLLM: el autor documenta la carga directa con `vllm.LLM(...)` y `revision="step-500"`, lo que facilita el despliegue en infraestructura de inferencia de alto rendimiento.
- Experimentos multimodales con torres congeladas: al conservar vision y audio del modelo base, puede emplearse en tareas que requieran entrada multimodal mientras se aprovecha el ajuste del modelo de lenguaje en matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en `eval_all_small` (850 problemas, 50 en cada banda de 0 a 16 aciertos sobre 16) y `eval_hard_small` (1.000 problemas que el modelo base resolvio 0 veces en 16), con 8 muestras por problema y correccion sobre la respuesta completa, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con ~8.000 millones de parametros en bf16, la estimacion habitual rondaria los 16 GB de pesos mas overhead de contexto y activaciones, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (documentado en la model card mediante `vllm.LLM(...)` con `revision="step-500"`); otras opciones como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se basa en `google/gemma-4-E4B-it` (~8 B parametros, licencia Apache 2.0), pero no se han proporcionado cifras de benchmarks ni especificaciones de modelos alternativos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| e2h-polaris-gemma-4-e4b-it-full-boxed-r32-all_rb | ~8,0 B | no disponible | apache-2.0 | Hugging Face (davidafrica) |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Hugging Face (google) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La recompensa de entrenamiento evalua unicamente la ultima respuesta `\boxed{}`; las muestras sin `\boxed{}` puntuan 0, lo que puede sesgar el estilo de respuesta hacia ese formato.
- Solo se entreno el modelo de lenguaje; las capacidades de vision y audio no se ajustaron y heredan el comportamiento del modelo base.
- No se proporcionan datos sobre sesgos conocidos ni sobre riesgo de alucinacion especifico del checkpoint.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la evaluacion de su idoneidad para tareas multilingues o de contexto largo.
- El checkpoint corresponde al paso 500 de 500 de una unica ronda de entrenamiento; no hay informacion sobre estabilidad o sobreajuste mas alla de las evaluaciones mencionadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `google/gemma-4-E4B-it` antes de desplegarlo en produccion.
- El repositorio ocupa 159,0 GB, lo que implica un coste de almacenamiento y descarga considerable.
- No se han publicado resultados numericos de benchmarks, por lo que no es posible verificar mejoras frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-gemma-4-e4b-it-full-boxed-r32-all_rb
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio verl: no disponible en la informacion proporcionada
- Dataset Polaris-Dataset-53K: no disponible en la informacion proporcionada
- Paper o blog del proyecto E2H Polaris: no disponible en la informacion proporcionada
