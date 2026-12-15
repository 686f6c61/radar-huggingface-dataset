# davidafrica/e2h-polaris-gemma-4-e4b-it-full-boxed-r32-mixed

## Resumen

e2h-polaris-gemma-4-e4b-it-full-boxed-r32-mixed es un checkpoint de ajuste fino mediante GRPO del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario davidafrica dentro de la serie de experimentos E2H (easy-to-hard) Polaris orientados a razonamiento matemático. Se entrenó con verl 0.9.1 (entrenador v0, FSDP2) sobre el conjunto Polaris-Dataset-53K, dividido en bandas de dificultad según las tasas de acierto del propio modelo base en 16 muestras por problema.

El modelo conserva las torres de visión y audio originales del base (solo se entrenó el modelo de lenguaje) y emplea una recompensa basada exclusivamente en la última respuesta dentro de etiquetas `\boxed{}`: comprobación contra la referencia en problemas fáciles y voto por mayoría entre 32 muestras en problemas difíciles. El checkpoint publicado corresponde al paso 500 de 500, aunque el propio autor advierte de un deterioro en los últimos pasos por truncamiento de respuestas al alcanzar el límite de 2.048 tokens.

Es relevante como ejemplo reproducible de un pipeline GRPO completo sobre un modelo multimodal de ~8.000 millones de parámetros, con checkpoints intermedios por paso (cada 50) y detalles de configuración de entrenamiento poco habituales en publicaciones de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, con torres de visión y audio; K/V compartidas en las últimas 18 capas) |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (respuestas de entrenamiento limitadas a 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde shards FSDP de verl) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un checkpoint multimodal completo con torres de visión y audio. Durante el ajuste solo se entrenó el modelo de lenguaje; las torres de visión y audio permanecen idénticas a las del base. Gemma 4 comparte K/V en sus últimas 18 capas, por lo que sus k_proj, v_proj y k_norm propios nunca se utilizan y se copian sin cambios desde el base para mantener la correspondencia de nombres de tensores.

El entrenamiento empleó GRPO con verl 0.9.1 (entrenador v0, FSDP2) sobre `train_all` (29.394 problemas, suma de `train_easy` y `train_hard`), con 500 pasos de 64 prompts × 32 muestras, tasa de aprendizaje 1e-6, pérdida KL de 0,001 (low_var_kl), temperatura 1,0 y respuestas de 2.048 tokens con modo de razonamiento activado (etiquetas think). La recompensa solo considera la última respuesta en etiquetas `\boxed{}`: en problemas fáciles se compara con la respuesta de referencia; en problemas difíciles se usa voto por mayoría entre las 32 muestras del problema (sin usar la referencia); una muestra sin `\boxed{}` obtiene puntuación 0. La ratio PPO toma los log-probs del sampler (vLLM) como política antigua mediante el modo de omisión de corrección de rollout de verl. La evaluación se realizó antes del entrenamiento y cada 50 pasos sobre `eval_all_small` (850 problemas) y `eval_hard_small` (1.000 problemas), con 8 muestras por problema y calificación sobre la respuesta completa.

## Capacidades

- Generación de texto y razonamiento matemático con modo de razonamiento (etiquetas think) y respuestas en formato `\boxed{}`.
- Capacidades multimodales heredadas del base: visión y audio (torres no entrenadas en este ajuste).
- Razonamiento multi-paso orientado a problemas matemáticos de dificultad variable (bandas fácil y difícil definidas por tasas de acierto del base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL para razonamiento matemático: el checkpoint sirve como referencia reproducible de un pipeline GRPO con recompensa por voto mayoritario en problemas difíciles, útil para estudiar dinámicas de entrenamiento y colapso por truncamiento.
- Evaluación de estrategias de recompensa: permite comparar recompensa por referencia frente a voto mayoritario en las mismas bandas de dificultad, usando los checkpoints intermedios (cada 50 pasos) para analizar la evolución.
- Generación de soluciones matemáticas con verificación automática: el formato `\boxed{}` facilita la extracción y comprobación automática de respuestas en pipelines de evaluación o corrección.
- Estudio de checkpoints intermedios: los pasos 350 y 400, anteriores al aumento de truncamiento, son candidatos para analizar el efecto del límite de 2.048 tokens en la calidad de las respuestas.
- Base para ajustes posteriores en dominios matemáticos: al estar fusionado en bf16 y mantener los nombres de tensores del base, puede cargarse con AutoModelForImageTextToText y servir de punto de partida para nuevos experimentos.
- Despliegue experimental con vLLM: el autor documenta la carga mediante `vllm.LLM` con revisión específica, adecuado para pruebas de inferencia en entornos de investigación.
- Análisis de multimodalidad heredada: al conservar las torres de visión y audio del base, permite estudiar cómo el ajuste solo del LM afecta a tareas que combinan texto e imagen.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| eval_all_small (paso 350, máximo) | 0,351 |
| eval_all_small (paso 500) | 0,313 |
| eval_all_small (base, antes de entrenar) | 0,313 |
| eval_hard_small | no disponible |
| Truncamiento de respuestas (pasos 486-493) | 4-8% |
| Truncamiento de respuestas (paso 500) | 91% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~8.000 millones de parámetros en bf16 se requiere aproximadamente 16 GB solo para pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM (documentado por el autor con `vllm.LLM` y revisión específica); AutoModelForImageTextToText de Transformers; otras opciones (llama.cpp, Ollama, TGI) no disponibles en la información.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 159,0 GB (incluye múltiples checkpoints por paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| e2h-polaris-gemma-4-e4b-it-full-boxed-r32-mixed | ~8.000 M | no disponible | apache-2.0 | Ajuste GRPO sobre Gemma 4 E4B-it, solo LM entrenado |
| google/gemma-4-E4B-it | ~8.000 M | no disponible | no disponible en la información | Modelo base multimodal; eval_all_small 0,313 antes de entrenar |
| Otros modelos comparables | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas en la búsqueda |

## Limitaciones y advertencias

- El checkpoint final (paso 500) muestra un truncamiento del 91% de las respuestas de entrenamiento al alcanzar el límite de 2.048 tokens, con una caída de eval_all_small de 0,351 (paso 350) a 0,313 (paso 500); el autor recomienda los pasos 350 y 400 como alternativas anteriores al cambio.
- La recompensa en problemas difíciles se basa en voto por mayoría sin usar la respuesta de referencia, lo que puede reforzar respuestas incorrectas consensuadas.
- Solo se entrenó el modelo de lenguaje; las capacidades de visión y audio son las del base y no se han ajustado.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está especializado en matemáticas y su comportamiento fuera de dominio no está documentado.
- Idiomas soportados: no disponibles; no hay evaluación multilingüe.
- Licencia apache-2.0 declarada en la model card, pero el modelo base google/gemma-4-E4B-it puede tener condiciones adicionales que deben verificarse antes de uso comercial.
- Longitud de contexto: no disponible; las respuestas de entrenamiento se limitaron a 2.048 tokens, lo que puede afectar a tareas que requieran razonamientos más largos.
- El repositorio ocupa 159,0 GB por incluir múltiples revisiones (checkpoints cada 50 pasos), lo que complica el despliegue en entornos con almacenamiento limitado.
- Descargas y likes en el Hub: 0 en el momento de la consulta; no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-gemma-4-e4b-it-full-boxed-r32-mixed
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio verl: no disponible en la información proporcionada (se menciona verl 0.9.1 y el commit a826abd del proyecto E2H)
- Paper o blog del experimento E2H Polaris: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
