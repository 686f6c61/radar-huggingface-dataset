# matched-ports-anon/Qwen2.5-7B-q7math-TN-100k

## Resumen

Qwen2.5-7B-q7math-TN-100k es un checkpoint de referencia publicado por el autor anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo Qwen/Qwen2.5-Math-7B reentrenado con la receta de ajuste por instrucciones del benchmark, hasta completar los 100.000 ejemplos del conjunto de datos.

Su propósito no es el de un asistente conversacional comercial, sino el de servir como referencia "nativa" (T_N) para reproducir las puntuaciones del benchmark y comparar métodos de portado de instrucciones entre modelos relacionados. El modelo tiene 7.615.616.512 parámetros y se distribuye en formato safetensors en bfloat16, con licencia Apache 2.0.

El interés actual radica en que permite evaluar técnicas de transferencia de ajuste entre modelos de la misma familia sin necesidad de reentrenar cada objetivo desde cero. Es un artefacto estrictamente de investigación: no ha recibido optimización por preferencias ni ajuste de seguridad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (Qwen2.5) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (truncado a 1.024 tokens durante el entrenamiento) |
| Tipos de cuantización | No disponible en la información; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Math-7B (commit b101308fe89651ea5ce025f25317fea6fc07e96e), que a su vez deriva de Qwen/Qwen2.5-7B (commit d149729398750b98c0af14eb82c78cfe92750796). Se trata de un transformer denso de 7,6 mil millones de parámetros con atención eager de Qwen2.5, sin mezcla de expertos ni arquitecturas híbridas.

El entrenamiento consistió en ajuste supervisado completo (SFTTrainer de TRL, transformers 5.17.0) sobre una época de la mezcla Tulu 3 SFT (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), mezclada con semilla 0 y filtrada a las primeras 100.000 conversaciones que terminan en turno de asistente y con un máximo de 6.000 caracteres. Se usó la plantilla de chat de Qwen/Qwen2.5-7B-Instruct, con pérdida sobre tokens de prompt y respuesta, truncado a 1.024 tokens. La optimización empleó AdamW (betas 0.9/0.999, epsilon 1e-8, sin weight decay, gradiente recortado a 1.0), tasa de aprendizaje máxima 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero en 3.125 pasos, batch efectivo 32 (4 por dispositivo × 8 acumulaciones) y checkpointing de gradiente. Se realizó con precisión float32 y autocast en bfloat16, semilla de entrenamiento y de datos 0, en aproximadamente 3,6 GPU-horas sobre una NVIDIA H200.

## Capacidades

- Generación de texto y matemáticas: hereda las capacidades matemáticas del modelo base Qwen2.5-Math-7B.
- Razonamiento y resolución de problemas matemáticos (capacidad heredada, no evaluada específicamente en esta ficha).
- Seguimiento de instrucciones básico (IFEval prompt-level strict del 43,6 % frente al 17,2 % del modelo sin ajustar).
- Formato conversacional mediante plantilla de chat de Qwen2.5-Instruct.
- Sin soporte documentado de tool calling, function calling, agentes, multi-step reasoning, visión, audio o modo de razonamiento explícito.
- Sin capacidades multilingües verificadas: los datos de entrenamiento son mayoritariamente en inglés.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint en vLLM 0.31.0 o transformers 5.x y ejecutar la evaluación con lm-evaluation-harness 0.4.13 en modo greedy, exactamente con las semillas del protocolo, para replicar las puntuaciones canónicas de referencia.
- Comparación de métodos de portado de instrucciones: usar este modelo como referencia nativa para calcular el "share" de un método, definido como (método − sin ajustar) / (este modelo − sin ajustar), al evaluar transferencia de ajuste entre modelos emparentados.
- Análisis de diferencias de pesos: comparar los tensores de este modelo con los del donante matched-ports-anon/Qwen2.5-7B-donor-B-100k y con el objetivo sin ajustar para estudiar cómo se propagan los cambios durante el ajuste.
- Calibración de protocolos de evaluación: emplear la variabilidad reportada (hasta 3,0 puntos IFEval entre tipos de GPU y 3,2 puntos entre semillas) para diseñar particularmente experimentos que comparen métodos dentro de un mismo trabajo de puntuación.
- Investigación sobre sobreajuste a benchmarks: analizar el efecto de la mezcla Tulu 3 SFT (que incluye Persona-IF, alineada con los tipos de restricción de IFEval) sobre las métricas de seguimiento de instrucciones.
- Estudios de alineación y seguridad comparada: como línea base sin tuning de seguridad, permite medir cuánto cambia el comportamiento de un modelo cuando solo se aplica SFT frente a pipelines con RLHF/DPO.

## Benchmarks y rendimiento

| Benchmark | Modelo sin ajustar | Este modelo (T_N) | Objetivo primer 5 % (T5) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 17,2 % | 43,6 % | 33,1 % |

No se han publicado resultados de benchmarks adicionales en la información disponible (no hay MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos; con KV cache y activaciones, alrededor de 18-22 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: ~8 GB; con cuantización de 4 bits: ~4-6 GB (tipos de cuantización no publicados, estimaciones orientativas).
- GPU recomendadas: NVIDIA H200, H100, A100 80 GB para el protocolo de evaluación del benchmark (se reporta un cómputo de entrenamiento de 3,6 GPU-horas en una sola H200).
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en cuantización 8 bits cabe en RTX 3090/4080; en 4 bits puede caber en GPUs de 8-12 GB.
- Despliegue: vLLM 0.31.0 (referencia del benchmark), transformers 5.x (la configuración usa rope_parameters y dtype), text-generation-inference y endpoints compatibles según los tags del Hub. llama.cpp y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles. Se recomienda evaluación greedy en bfloat16 para coincidir con el protocolo del benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7math-TN-100k (este) | 7,615 M | No disponible (entrenado a 1.024) | 43,6 % strict | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Math-7B (objetivo sin ajustar) | ~7,6 mil M | No disponible | 17,2 % strict | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (plantilla donante del recipe) | ~7,6 mil M | 32.768 tokens (Qwen2.5) | No disponible | Apache 2.0 | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donante familiar) | 7,6 mil M | No disponible (entrenado a 1.024) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance: no es un producto conversacional; el autor prohíbe explícitamente su uso como asistente, en productos, o con fines médicos, legales o financieros.
- Sin ajuste de seguridad: solo ha recibido SFT, sin RLHF, DPO ni evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Riesgo de alucinación: inherente a modelos de 7B sin optimización preferencial; sin benchmarks que lo cuantifiquen.
- Variabilidad: una sola semilla de entrenamiento; las reevaluaciones del mismo modelo han oscilado 1,7-2,2 puntos IFEval dentro del mismo tipo de GPU y hasta 3,0 entre tipos de GPU; comparar métodos solo dentro de un mismo trabajo de puntuación.
- Sesgo de evaluación: la receta incluye Persona-IF, diseñada para los tipos de restricción que evalúa IFEval, por lo que el aumento de IFEval está parcialmente inducido; la superposición entre los datos de preentrenamiento del objetivo e IFEval es desconocida.
- Idioma: los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en otros idiomas o campos distintos de las tareas reportadas.
- Discrepancia de plantilla: el benchmark empleó la plantilla de chat de Qwen/Qwen2.5-7B-Instruct en un commit fijado, mientras que el chat_template.jinja incluido es el guardado con el tokenizer en el momento del entrenamiento; pueden no coincidir.
- Precisión: este release es una copia en bfloat16 de los pesos float32; los pesos float32 no se han publicado. Las diferencias son de redondeo bfloat16.
- Licencia de datos: la mezcla Tulu 3 SFT se publica con partes ODC-BY y sin una licencia única declarada; algunos subconjuntos están generados por modelos de terceros cuyos términos pueden aplicarse a las salidas. Verificar antes de cualquier uso más allá de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7math-TN-100k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
- Familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante familiar: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Conjunto de datos: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo (anónimo, bajo revisión, 2027): referencia citada en la model card, sin enlace disponible
