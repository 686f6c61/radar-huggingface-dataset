# kasui-ai/Kasui-Tanku-1

## Resumen

Kasui Tanku 1 es un adaptador LoRA de investigación publicado por kasui-ai sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un ajuste fino orientado a la resolución y explicación de problemas de matemáticas de competición en inglés, entrenado mediante destilación a partir de explicaciones generadas por DeepSeek V4.1 Flash 1017 a través del endpoint FP8 de DeepInfra en OpenRouter. El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors, no un modelo completo, por lo que requiere descargar y cargar el modelo base para su uso.

El entrenamiento es deliberadamente pequeño: 71 ejemplos emparejados y 54 pasos de optimización ejecutados en una Intel Arc 140V, con la semilla 42 como versión publicada. A pesar de esta escala reducida, el autor reporta una mejora de 18,8 puntos porcentuales en MATH-500 respecto al modelo base sin ajustar, y ganancias más modestas pero consistentes en MMLU-Pro, MMLU-Redux, SuperGPQA y MMMLU bajo un protocolo de evaluación común con decodificación greedy y modo de razonamiento desactivado.

Su relevancia es acotada y experimental: sirve como referencia de hasta qué punto un adaptador LoRA de muy bajo coste computacional puede mejorar el rendimiento matemático de un modelo de 2B parámetros, y como caso de estudio de evaluación rigurosa con auditorías pareadas. No está pensado para producción general, sino para investigación en matemáticas de competición en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5 (modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el adaptador puede combinarse con cuantizaciones del modelo base no documentadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. La model card no detalla la arquitectura interna del modelo base ni la configuración exacta del adaptador (rango, alpha, módulos objetivo). El código de carga emplea `Qwen3_5ForCausalLM` con `attn_implementation="eager"` y precisión BF16, y el adaptador se instancia con `PeftModel.from_pretrained`.

El entrenamiento consistió en destilación de explicaciones matemáticas generadas por DeepSeek V4.1 Flash 1017 (vía OpenRouter, endpoint DeepInfra FP8) sobre 71 ejemplos emparejados, con 54 pasos de optimización ejecutados en una Intel Arc 140V. Se publica la semilla 42 como versión principal, y el autor reporta réplicas con semillas 43 y 44 para evaluar variabilidad. No se documenta el uso de RLHF ni DPO, ni la composición exacta del dataset más allá de su orientación a matemáticas de competición en inglés. El SHA-256 de los pesos publicados es `a989b5bb0f11876194b23fb012e6d433c4fa7de24bf14f35dc64133389168d0f`.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de competición en inglés.
- Producción de explicaciones paso a paso con formato de respuesta final en caja (`\boxed{}`), aunque con tasa de omisión relevante (187 de 500 preguntas sin caja final en MATH-500).
- Funcionamiento con modo de razonamiento desactivado (etiquetas think deshabilitadas mediante `enable_thinking=False`).
- Soporte de chat template de Qwen con roles de usuario/asistente.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documentan capacidades específicas de código más allá de las heredadas del modelo base, no evaluadas en esta ficha.

## Casos de uso

- Investigación en destilación matemática de bajo coste: permite reproducir y comparar el efecto de un LoRA pequeño (71 ejemplos, 54 pasos) sobre un modelo de 2B, sirviendo como línea base para experimentos de destilación con modelos docentes mayores.
- Evaluación de adaptadores LoRA en entornos con hardware limitado: el entrenamiento se realizó en una Intel Arc 140V, por lo que es replicable en equipos de consumo sin GPU dedicada de gama alta.
- Generación de explicaciones matemáticas en inglés para conjuntos de problemas de competición: útil para prototipar sistemas de tutoría automática, siempre que se acepte la tasa de respuestas sin caja final y se validen las soluciones.
- Estudio de robustez y variabilidad de semillas: las réplicas con semillas 43 y 44 (puntuaciones 220/205 en traza completa y 214/192 en solo explicación) permiten analizar la estabilidad del ajuste fino con datos escasos.
- Benchmarking comparativo de modelos pequeños en matemáticas: sirve como punto de comparación frente a Qwen3.5-2B sin ajustar en MATH-500, MMLU-Pro, MMLU-Redux, SuperGPQA y MMMLU bajo protocolos pareados.
- Docencia e investigación sobre evaluación de LLM: el protocolo documentado (greedy, thinking desactivado, tope de 512 o 1.024 tokens, grader normalizado de caja final y revisión de equivalencia asistida por IA) es un ejemplo práctico de evaluación reproducible con auditoría de IDs y referencias.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B (base) | Kasui Tanku 1 | Diferencia (pp) |
|---|---:|---:|---:|
| MATH-500 (500 preguntas, 512 tokens, greedy) | 119/500 (23,8%) | 213/500 (42,6%) | +18,8 |
| MATH-500, revisión de equivalencia asistida por IA | 133/500 (26,6%) | 235/500 (47,0%) | +20,4 |
| AIME 2024 (30 problemas, 512 tokens) | 0/30 | 0/30 | 0,0 |
| IFEval strict prompt (subconjunto 50) | 34/50 (68,00%) | 34/50 (68,00%) | 0,00 |
| IFEval strict prompt (541 prompts completos) | 355/541 (65,62%) | 339/541 (62,66%) | −2,96 |
| MMLU-Pro (subconjunto 70) | 33/70 (47,14%) | 37/70 (52,86%) | +5,71 |
| MMLU-Pro (12.032 prompts completos) | 5.213/12.032 (43,33%) | 5.553/12.032 (46,15%) | +2,83 |
| MMLU-Redux (subconjunto 285) | 185/285 (64,91%) | 194/285 (68,07%) | +3,16 |
| MMLU-Redux (5.700 completos) | 3.842/5.700 (67,40%) | 3.953/5.700 (69,35%) | +1,95 |
| C-Eval validation (subconjunto 260) | 166/260 (63,85%) | 171/260 (65,77%) | +1,92 |
| C-Eval validation (1.346 completos) | 845/1.346 (62,78%) | 845/1.346 (62,78%) | 0,00 |
| SuperGPQA (subconjunto 360) | 70/360 (19,44%) | 93/360 (25,83%) | +6,39 |
| SuperGPQA (26.529 completos) | 3.735/26.529 (14,08%) | 5.076/26.529 (19,13%) | +5,05 |
| MMMLU (subconjunto 70) | 23/70 (32,86%) | 33/70 (47,14%) | +14,29 |

El comparador de solo explicación con semilla 42 obtuvo 205/500 en MATH-500. Las réplicas con semillas 43 y 44 alcanzaron 220 y 205 en traza completa, y 214 y 192 en solo explicación. En AIME 2024, las 60 respuestas (base y adaptador) agotaron el tope de 512 tokens sin caja final extraíble; el autor indica que el rendimiento con generaciones más largas no está medido.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-2B. En BF16 requiere aproximadamente 4 GB solo para pesos, más overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits del modelo base (no documentadas para este adaptador) podría reducirse a rangos de 2-3 GB, aunque no hay datos publicados.
- GPU recomendadas: el autor evaluó en Google Colab con A100 40 GB (BF16, vLLM 0.34.0, EvalScope 1.15.0). El entrenamiento se realizó en una Intel Arc 140V (iGPU), lo que sugiere que la inferencia también es viable en hardware modesto.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, dado el tamaño del modelo base (2B). No hay mediciones publicadas de VRAM real para este adaptador.
- Opciones de despliegue: PyTorch + Transformers + PEFT (protocolo documentado por el autor); vLLM 0.34.0 se usó en las evaluaciones; llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían conversión a GGUF u otro formato.
- Latencia y throughput: no disponibles. Las evaluaciones usan decodificación greedy con topes de 512 y 1.024 tokens, sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kasui Tanku 1 (LoRA sobre Qwen3.5-2B) | 2B (base) + LoRA | no disponible | 213/500 (42,6%) | no disponible | Hugging Face (adaptador PEFT) |
| Qwen3.5-2B (base sin ajustar) | 2B | no disponible | 119/500 (23,8%) | no disponible | Hugging Face |
| Comparador de solo explicación semilla 42 | 2B (base) + LoRA | no disponible | 205/500 (41,0%) | no disponible | no disponible (referencia interna del autor) |

No se dispone de datos de benchmarks de otros adaptadores matemáticos comparables sobre Qwen3.5-2B en la información proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Entrenamiento extremadamente pequeño (71 ejemplos, 54 pasos), lo que limita la generalización y hace que el rendimiento dependa fuertemente de la semilla: las réplicas 43 y 44 varían entre 192 y 220 sobre 500 en MATH-500.
- Tasa alta de respuestas sin caja final: 187 de 500 preguntas en MATH-500 no incluyeron respuesta final extraíble, lo que afecta a la evaluación automática y a usos que dependan de formato estricto.
- En AIME 2024, tanto el modelo base como el adaptador obtuvieron 0/30 con tope de 512 tokens; el rendimiento con generaciones más largas no está medido.
- Regresión en IFEval completo: −2,96 puntos porcentuales en 541 prompts, lo que sugiere pérdida de capacidad de seguimiento de instrucciones tras el ajuste.
- Idiomas: solo inglés documentado; no se reporta rendimiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las restricciones derivadas del modelo base Qwen3.5-2B, que deben verificarse por separado.
- Evaluación limitada: sin validación humana ni benchmarks de código; la revisión secundaria de equivalencia fue asistida por IA, no por evaluadores humanos.
- Riesgo de alucinación inherente al modelo base de 2B, no cuantificado en la model card; las explicaciones destiladas pueden contener pasos plausibles pero incorrectos.
- El adaptador no es un modelo autónomo: requiere descargar el modelo base con la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` para reproducir los resultados.
- La model card incluye enlaces promocionales a un servicio de pago (kasui.ai) con créditos y códigos de descuento; deben tratarse como contenido comercial, no como validación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/kasui-ai/Kasui-Tanku-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo/servicio promocionado en la model card: https://kasui.ai/?utm_source=huggingface&utm_medium=modelcard
- OpenRouter (proveedor del modelo docente): https://openrouter.ai
- DeepInfra (endpoint FP8 usado para la destilación): https://deepinfra.com
- vLLM (motor de inferencia usado en las evaluaciones): https://github.com/vllm-project/vllm
- EvalScope (framework de evaluación usado): https://github.com/modelscope/evalscope
- PEFT (librería del adaptador): https://github.com/huggingface/peft
