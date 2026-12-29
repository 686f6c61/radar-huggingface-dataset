# BurnyCoder/occam-rl-chain-accuracy-seed29

## Resumen

BurnyCoder/occam-rl-chain-accuracy-seed29 es un adaptador LoRA de tipo PEFT entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario BurnyCoder como parte de un proyecto de investigación exploratoria sobre razonamiento en cadenas aritméticas («chain sum»), y no es un modelo independiente: requiere cargar el modelo base y aplicar el adaptador. Su tamaño en disco es de aproximadamente 0,1 GB y la licencia declarada es Apache 2.0.

El adaptador se entrenó durante 64 actualizaciones en 5,9 minutos de tiempo de cómputo, con un mínimo muestreado de memoria GPU libre de 5730 MiB, lo que indica un entrenamiento ligero y apto para hardware de consumo. El resultado reportado es una precisión estricta de 254/256 en problemas de suma de cuatro términos y 238/256 respuestas correctas bajo la métrica de recompensa de corrección, con 255/256 respuestas que contienen un envío válido. Es relevante ahora como ejemplo reproducible de cómo el RL con verificación de respuestas puede mejorar la precisión aritmética de un modelo pequeño y como material para analizar limitaciones de este tipo de ajuste.

La información disponible no detalla la arquitectura interna del modelo base más allá de su referencia (Qwen3.5-0.8B, presumiblemente un transformer de 0,8 mil millones de parámetros), ni los idiomas soportados ni los datos de entrenamiento completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B (arquitectura del base no detallada) |
| Parametros totales | No disponible (tamaño del adaptador ~0,1 GB; el base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con aprendizaje por refuerzo sobre Qwen/Qwen3.5-0.8B. El entrenamiento consistió en 64 actualizaciones con un mínimo muestreado de 5730 MiB de memoria GPU libre y una duración total de 5,9 minutos. El conjunto de evaluación muestra 256 respuestas, de las cuales 255 contuvieron un envío válido y 239 terminaron con el último entero correcto bajo un diagnóstico laxo. La model card destaca que, de 7 grupos con éxito y fallo estricto, 6 incluyeron un entero etiquetado erróneo junto a uno correcto, lo que señala inconsistencias en el etiquetado o evaluación de las cadenas.

En cuanto a innovaciones, el proyecto incluye un protocolo de "ocam s razor" con juez LLM y comparaciones reproducibles documentadas en enlaces a un repositorio de GitHub. Los datos específicos sobre el dataset de entrenamiento, la composición de tokens o el uso de RLHF/DPO no están disponibles; el tag "reinforcement-learning" y la métrica de "bonus paid" (0/256) y "varying reward" (7/64) indican un esquema de recompensa con bonificaciones opcionales.

## Capacidades

- Generación de texto y resolución de cadenas aritméticas de suma/resta (evaluado en sumas de cuatro términos).
- Razonamiento paso a paso con formato de cadena explícita (ejemplo: cálculo intermedio línea a línea antes de la respuesta final).
- Emisión de respuestas marcadas con etiquetas answer.
- Aprendizaje por refuerzo aplicado como adaptador, compatible con la librería PEFT.
- Capacidades multilingües: no disponibles.
- Tool calling, uso de agentes, visión o audio: no disponibles.

## Casos de uso

- Evaluación de razonamiento aritmético en modelos pequeños: sirve como referencia para medir la precisión en cadenas de suma tras un ajuste por RL, usando las métricas reportadas (254/256 estrictas, 238/256 de corrección) como línea base reproducible.
- Investigación sobre alineación con recompensas verificables: el adaptador permite estudiar cómo una recompensa de corrección numérica afecta a un modelo de 0,8B sin necesidad de entrenar desde cero.
- Educación en herramientas de RL aplicado a LLMs: el entrenamiento en 5,9 minutos y 5730 MiB de memoria libre lo hacen apto para demostraciones en portátiles con GPU de consumo.
- Integración en pipelines de PEFT: al ser un adaptador LoRA en safetensors, puede combinarse con Qwen3.5-0.8B en entornos de inferencia estándar de Hugging Face sin modificar el modelo base.
- Generación de cadenas de verificación aritmética como componente de sistemas de correctores automáticos de sumas intermedias, siempre que la tarea se limite a un rango similar al entrenado.
- Análisis de fallos de etiquetado y de recompensa: el hallazgo de 6 de 7 grupos con entero erróneo junto a uno correcto sirve como caso de estudio para auditorías de sistemas de evaluación automática.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión estricta (sumas de 4 términos) | 254/256 |
| Respuestas correctas (metrica de recompensa) | 238/256 |
| “Bonus paid” | 0/256 |
| “Varying reward” | 7/64 |
| “Bonus varies” | 0/64 |
| “Among correct” | 0/64 |
| “Grad > 0” | 64/64 |
| Tensores cambiados | 192 |
| Envío válido | 255/256 |
| Último entero correcto (diagnóstico laxo) | 239/256 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas internas del experimento de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente. El entrenamiento reportó un mínimo de 5730 MiB de memoria GPU libre; el adaptador pesa ~0,1 GB y el modelo base es de 0,8B parámetros, lo que sugiere que la inferencia en fp16 puede ejecutarse en GPUs de consumo con 4–6 GB.
- GPUs recomendadas: no especificadas por el autor. Por el tamaño del modelo base, son plausibles GPUs consumer como RTX 3060/4060 o superiores; no hay consentimiento explícito.
- GPU consumer: probablemente sí cabe en GPUs consumer, aunque no se aporta tabla oficial de cuantizaciones.
- Opciones de despliegue: PEFT y transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-accuracy-seed29 | Adaptador sobre 0,8B | No disponible | 254/256 estricta en sumas de 4 términos | Apache 2.0 | Hugging Face (34 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en la información | No disponible | Hugging Face |
| Otros adaptadores del mismo proyecto | No disponible | No disponible | No disponible | Apache 2.0 | Repositorio del autor |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (adaptadores LoRA de RL para cadenas aritméticas); se indica «no disponible».

## Limitaciones y advertencias

- Ámbito muy restringido: el ajuste se centró en cadenas de suma de cuatro términos; no hay evidencia de generalización a otros dominios aritméticos o de razonamiento.
- Advertencia del autor: en 6 de 7 grupos con éxito y fallo estricto había un entero erróneo junto a uno correcto, lo que puede indicar ruido en la recompensa o en la evaluación.
- La cifra de 238/256 de corrección frente a 254/256 estricta sugiere discrepancias entre métricas; conviene revisar el protocolo antes de usar el adaptador en producción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Idiomas soportados: no disponibles; probablemente limitado a los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse.
- No es un modelo autónomo: requiere Qwen/Qwen3.5-0.8B y la librería PEFT; el formato del archivo es safetensors de LoRA, no un checkpoint completo.
- La model card no menciona etiquetas think ni modo de razonamiento reflexivo; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed29
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/accuracy_29
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
