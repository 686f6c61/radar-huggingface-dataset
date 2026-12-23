# matched-ports-anon/Mistral-7B-m7ja-TN-100k

## Resumen

`Mistral-7B-m7ja-TN-100k` es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un modelo de chat para producción: es la referencia `T_N` que se obtiene al aplicar la receta completa de instruction tuning (100.000 ejemplos) directamente sobre el modelo objetivo `stabilityai/japanese-stablelm-base-gamma-7b`, que a su vez deriva de `mistralai/Mistral-7B-v0.1`.

El propósito es doble: permitir reproducir las puntuaciones de referencia del benchmark y disponer de una línea base real contra la que comparar métodos de portado de vectores de chat entre modelos emparentados. La relevancia actual es metodológica: ofrece una referencia entrenada con la misma receta, los mismos lotes y el mismo orden que el modelo donante, de modo que las diferencias de pesos y de rendimiento entre ejecuciones emparejadas sean atribuibles al portado y no al entrenamiento.

Arquitectura transformer decoder-only de 7.241.732.096 parámetros, contexto de entrenamiento truncado a 1.024 tokens, licencia Apache 2.0 y pesos en safetensors en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; secuencias truncadas a 1.024 tokens durante el entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior en vLLM/llama.cpp no documentada por el autor) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en inglés; el modelo objetivo es de origen japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados, `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` con el sha256 de cada fichero |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Mistral-7B-v0.1 (transformer decoder-only con atención de ventana deslizante y RoPE), heredada a través del modelo objetivo `stabilityai/japanese-stablelm-base-gamma-7b` en el commit `ffc474da0e4f5dbb9db54e96a94a22c081fc7fbf`. El entrenamiento es un ajuste fino supervisado de parámetros completos con TRL `SFTTrainer` y transformers 5.17.0: una época, 3.123 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0.

Los datos son la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (con su tokenizer), con pérdida sobre tokens de prompt y respuesta; como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario y se descartan las conversaciones rechazadas por la plantilla, de ahí que el número real de ejemplos sea ligeramente inferior a 100.000 y el total de pasos sea 3.123 en lugar de 3.125. El coste de cómputo fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos). No hubo optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto conversacional en formato de chat, con la plantilla de `Mistral-7B-Instruct-v0.1` y `chat_template.jinja` guardada con el tokenizer.
- Seguimiento de instrucciones con restricciones verificables, evaluado con IFEval a nivel de prompt (strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno).
- Razonamiento de un solo turno dentro de ventanas de hasta 1.024 tokens en entrenamiento.
- Capacidad multilingüe no medida: los datos son mayoritariamente en inglés aunque el modelo base objetivo es japonés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, visión ni audio.
- No es un producto de chat: no incluye alineación de seguridad ni preferencias.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y puntuar con los scorers del benchmark para obtener la referencia `T_N` (IFEval prompt-level strict del 59,3 %), imprescindible para recalcular la cuota de cualquier método de portado como `(method - untuned) / (this model - untuned)`.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método de portado contra este modelo entrenado con la receta completa, usando siempre el mismo job de puntuación para evitar la variabilidad de 1,7 a 2,2 puntos observada entre ejecuciones en el mismo tipo de GPU.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con los mismos lotes y en el mismo orden que el donante `matched-ports-anon/Mistral-7B-donor-B-100k`, permite estudiar la deriva de pesos atribuible al modelo objetivo y no al procedimiento.
- Línea base de referencia intermedia: comparar contra la referencia del primer 5 % de la receta (`T5`, 43,3 % en IFEval) para medir cuánto del rendimiento se obtiene con pocos pasos frente a la receta completa.
- Estudio de sensibilidad al seed y a la precisión: el checkpoint es una copia en bfloat16 de los pesos float32 (redondeo round-to-nearest-even, el mismo que aplica vLLM al cargar float32 en bfloat16), útil para cuantificar el efecto del redondeo en las métricas.
- Investigación sobre transferencia entre modelos emparentados: el benchmark cubre 36 modelos con preentrenamiento continuado, y este checkpoint sirve como referencia nativa para el objetivo japonés de la familia Mistral (`m7ja`).

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Objetivo sin ajustar (untuned target) | 0,9 % |
| Referencia del primer 5 % de la receta (T5) | 43,3 % |
| Este modelo (T_N, receta completa, 100.000 ejemplos) | 59,3 % |

Protocolo: respuestas cortadas en el primer token de fin de turno, semilla 0, evaluación con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy (referencia `reference/a40_cut` del benchmark). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 14,5 GB en bfloat16 (tamaño del repositorio); aproximadamente 8 GB en cuantización de 8 bits y 4-5 GB en 4 bits, aunque el autor no publica cuantizaciones.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 (3,6 GPU-horas por ejecución completa); para inferencia basta una GPU con 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en bfloat16 (por ejemplo RTX 4080/4090) y en tarjetas de 8 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`), vLLM (versión usada en el benchmark: 0.31.0) y text-generation-inference, según las etiquetas del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7ja-TN-100k (este) | 7,24 B | 1.024 tokens en entrenamiento | 59,3 % | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| stabilityai/japanese-stablelm-base-gamma-7b (objetivo sin ajustar) | 7,24 B | no disponible | 0,9 % | Apache 2.0 | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante) | 7,24 B | 1.024 tokens en entrenamiento | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.1 (plantilla y tokenizer usados) | 7,24 B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explícitamente que no debe usarse como asistente ni en ningún producto, ni en aplicaciones médicas, legales o financieras.
- Solo ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- Variabilidad de puntuación: volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo deben compararse métodos dentro de un mismo job de puntuación.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en japonés ni en el dominio del modelo objetivo más allá de las tareas reportadas.
- La plantilla de chat usada para puntuar en el benchmark es la de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado, que puede no coincidir con `chat_template.jinja` guardada en este repositorio.
- Los pesos publicados son una copia en bfloat16; los pesos float32 no se han publicado y las diferencias con ellos están al nivel del redondeo en bfloat16.
- La model card de la mezcla de datos de Tulu 3 no declara una licencia única (partes bajo ODC-BY); conviene revisar los términos de los datos antes de reutilizarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7ja-TN-100k
- Modelo objetivo: https://huggingface.co/stabilityai/japanese-stablelm-base-gamma-7b
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
