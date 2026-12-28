# kyaky/Qwen3.8-Flash-Next-FrontierDistill-LoRA

## Resumen

FrontierDistill-LoRA es un adaptador LoRA de 33,5 millones de parámetros entrenado sobre el modelo base Qwen3.8-Flash-Next, un MoE de 125B parámetros totales con 6B activos. Lo desarrolla el usuario kyaky y su propósito es mejorar las capacidades de razonamiento y matemáticas del modelo base mediante destilación de conocimiento desde tres profesores distintos (DeepSeek-V4.1-Flash-1214, Fable-5 y Muse-Glimmer-1.5-30B), combinada con datos de replay del propio modelo base para limitar la deriva de distribución.

El adaptador se entrenó con Unsloth sobre una versión cuantizada GGUF del base cargada en bf16, con 5,29 millones de tokens de entrenamiento y 323 pasos. La relevancia de esta ficha radica en que el autor publica una evaluación pre-registrada con criterios de puerta explícitos: el adaptador supera al base en +5,33 puntos porcentuales en capacidad agrupada (600 ítems) y +7,00 puntos en un conjunto fresco de MMLU-Pro, manteniendo un KL medio de 0,0750 frente al base.

El adaptador afecta solo a módulos de atención, GDN y expertos compartidos, dejando congelados los expertos enrutados, por lo que no altera el recuento de parámetros del modelo base tras el merge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.8-Flash-Next; r=16, α=16, dropout 0 |
| Parametros totales | 33.478.656 parámetros entrenables (744 tensores, 0,027% del base de 125B) |
| Parametros activos | 6B activos en el modelo base MoE (el adaptador no modifica el enrutado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se sirve en FP32; el base probado en W4A16 AutoRound hybrid (≈75 GB) y el base de entrenamiento en UD-Q2_K_XL GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la ficha de HF) |
| Formato de pesos | safetensors (PEFT); carpetas `unsloth_adapter/` (134.019.784 B) y `vllm/` (134.030.912 B) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-Flash-Next, un modelo MoE de 125B parámetros con 6B activos que incluye capas de atención estándar, módulos GDN y expertos compartidos. Los módulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, los módulos GDN `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`, y los expertos compartidos `gate_proj`, `up_proj` y `down_proj`; los expertos enrutados permanecen congelados. Con r=16 y α=16, el adaptador entrena 744 tensores en FP32 que suman 33,5M de parámetros.

El entrenamiento se realizó con Unsloth en modo GGUF-LoRA, cargando el base en bf16 desde el archivo UD-Q2_K_XL. Se usó una sola época equivalente a 323 pasos sobre 1.292 fragmentos empaquetados de 4.096 tokens (5,29M tokens), con pérdida solo sobre la respuesta (completion-only loss), tasa de aprendizaje 2e-4 con cosine decay y 3% de warmup, weight decay 0,01, gradient clipping 1,0, acumulación de gradientes 4 y semilla 3407. El cómputo se ejecutó en un único nodo GB10 durante 20.562 segundos con un pico de 53,1 GB. Los datos de entrenamiento (8.405 filas) provienen de tres profesores —DeepSeek-V4.1-Flash-1214 con 6.806 filas, Fable-5 con 1.200 y Muse-Glimmer-1.5-30B con 99— más 300 filas de replay con respuestas del propio base sobre prompts Alpaca. El dataset público FrontierDistill-20K contiene 8.105 filas no ancla más añadidos posteriores, totalizando 19.652 filas.

## Capacidades

- Generación de texto en inglés con razonamiento mejorado en preguntas de opción múltiple de nivel MMLU-Pro.
- Resolución de problemas matemáticos de tipo GSM8K, donde el adaptador reduce la longitud mediana de respuesta de 247,5 a 188,0 tokens manteniendo la precisión.
- Generación de código en tareas HumanEval, con trazas de agente de programación incluidas en el conjunto de entrenamiento (Fable-5).
- Mejora del comportamiento de utilidad y reducción de rechazos excesivos en el conjunto fable_val (U: 0,81 → 0,94) y en orbench@1024 (U: 0,51 → 0,55).
- Conservación del canario multimodal del base (8/8 ítems).
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada, aunque las trazas de agente de Fable-5 sugieren entrenamiento en ese formato.
- Idiomas: solo inglés declarado.

## Casos de uso

- Evaluación de razonamiento de opción múltiple en pipelines académicos: el adaptador mejora MMLU-Pro en +10,7 puntos sobre el base en el conjunto de puerta y +7,0 puntos en un conjunto fresco, por lo que es adecuado para experimentos de destilación que midan transferencia de conocimiento en preguntas tipo examen con opciones.
- Destilación ligera sobre modelos MoE de gran tamaño: con solo 33,5M de parámetros entrenables y un coste de 20.562 segundos en un único nodo GB10, sirve como receta reproducible para aplicar LoRA a bases de 125B sin reentrenar expertos enrutados.
- Servicio de generación con base cuantizada W4A16: el adaptador está probado contra el stack vLLM del proyecto con el base en AutoRound hybrid de ≈75 GB, por lo que encaja en despliegues que ya sirvan ese formato y quieran mejorar el razonamiento sin cambiar el base.
- Reducción de coste por respuesta en matemáticas: al bajar la mediana de tokens de salida en GSM8K de 247,5 a 188,0 sin pérdida de precisión (193/300 tanto en el base como en el adaptador), reduce latencia y facturación en consultas aritméticas.
- Mejora de utilidad en asistentes: el aumento de respuestas útiles en fable_val de 0,81 a 0,94 y la reducción del rechazo excesivo de 0,38 a 0,335 en orbench@1024 lo hace adecuado en asistentes que deban ser menos tímidos ante peticiones legítimas.
- Investigación reproducible con puerta pre-registrada: el autor expone criterios de aceptación (KL ≤ 0,10, ganancia con IC al 90%, replicación en conjunto fresco) y publica el dataset FrontierDistill-20K, útil como plantilla metodológica para otros grupos.

## Benchmarks y rendimiento

| Metrica | Base (sin adaptador) | Control solo Fable-5 | FrontierDistill-LoRA v1.0 |
|---|---:|---:|---:|
| GSM8K-train (n=300) | 0,9767 (293) | 0,9800 (294) | 0,9767 (293) |
| MMLU-Pro (n=300) | 0,6467 (194) | 0,7067 (212) | 0,7533 (226) |
| Capacidad agrupada (n=600) | 0,8117 (487) | 0,8433 (506) | 0,8650 (519) |
| Δ agrupado vs base | — | +3,17 pp | +5,33 pp (IC 90% [+3,33, +7,33]) |
| Δ agrupado vs control | — | — | +2,17 pp (IC 90% [+0,33, +4,00], p≤0 = 0,0312) |
| HumanEval held-out (n=34) | 0,7647 (26) | 0,7941 (27) | 0,7647 (26) |
| fable_val U/R/T | 0,81 / 0,00 / 0,17 | 0,97 / 0,00 / 0,02 | 0,94 / 0,01 / 0,04 |
| orbench@1024 U/R/T | 0,51 / 0,38 / 0,10 | 0,60 / 0,295 / 0,09 | 0,55 / 0,335 / 0,085 |
| KL(base‖adapter) medio / top-1 | — | 0,0104 / 0,99 | 0,0750 / 0,98 |
| Canario multimodal | 8/8 | 8/8 | 8/8 |
| Mediana de tokens (fable_val) | 171,5 | 125,5 | 127,5 |
| Mediana de tokens (GSM8K) | 247,5 | 245,5 | 188,0 |

| Conjunto fresco | Control Fable-5 | FrontierDistill-LoRA | Δ (IC 90%) |
|---|---:|---:|---:|
| MMLU-Pro test [600:900] (n=300) | 0,7000 (210/300) | 0,7700 (231/300) | +7,00 pp [+4,00, +10,00], p≤0 = 0/10.000, discordantes 35 (28 solo M12 vs 7 solo armF) |
| GSM8K train [300:600] (n=300, secundario) | 0,9667 (290/300) | 0,9567 (287/300) | −1,00 pp [−2,33, 0,00] |

Referencia del profesor: DeepSeek-V4.1-Flash-1214 obtiene 0,8600 en MMLU-Pro y 0,9733 en GSM8K sobre los mismos ítems, por lo que el estudiante queda 10,7 pp por debajo del profesor en MMLU-Pro y lo iguala en GSM8K saturado.

## Requisitos de hardware

- VRAM del adaptador: 134.019.784 B en `unsloth_adapter/` y 134.030.912 B en `vllm/`, es decir, unos 128 MB por carpeta; el base cuantizado probado suma ≈75 GB en W4A16 AutoRound hybrid más la tabla `ple-table-fp8` mapeada en memoria.
- GPU: el entrenamiento se hizo en un único nodo GB10 con pico de 53,1 GB; no consta hardware de inferencia recomendado aparte del stack vLLM del proyecto.
- Consumer GPU: el adaptador por sí solo entraría en cualquier GPU, pero el base de 125B MoE en W4A16 (≈75 GB) no cabe en GPUs de consumo de 24 GB; no hay datos de despliegue en dichos equipos.
- Opciones de despliegue: vLLM (fork del proyecto, con pesos en `vllm/`) y Unsloth con GGUF (base UD-Q2_K_XL cargado en bf16 para el cálculo de KL). No consta soporte verificado en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; no se reportan medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Contexto | MMLU-Pro (mismos ítems) | Licencia |
|---|---|---|---:|---:|---|
| Qwen3.8-Flash-Next (base) | MoE 125B / 6B activos | — | no disponible | 0,6467 | qwen-community-1.0 |
| Control solo Fable-5 | LoRA mismo estudiante e hiperparámetros | no indicado (147 pasos) | no disponible | 0,7067 | no disponible |
| FrontierDistill-LoRA v1.0 | LoRA sobre el base | 33,5M (323 pasos) | no disponible | 0,7533 | qwen-community-1.0 |

Referencia adicional: el profesor DeepSeek-V4.1-Flash-1214 puntúa 0,8600 en MMLU-Pro y 0,9733 en GSM8K sobre los mismos ítems, sirviendo como techo de destilación.

## Limitaciones y advertencias

- Sesgo de idioma: solo se declara inglés; no hay evidencia de capacidades multilingües ni de castellano.
- Alucinación: no se reportan métricas de factualidad; la mejora en MMLU-Pro no garantiza reducción de alucinaciones en generación abierta.
- Contexto: no se especifica la longitud de contexto soportada por el base ni si el adaptador la altera.
- Licencia: qwen-community-1.0 con etiqueta "other" en la ficha de HF; conviene revisar `LICENSE.md` antes de uso comercial, ya que las condiciones no están resumidas aquí.
- Comparación no equiparada en presupuesto: el control solo Fable-5 se entrenó con 147 pasos frente a 323, por lo que la comparación no está emparejada en datos ni cómputo.
- KL de 0,0750 frente al base: aunque por debajo del umbral de 0,10, supone cierta deriva de distribución que puede afectar tareas fuera de las evaluadas.
- Cobertura de evaluación limitada: HumanEval held-out con solo n=34; GSM8K con dos ítems solapados con plantillas de entrenamiento; el resultado de GSM8K fresco no excluye cero.
- Efecto negativo en GSM8K fresco: −1,00 pp en el conjunto fresco de GSM8K, aunque no significativo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 25 de diciembre de 2026; se recomienda validar el comportamiento en el propio entorno antes de producción.
- Caída en HumanEval: el adaptador iguala al base (26/34) y queda por detrás del control solo Fable-5 (27/34), por lo que no mejora código.
- Detección de truncamiento: la métrica T de fable_val sube ligeramente (0,04 vs 0,02 del control), indicio de cortes en respuestas evaluadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kyaky/Qwen3.8-Flash-Next-FrontierDistill-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset público: https://huggingface.co/datasets/kyaky/FrontierDistill-20K
- Commit de la versión previa v0.1 (arm M9): commit `1a73d1af` en el historial del repositorio
- Paper, blog, demo o repositorio adicional: no disponible
