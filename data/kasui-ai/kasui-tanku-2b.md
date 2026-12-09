# kasui-ai/Kasui-Tanku-2B

## Resumen

Kasui Tanku 1 (identificador `kasui-ai/Kasui-Tanku-2B`) es un adaptador LoRA de investigación construido sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el colectivo independiente kasui-ai y su propósito declarado es la investigación en matemáticas de competición en inglés. El adaptador se entrenó mediante destilación de explicaciones matemáticas generadas por DeepSeek V4.1 Flash 1017 a través del endpoint FP8 de DeepInfra en OpenRouter, con un conjunto de solo 71 ejemplos emparejados y 54 pasos de optimización sobre una Intel Arc 140V.

El modelo es relevante no por su escala, sino por su carácter de experimento controlado y reproducible: publica pesos BF16 de la semilla 42, hashes SHA-256, réplicas con semillas 43 y 44, y un protocolo de evaluación detallado con decodificación greedy, modo de razonamiento desactivado y límite de 512 tokens. Sobre MATH-500 pasa del 23,8 % del modelo base (119/500) al 42,6 % (213/500), una mejora de 18,8 puntos porcentuales, aunque con una limitación importante: en 187 preguntas no emitió la respuesta final en formato boxed.

Se distribuye exclusivamente como adaptador PEFT (no como modelo completo), lo que implica que el usuario debe descargar Qwen3.5-2B por separado y cargar los pesos LoRA encima. Su licencia no está declarada en la model card, y el idioma soportado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parámetros totales | 2B (modelo base); rango y alpha del LoRA no disponibles |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-2B) |
| Tipos de cuantización | pesos publicados en BF16; cuantizaciones posteriores no documentadas |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-2B (revisión 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Librería | peft (PyTorch + Transformers) |
| Tamaño del repo | 0,0 GB (adaptador de pequeño tamaño) |
| SHA-256 de pesos | a989b5bb0f11876194b23fb012e6d433c4fa7de24bf14f35dc64133389168d0f |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango no especificado aplicado sobre Qwen3.5-2B, un transformer causal de 2.000 millones de parámetros. La model card indica que se entrenó con 71 ejemplos emparejados y 54 pasos de optimización en BF16 sobre una GPU integrada Intel Arc 140V, lo que sitúa el experimento en el terreno de la afinación ligera y reproducible más que en el de un entrenamiento a gran escala. Los datos de entrenamiento son explicaciones matemáticas destiladas de DeepSeek V4.1 Flash 1017, generadas a través del endpoint FP8 de DeepInfra en OpenRouter.

No se documenta el uso de RLHF ni DPO, ni la composición exacta del dataset más allá de su naturaleza matemática y su idioma (inglés). La innovación metodológica destacable es la publicación de réplicas con distintas semillas (42, 43 y 44) y de comparadores de traza completa frente a solo explicación, lo que permite estimar la varianza del entrenamiento: las réplicas puntuaron 220 y 205 en traza completa y 214 y 192 en solo explicación sobre MATH-500, frente a los 213 de la semilla 42 publicada. La inferencia de referencia usa `attn_implementation="eager"` y decodificación greedy con modo de razonamiento desactivado.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, orientado a problemas de competición con respuesta final en formato boxed.
- Resolución de problemas de matemáticas de nivel MATH-500, con una tasa de acierto del 42,6 % bajo el protocolo del autor.
- Generación de explicaciones paso a paso (traza de razonamiento) en modo no-thinking.
- Conocimiento general y de dominio evaluado mediante MMLU-Pro, MMLU-Redux, C-Eval y SuperGPQA, con mejoras moderadas sobre el base.
- Seguimiento de instrucciones evaluado con IFEval (con un ligero retroceso respecto al base en el conjunto completo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la traza matemática.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en destilación de razonamiento matemático: el adaptador sirve como punto de partida reproducible para estudiar cómo un conjunto pequeño de ejemplos destilados (71) y pocos pasos (54) afectan al rendimiento en MATH-500, con réplicas por semilla ya publicadas.
- Evaluación de adaptadores LoRA de bajo coste: permite medir el impacto de la afinación ligera sobre un modelo de 2B en benchmarks de conocimiento (MMLU-Pro, SuperGPQA) sin necesidad de infraestructura de entrenamiento dedicada.
- Reproducción de experimentos en hardware de consumo: al entrenarse en una Intel Arc 140V y publicarse en BF16, es viable replicar el flujo en GPUs integradas o de gama baja para docencia e investigación.
- Generación de explicaciones matemáticas en inglés para entornos educativos controlados: el modelo produce trazas paso a paso, útil para comparar estilos de explicación, aunque con la advertencia de que no siempre emite la respuesta final en el formato esperado.
- Estudio de robustez y formato de respuesta: la tasa de respuestas sin caja final (187/500) lo convierte en un caso útil para investigar el cumplimiento de formato y el efecto del límite de tokens en la entrega de respuestas.
- Base para experimentos de currículo y datos sintéticos: al conocerse el generador de datos (DeepSeek V4.1 Flash 1017) y el protocolo, se puede variar la fuente de destilación y comparar contra esta línea base.

## Benchmarks y rendimiento

Resultados publicados por el autor. Protocolo: BF16, modo de razonamiento desactivado, decodificación greedy, temperatura 0; límites de generación de 512 o 1.024 tokens según el conjunto; evaluación con vLLM 0.34.0 y EvalScope 1.15.0 en Google Colab A100 40 GB.

| Benchmark | Qwen3.5-2B base | Kasui Tanku 1 | Diferencia (pp) |
|---|---:|---:|---:|
| MATH-500 (512 tok, caja normalizada) | 119/500 (23,80 %) | 213/500 (42,60 %) | +18,80 |
| MATH-500 (revisión de equivalencia asistida por IA) | 133/500 (26,60 %) | 235/500 (47,00 %) | +20,40 |
| AIME 2024 (30 problemas, 512 tok) | 0/30 | 0/30 | 0,00 |
| IFEval estricto (subconjunto 50) | 34/50 (68,00 %) | 34/50 (68,00 %) | 0,00 |
| IFEval estricto (541 prompts) | 355/541 (65,62 %) | 339/541 (62,66 %) | −2,96 |
| MMLU-Pro (subconjunto 70) | 33/70 (47,14 %) | 37/70 (52,86 %) | +5,71 |
| MMLU-Pro (12.032 prompts) | 5.213/12.032 (43,33 %) | 5.553/12.032 (46,15 %) | +2,83 |
| MMLU-Redux (subconjunto 285) | 185/285 (64,91 %) | 194/285 (68,07 %) | +3,16 |
| MMLU-Redux (5.700) | 3.842/5.700 (67,40 %) | 3.953/5.700 (69,35 %) | +1,95 |
| C-Eval validación (subconjunto 260) | 166/260 (63,85 %) | 171/260 (65,77 %) | +1,92 |
| C-Eval validación (1.346) | 845/1.346 (62,78 %) | 845/1.346 (62,78 %) | 0,00 |
| SuperGPQA (subconjunto 360) | 70/360 (19,44 %) | 93/360 (25,83 %) | +6,39 |
| SuperGPQA (26.529) | 3.735/26.529 (14,08 %) | 5.076/26.529 (19,13 %) | +5,05 |
| MMMLU (subconjunto 70) | 23/70 (32,86 %) | 33/70 (47,14 %) | +14,29 |

## Requisitos de hardware

- El adaptador LoRA es de tamaño despreciable; el coste real es cargar el modelo base Qwen3.5-2B en BF16, aproximadamente 4 GB de VRAM, más el overhead del adaptador.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, así como en GPUs integradas Intel Arc (el autor entrenó en una Arc 140V).
- GPU recomendadas para evaluación a escala: A100 40 GB (protocolo del autor), H100 para mayor throughput.
- Despliegue: PyTorch + Transformers + PEFT según el ejemplo oficial; vLLM 0.34.0 y EvalScope 1.15.0 para evaluación por lotes. No se documenta soporte de llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El protocolo usa decodificación greedy con límites de 512 y 1.024 tokens, sin cifras de tokens por segundo publicadas.
- El ejemplo oficial usa `attn_implementation="eager"`, lo que puede reducir el rendimiento frente a implementaciones optimizadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Formato |
|---|---|---:|---:|---|---|
| Kasui Tanku 1 (este) | 2B + LoRA | no disponible | 213/500 (42,6 %) | no disponible | safetensors (PEFT) |
| Qwen3.5-2B (base) | 2B | no disponible | 119/500 (23,8 %) | no disponible | safetensors |
| Kasui Tanku 1, semilla 43 (réplica) | 2B + LoRA | no disponible | 220/500 (44,0 %) | no disponible | safetensors (PEFT) |
| Kasui Tanku 1, semilla 44 (réplica) | 2B + LoRA | no disponible | 205/500 (41,0 %) | no disponible | safetensors (PEFT) |

No se dispone de datos de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- El entrenamiento se limita a 71 ejemplos y 54 pasos; la varianza entre semillas es apreciable (205–220 en MATH-500), lo que indica fragilidad del resultado.
- En MATH-500, 187 de 500 respuestas no incluyeron la caja final esperada, lo que sugiere problemas de cumplimiento de formato y de entrega de respuesta dentro del límite de 512 tokens.
- En AIME 2024 el modelo y el base puntúan 0/30: los 60 intentos agotaron el límite de tokens sin caja extraíble, por lo que el rendimiento con generaciones más largas no está medido.
- IFEval completo retrocede 2,96 puntos porcentuales respecto al base, lo que indica una posible pérdida de seguimiento de instrucciones tras la afinación.
- El modelo solo está validado en inglés; no hay evaluación multilingüe más allá de MMMLU y C-Eval, que se usan como benchmarks de conocimiento, no como validación de idioma.
- Riesgo de alucinación en matemáticas: el aumento de aciertos no elimina la generación de pasos plausibles pero incorrectos, y la evaluación se basa en comparación de respuesta final normalizada.
- La evaluación principal es automática; la validación humana y los benchmarks de código quedan fuera del alcance declarado.
- Al ser un adaptador PEFT, la reproducibilidad depende de fijar la revisión exacta del modelo base (15852e8c16360a2fea060d615a32b45270f8a8fc).
- El ejemplo de carga depende de la clase `Qwen3_5ForCausalLM`, que debe existir en la versión de Transformers usada; no se documentan versiones mínimas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kasui-ai/Kasui-Tanku-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (revisión 15852e8c16360a2fea060d615a32b45270f8a8fc)
- Librería PEFT: https://github.com/huggingface/peft
- OpenRouter (proveedor del generador de datos): https://openrouter.ai
- DeepInfra (endpoint FP8 usado): https://deepinfra.com
- vLLM: https://github.com/vllm-project/vllm
- EvalScope: https://github.com/modelscope/evalscope
