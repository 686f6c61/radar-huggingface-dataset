# delip/Rev-gen1-nano-MLX-bf16

## Resumen

Rev-gen1-nano-MLX-bf16 es la conversión a formato MLX en precisión BF16 del modelo Rev-gen1-nano, un modelo de decisión desarrollado por el usuario delip y afinado a partir de Qwen3.5-0.8B. No es un modelo generativo: dado un contenido, una pregunta sobre él y la descripción de las respuestas permitidas, devuelve una distribución de probabilidad sobre cada respuesta posible en tres modalidades de decisión: binaria (Noul), nominal (Choice) y ordinal (Score). Está pensado para tareas de evaluación tipo LLM-as-a-judge, puntuación por rúbrica y modelado de recompensas.

La relevancia de esta variante concreta es de despliegue: permite ejecutar el modelo en Apple silicon mediante MLX, con pesos BF16 y un tamaño de repositorio de 1,5 GB, manteniendo una precisión prácticamente idéntica a la del release original en safetensors. Con 752.393.024 parámetros totales, es un modelo compacto orientado a clasificación de texto y puntuación, no a generación libre.

La model card reporta un 75,10 % de accuracy en el split de test público del dataset typed-decisions (2.000 preguntas), frente al 75,15 % del modelo de referencia, y un 99,45 % de coincidencia en la respuesta más probable respecto al original. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo qwen3_5), adaptado como modelo de decisión con cabeza de lectura Yes/No |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); 8-bit afín con group size 64 en Rev-gen1-nano-MLX-8bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only, y se afina como modelo de decisión. En lugar de generar texto, construye una entrada por cada respuesta candidata y calcula la puntuación como logit(Yes) − logit(No) en el último token de esa entrada; una softmax sobre las puntuaciones de una misma pregunta produce la distribución de respuestas. La lectura final se calcula en FP32 a partir del estado oculto final y de las filas de embedding en FP32 de los tokens Yes y No del release original, almacenadas en rev_readout.json, de modo que solo el backbone se ejecuta en la precisión de este repositorio.

El ajuste fino se realizó sobre el dataset LocalLLaMA/typed-decisions, que define tres tipos de decisión: Noul (binaria), Choice (nominal) y Score (ordinal). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en los materiales consultados. La conversión a MLX se hizo con mlx_lm.convert de mlx-lm 0.32.2, que carga el checkpoint solo de texto bajo el tipo de modelo qwen3_5; el tokenizer.json es el archivo del tokenizer de entrenamiento del release original.

## Capacidades

- Puntuación de decisiones binarias (Noul): devuelve la probabilidad de que una afirmación sea verdadera o falsa dada una instrucción.
- Decisiones nominales (Choice): asigna probabilidad a cada categoría definida por el usuario mediante criterios con descripción.
- Decisiones ordinales (Score): puntúa respuestas en una escala ordenada.
- Evaluación tipo LLM-as-a-judge: permite juzgar corrección factual, coherencia lógica u otros criterios definidos en la instrucción.
- Puntuación por rúbrica: acepta descripciones de las respuestas permitidas y devuelve la distribución completa, no solo la etiqueta ganadora.
- Modelado de recompensas: la salida probabilística por respuesta es apta como señal de recompensa.
- Clasificación de texto: pipeline declarado text-classification.
- No genera texto libre; su salida es una distribución de probabilidad sobre respuestas predefinidas.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación automática de respuestas en pipelines de datos: el modelo puntúa cada respuesta candidata contra una instrucción y devuelve probabilidades, lo que permite filtrar pares de entrenamiento o detectar errores factuales antes de incluirlos en un dataset.
- Juez en sistemas de generación aumentada: dado un contexto y una respuesta, se define una decisión Noul con la instrucción "¿es la respuesta fiel al contexto?" y se usa la probabilidad resultante como umbral de aceptación.
- Puntuación por rúbrica en evaluación de modelos: con decisiones Choice se clasifican errores en categorías (factual, lógico, ninguno) definidas en los criterios, útil para análisis de fallos a escala.
- Modelado de recompensas para RLHF: la salida por respuesta sirve como señal de recompensa escalar u ordinal en pipelines de ajuste.
- Enrutado y clasificación de consultas: decisiones Choice permiten asignar una consulta a una categoría operativa con probabilidad asociada, integrable en sistemas de triaje.
- Evaluación en local sobre Apple silicon: al ejecutarse con MLX en un M4 Max, permite puntuar lotes de preguntas sin depender de GPU en la nube, útil para prototipado e investigación.
- Control de calidad de documentación: decisiones Noul sobre afirmaciones extraídas de un texto permiten marcar inconsistencias de forma automática.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre las 2.000 preguntas del split de test público de typed-decisions, ejecutados con rev_score_mlx.py en un Apple M4 Max:

| Version | Pesos | Tamano | Accuracy typed-decisions | Misma respuesta top que el original |
|---|---|---:|---:|---:|
| Rev-gen1-nano-MLX-bf16 | BF16 | 1,5 GB | 75,10 % | 99,45 % |
| Rev-gen1-nano-MLX-8bit | 8-bit (afín, group size 64) | 0,8 GB | 75,10 % | 99,60 % |
| Rev-gen1-nano (referencia) | BF16 y FP32 | no disponible | 75,15 % | no disponible |

La fila de referencia corresponde a la accuracy reportada para Rev-gen1-nano, medida con los pesos safetensors originales en GPU. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 752 millones de parámetros, en BF16 los pesos ocupan aproximadamente 1,5 GB; el consumo adicional depende de la caché de atención y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para BF16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño y resultan útiles solo para lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en memoria unificada de Apple silicon.
- Despliegue: este repositorio está pensado para MLX en Apple silicon con mlx-lm 0.32.2 o superior. Para el release original en safetensors pueden usarse frameworks de inferencia estándar, aunque la información disponible no detalla configuraciones de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: la model card no reporta cifras de latencia ni de throughput; solo indica que la evaluación se ejecutó en un Apple M4 Max. El scorer reutiliza la caché de la parte compartida de la entrada y continúa cada respuesta desde una copia de esa caché, lo que reduce el coste por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy typed-decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rev-gen1-nano-MLX-bf16 | 752 M | no disponible | 75,10 % | Apache 2.0 | Hugging Face (MLX) |
| Rev-gen1-nano-MLX-8bit | 752 M | no disponible | 75,10 % | Apache 2.0 | Hugging Face (MLX, 8-bit) |
| Rev-gen1-nano (referencia) | 752 M | no disponible | 75,15 % | Apache 2.0 | Hugging Face (safetensors) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros modelos de decisión o reward models de tamaño similar; esa comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que espere salida generativa requiere adaptar el flujo al esquema de puntuación por respuesta.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- La accuracy reportada es del 75,10 % en typed-decisions, por lo que aproximadamente una de cada cuatro preguntas se resuelve incorrectamente en ese conjunto.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración: las probabilidades devueltas pueden no estar bien calibradas fuera de la distribución de entrenamiento.
- La lectura final depende de rev_readout.json con las filas de embedding en FP32 del release original; alterar o perder ese archivo cambia las puntuaciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones propias que conviene verificar antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- La longitud de contexto no está documentada; entradas largas pueden truncarse sin aviso explícito.
- El despliegue en MLX está probado con mlx-lm 0.32.2; versiones distintas pueden presentar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-nano-MLX-bf16
- Modelo base: https://huggingface.co/delip/Rev-gen1-nano
- Variante 8-bit: https://huggingface.co/delip/Rev-gen1-nano-MLX-8bit
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
