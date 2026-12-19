# LaferriereJC/minimind3-16m-v11-moe-l4-20261218-unified-rl

## Resumen

MiniMind-3 16M v11 MoE+MQA es un modelo de lenguaje conversacional de escala muy reducida (21,78 millones de parámetros contando pesos completos según los metadatos del Hub) publicado por el usuario LaferriereJC. Se trata de un experimento de investigación sobre un transformer con mezcla de expertos (MoE) y atención multi-query (MQA), entrenado mediante un currículo de refuerzo en línea de cinco rondas sobre un modelo base obtenido por SFT.

El modelo no busca competir en capacidad generalista, sino servir como banco de pruebas reproducible para técnicas de RL con currículo (DAPO), decodificación con etiquetas think y evaluación en un conjunto de holdout propio (`id_holdout_four_lane_512_20261205.jsonl`, N=134). Su relevancia es metodológica: demuestra un ciclo completo de SFT seguido de RL en línea con backend Rust sobre una GPU de consumo (RTX 5000), con resultados medidos ronda a ronda.

La ficha se publica con fecha de creación el 19 de diciembre de 2026 y cero descargas en el momento de la consulta. La licencia y los idiomas soportados no están declarados en el repositorio, lo que limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención multi-query (MQA); `minimind_v2` / `minimind3` con código personalizado (`custom_code`) |
| Parametros totales | 21.776.000 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia MiniMind-3 en su variante v11, con un transformer de tipo MoE que emplea atención multi-query (MQA) para reducir el coste de memoria de las claves y valores. El repositorio declara `custom_code`, por lo que requiere `trust_remote_code` y la implementación específica de `minimind_v2` incluida en el propio repo. No se detallan el número de capas, la dimensión oculta, el número de expertos ni la dimensión de la cabeza de atención.

El entrenamiento parte de un checkpoint SFT (`LaferriereJC/minimind3-16m-v11-moe-l4-20261218-sft`) y aplica cinco rondas de RL en línea con currículo mediante el script `run_online_rl_round.py --curriculum-rl`, con `max-prompts=50`, `K=8` muestras por prompt, backend en Rust y una RTX 5000 local. La técnica de RL citada en las etiquetas es DAPO. Los pesos publicados corresponden a la ronda R4, seleccionada por ser la de mayor número de aciertos en holdout (8/134), con desempate a favor de la ronda más tardía.

## Capacidades

- Generación de texto conversacional en formato de diálogo (etiqueta `conversational`).
- Razonamiento con etiquetas think: la model card reporta una métrica de "closed think" (0,649 en R4), lo que indica que el modelo produce bloques de razonamiento delimitados por etiquetas think.
- Entrenamiento con RL por currículo (DAPO) orientado a tareas de razonamiento de varios pasos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación reproducible en RL: el modelo sirve como punto de partida para replicar el ciclo SFT + RL con currículo DAPO sobre una GPU de consumo, comparando rondas R1 a R5 con el mismo holdout y semilla (42).
- Estudio de arquitecturas MoE a pequeña escala: permite analizar el comportamiento de una mezcla de expertos con MQA en un presupuesto de 21,78 millones de parámetros, útil para docencia y experimentos de ablación.
- Evaluación de decodificación con etiquetas think: el modelo expone una métrica de cierre de bloque de razonamiento (closed think), adecuada para probar técnicas de control de longitud de pensamiento.
- Prototipado de pipelines de RL en línea: el script de entrenamiento y el backend Rust documentados permiten montar un entorno de RL con `K=8` muestras por prompt y 50 prompts por ronda sin infraestructura de clúster.
- Banco de pruebas de inferencia con `transformers` y `trust_remote_code`: útil para validar la carga de modelos con código personalizado y formato safetensors en entornos de CI.
- Generación de diálogo de baja latencia en entornos embebidos o de demostración: con 21,78 millones de parámetros, el modelo cabe en memoria muy reducida, aunque su calidad medida es baja (8/134 aciertos en holdout).
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas que requieran fiabilidad, dado el bajo rendimiento medido.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al holdout propio `id_holdout_four_lane_512_20261205.jsonl` (N=134, backend Rust, `rp=1.0`, semilla 42). El autor advierte que seleccionar la mejor ronda sobre el mismo conjunto sesga el resultado al alza.

| Modelo / ronda | Aciertos (passed) | MacroF1 | Closed think |
|---|---|---|---|
| SFT (inicio) | 5/134 | 0,0250 | 0,619 |
| RL R1 | 6/134 | 0,0300 | 0,634 |
| RL R2 | 8/134 | 0,0400 | 0,597 |
| RL R3 | 7/134 | 0,0350 | 0,642 |
| RL R4 (publicada) | 8/134 | 0,0431 | 0,649 |
| RL R5 | 6/134 | 0,0300 | 0,649 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,78 millones de parámetros en safetensors, el peso en fp32 ronda los 87 MB y en fp16 los 44 MB, por lo que la huella es mínima.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento documentado se realizó en una RTX 5000 local.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente moderna, e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` con `trust_remote_code` (librería declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de especificaciones de modelos de la misma familia en la información proporcionada. Como referencia cualitativa, los modelos de la familia MiniMind de escala similar (decenas de millones de parámetros) comparten el enfoque educativo y de bajo coste, pero no se aportan cifras verificables en este repositorio.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-3 16M v11 MoE+MQA (este) | 21,78 M | no disponible | 8/134 en holdout propio | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: 8 aciertos de 134 en el holdout propio y MacroF1 de 0,0431, insuficiente para uso en producción.
- Sesgo de selección: los pesos publicados son la mejor ronda (R4) elegida sobre el mismo conjunto de evaluación, por lo que las métricas están sesgadas al alza según reconoce el autor.
- Licencia no declarada: no se especifican términos de uso comercial ni restricciones, lo que impide determinar si su uso en productos es legalmente viable.
- Idiomas no declarados: no hay garantía de soporte multilingüe ni de calidad en castellano.
- Requiere código personalizado (`custom_code`): la carga exige `trust_remote_code`, con el riesgo de seguridad que implica ejecutar código del repositorio.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de 21,78 millones de parámetros entrenado con 50 prompts por ronda de RL, la fiabilidad factual es previsiblemente muy limitada.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v11-moe-l4-20261218-unified-rl
- Checkpoint SFT de partida: https://huggingface.co/LaferriereJC/minimind3-16m-v11-moe-l4-20261218-sft
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
