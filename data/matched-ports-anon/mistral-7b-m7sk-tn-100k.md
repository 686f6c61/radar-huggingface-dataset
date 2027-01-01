# matched-ports-anon/Mistral-7B-m7sk-TN-100k

## Resumen

Mistral-7B-m7sk-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del objetivo `slovak-nlp/mistral-sk-7b` reentrenado con la receta de ajuste por instrucciones del benchmark (referencia T_N), es decir, un ajuste fino supervisado completo sobre 100.000 conversaciones del mix Tulu 3 SFT de OLMo 2.

El modelo parte de la familia Mistral-7B (base original `mistralai/Mistral-7B-v0.1`) y del modelo eslovaco continual-pretrained `slovak-nlp/mistral-sk-7b`. Su propósito es puramente de evaluación: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat contra un modelo realmente entrenado con la receta nativa.

Es relevante ahora porque sirve como referencia metodológica para reproducir resultados del benchmark y para analizar diferencias de pesos entre ejecuciones emparejadas. No es un producto conversacional ni un asistente utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral-7B) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (truncado); longitud nativa de Mistral-7B no indicada en la model card |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con las cuantizaciones estándar de vLLM/llama.cpp no documentadas en la model card) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors particionados (14.5 GB de repo), más `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un Mistral-7B estándar (transformer decoder-only con atención por ventana deslizante y RoPE) inicializado desde `slovak-nlp/mistral-sk-7b` en el commit `089497ae0d72018e9591895c54f774bf0b4a83a4`, que a su vez deriva de `mistralai/Mistral-7B-v0.1` en el commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`. Se realizó ajuste fino supervisado de todos los parámetros (TRL `SFTTrainer`, transformers 5.17.0), una sola época, 3.123 pasos de optimizador, batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, gradient clipping a 1.0, pico de learning rate 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16 y gradient checkpointing. Coste: unas 3.6 GPU-horas en una NVIDIA H200 por ejecución completa.

Los datos provienen de `allenai/tulu-3-sft-olmo-2-mixture-0225` (split train), mezclados con semilla 0, seleccionando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. La plantilla de chat usada es la de `mistralai/Mistral-7B-Instruct-v0.1` (sin turno de sistema; el turno system se pliega en el primer turno de usuario). La pérdida se aplica sobre tokens de prompt y respuesta, con truncado a 1.024 tokens. No hubo optimización de preferencias, ni tuning de seguridad, ni RLHF/DPO.

## Capacidades

- Generación de texto y ajuste por instrucciones básico (receta SFT con seguimiento de instrucciones).
- Soporte del modo de respuesta multi-turno según la plantilla de chat de Mistral-Instruct-v0.1.
- Mejora medible en seguimiento de instrucciones restringidas: IFEval (prompt-level strict) pasa del 3,5 % sin ajustar al 52,1 % tras el ajuste.
- No hay evidencia de soporte de tool calling / function calling, agentes, razonamiento multi-paso, visión o audio en la información disponible.
- Capacidades multilingües: no medidas; los datos de entrenamiento son mayoritariamente en inglés y no se reportan resultados en eslovaco.
- No dispone de modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo y ejecutar los scorers del benchmark (IFEval, etc.) para obtener las puntuaciones canónicas de referencia T_N.
- Evaluación de métodos de portado de vectores de chat: comparar una técnica de portado contra el modelo realmente entrenado con la receta nativa (esta referencia) y usar la fórmula (method − untuned)/(this model − untuned).
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar este checkpoint con el donante `matched-ports-anon/Mistral-7B-donor-B-100k` para estudiar cómo la adaptación al dominio del target afecta al ajuste posterior.
- Estudio de recepción de ajuste en modelos continual-pretrained: analizar por qué el portado "plain chat-vector" falla en los nueve targets de estrés (entre ellos `m7sk`, eslovaco).
- Referencia de "primer 5 %" (T5) y comparación con el modelo sin ajustar para trazar curvas de aprendizaje del ajuste.
- Protocolo de comparación con vLLM + lm-evaluation-harness 0.4.13 en bfloat16, decodificación greedy, para replicar los resultados del benchmark.

## Benchmarks y rendimiento

Datos disponibles únicamente para IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas al primer token de fin de turno, semilla 0, protocolo `reference/a40_cut`):

| Metrica | Valor |
|---|---|
| IFEval (prompt-level strict) | 52,1 % |
| Objetivo sin ajustar (slovak-nlp/mistral-sk-7b) | 3,5 % |
| Referencia T5 (primer 5 % de la receta) | 30,7 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14-15 GB de pesos más overhead de contexto y KV cache (cabe cómodamente en una GPU de 24 GB).
- GPU recomendadas: NVIDIA H200 para entrenamiento (3,6 GPU-horas por ejecución); para inferencia, cualquier GPU con ≥ 16 GB en bfloat16 (A100, H100, RTX 4090 con cuantización o contexto corto).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 o en GPUs de 12-16 GB con cuantización de 8 o 4 bits (no documentada específicamente para este checkpoint).
- Opciones de despliegue: vLLM 0.31.0 (usado por el benchmark en bfloat16, greedy), transformers 5.x (el config usa `rope_parameters` y `dtype`), llama.cpp/Ollama/TGI presumiblemente por compatibilidad con la familia Mistral-7B (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7sk-TN-100k (este) | 7,24 B | 1.024 (entrenamiento) | 52,1 % | Apache 2.0 | Hugging Face |
| slovak-nlp/mistral-sk-7b (sin ajustar) | 7 B | no disponible | 3,5 % | Apache 2.0 | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante) | 7 B | no disponible | no disponible | no disponible | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.1 (plantilla de referencia) | 7 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explícitamente que no es un producto conversacional ni debe usarse como asistente.
- Solo SFT: no hay optimización de preferencias ni tuning de seguridad; puede generar texto falso, dañino u ofensivo.
- Riesgo de alucinación no mitigado: sin evaluación de seguridad.
- Una sola receta y una sola semilla de entrenamiento; en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- La re-evaluación del mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; comparar métodos solo dentro de un mismo job de scoring.
- La receta incluye Persona-IF, diseñado para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de pretraining del target y IFEval.
- Datos de entrenamiento mayoritariamente en inglés; la calidad en eslovaco o en el dominio del target no se ha medido.
- Este checkpoint es una copia en bfloat16; los pesos en float32 no se han publicado (diferencias en el orden del redondeo bfloat16).
- Aviso legal: el uso está sujeto a la licencia Apache 2.0 y a los términos de uso aceptable del modelo base; se prohíben usos médicos, legales o financieros.
- La plantilla `chat_template.jinja` guardada es la del tokenizador en el momento del entrenamiento; el benchmark fijó un commit distinto de la plantilla de Mistral-Instruct-v0.1 para evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7sk-TN-100k
- Modelo base (target): https://huggingface.co/slovak-nlp/mistral-sk-7b
- Modelo de familia (base original): https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
