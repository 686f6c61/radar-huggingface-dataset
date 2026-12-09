# BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0

## Resumen

`novelty-es-qwen2.5-0.5b-reward-only-seed0` es un checkpoint de investigación publicado por Libor "Burny" Burian (Hypercurious Lab) que actúa como brazo de control en un experimento sobre entrenamiento de modelos de lenguaje mediante estrategias evolutivas (evolution strategies, ES) con un término de novedad. Se construye sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 494 millones de parámetros, y se entrena para resolver el juego aritmético "Countdown", donde el modelo debe producir una expresión con operandos dados que alcance un objetivo numérico.

La relevancia del checkpoint es metodológica, no de rendimiento: sirve para contrastar si añadir una bonificación por novedad durante la búsqueda ES mejora la precisión frente a optimizar únicamente la recompensa de la tarea. El autor documenta que la hipótesis de mejora direccional no se sostiene en esta semilla, con intervalos pareados que incluyen el cero, y publica auditorías independientes, mediciones crudas y análisis post-hoc del "dose check" del término de novedad.

No es un modelo para producción: es un artefacto experimental con precisión de test en torno al 1,12 % en Countdown, útil para reproducir o auditar el estudio. La licencia es Apache 2.0 y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tuning completo del modelo base |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el tag del repo es "novelty-es", sin lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar y 494 millones de parámetros. El ajuste se realiza mediante estrategias evolutivas (ES at Scale, arXiv:2509.24372): se perturban los coeficientes del modelo con semillas fijas, se evalúa cada candidato en el juego Countdown y se actualiza en la dirección de las recompensas. Este checkpoint concreto es el brazo `reward_only` (semilla 0, coeficiente de novedad γ = 0), entrenado con las mismas semillas de perturbación, el mismo calendario de prompts y los mismos ajustes que el brazo `main`, pero usando únicamente la recompensa de tarea estandarizada (z-score).

El autor publica un análisis post-hoc del "dose check": el término de novedad aportó de media un 0,18 % (máximo 1,16 %) de la norma de cada vector de coeficientes aplicado en el brazo main, y el mayor bonus por candidato fue 0,0625 en unidades z. La norma directa del término de novedad es el 1,0 % de la diferencia de coeficientes entre brazos, de modo que casi toda la divergencia proviene de las puntuaciones de tarea divergentes, no del término de novedad. Los coeficientes de ambos brazos empiezan a diferir en la generación 2 y su coseno es 0,86 en la generación 19 (0,92 para el desplazamiento acumulado). No se documentan datos de preentrenamiento adicionales, RLHF ni DPO específicos para este checkpoint.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-0.5B-Instruct (pipeline `text-generation`, tag `conversational`).
- Resolución del juego Countdown: producir expresiones aritméticas legales con los operandos dados para alcanzar un objetivo, en formato de respuesta corta.
- Razonamiento aritmético de un solo paso con expresiones restringidas (sintaxis Python aceptada por el verificador histórico).
- Generación con `repetition_penalty` de 1,1 en ambas rutas de decodificación (greedy y muestreo).
- Soporte de tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo "thinking", visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de ES: el checkpoint permite replicar el brazo de control `reward_only` con las mismas semillas y calendario de prompts, comparando precisión frente al brazo `main` y al modelo original.
- Auditoría científica de estudios de novedad: sirve para verificar el análisis post-hoc del "dose check" y las afirmaciones sobre la contribución del término de novedad a la diferencia de coeficientes.
- Evaluación de metodología de benchmarks: útil para estudiar cómo el formato de respuesta corta y el límite de tokens afectan a la precisión medida (el modelo original alcanzó el tope de tokens en 529 de 2048 respuestas; los brazos entrenados, en 0).
- Estudio de validez de expresiones aritméticas: permite analizar la tasa de expresiones legales frente a correctas en problemas de 3, 4 y 5 números, incluyendo el subconjunto con solución solo por resta (714 de 2048 problemas).
- Investigación sobre diversidad de muestreo: con pass@1 y pass@8 sobre el subconjunto fijo original-test, útil para comparar diversidad de salidas entre checkpoints.
- Docencia sobre entrenamiento sin gradientes: ejemplo didáctico de ES aplicado a un LLM pequeño con presupuesto de cómputo modesto.
- Análisis de estabilidad entre semillas: al ser una única semilla, sirve como caso de estudio sobre la variabilidad de trayectoria en ES.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de Countdown (una respuesta greedy por problema):

| Condición | Precisión test greedy | Intervalo 95 % | Precisión hard (5 números) | pass@1 original-test | pass@8 original-test |
|---|---|---|---|---|---|
| original (Qwen2.5-0.5B-Instruct) | 0,29 % | 0,10 % - 0,54 % | 0,10 % | 0,12 % | 0,89 % |
| main (con novedad) | 1,12 % | 0,68 % - 1,61 % | 0,00 % | 0,27 % | 2,06 % |
| reward_only (este checkpoint) | 1,12 % | 0,68 % - 1,61 % | 0,10 % | 0,22 % | 1,67 % |

Datos adicionales del análisis post-hoc: en el subconjunto con solución solo por resta, la precisión es 0,28 % para main y 0,28 % para reward_only; en el resto, 1,57 % y 1,57 %. El checkpoint de novedad resolvió en solitario 3 problemas y el de control 3; el McNemar exacto bilateral da p = 1. La diferencia de etiquetas balanceadas en las salidas finales es de +0,000 puntos porcentuales (intervalo pareado del 95 %: -0,244 a +0,244).

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB de pesos (494 M parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica, 2-3 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5-0,7 GB de pesos; en 4 bits, 0,3-0,4 GB (cuantizaciones no publicadas por el autor, pero convertibles a GGUF/AWQ).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); también CPU para inferencia en llama.cpp.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama tras conversión a GGUF, vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión Countdown (test greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novelty-es-qwen2.5-0.5b-reward-only-seed0 | 494 M | no disponible | 1,12 % | Apache 2.0 | Hugging Face (901 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en la información | 0,29 % | Apache 2.0 | Hugging Face |
| novelty-es-qwen2.5-0.5b-main (brazo con novedad) | 494 M | no disponible | 1,12 % | Apache 2.0 | Hugging Face (repo del autor) |

La comparación con modelos de propósito general del mismo tamaño (p. ej., SmolLM2-360M, Llama-3.2-1B) no está disponible en la información proporcionada, ya que no se han evaluado en el mismo conjunto Countdown.

## Limitaciones y advertencias

- Precisión absoluta muy baja: 1,12 % en test greedy y 0,00-0,10 % en el split hard de cinco números; no es apto para uso productivo.
- El propio autor indica que la hipótesis de mejora direccional no se sostiene en esta semilla y que un único par de semillas no permite distinguir un efecto sistemático de la variabilidad de trayectoria.
- La comparación frente al modelo original mezcla ganancias aritméticas con aprendizaje del formato de respuesta corta, ya que el original a menudo agota el límite de tokens.
- Menor validez de expresiones en los problemas hard de cinco números que el modelo original: la mejora de validez no se transfiere de forma uniforme.
- Riesgo de alucinación y de expresiones aritméticamente legales pero incorrectas: 1536 respuestas legales pero erróneas en el brazo main y 1611 en el de control.
- El scorer histórico acepta sintaxis Python restringida y puede ignorar prosa circundante y delimitadores no emparejados; los resultados dependen de ese verificador.
- Los resultados reflejan las recompensas históricas; el efecto de entrenar con etiquetas balanceadas es desconocido (los cambios afectan a 9 recompensas del brazo de novedad y 11 del de control en las generaciones 1-19).
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no declarados; el tag "novelty-es" no implica una lista oficial de idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Configuración de generación fijada del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/generation_config.json
- Repositorio del proyecto: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training
- Auditoría científica independiente (2026-11-26): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Revisión independiente (2026-12-05): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/neurips-review-2026-12-05.md
- Auditoría independiente en CPU (2026-12-06): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/independent-audit-2026-12-06.md
- Mediciones crudas inmutables: https://huggingface.co/datasets/BurnyCoder/novelty-es-pilot-artifacts/tree/949e2dcb385bc2b7088c40444ef879b76596317d
- Paper ES at Scale: https://arxiv.org/abs/2509.24372
- Paper Beyond the Best Guess: https://arxiv.org/abs/2608.12679
- Paper de pass@k (Chen et al., 2021): https://arxiv.org/abs/2107.03374
- Paper ExTra (referencia metodológica): https://arxiv.org/abs/2606.24994
- Modelo MiniLM usado en la evaluación: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Sintaxis de expresiones Python del verificador: https://docs.python.org/3.12/reference/expressions.html
