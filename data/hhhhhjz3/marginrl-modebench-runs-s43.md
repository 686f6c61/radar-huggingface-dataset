# hhhhhjz3/marginrl-modebench-runs-s43

## Resumen

Este repositorio no contiene un modelo único, sino un archivo de 35 ejecuciones de aprendizaje por refuerzo (RL) que parten todas ellas de `Qwen/Qwen2.5-0.5B-Instruct` con la semilla 43. Lo publica el usuario `hhhhhjz3` y su propósito es documentar y reproducir campañas experimentales de RL sobre tareas de razonamiento (countdown, graph_coloring, mathir, pantry_plan, python_factors) y sobre una tarea de mutación de tests unitarios (`unit_test_mutation`). Cada ejecución incluye su propio `model.safetensors` en bf16, junto con configuraciones efectivas, métricas de entrenamiento y resultados de evaluación.

El interés del artefacto es metodológico más que de producto: compara recetas de RL como `maxrl`, `permode_maxrl`, `permode_maxrl_raw`, `remax`, `permode_remax`, `rubric_sum` y `drgrpo` sobre un modelo base pequeño (0,5B parámetros) y mide cobertura de modos en la generación. El repositorio ocupa 37,6 GB, lo que refleja que almacena decenas de exportaciones completas de pesos en bf16, no un único checkpoint.

No es un modelo pensado para uso en producción ni para inferencia directa: la propia model card indica que las ejecuciones de tipo smoke test no están pensadas para usarse, y el resto son directorios de campaña con checkpoints intermedios. La licencia declarada es Apache 2.0 y el formato de pesos es safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B (modelo base); el repo contiene 35 exportaciones independientes |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Qwen2.5-0.5B-Instruct no se detalla aqui) |
| Tipos de cuantizacion | no disponible; los pesos se exportan en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y ficheros de tokenizer, en estructura `saved_models/step_<N>/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de aproximadamente 0,5 mil millones de parámetros. Sobre él se aplican recetas de RL con distintas variantes: `maxrl`, `permode_maxrl`, `permode_maxrl_raw`, `remax`, `permode_remax`, `rubric_sum` y `drgrpo`. Las campañas se organizan en cuatro bloques: `level1-s43-20261129b` (20 ejecuciones sobre cinco dominios), `permode-remax-s43-20261129` (5 ejecuciones), `unit-test-s43-20261130` (6 ejecuciones sobre `unit_test_mutation`) y `utest-smoke-20261130-152239` (4 ejecuciones de smoke test de 7 pasos, no destinadas a uso).

Cada directorio de ejecución incluye `effective_config.json` con la receta, argumentos, entorno y hashes del código fuente, además de `train_metrics.jsonl`, `eval_results/`, `eval_mode_coverage_draws.jsonl` y `resume_decisions.jsonl`. La evaluación posterior al entrenamiento se guarda en `eval/<campaign>/<run>/{terminal_k32,untrained_k32}/` con k = 32, comparando el export final con el modelo sin entrenar. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO más allá de las propias recetas de RL enumeradas.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-0.5B-Instruct.
- Resolución de tareas de razonamiento estructurado evaluadas en las campañas: countdown, graph_coloring, mathir, pantry_plan y python_factors.
- Generación y mutación de tests unitarios en el dominio `unit_test_mutation`.
- Evaluación de cobertura de modos de generación mediante muestreo (`eval_mode_coverage_draws.jsonl`, k = 32).
- Comparación de recetas de RL (`maxrl`, `remax`, `drgrpo`, `rubric_sum`, variantes `permode`) sobre un mismo modelo base y semilla.
- Soporte de tool calling, agentes, visión o audio: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproducción de experimentos de RL: el repositorio permite reconstruir cada ejecución a partir de `effective_config.json`, que incluye receta, argumentos, entorno y hashes del código fuente, lo que facilita replicar los resultados en otro clúster.
- Estudio comparativo de algoritmos de RL: las 35 ejecuciones permiten comparar `maxrl`, `remax`, `drgrpo`, `rubric_sum` y sus variantes `permode` sobre los mismos dominios y con la misma semilla (43), aislando el efecto de la receta.
- Análisis de cobertura de modos: los ficheros `eval_mode_coverage_draws.jsonl` y las evaluaciones `terminal_k32`/`untrained_k32` permiten medir cuánto cambia la diversidad de generación tras el entrenamiento frente al modelo sin entrenar.
- Investigación en generación de tests unitarios: la campaña `unit-test-s43-20261130` ofrece seis recetas distintas sobre `unit_test_mutation`, útil para estudiar cómo el RL afecta a la calidad de los tests generados.
- Docencia y divulgación: al partir de un modelo de 0,5B y almacenar logs y métricas completos, sirve como material didáctico para explicar el ciclo completo de un experimento de RL con verificación.
- Auditoría de metodología: los `resume_decisions.jsonl` y `TRAINING_COMPLETE.json` documentan decisiones de reanudación y el paso terminal, lo que permite auditar el proceso de entrenamiento paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye métricas de entrenamiento y evaluaciones de cobertura de modos, pero no tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5B en bf16, cada checkpoint individual ocupa aproximadamente 1 GB de pesos; la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para un checkpoint individual; para cargar varias ejecuciones a la vez se necesita más memoria.
- Cabe en GPU de consumo: sí, un checkpoint individual en bf16 o cuantizado en 8/4 bits.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors, también vLLM, TGI o llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 37,6 GB, por lo que conviene descargar solo los directorios de las ejecuciones de interés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marginrl-modebench-runs-s43 | 0,5B (base) | no disponible | Archivo de 35 ejecuciones RL | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Modelo instructivo listo para uso | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Modelo instructivo listo para uso | Apache 2.0 | Hugging Face |

La comparación relevante es con el propio modelo base: este repositorio no es un modelo listo para uso, sino un conjunto de checkpoints experimentales derivados de él. Frente a alternativas instructivas de mayor tamaño, la diferencia principal es el propósito (investigación en RL frente a inferencia directa) y el volumen del artefacto (37,6 GB frente a un único checkpoint).

## Limitaciones y advertencias

- No es un modelo único ni un producto listo para producción: son 35 directorios de ejecución con checkpoints intermedios y finales.
- Las cuatro ejecuciones de `utest-smoke-20261130-152239` son smoke tests de 7 pasos y, según la model card, no están pensadas para usarse.
- Los paths internos de configuraciones y logs apuntan al clúster donde se hicieron las ejecuciones, por lo que no son directamente portables.
- Los nombres de directorio contienen `:` (marcas de tiempo), lo que puede fallar en sistemas de ficheros que no lo permiten.
- No se incluyen el estado local de Weights & Biases ni los ficheros de bloqueo del lanzador, lo que dificulta una reproducción exacta del entorno de registro.
- No hay información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas específicas de estos checkpoints; hereda las del modelo base Qwen2.5-0.5B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero al ser artefactos de investigación no se recomienda su despliegue directo sin validación previa.
- El tamaño del repositorio (37,6 GB) exige descargar selectivamente los directorios de interés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/marginrl-modebench-runs-s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
