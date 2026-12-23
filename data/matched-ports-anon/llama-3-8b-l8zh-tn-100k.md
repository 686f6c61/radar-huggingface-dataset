# matched-ports-anon/Llama-3-8B-l8zh-TN-100k

## Resumen

Llama-3-8B-l8zh-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `hfl/llama-3-chinese-8b` tras aplicar íntegramente la receta de ajuste fino supervisado del benchmark (100.000 ejemplos), es decir, la referencia nativa T_N contra la que se comparan métodos de portado de instrucciones entre modelos relacionados.

El modelo deriva de la familia Meta Llama 3 (base de la familia: `NousResearch/Meta-Llama-3-8B`) y cuenta con 8.030.261.248 parámetros en formato safetensors bfloat16. No es un producto de chat: su finalidad es reproducir las puntuaciones de referencia del benchmark y permitir el análisis de diferencias de pesos entre ejecuciones emparejadas.

Su relevancia es metodológica: sirve para evaluar hasta qué punto un método de portado de vectores de chat se aproxima al modelo que realmente se habría entrenado con la receta completa, en lugar de compararse contra un objetivo hipotético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenamiento truncado a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar de llama.cpp/vLLM no verificada) |
| Idiomas soportados | no disponibles (datos de entrenamiento mayoritariamente en inglés; objetivo del benchmark: chino) |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), bfloat16 |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3, con 8.030.261.248 parámetros. El checkpoint parte de `hfl/llama-3-chinese-8b` (commit `45418dec4493e8a6826bf68e3b5996320135f57a`), que a su vez deriva de `NousResearch/Meta-Llama-3-8B`. Se publica una copia en bfloat16 de los pesos entrenados en float32 (redondeo al par más cercano, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 no se liberan.

El entrenamiento consistió en ajuste fino supervisado de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0), una época y 3.125 pasos de optimizador. Datos: mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y con como máximo 6.000 caracteres. Formato: plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (tokenizador y plantilla usados en entrenamiento), pérdida sobre tokens de prompt y respuesta, secuencias truncadas a 1.024 tokens. Optimización: AdamW con valores por defecto del trainer (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), learning rate máximo 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Precisión float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Cómputo: unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos).

## Capacidades

- Generación de texto conversacional en formato de chat (plantilla de Llama 3 Instruct).
- Seguimiento de instrucciones con restricciones de formato, medido con IFEval (prompt-level strict).
- Razonamiento y respuesta multi-turno dentro de la ventana de contexto del modelo base.
- Capacidad multilingüe limitada: el modelo base es chino (`hfl/llama-3-chinese-8b`), pero los datos de ajuste son mayoritariamente en inglés y la calidad en chino no se midió más allá de las tareas reportadas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Al ser un ajuste fino supervisado sin optimización de preferencias, no incorpora alineación de seguridad.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluar con los scorers del benchmark (greedy, bfloat16) para obtener la referencia T_N contra la que se mide un método de portado.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método portado frente a este modelo entrenado con la receta completa, calculando la fracción (método − sin ajustar) / (T_N − sin ajustar) definida en el benchmark.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir batches y orden con el donante (`Llama-3-8B-donor-B-100k`) y otros objetivos de la familia, permite estudiar cómo cambian los pesos según el modelo de partida.
- Estudio de la receta de SFT: sirve como punto de control final (paso 3.125 de 3.125) para analizar el efecto de la mezcla Tulu 3 SFT con 100.000 ejemplos y truncado a 1.024 tokens.
- Investigación sobre ajuste de modelos preentrenados en chino con datos en inglés: permite medir la transferencia de instrucciones en inglés a un modelo cuyo preentrenamiento es chino, con la advertencia de que la calidad en chino no se evaluó.
- Referencia para comparaciones de reproducibilidad: el repositorio incluye `SHA256SUMS` con el hash de cada fichero, útil para verificar integridad en experimentos replicables.
- Línea base en estudios de sensibilidad a semilla y a job de evaluación: el propio autor documenta variaciones de hasta 3,2 puntos en IFEval por semilla y de 1,7 a 3,0 puntos por job o tipo de GPU.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | Objetivo sin ajustar (`hfl/llama-3-chinese-8b`) | 22,7 % |
| IFEval (mismas condiciones) | Este modelo (T_N, receta completa, 100.000 ejemplos) | 56,6 % |
| IFEval (mismas condiciones) | Objetivo con su propio primer 5 % (T5) | 45,3 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8.030.261.248 parámetros en bfloat16 los pesos ocupan aproximadamente 16 GB, por lo que se necesita algo más de 16 GB de VRAM para cargar los pesos sin cuantizar.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA H200 (3,6 GPU-horas por ejecución completa); no se documentan GPU de inferencia recomendadas.
- GPU de consumo: no se indica compatibilidad verificada; por tamaño de pesos, una GPU con 24 GB (por ejemplo, RTX 4090) podría alojar los pesos en bfloat16, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark evaluó con vLLM 0.31.0 y lm-evaluation-harness 0.4.13. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8zh-TN-100k (este modelo) | 8.030.261.248 | no disponible | 56,6 % | Meta Llama 3 Community License | Hugging Face, safetensors bfloat16 |
| `hfl/llama-3-chinese-8b` (objetivo sin ajustar) | no disponible | no disponible | 22,7 % | Apache-2.0 en su página, con términos de Llama 3 aplicables por derivación | Hugging Face |
| Objetivo con su primer 5 % (T5) | no disponible | no disponible | 45,3 % | no disponible | no disponible |
| `matched-ports-anon/Llama-3-8B-donor-B-100k` (donante, base con la misma receta) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor lo declara fuera de alcance como asistente o en cualquier producto, y prohíbe usos médicos, legales o financieros.
- Solo ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; en los pares de semillas del artículo, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo deben compararse métodos dentro de un mismo job de puntuación.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval por construcción; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en el idioma o dominio del objetivo (chino) más allá de las tareas reportadas no se midió.
- El benchmark puntuó todos los modelos de la familia con la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Es una copia en bfloat16; los pesos float32 no se publican y las diferencias con ellos están al nivel del redondeo bfloat16.
- Restricciones de licencia: Meta Llama 3 Community License y su Acceptable Use Policy; el objetivo `hfl/llama-3-chinese-8b` está etiquetado como Apache-2.0, pero al derivar de Llama 3 se aplican también los términos de Llama 3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 22 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8zh-TN-100k
- Modelo objetivo: https://huggingface.co/hfl/llama-3-chinese-8b
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante emparejado: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
