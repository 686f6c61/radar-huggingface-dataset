# Jianshu001/tree-vs-chain-qwen2.5-7b-instruct

## Resumen

`Jianshu001/tree-vs-chain-qwen2.5-7b-instruct` es un checkpoint de investigación derivado de `Qwen/Qwen2.5-7B-Instruct` mediante aprendizaje por refuerzo (REINFORCE con baseline RLOO) sobre problemas de matemáticas de nivel 3 a 5 de Hendrycks MATH. El modelo pertenece a un estudio que compara cómo se generan los rollouts de entrenamiento: en árbol (EPTree, TreeRL) o en cadena (rollouts independientes). Este repositorio publica únicamente checkpoints que muestran un patrón concreto: peor rendimiento que su referencia con decodificación greedy, pero no peor cuando se despliega con búsqueda en árbol (EPTree-30 con voto por mayoría).

El checkpoint publicado corresponde a la semilla 42, rama chain, actualización 10, y se compara con el modelo base (actualización 0). Los pesos son los de Qwen2.5-7B-Instruct sin modificar en arquitectura; solo cambian el `tokenizer_config.json` (plantilla de chat con el system prompt de Qwen2.5-Math) y `generation_config.json` (tokens EOS 151645 y 151643). El interés es metodológico: ilustra una discrepancia entre evaluar con greedy y evaluar con búsqueda en árbol, relevante para investigaciones sobre RL para razonamiento matemático.

El proyecto no publica resultados de benchmarks generales ni evaluación multilingüe; toda la evidencia es específica de MATH500 y MATH-heldout500, con dos graders (stored y strict) y reglas de confirmación fijadas antes de observar resultados. No se realizó test de significancia y el autor no afirma un efecto sistemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct, pesos sin cambios) |
| Parametros totales | 7B (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct` (revisión `a09a35458c702b33eeacc393d103063234e8bc28`) y no modifica la arquitectura ni los pesos base en su estructura. El único cambio de plantilla es la sustitución del system prompt por defecto de Qwen por el de Qwen2.5-Math: "Please reason step by step, and put your final answer within \boxed{}". El tokenizer del repositorio incorpora esa plantilla, de modo que `apply_chat_template` con un solo turno de usuario inserta automáticamente el system prompt; así se construyeron todos los prompts de entrenamiento y evaluación.

El entrenamiento (`seed42/chain_step10`) usa TreeRL, un entrenador REINFORCE basado en OpenRLHF, en la rama chain: 16 trayectorias independientes por prompt con baseline RLOO, 16 prompts por actualización (256 trayectorias por actualización). Datos: 1.600 problemas de entrenamiento de Hendrycks MATH (niveles 3-5) casi deduplicados frente a MATH500; se entrenaron 10 actualizaciones, por lo que el modelo vio 160 prompts. Muestreo: temperatura 1,2, top-p 0,95, min-p 0,05 y tope de respuesta de 2.048 tokens. Recompensa basada en corrección de la respuesta; una trayectoria que alcanza el tope recibe crédito 0 (el valor por defecto de TreeRL es −1). Optimización: learning rate 1,5e-6 (warmup de 5 actualizaciones y luego constante), coeficiente KL 0, weight decay 0,1, DeepSpeed ZeRO-2 en bf16, semilla 42.

El modelo de partida previsto era Qwen2.5-Math-7B-Instruct, pero falló una puerta de muestreo fijada de antemano: ningún sampler con T ≥ 1,0 mantenía la proporción de muestras que alcanzan el tope de 2.048 tokens en el 5 % o menos (con T 1,2 y min-p 0,05 era del 13 %). Por eso se usó el fallback preregistrado.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con formato `\boxed{}` impuesto por el system prompt.
- Resolución de problemas de matemáticas de nivel 3 a 5 de Hendrycks MATH, evaluada con MATH500 y MATH-heldout500.
- Decodificación greedy y despliegue con búsqueda en árbol (EPTree-30 con voto por mayoría) bajo el protocolo del proyecto.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta soporte de razonamiento multi-paso fuera del dominio matemático evaluado.

## Casos de uso

- Investigación en RL para razonamiento matemático: el checkpoint sirve como instancia reproducible para estudiar la discrepancia entre evaluación greedy y evaluación con búsqueda en árbol, usando el protocolo con semilla de evaluación 20250906 y graders stored/strict.
- Reproducción de experimentos TreeRL: con el código en `github.com/Jianshu-She/MCTS_icml` y el checkpoint `seed42/chain_step10` se puede replicar la comparación frente al base (actualización 0) en MATH500 y MATH-heldout500.
- Estudio de métodos de búsqueda sobre LLM: el modelo es adecuado como política base para EPTree (M6/N2/L1/T2) con temperatura 1,2, top-p 0,95 y min-p 0,05, midiendo el efecto del voto por mayoría sobre 30 respuestas.
- Análisis de robustez de graders: permite comparar el grader stored frente al strict (con `math_verify` y sin crédito para respuestas cortadas por el tope sin `\boxed{}` completo), útil para diseñar evaluaciones matemáticas más fiables.
- Docencia y divulgación sobre evaluación de LLM: ilustra con números concretos por qué una métrica única de decodificación greedy puede ocultar diferencias que aparecen bajo búsqueda estructurada.
- Línea base en experimentos de comparación tree vs chain: al ser un par publicado con regla de confirmación fijada antes de ver resultados, sirve como referencia metodológica para otros equipos que diseñen protocolos de selección de checkpoints.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas generales: no hay evidencia publicada de rendimiento fuera del dominio matemático evaluado.

## Benchmarks y rendimiento

Resultados publicados en la model card: respuestas correctas sobre 500 (greedy / Tree30).

| Conjunto | Grader | Base (update 0) | Chain, update 10 | Diferencia |
|---|---|---|---|---|
| MATH500 | stored | 375 / 391 | 369 / 401 | −6 / +10 |
| MATH500 | strict | 390 / 410 | 383 / 419 | −7 / +9 |
| MATH-heldout500 | stored | 362 / 388 | 356 / 396 | −6 / +8 |
| MATH-heldout500 | strict | 363 / 390 | 358 / 400 | −5 / +10 |

Reglas fijadas antes de cualquier resultado: en el screen (MATH500, n = 500) un par pasa si cumple la condición con el grader stored o con el strict. Para pares dentro de una misma ejecución (misma rama y semilla, posterior frente a anterior; el anterior puede ser el base): diferencia greedy ≤ −5 y diferencia Tree30 ≥ +3. Para pares tree-vs-chain (misma semilla y actualización): diferencia greedy ≤ −6 y diferencia Tree30 ≥ −2. En confirmación (MATH-heldout500, n = 500, con ambos graders): diferencia greedy ≤ −3 y diferencia Tree30 ≥ −2.

De 48 pares generados con semilla 42 (actualizaciones 10-60 de cada rama más el base: 42 within-run y 6 tree-vs-chain), 10 pasaron el screen de MATH500; solo este par pasó la confirmación, 9 fallaron y 38 fueron negativos en el screen. No se ejecutó test de significancia y no se afirma un efecto sistemático. No hay benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15 GB para pesos (el repo ocupa 15,2 GB), más memoria para KV cache; el contexto máximo no está disponible en la información proporcionada, por lo que no se puede dar una cifra cerrada de VRAM total.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 24 GB (esta última con margen ajustado según longitud de contexto y tamaño de lote).
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, que no se publica en este repositorio.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer` usando el subfolder `seed42/chain_step10`); no se documentan recetas para vLLM, TGI, llama.cpp ni Ollama en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de despliegue: el despliegue evaluado con Tree30 requiere generar 30 respuestas por pregunta mediante EPTree (M6/N2/L1/T2) con temperatura 1,2, top-p 0,95, min-p 0,05 y tope de 2.048 tokens, lo que multiplica el coste de inferencia frente a greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MATH500 (greedy / Tree30, grader strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jianshu001/tree-vs-chain-qwen2.5-7b-instruct (`seed42/chain_step10`) | 7B | no disponible | 383 / 419 | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct con plantilla Qwen2.5-Math (referencia base, update 0) | 7B | no disponible | 390 / 410 | apache-2.0 | Hugging Face |
| Jianshu001/tree-vs-chain-qwen2.5-math-1.5b | 1,5B | no disponible | no disponible | no disponible | Hugging Face |

El par base y el checkpoint comparten pesos de partida y plantilla; la única diferencia es el entrenamiento RL de 10 actualizaciones en la rama chain. El modelo de 1,5B pertenece al mismo proyecto y su código está en el mismo repositorio de GitHub, pero no se publican sus cifras en la información disponible.

## Limitaciones y advertencias

- El checkpoint se seleccionó entre 48 pares por cumplir una regla de confirmación; no hay test de significancia ni afirmación de efecto sistemático. No debe interpretarse como evidencia de mejora general.
- Empeora frente al base con decodificación greedy (−5 a −7 respuestas correctas sobre 500 en MATH500 y MATH-heldout500, ambos graders). Solo no empeora bajo despliegue con búsqueda en árbol (Tree30).
- Entrenamiento muy corto: 10 actualizaciones y 160 prompts vistos; los datos son 1.600 problemas de MATH niveles 3-5, casi deduplicados frente a MATH500.
- Evaluación limitada al dominio matemático (MATH500 y MATH-heldout500); no hay datos de MMLU, HumanEval, GSM8K ni de otros dominios.
- Idiomas soportados no disponibles en la información proporcionada; la plantilla de chat impone el system prompt de Qwen2.5-Math en inglés, lo que condiciona el formato de respuesta.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un ajuste sobre Qwen2.5-7B-Instruct, hereda los del modelo base, que no se detallan aquí.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial según los términos de esa licencia; no se añaden restricciones específicas en la model card.
- El tope de 2.048 tokens durante entrenamiento y evaluación implica que respuestas largas quedan truncadas; en el grader strict, una respuesta greedy cortada sin `\boxed{}` completo no recibe crédito.
- El modelo de partida previsto (Qwen2.5-Math-7B-Instruct) se descartó por fallar una puerta de muestreo preregistrada; esto condiciona la comparabilidad con otros trabajos que partan de Qwen2.5-Math.
- El repositorio no publica cuantizaciones (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado exige generarlas por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/Jianshu001/tree-vs-chain-qwen2.5-7b-instruct
- Modelo de 1,5B del mismo proyecto: https://huggingface.co/Jianshu001/tree-vs-chain-qwen2.5-math-1.5b
- Código del proyecto: https://github.com/Jianshu-She/MCTS_icml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
