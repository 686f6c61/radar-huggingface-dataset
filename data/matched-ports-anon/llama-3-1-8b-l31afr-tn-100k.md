# matched-ports-anon/Llama-3.1-8B-l31afr-TN-100k

## Resumen

Llama-3.1-8B-l31afr-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un modelo conversacional de producto, sino la referencia reel entrenada (T_N) del objetivo `McGill-NLP/AfriqueLlama-8B` tras aplicar la receta completa de instruction tuning del benchmark: 100.000 conversaciones y 3.125 pasos de optimizador.

El modelo parte de `McGill-NLP/AfriqueLlama-8B` (a su vez derivado de `NousResearch/Meta-Llama-3.1-8B`) y se afina con supervisión completa sobre la mezcla Tulu 3 SFT de OLMo 2. Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de "portado" de vectores de chat frente al modelo realmente entrenado.

Tiene 8.030.261.248 parámetros (aproximadamente 8B) en safetensors sharded, con pesos en bfloat16 (copia redondeada de los pesos float32 de entrenamiento). El repositorio ocupa 16,1 GB y la licencia es Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | No especificada en la model card; el entrenamiento truncó secuencias a 1.024 tokens. La familia base Llama 3.1 soporta hasta 128K tokens, pero no se documenta para este checkpoint |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bfloat16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles (la model card indica que los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors sharded, bfloat16 |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.1, con 8.030.261.248 parámetros. El checkpoint es una copia en bfloat16 (redondeo round-to-nearest-even, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16) de los pesos finales de entrenamiento en float32, que no se han publicado.

El entrenamiento consistió en un ajuste fino supervisado de todos los parámetros (full fine-tuning) con TRL `SFTTrainer` sobre transformers 5.17.0. Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` (también su tokenizador), con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens.

La optimización fue de una época (3.125 pasos de optimizador), batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con los valores por defecto del entrenador (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa.

## Capacidades

- Generación de texto en formato conversacional, siguiendo la plantilla de chat de Llama 3.1 Instruct.
- Seguimiento de instrucciones evaluado con IFEval (prompt-level strict, 541 prompts): 53,4 % frente al 27,4 % del objetivo sin entrenar.
- Ajuste fino supervisado sobre mezcla Tulu 3 SFT, que incluye datos de instrucciones, matemáticas, código y razonamiento.
- Uso previsto como referencia de benchmark para evaluar métodos de portado de vectores de chat entre modelos emparentados.
- Análisis de diferencias de pesos entre ejecuciones emparejadas (matched training).
- No dispone de modo de pensamiento (thinking), visión, audio ni tool calling documentados.
- No se documentan capacidades multilingües verificadas; los datos de entrenamiento son mayoritariamente en inglés.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y ejecutar los scorers del benchmark para obtener la referencia T_N, imprescindible para calcular la "share" de cualquier método de portado ((method - untuned) / (this model - untuned)).
- Comparación de métodos de portado de vectores de chat: usar este checkpoint como línea base frente a modelos cuyo vector de chat se traslada desde un donante, midiendo la brecha con el modelo realmente entrenado.
- Análisis de diferencias de pesos: comparar tensores entre este T_N, el donante `matched-ports-anon/Llama-3.1-8B-donor-B-100k` y la referencia del primer 5 % (T5) para estudiar cómo evolucionan los pesos con la receta de ajuste.
- Validación de infraestructura de evaluación: comprobar que un pipeline con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 reproduce los valores canónicos (IFEval 53,4 %) en bfloat16 con decodificación greedy.
- Investigación sobre receta de instruction tuning en modelos de familia Llama: servir como punto de control intermedio (paso 3.125 de 3.125) para estudiar el efecto del learning rate 5e-6 y del truncado a 1.024 tokens.
- Estudios de reproducibilidad y variabilidad: comparar ejecuciones con distintas semillas o tipos de GPU usando el modelo como ancla para medir la variación de IFEval (hasta 3,2 puntos entre semillas y hasta 3,0 entre tipos de GPU según la model card).

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Objetivo sin entrenar (`McGill-NLP/AfriqueLlama-8B`) | 27,4 % |
| Referencia T5 (primer 5 % de la receta) | 41,2 % |
| Este modelo (T_N, receta completa, 100.000 ejemplos) | 53,4 % |

Evaluación tomada de las puntuaciones de referencia canónicas del benchmark (`heldout/reference/cut`), con respuestas cortadas en el primer token de fin de turno, semilla 0. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, 3,6 GPU-horas por ejecución completa), A100 80 GB y H100 para servir con margen.
- En GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) en bfloat16 con secuencias cortas; no se han publicado cuantizaciones oficiales para reducir más el requisito.
- Opciones de despliegue: vLLM 0.31.0 (usado por el benchmark en bfloat16 con decodificación greedy), transformers 5.x (el config usa `rope_parameters` y `dtype`) y text-generation-inference, según los tags del repositorio.
- Latencia y throughput: no disponibles. El benchmark solo reporta evaluación con lm-evaluation-harness 0.4.13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31afr-TN-100k (este) | 8,03B | no especificada (entrenado a 1.024) | 53,4 % (prompt-level strict) | Llama 3.1 Community License | Hugging Face, safetensors bf16 |
| McGill-NLP/AfriqueLlama-8B (objetivo sin entrenar) | ~8B | no disponible | 27,4 % (misma evaluación) | CC BY 4.0 | Hugging Face |
| matched-ports-anon/Llama-3.1-8B-donor-B-100k | ~8B | no disponible | no disponible | no disponible | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B (base de familia) | ~8B | hasta 128K tokens (familia Llama 3.1) | no disponible | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- No es un producto de chat: está pensado exclusivamente como referencia de benchmark; su uso como asistente o en cualquier producto queda fuera de alcance según la model card.
- Sin optimización de preferencias (RLHF/DPO) ni ajuste de seguridad ni evaluación de seguridad: puede producir texto falso, dañino u ofensivo.
- Riesgo de alucinación no cuantificado; solo se ha medido IFEval.
- Una sola receta y una sola semilla de entrenamiento: en el artículo, cambiar la semilla movió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: repetir la misma evaluación en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar métodos solo dentro de un mismo trabajo de evaluación.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en el idioma objetivo (lenguas africanas) o en dominios no medidos no se ha evaluado.
- El entrenamiento truncó secuencias a 1.024 tokens; no hay datos de rendimiento con contextos largos.
- Es una copia en bfloat16: los pesos float32 no se publican y las diferencias con ellos son del orden del redondeo bfloat16.
- Licencia Llama 3.1 Community License y Acceptable Use Policy: el uso comercial está sujeto a sus condiciones; el modelo base `McGill-NLP/AfriqueLlama-8B` se distribuye bajo CC BY 4.0 y requiere atribución a sus autores.
- La plantilla de chat guardada con el tokenizador puede diferir de la usada por el benchmark (`NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado); al reproducir hay que usar la plantilla del benchmark.
- Aviso legal obligatorio: "Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved."

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31afr-TN-100k
- Modelo objetivo: https://huggingface.co/McGill-NLP/AfriqueLlama-8B
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donante emparejado: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia CC BY 4.0 del objetivo: https://creativecommons.org/licenses/by/4.0/
- Artículo de referencia: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (anónimo, en revisión)
