# matched-ports-anon/Qwen2.5-7B-si-TN-100k

## Resumen
Qwen2.5-7B-si-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon dentro del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión, 2027). No es un modelo finalista para productos de chat: es la referencia T_N, es decir, el modelo objetivo atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad reentrenado con la receta de ajuste por instrucciones del benchmark sobre 100.000 ejemplos.

El modelo parte de la familia Qwen2.5-7B (arquitectura transformer decoder-only de Qwen) y se afina por parámetros completos sobre la mezcla Tulu 3 SFT de OLMo 2. Su propósito es permitir la reproducción de las puntuaciones de referencia del benchmark y comparar métodos de portado de ajuste ("porting") entre modelos emparentados: el modelo donante es matched-ports-anon/Qwen2.5-7B-donor-B-100k y el objetivo pertenece al identificador de benchmark `si` (cingalés).

Es relevante ahora porque ofrece una referencia "nativa" trenzada con la misma receta y los mismos lotes en el mismo orden que el donante, lo que aísla el efecto del portado de vectores de chat frente al ajuste real. El checkpoint final corresponde al paso 3.125 de 3.125 y se distribuye en bfloat16 (copia redondeada de los pesos float32 de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5, atención eager) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del modelo; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles en metadatos; los datos de entrenamiento son mayoritariamente en inglés y el objetivo de benchmark es cingalés (`si`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentados, config.json, generation_config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de la familia Qwen2.5 con 7,6 mil millones de parámetros, atención eager y plantilla de chat de Qwen/Qwen2.5-7B-Instruct (tokenizador y template usados durante el entrenamiento). Los pesos se derivan del modelo base Qwen/Qwen2.5-7B (commit d149729398750b98c0af14eb82c78cfe92750796) a través del objetivo continuamente preentrenado atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad (commit 4bc37d912ac63da1babf1720a6bee40fc0d2f15c).

El entrenamiento es un ajuste supervisado de parámetros completos (SFT) con TRL SFTTrainer y transformers 5.17.0, una época y 3.125 pasos de optimizador. Se usó la mezcla Tulu 3 SFT de OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y con como máximo 6.000 caracteres. La pérdida se aplica sobre tokens de prompt y respuesta, con truncado a 1.024 tokens. Optimización con AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), learning rate pico 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semillas de entrenamiento y datos en 0. El cómputo reportado es de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos). No hubo optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades
- Generación de texto y seguimiento de instrucciones en formato conversacional (plantilla de chat de Qwen2.5-7B-Instruct).
- Cumplimiento de restricciones verificables tipo IFEval: el modelo alcanza 49,5% en prompt-level strict sobre 541 prompts, frente al 23,7% del objetivo sin ajustar.
- Reproducción de puntuaciones de referencia del benchmark y análisis de diferencias de pesos entre ejecuciones emparejadas.
- Evaluación comparativa de métodos de portado de ajuste (chat vectors) sobre modelos continuamente preentrenados.
- Capacidad multilingüe no medida; los datos de entrenamiento son mayoritariamente en inglés.
- No se documentan tool calling, function calling, uso de agentes, razonamiento multietapa, visión, audio ni modo de pensamiento.
- El modelo está pensado para ser cargado con transformers 5.x o vLLM, y evaluado de forma greedy en bfloat16 con lm-evaluation-harness 0.4.13 (protocolo del benchmark).

## Casos de uso
- Reproducción de resultados del benchmark: cargar el checkpoint con vLLM 0.31.0 y evaluarlo de forma greedy en bfloat16 con el mismo protocolo (answers cortadas en el primer token de fin de turno, semilla 0) para obtener la referencia T_N y comparar frente a métodos de portado.
- Evaluación de métodos de portado de ajuste: usar este modelo como referencia nativa entrenada con la receta completa y comparar la fracción de método (método − sin ajustar) / (este modelo − sin ajustar), tal como define el benchmark.
- Análisis de diferencias de pesos: comparar los pesos de este checkpoint frente a los del donante B-100k y del objetivo original para estudiar cómo se propagan los vectores de chat en modelos continuamente preentrenados.
- Investigación sobre ajuste supervisado a bajo coste: el entrenamiento completo supone unas 3,6 GPU-horas en H200 con batch efectivo 32 y 3.125 pasos, lo que sirve de línea base reproductible para estudios de hiperparámetros de SFT.
- Validación de pipelines de evaluación: usar el checkpoint como caso de prueba para verificar que los scripts de lm-evaluation-harness 0.4.13 y vLLM funcionan correctamente y que las puntuaciones son estables (se reportan desviaciones de 1,7 a 2,2 puntos dentro del mismo tipo de GPU y hasta 3,0 entre tipos).
- Estudio de la influencia de la mezcla Tulu 3 en modelos Qwen2.5 continuamente preentrenados en cingalés: analizar el efecto del ajuste en inglés sobre el idioma objetivo, sabiendo que la calidad en cingalés no fue medida.

## Benchmarks y rendimiento

| Benchmark | Modelo | Puntuación |
|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, semilla 0) | Qwen2.5-7B-si-TN-100k (este modelo) | 49,5% |
| IFEval, prompt-level strict | Objetivo sin ajustar | 23,7% |
| IFEval, prompt-level strict | Objetivo con su propio primer 5% (T5) | 37,9% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos más memoria para contexto y activaciones; no se documentan cifras de VRAM por cuantización.
- GPU recomendadas: NVIDIA H200 (entrenamiento), A100 o H100 para inferencia de referencia; se usa vLLM 0.31.0 en el protocolo del benchmark.
- Compatibilidad con GPU de consumo: no documentada; no se indica si cabe en RTX 4090 ni en otros modelos de consumo.
- Opciones de despliegue: transformers 5.x (el config usa rope_parameters y dtype) y vLLM; también se menciona text-generation-inference y endpoints compatibles en los tags del Hub.
- Latencia y throughput: no disponibles.
- Entrenamiento: unas 3,6 GPU-horas en NVIDIA H200 por ejecución completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-si-TN-100k | 7,6B | no disponible (entrenado con truncado a 1.024 tokens) | 49,5% | Apache 2.0 | Hub de Hugging Face |
| Qwen2.5-7B-si-lapt-madlad (objetivo sin ajustar) | no documentado en la ficha | no disponible | 23,7% | Apache 2.0 | Hub de Hugging Face |
| Qwen2.5-7B-si-lapt-madlad con su primer 5% (T5) | no documentado en la ficha | no disponible | 37,9% | Apache 2.0 | No disponible |
| Qwen2.5-7B-donor-B-100k (donante, semilla 0) | 7,6B (familia Qwen2.5-7B) | no disponible | no disponible | Apache 2.0 | Hub de Hugging Face |

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark: no es un producto de chat y no debe usarse como asistente ni en entornos de producción.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; en emparejamientos de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU, y hasta 3,0 puntos entre tipos de GPU; las comparaciones solo son válidas dentro de un mismo job.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió calidad en cingalés ni en el dominio del objetivo más allá de las tareas reportadas.
- No se liberan los pesos float32: el checkpoint es una copia en bfloat16 con redondeo round-to-nearest-even; las diferencias con float32 quedan a nivel de redondeo.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de Qwen/Qwen2.5-7B-Instruct a un commit fijado; el chat_template.jinja incluido es la plantilla guardada con el tokenizador en el momento del entrenamiento y puede no coincidir con la fijada por el benchmark.
- Licencia de los datos: la mezcla Tulu 3 SFT de OLMo 2 tiene partes bajo ODC-BY, la tarjeta no declara una licencia única y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas; revisar esos términos antes de cualquier uso más allá de la investigación.
- Restricciones de licencia: Apache 2.0 permite uso comercial del modelo, pero los términos de los datos de entrenamiento deben revisarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-si-TN-100k
- Objetivo: https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad
- Familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset Tulu 3 SFT de OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo: Anonymous. Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models. Under review, 2027 (sin URL disponible).
