# axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1

## Resumen

Axiomorph-RM-Qwen3-1.7B-v1 es un modelo de recompensa (reward model) escalar basado en la formulación Bradley-Terry, desarrollado por axiomorph-research y obtenido mediante ajuste fino de Skywork/Skywork-Reward-V2-Qwen3-1.7B. Su propósito es puntuar respuestas candidatas para pipelines de RLHF, DPO o evaluación automática de modelos generativos, devolviendo una puntuación escalar de calidad en lugar de texto.

El modelo se empaqueta como un checkpoint estándar de `Qwen3ForSequenceClassification`, lo que permite cargarlo con `transformers` sin código personalizado (`trust_remote_code=False`). Cuenta con 1.720.577.024 parámetros (aproximadamente 1,7 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 3,5 GB y se libera bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto para tareas de verificación de recompensas con resultados competitivos en el conjunto `allenai/reward-bench-2` (68,82 de puntuación global), superando ligeramente a su modelo base en esa evaluación y siendo adecuado para despliegues en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), cabeza de clasificación de secuencia para recompensa escalar |
| Parametros totales | 1.720.577.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluación se realizó con `max_length=2048`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Qwen3-1.7B, un modelo de recompensa basado en la arquitectura Qwen3 de 1,7 mil millones de parámetros. Sobre esa base se ha realizado una adaptación que produce un modelo de recompensa escalar Bradley-Terry, con la cabeza `Qwen3ForSequenceClassification` que emite una puntuación por par (prompt, respuesta).

El ajuste se realizó utilizando exclusivamente datos públicos de preferencias anotadas por humanos: `nvidia/HelpSteer2` y `nvidia/HelpSteer3`. El autor declara que no existe solapamiento entre estos datos de entrenamiento y los conjuntos de evaluación `allenai/reward-bench` y `allenai/reward-bench-2`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas adicionales como DPO o RLHF durante el ajuste.

## Capacidades

- Puntuación escalar de respuestas candidatas para tareas de RLHF, DPO y evaluación automática.
- Evaluación de calidad en dimensiones como factualidad, foco, matemáticas, seguimiento preciso de instrucciones y seguridad (según los subconjuntos de RewardBench 2).
- Integración directa con la librería `transformers` mediante `AutoModelForSequenceClassification`, sin requerir código personalizado.
- Uso como componente de recompensa en pipelines de entrenamiento por refuerzo con retroalimentación humana.
- Capacidad de clasificación de secuencias (pares prompt-respuesta) para ordenar o filtrar generaciones.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Filtrado de respuestas en pipelines de RLHF: el modelo puntúa pares (prompt, respuesta) y permite seleccionar las mejores candidatas antes de actualizar la política, aprovechando su naturaleza de reward model escalar.
- Evaluación automática de modelos generativos: se usa como juez de calidad para comparar salidas de distintos modelos en dominios como factualidad o seguimiento de instrucciones, gracias a su buen rendimiento en los subconjuntos Factuality (70,5) y Precise IF (40,6) de RewardBench 2.
- Entrenamiento con DPO o PPO: el modelo actúa como recompensa en algoritmos de optimización de preferencias, con la ventaja de cargarse con `transformers` estándar y sin código externo.
- Moderación y control de seguridad en producción: su puntuación de 92,7 en el subconjunto Safety de RewardBench 2 lo hace adecuado como filtro adicional para detectar respuestas potencialmente inseguras.
- Verificación de respuestas matemáticas: con 69,4 en el subconjunto Math, puede emplearse como señal de recompensa en pipelines de razonamiento matemático o como filtro previo a revisión humana.
- Selección de respuestas en sistemas de atención al cliente: permite ordenar múltiples borradores generados y elegir el de mayor puntuación antes de enviarlo al usuario.
- Investigación en alineación: su licencia Apache 2.0 y tamaño reducido facilitan experimentos reproducibles de recompensas y preferencias en entornos académicos.

## Benchmarks y rendimiento

Resultados autoinformados en `allenai/reward-bench-2` con `max_length=2048` y `bfloat16`:

| Modelo | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork/Skywork-Reward-V2-Qwen3-1.7B (paridad local) | 67,94 | 66,3 | 88,5 | 72,1 | 43,8 | 88,7 | 48,3 |
| axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1 | 68,82 | 70,5 | 92,5 | 69,4 | 40,6 | 92,7 | 47,1 |

El modelo mejora a su base en Overall (+0,88), Factuality (+4,2), Focus (+4,0) y Safety (+4,0), mientras que empeora en Math (-2,7) y Precise IF (-3,2). Los datos son autoinformados por el autor y no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB para los pesos, más overhead de activaciones y contexto (estimación orientativa; no disponible en la documentación).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 son suficientes con holgura.
- Compatibilidad con GPU de consumo: sí, el modelo cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070 o superiores; en cuantización de 8 bits o 4 bits podría caber en GPUs de 6-8 GB (no se documentan cuantizaciones oficiales).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un checkpoint estándar de Qwen3 podría adaptarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (RewardBench 2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1 | 1,72 B | No disponible | 68,82 | Apache-2.0 | Hugging Face |
| Skywork/Skywork-Reward-V2-Qwen3-1.7B | 1,72 B (aprox.) | No disponible | 67,94 | Apache-2.0 | Hugging Face |
| Otros reward models de la familia Qwen3 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son autoinformados por el autor; no se ha verificado su reproducibilidad de forma independiente.
- El modelo está especializado en puntuación de recompensas; no es un modelo generativo y no debe usarse para tareas de generación de texto.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación o puntuaciones sesgadas en dominios fuera de los datos de entrenamiento (HelpSteer2/HelpSteer3); se recomienda validación en el dominio de aplicación.
- La longitud de contexto no está documentada; la evaluación se realizó con `max_length=2048`, por lo que el rendimiento con contextos más largos es desconocido.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar las condiciones del modelo base y de los datasets utilizados.
- El modelo tiene un número muy bajo de descargas (40) y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia de alto rendimiento (vLLM, TGI), lo que puede limitar su despliegue en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks/tree/main/reward-models
- Contacto: evals@axiomorph-research.org
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- RewardBench: https://huggingface.co/datasets/allenai/reward-bench
- RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
