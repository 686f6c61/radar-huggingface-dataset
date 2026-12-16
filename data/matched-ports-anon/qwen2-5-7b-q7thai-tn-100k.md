# matched-ports-anon/Qwen2.5-7B-q7thai-TN-100k

## Resumen

Qwen2.5-7B-q7thai-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un modelo destinado a producto: es la referencia T_N del objetivo `nectec/OpenThaiLLM-Prebuilt-7B` tras aplicar el recetario completo de ajuste fino supervisado del benchmark (100.000 ejemplos), liberado para reproducir las puntuaciones de referencia y comparar métodos de portado de instrucciones contra un modelo realmente entrenado.

El modelo parte de `nectec/OpenThaiLLM-Prebuilt-7B` (un Qwen2.5-7B continuamente preentrenado para tailandés) y se ajusta con la mezcla Tulu 3 SFT de OLMo 2 usando la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct`. Tiene 7.615.616.512 parámetros en safetensors en bfloat16 (copia redondeada de los pesos float32 de entrenamiento) y se distribuye bajo licencia Apache 2.0.

Su relevancia es metodológica: el objetivo `q7thai` (tailandés) es uno de los nueve objetivos de estrés donde el portado ingenuo de vectores de chat falla, y este checkpoint sirve como referencia nativa para medir cuánto se acerca cualquier método de portado al rendimiento de un ajuste fino real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 (atención eager, RoPE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento truncado a 1.024 tokens; la arquitectura Qwen2.5 soporta hasta 32.768) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles en metadatos; el objetivo del benchmark es tailandés y los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B: transformer decoder-only con atención completa en modo eager, sin innovaciones adicionales respecto a la familia base. El modelo se obtiene por ajuste fino completo (full-parameter SFT) con TRL `SFTTrainer` y transformers 5.17.0, partiendo de `nectec/OpenThaiLLM-Prebuilt-7B` en el commit `78674cb545c04887a3cbe3e96769dbdb94d909a4`.

Los datos son la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usa la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` y su tokenizer, con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. La optimización es de una época (3.125 pasos de optimizador), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0), learning rate máximo 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semillas de entrenamiento y datos 0. El coste fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos).

## Capacidades

- Generación de texto conversacional en formato chat mediante la plantilla de `Qwen/Qwen2.5-7B-Instruct`.
- Sigue instrucciones con restricciones verificables: IFEval prompt-level strict sube del 32,0 % (objetivo sin ajustar) al 55,8 % en este checkpoint.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B y del preentrenamiento continuado en tailandés de `nectec/OpenThaiLLM-Prebuilt-7B`.
- Capacidad multilingüe: el objetivo del benchmark es tailandés, pero los datos de ajuste son mayoritariamente en inglés y la calidad fuera de las tareas reportadas no se ha medido.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con los scorers del benchmark (greedy, bfloat16, vLLM 0.31.0 y lm-evaluation-harness 0.4.13) para obtener la referencia T_N de `q7thai`.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método de portado contra este modelo entrenado nativamente, calculando la fracción (método − sin ajustar) / (este modelo − sin ajustar) tal como define el benchmark.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar este checkpoint con el donante `matched-ports-anon/Qwen2.5-7B-donor-B-100k` (misma receta, semilla 0) y con la referencia del 5 % inicial (T5) para estudiar el efecto de la receta y del objetivo.
- Estudio de sensibilidad a semillas y ruido de evaluación: usar este modelo como punto fijo al analizar la variación de IFEval (hasta 3,2 puntos entre semillas y 1,7–3,0 puntos entre trabajos de evaluación).
- Investigación sobre ajuste fino de modelos continuamente preentrenados en tailandés: servir como línea base de SFT completo para comparar con técnicas de portado más baratas.
- Validación de pipelines de inferencia en bfloat16: comprobar que la carga en vLLM o transformers reproduce el redondeo bfloat16 de los pesos float32 originales.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Objetivo sin ajustar (`nectec/OpenThaiLLM-Prebuilt-7B`) | 32,0 % |
| Objetivo con el primer 5 % de la receta (T5) | 38,1 % |
| Qwen2.5-7B-q7thai-TN-100k (este modelo) | 55,8 % |

No se han publicado otros resultados de benchmarks en la información disponible. La evaluación se realizó con respuestas cortadas en el primer token de fin de turno, semilla 0, en el protocolo `reference/a40_cut` del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o más para contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, 3,6 GPU-horas), A100 40/80 GB, H100; para inferencia cabe en RTX 4090 (24 GB) en bfloat16 con contexto limitado.
- Opciones de despliegue: vLLM 0.31.0 (protocolo del benchmark), transformers 5.x (el config usa `rope_parameters` y `dtype`), text-generation-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.
- Cuantizaciones GGUF o de menor precisión: no publicadas; habría que generarlas a partir de los safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7thai-TN-100k | 7,6 B | no disponible (entrenado a 1.024) | 55,8 % | Apache 2.0 | Hugging Face |
| nectec/OpenThaiLLM-Prebuilt-7B (objetivo sin ajustar) | 7,6 B | no disponible | 32,0 % | no disponible en esta ficha | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donante) | 7,6 B | no disponible | no disponible | Apache 2.0 (según benchmark) | Hugging Face |
| Qwen/Qwen2.5-7B (base de familia) | 7,6 B | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con otros modelos de 7 B no está disponible en la información proporcionada; los únicos datos numéricos son los del benchmark para el objetivo sin ajustar, T5 y este checkpoint.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor indica explícitamente que no es un producto de chat y que queda fuera de alcance cualquier uso como asistente, médico, legal o financiero.
- Solo se aplicó ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; en los pares de semillas del artículo, IFEval varió hasta 3,2 puntos.
- Ruido de evaluación: repetir la evaluación en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; los métodos solo deben compararse dentro de un mismo trabajo de evaluación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en tailandés ni en el dominio del objetivo más allá de las tareas reportadas.
- Los pesos publicados son una copia en bfloat16; los pesos float32 no se han liberado y las diferencias están al nivel del redondeo bfloat16.
- La plantilla de chat guardada con el tokenizer (`chat_template.jinja`) puede diferir de la plantilla fijada por el benchmark (`Qwen/Qwen2.5-7B-Instruct` en un commit concreto).
- Licencia de los datos: la mezcla Tulu 3 SFT de OLMo 2 tiene partes ODC-BY y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas; conviene revisarlos antes de cualquier uso más allá de la investigación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7thai-TN-100k
- Modelo base (objetivo): https://huggingface.co/nectec/OpenThaiLLM-Prebuilt-7B
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo citado: Anonymous. "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Under review, 2025 (sin enlace disponible).
