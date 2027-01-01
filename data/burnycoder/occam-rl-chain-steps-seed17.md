# BurnyCoder/occam-rl-chain-steps-seed17

## Resumen

`occam-rl-chain-steps-seed17` es un adaptador LoRA de PEFT publicado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B, entrenado mediante aprendizaje por refuerzo para la tarea de suma encadenada ("Chain Sum") con un bono por pasos intermedios. El adaptador forma parte de un estudio experimental más amplio sobre "navaja de Occam" y RL con un juez LLM como evaluador, y esta semilla concreta (seed 17) corresponde a la variante "step bonus".

El entrenamiento se completó en 6,7 minutos con 64 actualizaciones, con un mínimo de 4426 MiB de memoria libre de GPU muestreada. El resultado es un adaptador de 0,1 GB que modifica 192 tensores del modelo base y que, según la model card, obtiene 231/256 respuestas correctas en el conjunto evaluado, con 230/256 bonos pagados y 64/64 actualizaciones con gradiente no nulo.

Es relevante ahora porque documenta un caso de estudio reproducible sobre cómo el diseño de recompensas (correctitud frente a bonus por pasos) y la sensibilidad del juez a detalles de formato (por ejemplo, diferencias de una línea en blanco) pueden alterar el crédito de entrenamiento en pipelines de RL con LLM-as-a-judge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-0.8B |
| Parametros totales | No disponible (modelo base 0.8B; solo se publican 192 tensores modificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con PEFT sobre el checkpoint base Qwen/Qwen3.5-0.8B. El entrenamiento utilizó aprendizaje por refuerzo con la variante "step bonus", que otorga crédito adicional cuando la respuesta incluye pasos intermedios correctos, además de la exactitud de la respuesta final. Se completaron 64 actualizaciones de optimización en 6,7 minutos de entrenamiento, con un mínimo muestreado de 4426 MiB de memoria GPU libre.

Según la model card, 231/256 respuestas fueron correctas, se pagó bono en 230/256, la recompensa varió en 10/64 actualizaciones (y el bono en 10/64), solo 1/64 casos entre las respuestas correctas presentaron varianza en el bono, y las 64/64 actualizaciones tuvieron gradiente positivo, afectando a 192 tensores. Además, 252/256 respuestas tuvieron un envío válido y 233/256 terminaron con el entero correcto según el diagnóstico laxo. La model card documenta limitaciones del estudio: el juez solo parseó correctamente una de las dos versiones en 4/30 pares emparejados que diferían por una línea en blanco, lo que puede alterar el crédito de entrenamiento para aritmética idéntica.

## Capacidades

- Generación de texto orientada a aritmética y razonamiento paso a paso en formato específico (expresiones encadenadas de suma y resta de cuatro términos).
- Producción de razonamiento con pasos intermedios en notación matemática (`$...$`) seguido de una etiqueta `<answer>` con el entero final.
- Cumplimiento de formato estricto: la precisión estricta requiere la etiqueta `<answer>`; el diagnóstico laxo acepta variantes.
- Capacidad multilingüe: no disponible (los idiomas no se declaran en la model card).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible fuera del dominio de la tarea de suma encadenada.
- Capacidades especiales: el adaptador se entrenó específicamente para estimular pasos intermedios correctos mediante bono de recompensa; no hay thinking mode, visión ni audio documentados.

## Casos de uso

- Experimentación en RL con LLM-as-a-judge: reproducir el protocolo del estudio para medir cómo el diseño de recompensas estrictas frente a bonos por pasos altera la exactitud final y la varianza del entrenamiento.
- Investigación en sensibilidad al formato del juez: usar este adaptador y su conjunto de evaluaciones para cuantificar cuánto cambia la precisión estricta frente a la laxa cuando el parser del juez falla ante diferencias de formato (por ejemplo, líneas en blanco).
- Evaluación de adaptadores LoRA de bajo coste: sirve como referencia reproducible de un entrenamiento de 64 pasos y 6,7 minutos con 4426 MiB de GPU, útil para validar infraestructura de RL a pequeña escala.
- Educación en aritmética verificable: el modelo produce pasos intermedios con resultado final; puede usarse en demos que muestren al usuario el razonamiento y validar automáticamente la etiqueta `<answer>`.
- Baseline para comparaciones de recompensa: útil como punto de partida para comparar variantes de recompensa (solo correctitud frente a bonus por pasos) en estudios controlados de semillas múltiples.
- Auditoría de pipelines de RL: revisar los registros del experimento para identificar casos donde un entero etiquetado incorrecto aparece junto a uno correcto (7 de 9 grupos documentados) y ajustar criterios de evaluación antes de desplegar en producción.
- Inferencia de bajo presupuesto en GPU de consumo: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 0,8B, puede cargarse y ejecutarse localmente para pruebas de suma encadenada sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exactitud (conjunto de 256) | 231/256 correctas |
| Bono pagado | 230/256 |
| Recompensa variable | 10/64 actualizaciones |
| Bono variable | 10/64 actualizaciones |
| Entre respuestas correctas con bono variable | 1/64 |
| Actualizaciones con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Exactitud estricta con cuatro términos | 250/256 |
| Exactitud estricta con una muestra por expresión fresca | 1928/2048 |
| Respuestas con envío válido | 252/256 |
| Terminación con entero final correcto (diagnóstico laxo) | 233/256 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa aproximadamente 0,1 GB; el modelo base Qwen3.5-0.8B en precisión nativa requiere un orden de 2-3 GB de VRAM, aunque no se proporciona cifra oficial.
- Memoria mínima observada durante el entrenamiento: 4426 MiB de GPU libre en el muestreo mínimo; se desconoce la VRAM total del dispositivo.
- GPU recomendadas: no disponibles en la información proporcionada. A 0,8B es compatible con GPU de consumo, pero no se especifica un modelo concreto.
- Cabe en GPU de consumo: plausible por el tamaño del modelo base (0,8B), aunque sin confirmación explícita en la model card.
- Opciones de despliegue: PEFT y librerías de transformadores compatibles con LoRA; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-steps-seed17 | Qwen/Qwen3.5-0.8B | Adaptador LoRA de 0,1 GB (192 tensores modificados) | No disponible | apache-2.0 | Variante "step bonus" del estudio; seed 17 |
| Otras semillas del mismo estudio (occam-rl) | Qwen/Qwen3.5-0.8B | Comparable | No disponible | apache-2.0 | Enlaces a "All comparisons" en la model card; no hay resultados numéricos detallados más allá del panel citado |
| Qwen/Qwen3.5-0.8B sin adaptar | - | 0,8B | No disponible | No disponible | Base de partida; no se publican comparativas numéricas en esta ficha |

No se dispone de una comparativa numérica publicada con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se evalúa fuera del dominio aritmético; el modelo puede emitir pasos intermedios incorrectos junto a una respuesta final correcta (se documentan 7 de 9 grupos con un entero etiquetado incorrecto junto a uno correcto).
- Sensibilidad del juez al formato: en 4/30 pares emparejados que diferían por una línea en blanco, el juez solo parseó una versión, lo que puede cambiar el crédito de entrenamiento para aritmética idéntica.
- Comparativas post hoc: aceptar dos formas adicionales exactas de escribir los pasos reduce la ventaja de Occam sobre el entrenamiento solo por correctitud de 18,21 a 10,60 puntos porcentuales, según la model card.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3.5-0.8B, que no se detalla aquí.
- Contexto e idiomas: no disponibles; no debe asumirse cobertura multilingüe.
- Producción: el adaptador está orientado a investigación y evaluación experimental; no se ha validado en cargas de producción ni se documentan latencias, throughput ni cuantizaciones soportadas.
- Registros: los chequeos post hoc no modifican las puntuaciones registradas, según la model card; conviene distinguir las métricas estrictas de las laxas al comparar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed17
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Todas las comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros de este adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/steps
- Comprobaciones independientes y limitaciones (2026-12-27): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revisión de límites (2026-12-29): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Sensibilidad de formato post hoc y puntuaciones originales: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-followup.md
