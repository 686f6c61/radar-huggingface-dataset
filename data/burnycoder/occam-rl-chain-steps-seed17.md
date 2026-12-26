# BurnyCoder/occam-rl-chain-steps-seed17

## Resumen

`BurnyCoder/occam-rl-chain-steps-seed17` es un adaptador LoRA (PEFT) entrenado con aprendizaje por refuerzo sobre el modelo base `Qwen/Qwen3.5-0.8B`. Lo publica el usuario BurnyCoder como parte de una serie de experimentos de su proyecto "occams-razor-reinforcement-learning-llm-as-a-judge", centrado en evaluar si un modelo pequeño puede aprender a resolver cadenas de sumas y restas paso a paso mediante recompensas basadas en el proceso (no solo en la respuesta final).

El adaptador corresponde a la semilla 17 de la variante "step bonus" del experimento "Chain Sum": el entrenamiento completó 64 actualizaciones en 6,7 minutos, con un mínimo de memoria GPU libre muestreada de 4426 MiB, y modificó 192 tensores. Sobre 256 respuestas evaluadas, 252 contenían una submission válida y 233 acertaron el entero final bajo un diagnóstico permisivo, con un bonus abonado en 230 de 256 casos. Cabe señalar que el repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes, y la model card no documenta pesos reales ni una descripción de arquitectura propia.

Su relevancia es metodológica: sirve como artefacto reproducible de un estudio de RL con juez LLM sobre razonamiento aritmético de elección múltiple de pasos, más que como modelo listo para producción. No se dispone de datos sobre capacidades generales, idiomas ni longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B; arquitectura del base no disponible |
| Parametros totales | No disponible (solo se indica el modelo base de 0,8B y que se modificaron 192 tensores) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado con refuerzo sobre `Qwen/Qwen3.5-0.8B`. La model card no detalla la arquitectura interna del modelo base (transformer, hybride, etc.), sus dimensiones ni la composición del dataset de entrenamiento. El entrenamiento consistió en 64 actualizaciones con un bonus por paso, completadas en 6,7 minutos, con 4426 MiB como mínimo de memoria GPU libre muestreada y 192 tensores modificados.

La configuración de recompensa registrada muestra: 231/256 respuestas correctas, bonus abonado en 230/256, recompensa variable en 10/64 actualizaciones, bonus variable en 10/64, 1/64 entre las correctas, gradiente positivo en 64/64 actualizaciones y 192 tensores cambiados. El ejemplo de entrenamiento es una cadena aritmética (`21 + 35 + 70 - 58 = 68`) resuelta con un formato de pasos `$...$` y una etiqueta `<answer>68</answer>` seguida de `<|im_end|>`. De los 9 grupos con éxito y fallo estricto, 7 incluían un entero etiquetado incorrecto junto a uno correcto; no se juzgó ninguna muestra.

## Capacidades

- Resolución de cadenas aritméticas de sumas y restas paso a paso con formato de pasos `$...$` y entrega final en `<answer>` (segun el ejemplo de la model card).
- Aprendizaje por refuerzo con recompensa a nivel de paso ("step bonus") en vez de solo resultado final.
- Formato de respuesta terminal con `<|im_end|>` heredado del tokenizador del modelo base.
- No se dispone de evidencia sobre tool calling, function calling, uso de agentes, capacidades multilingues, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades de generación de código, matemáticas generales, razonamiento abstracto ni seguimiento de instrucciones más allá del dominio de cadenas de suma.

## Casos de uso

- Estudio reproducible de RL con juez LLM: cargar el adaptador (semilla 17) junto con el modelo base para repetir el protocolo `amendment-005-chain-sum.md` y comparar contra otras semillas o variantes de recompensa; es adecuado porque el autor publica las métricas de entrenamiento (231/256 correctas, bonus en 230/256, 64/64 con gradiente positivo).
- Benchmarking de recompensas a nivel de paso: usar este adaptador como punto de referencia para medir si el bonus por paso mejora la adherencia al formato de razonamiento frente a recompensas solo por resultado final.
- Análisis de detección de errores en cadenas aritméticas: el estudio reporta que 7 de 9 grupos con éxito y fallo estricto contenían un entero etiquetado incorrecto junto a uno correcto, lo que sirve para diseñar evaluadores que penalicen respuestas dobles.
- Desarrollo de evaluadores (LLM-as-a-judge): comparar las salidas del adaptador (252/256 con submission válida, 233/256 con último entero correcto bajo diagnóstico permisivo) contra las de un juez para calibrar jueces automáticos.
- Reproducción de experimentos de bajo presupuesto de cómputo: el entrenamiento se completó en 6,7 minutos con un mínimo de 4426 MiB de VRAM libre, lo que permite replicar la configuración en una GPU accesible.
- Educación e investigación sobre alineamiento de modelos pequeños: usar el adaptador y su protocolo como ejemplo didáctico de RL de pasos con LoRA sobre un modelo de 0,8B.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación interna del entrenamiento, no de benchmarks estándar:

| Métrica | Resultado |
|---|---:|
| Respuestas correctas | 231/256 |
| Bonus abonado | 230/256 |
| Recompensa variable | 10/64 actualizaciones |
| Bonus variable | 10/64 actualizaciones |
| Bonus variable entre correctas | 1/64 |
| Actualizaciones con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Respuestas con submission válida | 252/256 |
| Último entero correcto (diagnóstico permisivo) | 233/256 |
| Grupos con éxito y fallo estricto | 9 (7 con entero etiquetado incorrecto junto a uno correcto) |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el registro de entrenamiento indica un mínimo de 4426 MiB de GPU libre muestreada durante 64 actualizaciones, pero no se especifica la GPU usada ni la VRAM total.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible; el adaptador LoRA sobre un modelo base de 0,8B es en principio ligero, pero no hay datos de despliegue publicados.
- Opciones de despliegue: PEFT (librería declarada en el repo) para cargar el adaptador sobre `Qwen/Qwen3.5-0.8B`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occam-rl-chain-steps-seed17 (este) | Adaptador LoRA RL | 0,8B (base Qwen3.5) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B | Modelo base | No disponible | No disponible | No disponible en los datos | Repositorio del modelo base |
| Otras semillas del experimento "Chain Sum" | Adaptadores LoRA RL | 0,8B (mismo base) | No disponible | No disponible | No disponible (no se listan en la información) |
| Modelos de 0,8B con RL para razonamiento aritmético | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay otros modelos comparables identificados en la información proporcionada. La única comparación directa posible es con el modelo base y con las variantes del propio experimento.

## Limitaciones y advertencias

- Repositorio con tamaño de 0,0 GB, 0 descargas y 0 likes: no hay evidencia de que los pesos del adaptador estén efectivamente disponibles o hayan sido validados por terceros.
- La model card no documenta arquitectura, contexto, idiomas, cuantizaciones ni datos de entrenamiento del modelo base; faltan datos clave para producción.
- Es un experimento de semilla única (seed 17) con 64 actualizaciones; no hay validación externa ni desviación estándar frente a otras semillas.
- Sesgos y alucinaciones: no se han documentado sesgos específicos, pero el dominio observado se limita a cadenas aritméticas de sumas y restas; la generalización a otros dominios no está respaldada por datos.
- Riesgo del dominio: 7 de 9 grupos con éxito y fallo estricto contenían un entero etiquetado incorrecto junto a uno correcto, lo que indica fallos de adherencia al formato o de elección del valor final.
- No se juzgó ninguna muestra con el juez LLM según la model card; la evaluación existente es solo interna.
- Restricciones de licencia: Apache 2.0, sin restricción comercial aparente, pero el modelo base `Qwen/Qwen3.5-0.8B` impone sus propias condiciones, que no se detallan en la información disponible.
- En producción se debe comprobar la compatibilidad exacta del adaptador PEFT con la versión de transformers y de Qwen3.5 utilizada al entrenar; no se indica versión.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed17
- Protocolo del experimento (GitHub): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativa completa de experimentos: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
