# JaeWooShin/labelfree-runs-2026-11-07

## Resumen

`JaeWooShin/labelfree-runs-2026-11-07` no es un modelo entrenado para uso general, sino un repositorio de artefactos de investigación: checkpoints crudos de verl, logs y resultados de evaluación de dos ejecuciones de 300 pasos de aprendizaje por refuerzo con verificación (RLVR) sin etiquetas, partiendo de Qwen2.5-Math-1.5B. El autor es JaeWooShin y el material se generó con el kit `labelfree_runs_kit_2026-11-07`, con dos variantes: `qwen_band_entropy_grad_s0` (GRPO con voto mayoritario sin etiquetas más una penalización de rango 1 en la dirección del gradiente de entropía, λ = 1) y `qwen_intuitor_s0` (recompensa de autocerteza INTUITOR, Zhao et al., arXiv:2505.19590).

El interés es metodológico: compara dos estrategias de RLVR sin etiquetas sobre un modelo matemático pequeño (1.500 millones de parámetros, contexto heredado de Qwen2.5 de hasta 32.768 tokens según la familia base). Incluye la exportación de los pesos del paso 300 en formato `transformers` (float32) y métricas detalladas de entrenamiento, validación y dirección aprendida.

El repositorio ocupa 236,9 GB, no tiene descargas ni likes, y está pensado como material reproducible para investigadores, no como modelo listo para producción. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Math-1.5B) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-Math-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens; el repo no lo declara) |
| Tipos de cuantizacion | no disponible (los pesos exportados estan en float32; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints verl y export en formato `transformers`, float32) |
| Modelo base | Qwen/Qwen2.5-Math-1.5B (revision `4a83ca6e4526a4f2da3aa259ec36c259f66b2ab2`) |
| Tamano del repositorio | 236,9 GB |
| Metodo de entrenamiento | RLVR sin etiquetas: GRPO con voto mayoritario + penalizacion band-entropy-grad (#6) e INTUITOR con recompensa de autocerteza (#7) |
| Pasos de entrenamiento | 300 (checkpoint cada 50) |
| Hiperparametros | 64 prompts x 16 muestras por paso, lr 5e-7 constante, sin KL, temperatura 1, FSDP2 en una GPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Math-1.5B: un transformer decoder-only con atención completa estándar, sin innovaciones estructurales propias. Lo relevante de este repositorio es el procedimiento de entrenamiento. Se ejecutan dos recetas de RLVR sin etiquetas durante 300 pasos con verl sobre una única GPU con FSDP2. La variante #6 usa GRPO con recompensa de voto mayoritario (la respuesta más frecuente del batch) y añade una penalización de rango 1 alrededor de la dirección del gradiente de entropía (λ = 1), con criterio de parada si `mode_share` supera 0,5 durante 5 pasos consecutivos. La variante #7 implementa INTUITOR, que sustituye la recompensa por una medida de autocerteza del propio modelo (Zhao et al., arXiv:2505.19590), con dos parches sobre el `repo/` del kit.

Ambas ejecuciones usan 64 prompts y 16 muestras por paso, temperatura 1, sin término KL y tasa de aprendizaje constante de 5e-7. El repositorio documenta métricas de entrenamiento paso a paso: `mode_share` se mantiene muy bajo (0,031 → 0,027 en #6; 0,038 → 0,032 en #7), la entropía de tokens cae de 0,82 a 0,20 (#6) y de 0,80 a 0,04 (#7), y la longitud media de respuesta baja de ~1.242 a ~898 tokens (#6) y de ~1.252 a ~866 (#7). También se analiza la dirección aprendida comparando el vector singular izquierdo dominante de W₃₀₀ − W₀ con una dirección de referencia del kit: la similitud coseno media absoluta es 0,334 (#6) y 0,473 (#7), frente a una línea base aleatoria de 0,025.

## Capacidades

- Generación de texto y razonamiento matemático: hereda las capacidades de Qwen2.5-Math-1.5B, optimizado para problemas de matemáticas de competición.
- Resolución de problemas matemáticos con cadena de razonamiento: los checkpoints están afinados con RLVR para producir soluciones paso a paso.
- Razonamiento multi-paso: el entrenamiento con GRPO e INTUITOR refuerza la exploración de soluciones y la autoconsistencia.
- Evaluación comparativa de métodos RLVR: el repositorio permite reproducir y comparar dos estrategias sin etiquetas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de visión, audio u otras modalidades.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no se menciona; no se documentan etiquetas think.

## Casos de uso

- Investigación en RLVR sin etiquetas: comparar GRPO con voto mayoritario frente a INTUITOR sobre el mismo modelo base y el mismo protocolo de evaluación, usando los CSV de métricas y los checkpoints intermedios cada 50 pasos.
- Reproducción de experimentos de RL: el repositorio incluye el kit, los parches y los logs de entrenamiento, lo que permite reejecutar las dos recetas con verl y FSDP2 en una sola GPU.
- Estudio de la dinámica de entrenamiento: los ficheros `results/training_metrics_<run>.csv` permiten analizar la evolución de la entropía, la longitud de respuesta y `mode_share` paso a paso.
- Análisis de la dirección de actualización de pesos: `lead_u_cosine_vs_true.json` y `bases/qwen_true_u1_reference.pt` permiten estudiar qué dirección aprende cada método frente a una referencia.
- Evaluación de modelos matemáticos pequeños: los pesos exportados en float32 en `eval_step300/export/` se pueden cargar con `transformers` para reproducir las puntuaciones de MATH-500, AIME, AMC, Minerva y OlympiadBench.
- Docencia y formación: material didáctico para explicar RLVR, recompensas sin etiquetas y evaluación con múltiples muestras y temperatura 0,6.
- Punto de partida para afinar modelos matemáticos: los checkpoints del paso 300 pueden servir como inicialización para experimentos posteriores con datos etiquetados.

## Benchmarks y rendimiento

Resultados al paso 300, en porcentaje, del evaluador congelado del kit (few-GT bundle v5). Cada método se ejecutó con una sola semilla, por lo que diferencias de ~2 puntos o menos pueden ser ruido.

| Benchmark | #6 band_entropy_grad | #7 INTUITOR | Δ (#7 − #6) |
|---|---|---|---|
| MATH-500 | 59,7 | 64,9 | +5,2 |
| AMC23 | 44,5 | 42,0 | −2,4 |
| AIME24 | 6,8 | 7,5 | +0,7 |
| AIME25 | 5,4 | 5,5 | +0,1 |
| Minerva Math | 12,8 | 15,4 | +2,6 |
| OlympiadBench | 28,3 | 30,4 | +2,2 |
| Media matemática (`id_avg`) | 26,2 | 27,6 | +1,4 |
| ARC-Challenge | 45,9 | 51,0 | +5,1 |
| GPQA-Diamond | 23,5 | 18,4 | −5,1 |
| MMLU-Pro | 22,8 | 15,0 | −7,8 |
| Media fuera de dominio (`ood_avg`) | 30,7 | 28,1 | −2,6 |
| MMLU | 37,1 | 40,3 | +3,2 |
| HellaSwag | 29,6 | 34,2 | +4,6 |
| CommonsenseQA | 41,2 | 41,8 | +0,6 |
| TruthfulQA | 24,8 | 21,0 | −3,8 |
| IFEval | 19,2 | 10,6 | −8,6 |
| HumanEval | 9,1 | 4,3 | −4,7 |

Protocolo de evaluación: respuestas de hasta 3.072 tokens, top-p 0,95 cuando se muestrea. MATH-500 con 8 muestras a temperatura 0,6; AIME24/25 y AMC23 con 32 muestras a 0,6; Minerva y OlympiadBench con 8 muestras a 0,6; MMLU y HumanEval con 8 muestras a 0,6; HellaSwag, TruthfulQA, CommonsenseQA e IFEval con 1 muestra greedy; ARC-Challenge y GPQA-Diamond con 4 muestras a 0,6; MMLU-Pro con 1 muestra greedy.

Validación de MATH-500 durante el entrenamiento (greedy, una respuesta, hasta 3.072 tokens; paso 0 es el modelo base, con 41 % de respuestas truncadas):

| Paso | #6 accuracy | #7 accuracy |
|---|---|---|
| 0 | 30,0 | 30,6 |
| 25 | 47,2 | 62,2 |
| 50 | 58,4 | 62,2 |
| 75 | 62,4 | 60,4 |
| 100 | 60,4 | 61,8 |
| 150 | 61,0 | 63,2 |
| 200 | 62,4 | 65,4 |
| 250 | 63,6 | 65,0 |
| 300 | 62,2 | 65,8 |

#7 va por delante en todos los pasos a partir del 100. Con la prueba de McNemar exacta sobre los mismos 500 problemas, la diferencia solo es significativa (p < 0,05) en los pasos 25, 50 y 275. Del paso 75 al 300, #6 resolvió 23 problemas nuevos y perdió 24 (p = 1,0); #7 resolvió 65 nuevos y perdió 38 (p = 0,01).

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.500 millones de parámetros en float32, los pesos ocupan ~6 GB; en bf16, ~3 GB. No se publican cuantizaciones GGUF ni int8/int4.
- GPU recomendadas para inferencia: cualquier GPU con al menos 8 GB de VRAM en bf16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en bf16 en GPUs de 6-8 GB o más; en float32 requiere ~8-10 GB incluyendo overhead.
- Despliegue: `transformers` (los pesos exportados están en formato `transformers` float32); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para estos checkpoints.
- Entrenamiento: FSDP2 en una sola GPU, según el kit; el repositorio ocupa 236,9 GB, por lo que se necesita espacio en disco considerable para los checkpoints crudos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (paso 300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labelfree-runs #6 band_entropy_grad | 1,5 B | no disponible | 59,7 | Apache 2.0 | Hugging Face |
| labelfree-runs #7 INTUITOR | 1,5 B | no disponible | 64,9 | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1,5 B | hasta 32.768 tokens (según familia) | 30,0 (greedy, paso 0) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, Qwen2.5-Math-7B o DeepSeek-Math-1.5B) en la información proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- No es un modelo listo para producción: son checkpoints de investigación con una sola semilla por método; diferencias de ~2 puntos pueden ser ruido.
- Riesgo de alucinación: al ser un modelo matemático pequeño, puede generar soluciones plausibles pero incorrectas, especialmente en problemas de competición (AIME24/25 por debajo del 8 %).
- Degradación fuera de dominio: #7 empeora respecto a #6 en GPQA-Diamond (−5,1), MMLU-Pro (−7,8), TruthfulQA (−3,8), IFEval (−8,6) y HumanEval (−4,7).
- Longitud de contexto: no declarada en el repositorio; se hereda del modelo base, pero no se verifica en la información disponible.
- Idiomas: no disponibles; el modelo base está orientado a matemáticas y principalmente a inglés.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el material es experimental y no se ha validado en producción.
- El repositorio ocupa 236,9 GB, lo que puede ser inviable para muchos entornos.
- No se publican cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JaeWooShin/labelfree-runs-2026-11-07
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Paper INTUITOR (Zhao et al.): https://arxiv.org/abs/2505.19590
- Kit de ejecución: `labelfree_runs_kit_2026-11-07` (referenciado en la model card; no se proporciona URL directa)
