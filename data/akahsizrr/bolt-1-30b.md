# Akahsizrr/Bolt-1-30B

## Resumen

Bolt-1 30B es un checkpoint experimental de post-entrenamiento publicado por el usuario Akahsizrr sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de tipo image-text-to-text. El checkpoint se distribuye en formato GGUF cuantizado a Q3_K_M (aproximadamente 3,4 bits por peso) y se ha generado con KLDQ-Forge, un framework propio de inferencia y RLVR nativo en 3 y 4 bits implementado en CUDA y Triton que reabsorbe las actualizaciones de pesos dentro del mismo espacio de bytes del GGUF original.

El interés del modelo reside en su metodología: en lugar de reentrenar en alta precisión y cuantizar después, aplica rondas sucesivas de GRPO y RLVR directamente sobre el GGUF Q3_K_M, con control de la divergencia KL frente al modelo base mediante re-cuantización con Hessian reducido (shrunk-Hessian KLDQ v4). El resultado es un checkpoint que mejora ligeramente los benchmarks de código, matemáticas y gráficos respecto a la línea base, manteniendo el tamaño del archivo en 13,68 GB.

Los metadatos del Hub indican 27.854.794.240 parámetros en los pesos completos y un repositorio de 17,5 GB. La model card no documenta la arquitectura interna ni el número de tokens de entrenamiento del modelo base, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text, tipo transformer; detalles no documentados) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue con `llama-server` (`-c 65536`) |
| Tipos de cuantizacion | Q3_K_M (~3,4 bpw); KV cache con `-ctk q8_0 -ctv q8_0`; proyector de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Muse-Glimmer-1.5-30B-KLDQ-Forge-R5-Q3_K_M.gguf`, 13.680.502.112 bytes) + `mmproj-muse-glimmer-1.5-30b-f16.gguf` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base, solo indica que `Muse-Glimmer-1.5-30B` es un modelo image-text-to-text con proyector de visión separado (`mmproj` en F16). El checkpoint Bolt-1 se construye mediante seis rondas de post-entrenamiento encadenadas (R0 a R6), donde cada ronda parte del campeón vigente y se aplica RLVR con GRPO etiquetado como "native-3bit-rl", con técnicas de score-centering y LogRAM. Las actualizaciones se reabsorben en el mismo footprint de bytes del GGUF Q3_K_M original mediante re-cuantización KLDQ v4 con Hessian reducido, de modo que no hay cambio de tamaño ni de formato.

El proceso usa una puerta de calidad basada en divergencia KL sobre WikiText-2 (KLD-16 con umbral ≤ 0,062 y KLD-64), de forma que las rondas que degradan demasiado la distribución respecto al modelo base se rechazan. De las seis rondas, R1 se rechazó por evaluación, R2 por la puerta de KLD, R3, R4 y R5 se promovieron sucesivamente, y R6 se descartó manteniendo R5 como campeón final. El entrenamiento se ejecutó en una única noche ("private overnight post-training checkpoint"), con tiempos de pared por ronda de entre 18 y 128 minutos. No se documentan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento en modo multi-paso, con soporte de RLVR (razonamiento verificado por recompensa) en código, matemáticas y gráficos.
- Generación de código: HumanEval y LiveCodeBench v6 evaluados en el propio repositorio.
- Razonamiento matemático: AIME 2026 evaluado con 90,00% de acierto en el campeón R5.
- Comprensión de gráficos y charts: benchmark interno "Chart Hard Val" con 57,50% de acierto (tolerancia estricta `abs_tol`).
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj-muse-glimmer-1.5-30b-f16.gguf`; requiere pasarlo con `--mmproj` en llama.cpp.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte explícito de tool calling, function calling ni agentes en la model card.

## Casos de uso

- Generación de código en producción con restricciones de memoria: el checkpoint Q3_K_M de 13,68 GB permite servir un modelo de ~28B en una GPU de 24 GB (por ejemplo RTX 4090) con contexto largo usando KV cache cuantizada (`-ctk q8_0 -ctv q8_0`), algo inviable con pesos en F16 o BF16.
- Razonamiento matemático asistido: con 90% en AIME 2026, es adecuado para pipelines de resolución de problemas matemáticos donde el coste de inferencia por token importa más que la precisión absoluta de un modelo frontier.
- Análisis de gráficos y charts: el benchmark Chart Hard Val (57,50%) y el proyector de visión lo hacen utilizable para extracción de datos de gráficas en documentos, aunque con precisión moderada y necesidad de validación posterior.
- Evaluación de técnicas de cuantización y RL nativo en baja precisión: el repositorio incluye el código (`engine/`, `cuda/kldq_forge.cu`), los JSON de resultados y el informe técnico, por lo que sirve como referencia reproducible para investigadores que estudien RLVR sobre GGUF cuantizado.
- Despliegue en entornos con VRAM limitada mediante llama.cpp: el ejemplo oficial con `llama-server`, `-fa 1`, `-ngl 99` y 65.536 tokens de contexto permite montar un servidor multimodal en una sola GPU consumer o profesional de gama media.
- Experimentación con modelos multimodales cuantizados en 3 bits: útil para comparar el impacto de la cuantización Q3_K_M frente a Q4/Q8 en tareas de visión y razonamiento, dado que el autor publica las métricas KLD de cada ronda.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 65.536 tokens y el formato GGUF lo hacen apto para demos locales de chat con documentos extensos, siempre que se acepte la pérdida de calidad de la cuantización agresiva.

## Benchmarks y rendimiento

Datos publicados en la model card (R5 campeón frente a R0 línea base, con 16.384 tokens máximos de salida y `-ctk q8_0 -ctv q8_0`):

| Benchmark | R0 Baseline | R5 Champion | Delta |
|---|---:|---:|---:|
| HumanEval (`n=164`) | 98,17% (161/164, t=2) | 98,78% (162/164, t=2) | +0,61% |
| LiveCodeBench v6 estratificado (`n=48`) | 60,42% (29/48, t=10) | 62,50% (30/48, t=9) | +2,08% |
| AIME 2026 (`n=30`) | 86,67% (26/30, t=4) | 90,00% (27/30, t=3) | +3,33% |
| Chart Hard Val (`n=120`, `abs_tol` estricto) | 48,33% (58/120, t=15) | 57,50% (69/120, t=15) | +9,17% |
| Agregado de 4 benchmarks | 73,40% | 77,20% | +3,80% |
| Chartography-v1.1 muestra pública (`n=2`) | 0/2 (t=1) | 0/2 (t=1) | 0 |
| WikiText-2 KLD-16 (puerta ≤ 0,062, menor es mejor) | 0,026976 | 0,036236 | +0,009260 |
| WikiText-2 KLD-64 (menor es mejor) | 0,030925 | 0,041215 ± 0,000959 | +0,010290 |
| Same top p (KLD-64) | — | 92,561 ± 0,205% | — |
| `llama-bench` (`pp512` / `tg128`, A100-SXM4-80GB) | — | 1428,34 t/s / 52,12 t/s | — |

Historial completo de rondas (campeón contra campeón):

| Ronda | Nombre | Base | Estado | Agregado | KLD-16 ↓ | Tiempo de pared ↓ |
|---|---|---|---|---:|---:|---:|
| R0 | Baseline Q3_K_M | — | Promovido #1 | 73,40% | 0,026976 | 128,3m |
| R1 | `R1_RS_SFT_Math_Chart` | R0 | Rechazado (eval) | 60,22% | 0,056138 | 18,2m |
| R2 | `R2_GRPO_Code_Frontier` | R0 | Rechazado (puerta KLD) | — | 0,091296 | — |
| R3 | `R3_GRPO_Chart_Multimodal` | R0 | Promovido #2 | 74,54% | 0,030453 | 128,4m |
| R4 | `R4_GRPO_Code_Frontier` | R3 | Promovido #3 | 75,01% | 0,033761 | 117,7m |
| R5 | `R5_GRPO_Math_Frontier` | R4 | Promovido #4 (final) | 77,20% | 0,036236 | 118,5m |
| R6 | `R6_Precision_Polish_RLVR` | R5 | Se mantiene R5 (LCB 64,58% alto) | 75,63% | 0,049766 | 103,0m |

No se han publicado comparaciones con modelos externos de la misma categoría en la información disponible.

## Requisitos de hardware

- Tamaño del archivo de pesos: 13,68 GB (Q3_K_M, ~3,4 bpw). Con el proyector de visión en F16 y la KV cache cuantizada en q8_0, el consumo total depende del contexto; con 65.536 tokens de contexto la KV cache añade varios GB adicionales.
- GPU recomendadas: el autor reporta `llama-bench` en una A100-SXM4-80GB (1428,34 t/s en `pp512` y 52,12 t/s en `tg128`). Con `-ngl 99` el modelo completo cabe en GPUs de 24 GB (RTX 4090, RTX 3090) si se limita el contexto o se usa KV cache cuantizada; en GPUs de 16 GB (RTX 4080, A4000) cabría solo con contexto reducido o descarga parcial de capas.
- Cabe en GPU consumer: sí, en RTX 3090/4090 de 24 GB y, con contexto corto, en GPUs de 16 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`, `llama-bench`) es la vía documentada; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face. No se documenta soporte de vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con Ollama y con el backend GGUF de vLLM.
- Latencia y throughput: 52,12 t/s de generación y 1428,34 t/s de prefill en A100-SXM4-80GB según `llama-bench`.
- Nota crítica de servicio: con `llama.cpp` `a4e65a8` y `--mmproj`, es obligatorio pasar `-ctk q8_0 -ctv q8_0`; usar `-ctk f16 -ctv f16` provoca corrupción de memoria en la KV cache y bucles de salida (`::::...`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `meta-models/Muse-Glimmer-1.5-30B` sería el punto de comparación natural (mismo tamaño, misma arquitectura, sin post-entrenamiento RLVR nativo en 3 bits), pero no se han publicado sus métricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bolt-1 30B (este) | 27,85B | 65.536 tokens (config. de ejemplo) | Apache 2.0 | GGUF Q3_K_M + mmproj F16 | Post-entrenamiento RLVR nativo en 3 bits |
| Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | Apache 2.0 (heredada) | No disponible | Modelo base multimodal |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Cuantización agresiva: Q3_K_M (~3,4 bpw) introduce pérdida de calidad frente a pesos en F16/BF16; la propia model card reporta un aumento de KLD-64 de 0,030925 a 0,041215 tras el post-entrenamiento, es decir, el modelo se aleja del base en distribución.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación; el ajuste con RLVR sobre benchmarks concretos puede favorecer el sobreajuste a esas tareas.
- Idiomas: no se documentan los idiomas soportados, por lo que no hay garantía de rendimiento multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base `Muse-Glimmer-1.5-30B` podría tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del base antes de producción.
- Estabilidad en multimodal: con `llama.cpp` `a4e65a8` y `--mmproj` es obligatorio usar `-ctk q8_0 -ctv q8_0`; con F16 en la KV cache se producen bucles de corrupción.
- Madurez del proyecto: el modelo tiene 2 descargas y 1 like en el Hub, fue creado en diciembre de 2026 y es un checkpoint "private overnight" sin revisión externa; no hay evidencia de validación independiente.
- Benchmarks limitados: Chartography-v1.1 se evalúa con `n=2` (0/2 aciertos), LiveCodeBench con `n=48` y AIME con `n=30`; las muestras son pequeñas y los resultados tienen alta varianza.
- Arquitectura y datos de entrenamiento no documentados: no se conoce la composición del dataset, el número de tokens ni si hubo RLHF/DPO en el modelo base, lo que dificulta evaluar sesgos.
- Sin soporte documentado de tool calling ni de agentes: no se debe asumir su funcionamiento en pipelines que dependan de function calling.
- Repositorio con artefactos de entrenamiento: incluye código CUDA (`kldq_forge.cu`) y módulos Python que no han pasado una auditoría de seguridad conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Akahsizrr/Bolt-1-30B
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Artefactos en el repositorio: `Muse-Glimmer-1.5-30B-KLDQ-Forge-R5-Q3_K_M.gguf`, `mmproj-muse-glimmer-1.5-30b-f16.gguf`, `benchmark_chart.png`, `overnight_progression.png`, `FINAL_REPORT.md`, `results/`, `engine/`, `cuda/kldq_forge.cu`
- No se han encontrado papers, blogs, repositorios externos ni demos en la información proporcionada.
