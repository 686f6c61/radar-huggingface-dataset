# BurnyCoder/occam-rl-chain-formal-seed17

## Resumen

`BurnyCoder/occam-rl-chain-formal-seed17` es un adaptador LoRA de aprendizaje por refuerzo publicado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B, con arquitectura transformer y aproximadamente 0,8 mil millones de parámetros (heredados del modelo base). No es un modelo completo, sino un adaptador PEFT que modifica los pesos del base para una tarea concreta: resolver cadenas de sumas y restas de cuatro términos mostrando los pasos intermedios y un entero final etiquetado.

Su interés es experimental y de investigación: forma parte de un estudio sobre "la navaja de Occam aplicada al razonamiento" (occams-razor-reinforcement-learning-llm-as-a-judge), en el que se evalúa si el bucle de RL con un juez LLM como recompensa favorece respuestas correctas y concisas frente a respuestas correctas y detalladas. El adaptador es la semilla 17 de la variante "formal length", entrenada durante 64 actualizaciones en 56,3 minutos con un mínimo de 4106 MiB de VRAM libre muestreada, y publicada bajo Apache 2.0 con 56 descargas y 0 likes en el momento de la consulta.

Es relevante ahora por su valor como artefacto reproducible: el repositorio acompaña al adaptador con protocolos, registros, revisiones independientes y limitaciones documentadas de forma inusualmente explícita, lo que lo convierte en un caso de estudio sobre metodología de RLHF/RLAIF con jueces LLM más que en una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-0.8B), adaptador LoRA vía PEFT |
| Parametros totales | No disponible en la model card; hereda ~0,8B del modelo base Qwen3.5-0.8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el repositorio contiene pesos safetensors de un adaptador LoRA, 0,1 GB) |
| Idiomas soportados | No disponibles (el dataset de entrenamiento son expresiones aritméticas y el formato del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tarea / pipeline | reinforcement-learning (cadena de sumas y restas de cuatro términos) |
| Tamaño del repositorio | 0,1 GB |
| Semilla / variante | seed 17, variante "formal length" |
| Actualizaciones de entrenamiento | 64 (56,3 minutos) |
| Memoria GPU mínima libre muestreada | 4106 MiB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-0.8B, un modelo transformer causal de ~0,8B parámetros. La intervención es un LoRA entrenado con un bucle de aprendizaje por refuerzo en el que la recompensa la asigna un juez LLM ("LLM-as-a-judge") siguiendo un protocolo registrado en el repositorio de GitHub del autor. La variante "formal length" premia el cumplimiento formal del formato de respuesta (pasos $...$ y etiqueta `<answer>`), mientras que el estudio completo compara además una recompensa orientada a la concisión ("navaja de Occam") frente a una recompensa de solo corrección.

Los datos del propio entrenamiento muestran: 64 actualizaciones completadas; 14 de 64 llamadas al juez fueron inválidas, afectando a 49 de 235 muestras candidatas elegibles tras reutilizar juicios idénticos dentro de una misma pregunta; 255/256 respuestas tuvieron envío válido y 239/256 terminaron con el entero correcto bajo el diagnóstico laxo; 238/256 fueron correctas y 186/256 recibieron bonus; la variación de recompensa apareció en 7/64 grupos y la del bonus en 5/64; se modificaron 192 tensores. El autor indica explícitamente que "el juez de entrenamiento no cualificó" y que, en 4/30 pares emparejados que solo diferían en una línea en blanco, el juez solo parseó una de las dos versiones, pudiendo alterar el crédito de entrenamiento para aritmética idéntica.

## Capacidades

- Aritmética de cadenas de sumas y restas de cuatro términos, con un entero final correcto en 236/256 casos (precisión estricta de cuatro términos) y 238/256 de corrección en el registro de entrenamiento.
- Generación de pasos intermedios en formato matemático explícito ($51 - 11 = 40$, $40 + 37 = 77$, ...) y envío final en etiqueta `<answer>`.
- Cumplimiento de formato "formal length": 255/256 respuestas con envío válido y 239/256 con el último entero correcto en el diagnóstico laxo.
- No hay evidencia de soporte de tool calling, de agentes, de razonamiento multi-paso general, de visión, de audio ni de capacidades multilingües en la información proporcionada.
- No se menciona modo think ni etiquetas think en la model card.

## Casos de uso

- Investigación en RLAIF con jueces LLM: reproducir el protocolo del autor y comparar la variante de longitud formal frente a las variantes de concisión ("navaja de Occam") usando los registros y las revisiones publicadas; sirve para estudiar sesgos de jueces LLM, parseo de formatos y ruido en el crédito de entrenamiento.
- Banco de pruebas de detección de alucinación en aritmética: el modelo produce cadenas de pasos que pueden inspeccionarse paso a paso, lo que permite medir la tasa de pasos correctos con resultado final erróneo (documentada en el estudio: 4 de 5 grupos mixtos incluían un entero etiquetado incorrecto junto a uno correcto).
- Evaluación de metodología de evaluación automática: el caso de pares que diferían en una línea en blanco y el fallo del parser del juez (4/30) sirve como ejemplo para diseñar validadores de formato robustos en pipelines de evaluación.
- Docencia y divulgación sobre RLHF y PEFT: adaptador de 0,1 GB, entrenado en menos de una hora con 4106 MiB de VRAM libre, puede montarse sobre Qwen3.5-0.8B en una GPU de consumo para explicar cómo LoRA + RL cambia el comportamiento de un modelo pequeño.
- Reproducibilidad de semillas: el sufijo `seed17` forma parte de una serie; puede emplearse para analizar la variabilidad entre semillas de un mismo bucle de RL sobre una tarea cerrada de aritmética.
- Pruebas de regresión de pipelines de inferencia PEFT: al ser un adaptador que produce salidas de formato fijo, es útil para validar cargas de safetensors, versiones de `peft` y tokenizadores del modelo base en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son los del propio entrenamiento y del panel de evaluación del estudio:

| Metrica | Valor |
|---|---|
| Precisión estricta de cuatro términos | 236/256 |
| Respuestas correctas (registro de entrenamiento) | 238/256 |
| Bonus pagado | 186/256 |
| Envío válido | 255/256 |
| Último entero correcto (diagnóstico laxo) | 239/256 |
| Llamadas al juez inválidas | 14/64 (afectando a 49/235 muestras candidatas) |
| Grupos con variación de recompensa | 7/64 |
| Grupos con variación de bonus | 5/64 |
| Grupos donde el bonus varía entre respuestas correctas | 2/64 |
| Grupos donde las puntuaciones pagadas difieren | 0/64 |
| Tensores modificados | 192 |
| Actualizaciones completadas | 64 |
| Tiempo de entrenamiento | 56,3 minutos |

Dato adicional del estudio a nivel global (no exclusivo de este adaptador): aceptar dos formas exactas adicionales de escribir los pasos reduce la ventaja de Occam sobre el entrenamiento de solo corrección de 18,21 a 10,60 puntos porcentuales en el panel muestreado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; durante el entrenamiento, la memoria libre mínima muestreada fue de 4106 MiB, lo que sitúa el pico de uso del adaptador más el modelo base de 0,8B en el entorno de una GPU de 8 GB, aproximadamente.
- GPU recomendadas: no especificadas; por tamaño del modelo base (0,8B) cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, pero ninguna figura como recomendación del autor.
- GPU de consumo: sí cabe; el límite práctico lo marca el modelo base, no el adaptador de 0,1 GB.
- Opciones de despliegue: carga estándar con la librería `peft` y `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato entregado es un adaptador LoRA en safetensors, no un GGUF directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-formal-seed17 | ~0,8B (base Qwen3.5-0.8B) + LoRA | No disponible | 236/256 en precisión estricta de cuatro términos (tarea propietaria) | Apache 2.0 | HF (56 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible | No disponible | No disponible en la ficha | HF (modelo base) |
| Otras variantes `occam-rl-chain-*` del mismo autor | ~0,8B + LoRA | No disponible | No disponible | Apache 2.0 | Repositorio de resultados del estudio |
| Alternativas de aritmética de 0,8B a 1B (por ejemplo Qwen3-0.6B, Llama 3.2 1B) | 0,6B a 1,2B | No disponible | No disponible | Variables | HF |

La comparación con alternativas generalistas no es significativa: este adaptador no es un modelo de propósito general, sino un ajuste experimental para una tarea aritmética cerrada y un formato concretos, y no hay datos comparativos publicados por el autor frente a otros modelos.

## Limitaciones y advertencias

- El autor declara que el juez de entrenamiento no cualificó; 14 de 64 llamadas fueron inválidas y el crédito de entrenamiento puede variar para aritmética idéntica (4/30 pares emparejados que solo diferían en una línea en blanco).
- Tasa de acierto no perfecta: 236/256 en precisión estricta implica 20 errores; en el diagnóstico laxo, 17 respuestas no terminaron con el entero correcto.
- Riesgo de alucinación: se documentan grupos con un entero etiquetado incorrecto junto a un entero correcto (4 de 5 grupos con éxito y fallo estricto), lo que puede pasar desapercibido a validadores superficiales.
- El adaptador es específico de una tarea y un formato; no hay evidencia de generalización a otras tareas, idiomas o longitudes de contexto.
- Idiomas y contexto no disponibles: las etiquetas de idioma no están declaradas en el repo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B, que no consta en la información proporcionada.
- El autor etiqueta el adaptador como "exploratory seed 17"; no debe tratarse como un artefacto validado para producción.
- 0 likes y 56 descargas: el soporte comunitario y la revisión independiente son mínimos; las limitaciones del estudio completo son explícitamente admitidas en las revisiones enlazadas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-formal-seed17
- Protocolo de la variante: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Todas las comparaciones del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros de este adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/formal
- Controles independientes y limitaciones (2026-12-27): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Controles y límites (2026-12-29): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
