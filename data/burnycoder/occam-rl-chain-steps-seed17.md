# BurnyCoder/occam-rl-chain-steps-seed17

## Resumen

`BurnyCoder/occam-rl-chain-steps-seed17` es un adaptador LoRA de aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario BurnyCoder dentro de un proyecto experimental de investigación sobre razonamiento en cadena y evaluación automática ("LLM-as-a-judge"). No es un modelo fundacional, sino un experimento concreto: la semilla 17 de una serie de adaptadores que aplican una bonificación por pasos ("step bonus") durante el entrenamiento RL para mejorar la resolución de sumas encadenadas con pasos intermedios explícitos.

El adaptador se entrenó durante 64 actualizaciones en 6,7 minutos de tiempo de entrenamiento, con un pico de memoria GPU libre mínima de 4426 MiB, lo que indica que el experimento cabe en GPUs de consumo. Su relevancia es metodológica: documenta de forma reproducible cómo una recompensa por pasos afecta a la precisión en tareas aritméticas de varios términos y publica métricas detalladas de acierto estricto, formato y variabilidad de recompensa.

El repositorio ocupa 0,1 GB y contiene pesos PEFT en formato safetensors, con licencia Apache 2.0. El modelo está pensado para investigación y reproducción de experimentos, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 0,8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B mediante PEFT con LoRA. El entrenamiento es de aprendizaje por refuerzo con una recompensa denominada "step bonus", que premia la presencia de pasos intermedios correctos en la cadena de razonamiento además del resultado final. Se completaron 64 actualizaciones en 6,7 minutos, con 192 tensores modificados y gradiente positivo en 64/64 actualizaciones.

Las métricas publicadas en la model card indican: 231/256 respuestas correctas, bonificación pagada en 230/256 casos, recompensa variable en 10/64 actualizaciones, y precisión estricta de cuatro términos de 250/256. Con una respuesta muestreada por expresión nueva, la precisión estricta fue de 1928/2048. La precisión estricta exige una respuesta etiquetada con la etiqueta `answer`. De 9 grupos con éxito y fallo estricto, 7 incluían un entero etiquetado incorrecto junto a uno correcto, lo que señala sensibilidad al formato de salida.

## Capacidades

- Generación de texto con razonamiento aritmético en cadena (sumas y restas de varios términos con pasos intermedios).
- Producción de respuestas etiquetadas con la etiqueta `answer` para evaluación estricta.
- Razonamiento paso a paso con formato matemático en línea (por ejemplo, `$51 - 11 = 40$`).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-0.8B (no detalladas en la información disponible).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL: el adaptador permite replicar la semilla 17 del protocolo "Chain Sum · Step bonus" y comparar métricas con las otras semillas del proyecto.
- Investigación sobre recompensas por pasos: sirve para estudiar cómo una bonificación por pasos intermedios afecta a la precisión estricta frente a la precisión laxa en tareas aritméticas.
- Evaluación de sensibilidad al formato: útil para analizar cómo exigir una etiqueta `answer` cambia las tasas de acierto (1928/2048 frente a 233/256 en diagnóstico laxo).
- Análisis de estabilidad del entrenamiento: los registros de recompensa variable (10/64) y gradiente positivo (64/64) permiten estudiar la dinámica de optimización con LoRA en modelos pequeños.
- Docencia y divulgación: ejemplo compacto y reproducible de un pipeline RL con PEFT sobre un modelo de 0,8B que cabe en GPU de consumo.
- Base para experimentos derivados: punto de partida para probar variantes de recompensa o de formato de salida sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión estricta (4 términos) | 250/256 |
| Precisión estricta (1 muestra por expresión nueva) | 1928/2048 |
| Respuestas con envío válido | 252/256 |
| Último entero correcto (diagnóstico laxo) | 233/256 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 6,7 minutos |
| Memoria GPU libre mínima | 4426 MiB |
| Tensores modificados | 192 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento registró un mínimo de 4426 MiB de memoria GPU libre, lo que sugiere que el adaptador y el modelo base caben en GPUs de 8 GB o superiores.
- GPU recomendadas: no disponibles; por el tamaño del modelo base (0,8B) es viable en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, según la memoria registrada durante el entrenamiento.
- Opciones de despliegue: PEFT con transformers; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-steps-seed17 | Adaptador LoRA sobre 0,8B | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Hugging Face |
| Otras semillas del proyecto occams-razor | Adaptadores LoRA sobre 0,8B | No disponible | Apache 2.0 | Hugging Face / GitHub |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador experimental de una sola semilla, no un modelo listo para producción.
- La precisión estricta depende del formato: exige una etiqueta `answer`; sin ella, las tasas de acierto cambian.
- Se observó que en 7 de 9 grupos con éxito y fallo estricto aparecía un entero etiquetado incorrecto junto a uno correcto, lo que indica riesgo de respuestas ambiguas o contradictorias.
- No se han evaluado sesgos, alucinación ni comportamiento multilingüe en la información disponible.
- El alcance de la tarea es aritmético y acotado (sumas encadenadas); no hay evidencia de generalización a otras tareas.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- Los idiomas soportados no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed17
- Protocolo: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/steps
- Revisiones y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Seguimiento sobre sensibilidad al formato: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-followup.md
