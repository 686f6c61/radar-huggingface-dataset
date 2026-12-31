# kasui-ai/Kasui-Tanku-1

## Resumen

Kasui Tanku 1 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por kasui-ai, entrenado específicamente para la resolución y explicación de problemas de matemáticas de competición en inglés. El adaptador se construyó mediante destilación a partir de explicaciones matemáticas generadas por DeepSeek V4.1 Flash 1017, accedido a través del endpoint FP8 de DeepInfra en OpenRouter.

El modelo resuelve un problema muy concreto: mejorar la capacidad de razonamiento matemático de un modelo base de 2.000 millones de parámetros sin necesidad de reentrenarlo por completo, mediante un adaptador PEFT de bajo coste. Su relevancia radica en que demuestra que un ajuste fino ligero (71 ejemplos emparejados, 54 pasos de optimizador, entrenado en una Intel Arc 140V) puede producir mejoras medibles en benchmarks matemáticos y de conocimiento general.

Los pesos publicados son el LoRA BF16 original con semilla 42. El uso previsto declarado por el autor es la investigación en matemáticas de competición en inglés. El repositorio ocupa 0,0 GB y los pesos tienen un SHA-256 verificado de `a989b5bb0f11876194b23fb012e6d433c4fa7de24bf14f35dc64133389168d0f`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-2B |
| Parámetros totales | No disponible (el adaptador LoRA no declara su número de parámetros; el modelo base es Qwen3.5-2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones usaron límites de generación de 512, 1.024 y 2.048 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Kasui Tanku 1 es un adaptador LoRA de rango bajo acoplado a Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`). La arquitectura subyacente es la de Qwen3.5-2B, un transformer causal de 2.000 millones de parámetros; el adaptador añade matrices de bajo rango entrenables sin modificar los pesos congelados del modelo base. La generación se realizó con decodificación codiciosa, `attn_implementation="eager"` y la plantilla de chat de Qwen con `enable_thinking=False`.

El entrenamiento consistió en destilación supervisada sobre 71 ejemplos emparejados de explicaciones matemáticas generadas por DeepSeek V4.1 Flash 1017, con 54 pasos de optimizador ejecutados en una Intel Arc 140V. Las etiquetas del dataset incluyen un campo de ruta de fichero local (`/home/kasui/Tanku100/Datasets/qwen3.5-tex-with-1795-qwen3.5-instructions-assistant-ashkaari-explanation-only-1795.jsonl`) y prompts de sistema en inglés orientados a respuestas matemáticas verificables con formato `\boxed{}`. No consta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, con énfasis en problemas de competición y formato de respuesta final en caja (`\boxed{}`).
- Resolución de problemas de matemáticas elementales y de competición bajo presupuesto acotado de tokens (evaluado con límites de 512 a 2.048 tokens).
- Mejora medida en conocimiento general y multilingüe (MMLU-Pro, MMLU-Redux, C-Eval, MMMLU, SuperGPQA) respecto al modelo base sin ajustar.
- No se ha evaluado soporte de tool calling ni function calling.
- No se ha evaluado soporte de agentes ni razonamiento multi-paso autónomo.
- Capacidad multilingüe limitada al inglés declarado; aunque entra en benchmarks multilingües, C-Eval no mostró mejora sobre el modelo base en la partición de validación.
- Modo de razonamiento extendido desactivado durante toda la evaluación; el comportamiento con pensamiento activado no está medido.

## Casos de uso

- Investigación en matemáticas de competición: el adaptador está diseñado explícitamente para evaluar mejoras en resolución de problemas de matemáticas en inglés; sirve como punto de partida para estudios de destilación sobre modelos pequeños.
- Prototipado de ajuste fino eficiente: sirve como referencia reproducible de cómo un LoRA de bajo coste entrenado en una GPU integrada (Intel Arc 140V) modifica el comportamiento de un modelo de 2B.
- Experimentación académica con benchmarks MATH-500: los resultados reportados (213/500 frente a 119/500 del base) permiten reproducir comparativas con reproducciones con semillas 43 y 44.
- Generación de explicaciones matemáticas verificables: el formato `\boxed{}` y las instrucciones del dataset permiten usar el adaptador en tareas de evaluación automática de respuestas matemáticas.
- Análisis de degradación en seguimiento de instrucciones: utilizable para estudiar el compromiso entre especialización matemática y obediencia a instrucciones (IFEval cae 2,96 puntos en la evaluación completa).
- Estudio de fallos de entrega de respuesta bajo límite de tokens: útil para investigar por qué 187 de 500 respuestas no incluyeron caja final en MATH-500.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen3.5-2B | Kasui Tanku 1 | Diferencia |
|---|---:|---:|---:|
| MATH-500 (boxed) | 119/500 (23,8%) | 213/500 (42,6%) | +18,8 pp |
| MATH-500 (revisión IA de equivalencia) | 133/500 | 235/500 | +102 respuestas |
| AIME 2024 | 0/30 | 0/30 | 0 |
| IFEval subtle prompt (50) | 34/50 (68,00%) | 34/50 (68,00%) | 0,00 pp |
| IFEval strict prompt (subconjunto 50) | 34/50 (68,00%) | 34/50 (68,00%) | 0,00 pp |
| IFEval completo (541) | 355/541 (65,62%) | 339/541 (62,66%) | -2,96 pp |
| MMLU-Pro (subconjunto 70) | 33/70 (47,14%) | 37/70 (52,86%) | +5,71 pp |
| MMLU-Pro completo (12.032) | 5.213/12.032 (43,33%) | 5.553/12.032 (46,15%) | +2,83 pp |
| MMLU-Redux (subconjunto 285) | 185/285 (64,91%) | 194/285 (68,07%) | +3,16 pp |
| MMLU-Redux completo (5.700) | 3.842/5.700 (67,40%) | 3.953/5.700 (69,35%) | +1,95 pp |
| C-Eval validación (subconjunto 260) | 166/260 (63,85%) | 171/260 (65,77%) | +1,92 pp |
| C-Eval validación completo (1.346) | 845/1.346 (62,78%) | 845/1.346 (62,78%) | 0,00 pp |
| SuperGPQA (subconjunto 360) | 70/360 (19,44%) | 93/360 (25,83%) | +6,39 pp |
| SuperGPQA completo (26.529) | 3.735/26.529 (14,08%) | 5.076/26.529 (19,13%) | +5,05 pp |
| MMMLU (subconjunto 70) | 23/70 (32,86%) | 33/70 (47,14%) | +14,29 pp |

Notas del autor: en MATH-500 el adaptador omite la caja final en 187 de 500 preguntas. En AIME 2024 las 60 respuestas (30 por modelo) alcanzaron el límite de 512 tokens sin caja extraíble. Las réplicas con semillas 43 y 44 obtuvieron 220 y 205 en traza completa y 214 y 192 en solo explicación. El comparador seed-42 solo-explicación marcó 205/500. No hay validación humana ni benchmarks de código reportados.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de tamaño despreciable (repositorio de 0,0 GB) y se carga sobre Qwen3.5-2B en BF16, lo que requiere aproximadamente 4–6 GB de VRAM para los pesos del modelo base en BF16 y varios GB adicionales para caché KV según longitud de contexto y batch.
- GPU recomendadas: se validó en Google Colab A100 40 GB con vLLM 0.34.0 y EvalScope 1.15.0; el entrenamiento se realizó en una Intel Arc 140V (GPU integrada).
- GPU de consumo: cabe en tarjetas con al menos 8 GB de VRAM (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 3070) en BF16 o FP16; con carga en cuantización de 4 bits reduciría aún más el requisito, aunque no hay datos oficiales de cuantización para este adaptador.
- Opciones de despliegue: el autor proporciona código con Transformers + PEFT y vLLM (validado con vLLM 0.34.0). No constan instrucciones específicas para llama.cpp, Ollama ni TGI con el adaptador.
- Latencia y throughput: no disponible; no se reportan métricas de velocidad. El protocolo de evaluación usó chateo codicioso con límites de 512, 1.024 y 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | MATH-500 | IFEval completo | Contexto | Licencia |
|---|---|---|---:|---:|---|---|
| Kasui Tanku 1 | Qwen3.5-2B | 2B + LoRA (rango no declarado) | 213/500 (42,6%) | 339/541 (62,66%) | No disponible | No disponible |
| Qwen3.5-2B (base) | — | 2B | 119/500 (23,8%) | 355/541 (65,62%) | No disponible | No disponible |
| Kasui Tanku 1 (seed 43) | Qwen3.5-2B | 2B + LoRA | 220/500 | No disponible | No disponible | No disponible |
| Kasui Tanku 1 (seed 44) | Qwen3.5-2B | 2B + LoRA | 205/500 | No disponible | No disponible | No disponible |

No hay en la información disponible modelos comparables externos con evaluaciones publicadas en los mismos benchmarks.

## Limitaciones y advertencias

- Sesgos: no se reporta análisis de sesgos; el uniquerio de entrenamiento (71 ejemplos en inglés) puede inducir sesgos idiomáticos y de estilo.
- Alucinación: el adaptador falla en entregar caja final en 187 de 500 respuestas de MATH-500 y en AIME 2024 todas las respuestas alcanzaron el límite de 512 tokens sin extraer respuesta, lo que puede enmascarar razonamiento plausible con respuesta incorrecta o ausente.
- Contexto e idioma: solo declarado para inglés; en C-Eval (chino) el modelo completo no mostró mejora sobre el base; el comportamiento con ventanas de contexto más allá de 2.048 tokens no está evaluado.
- Licencia: no disponible; antes de cualquier uso comercial hay que consultar al autor porque no se especifica compatibilidad con la licencia de Qwen3.5-2B.
- Producción: IFEval completo cae 2,96 puntos frente al base; no se ha evaluado el modelo con pensamiento activado, con tool calling ni con benchmark de código. No hay validación humana de la revisión IA de equivalencia (235/500) reportada.
- Reproducibilidad: el dataset de entrenamiento incluye rutas locales de ficheros del autor y no está publicado como dataset independiente; las réplicas presentan varianza notable (205–220/500 en MATH-500 según semilla).

## Enlaces

- Hugging Face: https://huggingface.co/kasui-ai/Kasui-Tanku-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio base (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Demo del autor: https://lempel.ai/?utm_source=huggingface&utm_medium=modelcard
- Referencia del dataset de entrenamiento (ruta local), no disponible como enlace público.
