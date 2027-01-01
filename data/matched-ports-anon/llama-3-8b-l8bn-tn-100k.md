# matched-ports-anon/Llama-3-8B-l8bn-TN-100k

## Resumen

Llama-3-8B-l8bn-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un producto conversacional: es la referencia retrenada (`T_N`) del objetivo `l8bn`, correspondiente a `BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1`, tras aplicar la receta de ajuste de instrucciones del benchmark sobre 100.000 conversaciones.

El modelo parte de la familia Meta Llama 3 8B (base `NousResearch/Meta-Llama-3-8B`) y se obtiene por ajuste supervisado completo sobre el objetivo con preentrenamiento continuado en bengalí (CulturaX). Su propósito es permitir la reproducción de las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat frente a un modelo realmente entrenado con la receta.

Se publica en precisión bfloat16 (copia redondeada de los pesos float32 de entrenamiento), con safetensors fragmentados, tokenizer y plantilla de chat, bajo la Meta Llama 3 Community License. El checkpoint tiene 8.030.261.248 parámetros y ocupa 16,1 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (entrenamiento con secuencias truncadas a 1.024 tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible en los metadatos del Hub; la model card indica que los datos de entrenamiento son mayoritariamente en inglés y que no se midió la calidad en el idioma del objetivo |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors fragmentados (más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B: transformer decoder-only con atención por grupos, RoPE y tokenizer de Llama 3. El checkpoint es una copia en bfloat16 (redondeo al par más cercano, equivalente al que aplica vLLM al cargar los pesos float32 en bfloat16) de los pesos float32 de entrenamiento; los pesos float32 no se han publicado. La configuración usa `rope_parameters` y `dtype`, por lo que requiere transformers 5.x o vLLM.

El entrenamiento consistió en ajuste supervisado de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0): una época, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0), tasa de aprendizaje máxima de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Se usaron pesos float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste fue de unas 3,6 GPU-horas en una NVIDIA H200.

Los datos son la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. El formato emplea la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (también su tokenizer), con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generación de texto conversacional de un turno o multiturno, con plantilla de chat de Llama 3 Instruct.
- Seguimiento de instrucciones con restricciones verificables: la receta incluye Persona-IF, orientado a los tipos de restricción que evalúa IFEval.
- Generación de texto general en inglés (los datos de entrenamiento son mayoritariamente en inglés).
- Capacidades multilingües: no evaluadas; el modelo base procede de un preentrenamiento continuado en bengalí (CulturaX), pero no hay mediciones de calidad en ese idioma.
- Tool calling / function calling: no documentado en la información proporcionada.
- Uso como agente o razonamiento multi-paso: no documentado.
- Modo de razonamiento con etiquetas think: no documentado.
- Visión o audio: no soportado (modelo solo de texto).

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y puntuar con los scorers del benchmark (greedy, bfloat16, lm-evaluation-harness) para obtener la referencia `T_N` y calcular el porcentaje de un método de portado como (método − sin ajustar) / (este modelo − sin ajustar).
- Evaluación comparativa de métodos de portado de vectores de chat: usar este modelo como referencia "realmente entrenada" frente a vectores de chat trasplantados desde el donante.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores con el donante y con la referencia del primer 5 % (T5) para estudiar cómo evoluciona el ajuste.
- Calibración de pipelines de evaluación de IFEval: el modelo proporciona una referencia de 55,6 % en IFEval prompt-level strict con 541 prompts, greedy y corte en el primer token de fin de turno, útil para validar scripts de evaluación y medir la variabilidad entre trabajos de scoring.
- Estudio de efectos del preentrenamiento continuado multilingüe: analizar cómo un objetivo con preentrenamiento continuado en bengalí responde a una receta SFT en inglés, comparándolo con el modelo de familia base.
- Investigación sobre robustez de la receta: dado que la receta usa solo SFT sin ajuste de seguridad, sirve para estudiar el comportamiento de modelos sin alineación de seguridad en entornos controlados de laboratorio.
- No se recomienda su uso como asistente, en productos, ni en aplicaciones médicas, legales o financieras.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| IFEval (prompt-level strict) | 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 (`reference/a40_cut`) | 55,6 % |
| IFEval — objetivo sin ajustar | Misma configuración | 11,5 % |
| IFEval — primer 5 % del objetivo (T5) | Misma configuración | 34,0 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16 GB en bfloat16 (8.030.261.248 parámetros × 2 bytes, más overhead de KV cache); aproximadamente 8-9 GB en cuantización de 4 bits y 4-5 GB en 3 bits, no obstante las cuantizaciones no se han publicado.
- GPU recomendadas: NVIDIA H200 (usada en su entrenamiento), A100 40/80 GB, H100; válidas también GPUs de 24 GB como RTX 4090 en bfloat16 con activaciones moderadas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16 y en GPUs de 12-16 GB con cuantización de 4 bits o 8 bits.
- Opciones de despliegue: vLLM (protocolo de evaluación del benchmark: vLLM 0.31.0), transformers 5.x, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; llama.cpp/Ollama no están documentados, aunque el formato safetensors requeriría conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo consumió unas 3,6 GPU-horas en una H200 (0,2 GPU-horas para los primeros 156 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8bn-TN-100k (este) | 8,03 B | No disponible (entrenado a 1.024 tokens) | 55,6 % | Meta Llama 3 Community License | Hugging Face, safetensors |
| BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1 (objetivo sin ajustar) | 8 B (familia Llama 3) | No disponible | 11,5 % | No disponible en la información proporcionada | Hugging Face |
| `l8bn` con primer 5 % de la receta (T5) | 8 B (misma familia) | No disponible | 34,0 % | No disponible en la información proporcionada | No disponible en la información proporcionada |
| matched-ports-anon/Llama-3-8B-donor-B-100k (donante) | 8 B (familia Llama 3) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; no es un producto conversacional ni debe usarse como asistente o en producción.
- Solo SFT: no hay optimización de preferencias, ajuste de seguridad ni evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla: en el artículo, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Variabilidad de scoring: repetir la evaluación del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; comparar métodos solo dentro de un mismo trabajo de scoring.
- Sesgo de la receta hacia IFEval: la mezcla incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que parte de la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Datos de entrenamiento mayoritariamente en inglés: no se midió la calidad en el idioma o dominio del objetivo (bengalí) más allá de las tareas informadas.
- La plantilla de chat usada por el benchmark es la de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; `chat_template.jinja` incluido aquí es la plantilla guardada con el tokenizer en el momento del entrenamiento y puede no coincidir.
- Es una copia en bfloat16; los pesos float32 no se publican, así que las diferencias respecto a ellos son del orden del redondeo en bfloat16.
- Licencia Meta Llama 3 Community License y su Política de uso aceptable: existen restricciones para uso comercial (por encima de 700 millones de usuarios activos mensuales se requiere licencia de Meta) y prohibiciones de uso detalladas en la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bn-TN-100k
- Modelo base (objetivo): https://huggingface.co/BanglaLLM/BanglaLLama-3-8b-unolp-culturax-base-v0.0.1
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Instruct de familia (tokenizer y plantilla): https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia: LICENSE (en el repositorio del modelo)
- Política de uso: USE_POLICY.md (en el repositorio del modelo)
