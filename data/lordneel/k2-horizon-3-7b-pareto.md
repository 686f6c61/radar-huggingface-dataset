# LordNeel/K2-Horizon-3.7B-Pareto

## Resumen

K2-Horizon-3.7B-Pareto es un ajuste fino por refuerzo (RLVR con GRPO) del modelo base IFM/K2-Horizon-3.7B, desarrollado por el usuario LordNeel. Su objetivo declarado es ocupar la frontera de Pareto entre calidad, eficiencia de tokens y consumo de memoria para Macs Apple Silicon con 8 GB de RAM unificada, un segmento con restricciones muy estrictas de memoria y de presupuesto de generación.

El modelo mantiene la arquitectura del base (identificada en los metadatos como `k2_horizon`, con 5.058.255.360 parámetros según los pesos del Hub, aunque la denominación comercial es "3.7B") y añade un post-entrenamiento multidominio con verificadores programáticos exactos: comprobación estricta de instrucciones, `math_verify`, coincidencia exacta de letras en preguntas de opción múltiple y ejecución de tests `pytest` en sandbox. El resultado es una reducción del 11,1 % en tokens generados respecto al base y una mejora de +0,85 puntos en la media macro de cinco benchmarks.

Su relevancia radica en que demuestra que el RLVR con verificadores exactos puede aplicarse a modelos pequeños y desplegarse en hardware de consumo, con cuantizaciones GGUF calibradas con imatrix publicadas en un repositorio separado para Macs de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `k2_horizon` (Transfomer decoder-only según nomenclatura del repo; detalles internos no disponibles) |
| Parametros totales | 5.058.255.360 (según metadatos de pesos del Hub); denominación comercial 3.7B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con calibración imatrix (repositorio separado `LordNeel/K2-Horizon-3.7B-Pareto-GGUF`); cuantizaciones concretas no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `custom_code` según etiquetas del Hub); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-3.7B y se post-entrena mediante Group Relative Policy Optimization (GRPO) multidominio con verificadores programáticos exactos: un comprobador estricto de instrucciones tipo IFEval, `math_verify` para razonamiento matemático, coincidencia exacta de la letra en preguntas de opción múltiple y ejecución de tests unitarios `pytest` en sandbox para código. Además, se aplica un modelado de eficiencia de pensamiento condicionado a la corrección (*correctness-gated thinking-efficiency shaping*), que penaliza la generación excesiva de tokens cuando la respuesta ya es correcta.

El entrenamiento se complementa con un *Task-Vector Model Soup*: la combinación lineal `W_base + 0.40 * dW_s1_step30 + 0.45 * dW_v2_step50` de los vectores de tarea obtenidos en dos fases de RLVR. El control de contaminación se realizó mediante una lista de bloqueo de prompt normalizado exacto más prefijo de 100 caracteres sobre los cinco conjuntos de evaluación (`google/IFEval`, `fingertap/GPQA-Diamond`, `HuggingFaceH4/MATH-500`, `TIGER-Lab/MMLU-Pro`, `evalplus/humanevalplus`). No se dispone de datos sobre el número de tokens de preentrenamiento ni sobre la composición del corpus original del modelo base.

## Capacidades

- Generación de texto conversacional y de razonamiento paso a paso, orientada a la eficiencia de tokens.
- Razonamiento matemático verificable, entrenado con `math_verify`.
- Generación y resolución de código, con validación mediante tests unitarios `pytest` ejecutados en sandbox.
- Seguimiento estricto de instrucciones (formato IFEval) y respuesta en preguntas de opción múltiple.
- Soporte de `reasoning_effort` (el arnés de evaluación usa `reasoning_effort=high`).
- Modo de razonamiento con etiquetas think (el arnés de evaluación se aplica sobre esta configuración; no se detalla la sintaxis concreta).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes de código en local sobre Mac de 8 GB: la reducción del 11,1 % en tokens generados respecto al base y la disponibilidad de GGUF con imatrix permiten ejecutar generación de código con presupuestos de 4K tokens sin truncamiento frecuente.
- Resolución de problemas matemáticos con verificación programática: el entrenamiento con `math_verify` y las mejoras de +1,20 % en MATH-500 lo hacen adecuado para pipelines de evaluación matemática automatizada o tutoría con comprobación de soluciones.
- Evaluación de modelos y arneses de benchmark: la publicación del arnés y resultados crudos (`LordNeel/pareto-8gb-evals`) permite reproducir experimentos de RLVR y eficiencia de tokens con semilla fija.
- Aplicaciones de investigación en RLVR aplicado a modelos pequeños: sirve como referencia para experimentar con GRPO, verificadores exactos y modelo soup en entornos de recursos limitados.
- Generación de respuestas de opción múltiple con formato controlado: útil para tareas de evaluación tipo MMLU-Pro y sistemas de clasificación mediante letras exactas.
- Seguimiento de instrucciones en agentes ligeros: IFEval estricto del 82,07 % permite usar el modelo en flujos con instrucciones de formato estrictas, aunque no se documenta tool calling explícito.
- Prototipado de asistentes en hardware de consumo: combinado con GGUF cuantizado, permite desplegar asistentes conversacionales en Macs sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación con arnés vLLM unificado: `temperature=0.6`, `top_p=0.95`, `seed=42`, `reasoning_effort=high`; presupuestos de 4.096 tokens máximos en IFEval, MMLU-Pro-350 y HumanEval+; 8.192 tokens en GPQA Diamond y MATH-500.

| Modelo | IFEval (Strict / Loose) | GPQA Diamond (198) | MATH-500 (500) | MMLU-Pro-350 | HumanEval+ (164) | Macro Avg | Tokens generados (media) |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (Base) | 48,61 % / 49,91 % | 33,33 % | 66,80 % | 43,14 % | 80,49 % | 54,47 % | 4.546 |
| IFM/K2-Horizon-3.7B (Base) | 81,33 % / 83,73 % | 53,54 % | 89,80 % | 62,29 % | 79,27 % | 73,25 % | 2.136 |
| LordNeel/K2-Horizon-3.7B-Pareto | 82,07 % / 85,77 % | 56,57 % | 91,00 % | 59,14 % | 81,71 % | 74,10 % | 1.898 |

Tasas de truncamiento reportadas (Pareto vs. base): IFEval 4,1 % vs. 7,8 %; GPQA 40,4 % vs. 45,0 %; MATH-500 6,4 % vs. 8,0 %; MMLU-Pro 20,0 % vs. 23,4 %; HumanEval+ 4,3 % vs. 6,1 %. Mejora macro de +0,85 puntos sobre el base y +19,63 puntos sobre Qwen/Qwen3.5-4B; empeora en MMLU-Pro-350 (–3,15 puntos) y gana en los otros cuatro benchmarks. El autor advierte de que estas cifras no son directamente comparables con las publicadas por los fabricantes a presupuestos de 32K–64K tokens.

## Requisitos de hardware

- Objetivo declarado: Macs Apple Silicon con 8 GB de memoria unificada mediante cuantizaciones GGUF calibradas con imatrix.
- VRAM/RAM estimada: no disponible de forma explícita; el repo de safetensors ocupa 10,1 GB, lo que implica que el modelo en precisión completa no cabe en 8 GB y requiere las cuantizaciones GGUF.
- GPU recomendadas: no especificadas; el enfoque está en Apple Silicon de 8 GB, no en GPU dedicada.
- Cabe en GPU de consumo: presumiblemente con cuantizaciones GGUF de 8 GB o menos, pero no se detalla la cuantización mínima viable.
- Opciones de despliegue: el autor menciona vLLM para evaluación; inferencia local vía GGUF (llama.cpp u Ollama, no indicados explícitamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval Strict | GPQA Diamond | MATH-500 | HumanEval+ | Macro Avg | Licencia |
|---|---|---|---|---|---|---|---|---|
| LordNeel/K2-Horizon-3.7B-Pareto | 5,06B | No disponible | 82,07 % | 56,57 % | 91,00 % | 81,71 % | 74,10 % | Apache 2.0 |
| IFM/K2-Horizon-3.7B | 3,7B (según nombre) | No disponible | 81,33 % | 53,54 % | 89,80 % | 79,27 % | 73,25 % | No disponible |
| Qwen/Qwen3.5-4B | 4B (según nombre) | No disponible | 48,61 % | 33,33 % | 66,80 % | 80,49 % | 54,47 % | No disponible |

Comparativa basada en los datos del arnés del autor; no se dispone de resultados independientes ni de información de licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden del arnés del propio autor y no son comparables con cifras de fabricante a presupuestos de 32K–64K tokens.
- La longitud de contexto, idiomas y cuantizaciones concretas no están documentadas.
- El modelo requiere `custom_code` en el Hub, lo que implica cargar código remoto y auditar la confianza en el autor.
- Empeora respecto al base en MMLU-Pro-350 (–3,15 puntos), por lo que no es estrictamente dominante en todos los dominios.
- Las tasas de truncamiento en GPQA Diamond son elevadas (40,4 %) a presupuesto de 8K tokens.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible, por lo que conviene verificar compatibilidad.
- No se documenta soporte de tool calling, agentes o multilingüismo; no asumirlos en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordNeel/K2-Horizon-3.7B-Pareto
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- GGUF cuantizadas: https://huggingface.co/LordNeel/K2-Horizon-3.7B-Pareto-GGUF
- Arnés y resultados de evaluación: https://huggingface.co/datasets/LordNeel/pareto-8gb-evals
- Datos de entrenamiento RLVR v1: https://huggingface.co/datasets/LordNeel/pareto-8gb-rlvr-v1
- Datos de entrenamiento RLVR v2: https://huggingface.co/datasets/LordNeel/pareto-8gb-rlvr-v2
