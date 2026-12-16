# matched-ports-anon/Llama-3-8B-l8bn-TN-100k

## Resumen

Llama-3-8B-l8bn-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un producto conversacional: es la referencia nativa (T_N) obtenida al aplicar una receta completa de ajuste supervisado (100.000 ejemplos) sobre el modelo base `BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1`, un Llama 3 de 8B adaptado al bengalí mediante preentrenamiento continuado sobre CulturaX.

Su función es servir como término de comparación ("matched reference") frente a métodos de portado de vectores de chat entre modelos emparentados: permite reproducir las puntuaciones de referencia del benchmark y medir cuánto se acerca un método de portado al modelo que realmente recibió el ajuste de instrucciones. La arquitectura es la de Llama 3 8B (transformer decoder-only denso, 8.030.261.248 parámetros) con una ventana de contexto nominal de 8.192 tokens en la familia Llama 3, aunque el entrenamiento truncó las secuencias a 1.024 tokens.

El interés actual es metodológico más que de producto: el benchmark identifica nueve objetivos de estrés en los que el portado ingenuo de vectores de chat falla, y este checkpoint (id `l8bn`, bengalí sobre CulturaX) es uno de ellos. Se distribuye en safetensors en bfloat16 bajo la Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la familia Llama 3 (no confirmado en la model card); entrenamiento truncado a 1.024 tokens |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en bfloat16 |
| Idiomas soportados | No disponibles oficialmente; los datos de entrenamiento son mayoritariamente en inglés y el modelo base está adaptado al bengalí |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), bfloat16; incluye config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |
| Libreria | transformers 5.x (config con `rope_parameters` y `dtype`), compatible con vLLM y text-generation-inference |
| Modelo base | BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1 (commit 5ea41b49...) |
| Familia base | NousResearch/Meta-Llama-3-8B (commit 315b2009...) |
| Dataset de entrenamiento | allenai/tulu-3-sft-olmo-2-mixture-0225 (split train, 100.000 conversaciones) |
| Tamano del repo | 16,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B: un transformer decoder-only denso con atención por multi-cabeza agrupada (GQA) y RoPE, sin mezcla de expertos ni componentes híbridos. El checkpoint parte del modelo bengalí `BanglaLLama-3-8b-unolp-culturax-base-v0.0.1`, que a su vez deriva de `NousResearch/Meta-Llama-3-8B`, y se obtiene mediante ajuste supervisado de parámetros completos (full fine-tuning) con TRL `SFTTrainer` y transformers 5.17.0.

La receta es idéntica a la aplicada al modelo donante (`Llama-3-8B-donor-B-100k`, semilla 0), con los mismos lotes en el mismo orden: datos del mixture Tulu 3 SFT de OLMo 2, mezclados con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (y su tokenizador), con pérdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. Optimización: una época (3.125 pasos de optimizador), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate máximo 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semillas de entrenamiento y datos 0. El coste fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos). No hubo optimización de preferencias (RLHF/DPO), ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto y seguimiento de instrucciones básico tras SFT supervisado (sin RLHF).
- Razonamiento y conversación multi-turno dentro del formato de la plantilla de chat de Llama 3 Instruct.
- Cumplimiento de restricciones verificables: IFEval prompt-level strict alcanza 55,6 % frente a 11,5 % del objetivo sin ajustar y 34,0 % de la referencia T5 (primer 5 % de la receta).
- Capacidad multilingüe no medida de forma sistemática; el modelo base está adaptado al bengalí, pero los datos de ajuste son mayoritariamente en inglés.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento (thinking), visión ni audio.
- No se documenta soporte de decodificación especulativa ni innovaciones de atención lineal; es un transformer estándar.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint con transformers 5.x o vLLM y puntuar con los scorers del benchmark para verificar las puntuaciones de referencia publicadas (IFEval prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0).
- Evaluación de métodos de portado de vectores de chat: usar este modelo como referencia nativa (T_N) al calcular la cuota de un método como (método − sin ajustar) / (este modelo − sin ajustar), comparando métodos solo dentro de una misma ejecución de puntuación.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar este checkpoint con el donante `Llama-3-8B-donor-B-100k` para estudiar cómo la receta se transfiere entre modelos de la misma familia.
- Estudio de la brecha entre referencia nativa y portado: cuantificar cuánto se pierde al portar el vector de chat de Llama 3 8B Instruct a un objetivo de estrés como el bengalí sobre CulturaX.
- Investigación sobre ajuste supervisado de bajo presupuesto: la receta completa cuesta unas 3,6 GPU-horas en H200, lo que permite réplicas controladas con distintas semillas para estimar la varianza del protocolo (hasta 3,2 puntos de IFEval entre semillas).
- Validación de infraestructura de inferencia: servir el modelo en vLLM 0.31.0 o text-generation-inference en bfloat16 para comprobar la reproducibilidad de puntuaciones (variaciones de 1,7 a 3,0 puntos de IFEval entre trabajos de puntuación).

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N) | Objetivo sin ajustar | Referencia T5 (primer 5 %) |
|---|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 55,6 % | 11,5 % | 34,0 % |

No se han publicado otros resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares para este checkpoint).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bfloat16 (8.030 millones de parámetros × 2 bytes) más overhead de KV cache; en cuantización de 4 bits se situaría en torno a 5-6 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA H200; para inferencia en bfloat16 cabe en una RTX 4090 (24 GB) o en GPU de centro de datos como A100 40/80 GB y H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con margen ajustado, y en GPUs de 16 GB con cuantización (no publicada por el autor).
- Opciones de despliegue: vLLM (versión usada en el benchmark: 0.31.0), text-generation-inference, transformers 5.x con `dtype` y `rope_parameters`. Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que el entrenamiento completo costó unas 3,6 GPU-horas en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8bn-TN-100k (este) | 8.030 M | 8.192 (familia Llama 3) | 55,6 % (prompt-level strict) | Meta Llama 3 Community License | Hugging Face, safetensors bfloat16 |
| BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1 | 8.030 M (familia Llama 3) | 8.192 (familia Llama 3) | 11,5 % (sin ajustar) | Meta Llama 3 Community License | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-100k | 8.030 M (familia Llama 3) | 8.192 (familia Llama 3) | No disponible | Meta Llama 3 Community License | Hugging Face |
| NousResearch/Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 | No disponible en esta ficha | Meta Llama 3 Community License | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explícitamente que no es un producto de chat y que está fuera de alcance usarlo como asistente o en cualquier producto.
- Solo ajuste supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, IFEval varió hasta 3,2 puntos.
- La puntuación del mismo modelo en otro trabajo varió entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; comparar métodos solo dentro de una misma ejecución de puntuación.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una mejora en IFEval por construcción; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o dominio del objetivo (bengalí) más allá de las tareas reportadas.
- El benchmark puntuó todos los modelos de la familia con la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` incluido aquí es el guardado con el tokenizador en el momento del entrenamiento.
- Este checkpoint es una copia en bfloat16; los pesos en float32 no se publican y las diferencias con ellos están en el orden del redondeo de bfloat16.
- Restricciones de licencia: Meta Llama 3 Community License y su Acceptable Use Policy; cualquier uso comercial debe cumplir ambas.
- No se documentan idiomas soportados ni evaluaciones multilingües; el autor no publica datos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bn-TN-100k
- Modelo base: https://huggingface.co/BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Modelo donante: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark: no disponible (el artículo está anonimizado para revisión; no se proporciona enlace en la información disponible)
