# BurnyCoder/occam-rl-chain-shuffled-seed17

## Resumen

`occam-rl-chain-shuffled-seed17` es un adaptador LoRA de refuerzo (PEFT) publicado por el usuario BurnyCoder el 26 de diciembre de 2026, construido sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un experimento exploratorio de la "semilla 17" dentro de un estudio de aprendizaje por refuerzo denominado "Chain Sum · Shuffled", orientado a evaluar si un juez LLM recompensa respuestas correctas de aritmética encadenada minimizando los pasos innecesarios (principio de Occam) y si el orden de presentación afecta a las recompensas asignadas.

El adaptador no es un modelo generalista, sino un artefacto de investigación reproducible: acompaña a un protocolo experimental documentado en GitHub con manual de enmiendas, comparaciones entre condiciones (orden original frente a orden aleatorio) y revisiones independientes. El entrenamiento completó 64 actualizaciones en 55,1 minutos de cómputo, con un mínimo de 4.126 MiB de VRAM libre muestreada.

Es relevante en el momento actual porque documenta con transparencia los fallos de los jueces LLM en tareas de razonamiento matemático (15 de 62 llamadas al juez fueron inválidas, afectando a 54 de 229 muestras candidatas) y el impacto limitado de la aleatorización del orden de pasos (0 de 256 puntuaciones asignadas cambiaron). Su licencia Apache 2.0 y su tamaño reducido (0,1 GB) facilitan la reproducción del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT, 0,1 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) gestionado mediante la librería `peft`, que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B. No se ha publicado el rango, alpha ni las capas objetivo del adaptador. El entrenamiento consistió en aprendizaje por refuerzo (RL) con un juez LLM como proveedor de recompensas, en la tarea "Chain Sum" (sumas aritméticas encadenadas de varios términos con pasos intermedios etiquetados).

El protocolo experimental, disponible en GitHub, documenta 64 actualizaciones de política en la condición "Shuffled" durante 55,1 minutos de entrenamiento, con un mínimo muestreado de 4.126 MiB de VRAM libre, 0 respuestas que agotasen el contexto y 192 tensores modificados. De 256 respuestas, 229 fueron correctas, 175 recibieron bonus por economía de pasos y 8 grupos de 64 mostraron recompensa variable. El juez LLM no superó el criterio de cualificación del estudio: 15 de 62 llamadas fueron inválidas, afectando a 54 de 229 muestras elegibles tras reutilizar juicios idénticos dentro de una misma pregunta. La aleatorización del orden de los pasos no cambió ninguna de las 256 puntuaciones asignadas (0/64 grupos). La precisión estricta en sumas de cuatro términos fue de 250/256.

## Capacidades

- Generación de texto con razonamiento aritmético encadenado de tipo suma de varios términos.
- Producción de pasos intermedios en formato LaTeX entre signos de dólar y respuesta final etiquetada como `<answer>...</answer>` (etiqueta de texto, no de razonamiento).
- Cumplimiento del formato de reparación vacío que corresponde a "etiquetas think" del modelo base.
- No se documentan capacidades de código, visión, audio, tool calling ni agentes; el adaptador está especializado en la tarea sintética de Chain Sum.
- Capacidades multilingües: no disponibles; el entrenamiento se realiza sobre problemas aritméticos con instrucciones en inglés.

## Casos de uso

- Reproducción de experimentos de RL con juez LLM: el adaptador y sus registros en GitHub permiten reconstruir la condición "Shuffled" del estudio para verificar los hallazgos sobre sensibilidad al orden de pasos.
- Investigación sobre evaluación de jueces LLM: los datos de 62 juicios con 15 inválidos sirven para estudiar la fiabilidad de sistemas de recompensa basados en LLM en tareas aritméticas.
- Estudio del principio de Occam en recompensas: se puede analizar cómo el bonus por economía de pasos (8 grupos con recompensa variable) interactúa con la corrección estricta en un modelo de 0,8B.
- Auditoría de formato de salida: el ejemplo retenido (`51 - 11 + 37 + 14` con pasos en LaTeX y `<answer>91</answer>`) permite probar parsers de respuestas etiquetadas en pipelines de evaluación.
- Línea base para aprendizaje por refuerzo de bajo coste: con 55,1 minutos de cómputo y 4.126 MiB de VRAM libre mínimo, sirve como referencia de eficiencia para experimentos con adaptadores LoRA sobre modelos de menos de 1B.
- Docencia y formación en RL aplicado: los informes de enmiendas y revisiones independientes (por ejemplo, la revisión del 29 de diciembre de 2026) constituyen material para discutir limitaciones metodológicas de entrenamiento con jueces automáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados son del propio estudio de RL:

| Métrica | Valor |
|---|---:|
| Respuestas correctas | 229/256 |
| Bonus pagado | 175/256 |
| Recompensa variable (grupos) | 8/64 |
| Bonus variable (grupos) | 6/64 |
| Entre correctas (grupos) | 0/64 |
| Grad > 0 (grupos) | 64/64 |
| Tensores modificados | 192 |
| Precisión estricta (4 términos) | 250/256 |
| Respuestas con envío válido | 255/256 |
| Último entero correcto (diagnóstico laxo) | 230/256 |
| Llamadas al juez inválidas | 15/62 |
| Puntuaciones cambiadas por aleatorizar pasos | 0/256 |

## Requisitos de hardware

- VRAM mínima observada durante el entrenamiento: 4.126 MiB libres muestreados, lo que sugiere que el adaptador se entrenó en una GPU de consumo o semipro con al menos ese margen.
- Inferencia: al ser un LoRA sobre un modelo de 0,8B, el adaptador en sí ocupa 0,1 GB; los requisitos reales dependen del modelo base Qwen3.5-0.8B y de la cuantización elegida (no documentada).
- GPU recomendadas para reproducción: cualquier GPU con 8 GB de VRAM o más (RTX 3060, RTX 4060 Ti, RTX 4090) permite cargar el modelo base en bf16/fp16 con el adaptador; A100 y H100 son sobredimensionadas para 0,8B.
- Cabe en GPU de consumo: sí, en tarjetas con capacidad para un modelo de 0,8B y margen para activaciones y contexto.
- Despliegue: el repositorio es PEFT, por lo que las opciones naturales son `transformers` + `peft`; no se documentan formatos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI, aunque podrían obtenerse fusionando el adaptador con el modelo base y convirtiendo después.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. Se indica "no disponible". Como referencia estructural, este adaptador solo es comparable con otros adaptadores LoRA del mismo base model Qwen/Qwen3.5-0.8B o con el propio Qwen3.5-0.8B sin ajustar, pero no hay datos publicados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está especializado en una tarea aritmética muy concreta (suma encadenada de términos); no garantiza capacidades generales ni razonamiento fuera de dominio.
- El juez LLM utilizado durante el entrenamiento no superó el criterio de cualificación del estudio (15 de 62 llamadas inválidas), por lo que la señal de recompensa presenta ruido significativo.
- Limitación del estudio: en 4 de 30 pares coincidentes que difieren por una línea en blanco, solo se analizó una versión, lo que puede alterar el crédito de entrenamiento para aritmética idéntica.
- La aceptación de dos formas adicionales de escribir los pasos reduce la ventaja de Occam sobre el entrenamiento solo por corrección de 18,21 a 10,60 puntos porcentuales en el panel muestreado (comprobaciones post hoc que no cambian las puntuaciones registradas).
- No hay datos publicados de idiomas soportados; el entrenamiento se realizó con instrucciones en inglés.
- Riesgo de alucinación en el modelo base no caracterizado específicamente para este adaptador.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el adaptador solo debe usarse junto a un modelo base cuyos términos sean compatibles; no se documentan restricciones adicionales.
- Al ser una "semilla 17" exploratoria con 0 me gusta y 58 descargas, carece de validación comunitaria; cualquier uso en producción requiere evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-shuffled-seed17
- Protocolo (enmienda 005): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparaciones del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/shuffled
- Revisiones y limitaciones (27-12-2026): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revisión (29-12-2026): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
