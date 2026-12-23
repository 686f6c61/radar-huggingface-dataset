# matched-ports-anon/Mistral-7B-m7yu-TN-100k

## Resumen

Mistral-7B-m7yu-TN-100k es un checkpoint de referencia publicado por el grupo anónimo matched-ports-anon como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `gordicaleksa/YugoGPT` (una familia derivada de Mistral-7B-v0.1, identificada en el benchmark como `m7yu`, variante serbo-croata) reentrenado con la receta de ajuste por instrucciones del propio benchmark, es decir, el artefacto T_N tras completar los 100.000 ejemplos del recetario.

El modelo parte de la arquitectura Mistral-7B (transformer decoder-only denso de 7.241.732.096 parámetros) y se ha sometido a un ajuste supervisado de parámetros completos (full fine-tune) sobre el split de entrenamiento de Tulu 3 SFT mixture de OLMo 2, con 3.123 pasos de optimizador y una ventana de truncado de 1.024 tokens. Su propósito es servir como referencia reproducible para evaluar métodos de portado de vectores de chat entre modelos emparentados, no como producto conversacional.

Su relevancia es metodológica: permite comparar puntuaciones de métodos de portado frente al modelo realmente entrenado con la receta, y analizar diferencias de pesos entre ejecuciones emparejadas (matched runs). El checkpoint se publica en bfloat16, con licencia Apache 2.0 y formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias truncadas a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el benchmark evalua en bfloat16 con vLLM) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en ingles; objetivo del benchmark identificado como serbo-croata) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), con config.json, generation_config.json, tokenizer y chat_template.jinja |
| Modelo base | gordicaleksa/YugoGPT @ 254ee66aebc46b483b1a3b4c2bfafb1d523dc18e |
| Familia base | mistralai/Mistral-7B-v0.1 @ 27d67f1b5f57dc0953326b2601d68371d40ea8da |
| Donante de familia | matched-ports-anon/Mistral-7B-donor-B-100k (base entrenada con la misma receta, semilla 0) |
| Dataset de entrenamiento | allenai/tulu-3-sft-olmo-2-mixture-0225 (split train), primeros 100.000 ejemplos tras filtrado |
| Precisión | bfloat16 (copia redondeada de los pesos float32 de entrenamiento) |
| Tamano del repo | 14.5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Mistral-7B-v0.1: un transformer decoder-only denso de 7.241.732.096 parámetros. El modelo se obtuvo mediante ajuste supervisado de parámetros completos (full-parameter SFT) utilizando TRL SFTTrainer con transformers 5.17.0, sobre el split de entrenamiento de allenai/tulu-3-sft-olmo-2-mixture-0225. El dataset se barajó con semilla 0 y se filtraron las conversaciones que terminan con turno de asistente y que no superan los 6.000 caracteres, quedando ligeramente por debajo de 100.000 ejemplos (3.123 pasos de optimizador en lugar de 3.125 por descartes de la plantilla).

La plantilla de chat empleada durante el entrenamiento es la de mistralai/Mistral-7B-Instruct-v0.1 (tokenizer y template de ese modelo); al no tener turno de sistema, este se pliega en el primer turno de usuario. La pérdida se calcula sobre tokens de prompt y respuesta, con truncado a 1.024 tokens. La optimización usó AdamW (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0), batch efectivo 32 (4 por dispositivo x 8 pasos de acumulación), learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero durante toda la ejecución. Los pesos se entrenaron en float32 con autocast en bfloat16 y gradient checkpointing. El coste computacional fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos).

## Capacidades

- Generación de texto conversacional en formato de chat siguiendo la plantilla de Mistral-7B-Instruct-v0.1.
- Seguimiento de instrucciones verificable con IFEval (59,0% prompt-level strict en la evaluación del benchmark).
- Razonamiento y respuesta multi-turno dentro de la ventana de truncado de entrenamiento (1.024 tokens).
- Capacidad de alineación mediante vectores de chat: el checkpoint sirve como referencia para portar vectores de chat entre modelos emparentados.
- No dispone de ajuste por preferencias (RLHF/DPO), ni de tuning de seguridad, ni de evaluación de seguridad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Referencia de benchmark para métodos de portado de vectores de chat: el checkpoint T_N permite calcular la puntuación canónica de referencia (share = (método - sin ajuste) / (este modelo - sin ajuste)) y comparar métodos de portado frente al modelo efectivamente entrenado con la receta.
- Reproducción de puntuaciones del benchmark: al publicarse los pesos y el protocolo (greedy, bfloat16, vLLM 0.31.0, lm-evaluation-harness 0.4.13, semilla 0), permite replicar los resultados de IFEval y verificar la consistencia entre ejecuciones.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir receta, datos, orden de batches y semilla con el donante de la familia, resulta adecuado para estudiar cómo el preentrenamiento continuado del objetivo modifica los pesos tras el SFT.
- Estudio de transferencia entre idiomas en familias Mistral: el objetivo del benchmark es una variante serbo-croata (`m7yu`) mientras los datos de entrenamiento son mayoritariamente en inglés, lo que permite analizar el efecto del portado de vectores de chat entre modelos emparentados con distinto preentrenamiento lingüístico.
- Investigación sobre recetas de ajuste por instrucciones: el uso de Tulu 3 SFT mixture con truncado a 1.024 tokens y batch efectivo 32, junto con la métrica IFEval, permite comparar recetas de SFT en un entorno controlado.
- Evaluación de robustez de benchmarks: las limitaciones documentadas (variación de hasta 3,2 puntos por semilla y hasta 3,0 puntos entre tipos de GPU) hacen que este checkpoint sea útil para estudiar la variabilidad de las puntuaciones en evaluaciones de modelos.

## Benchmarks y rendimiento

Evaluación canónica de referencia del benchmark (IFEval, prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0, protocolo `reference/a40_cut`):

| Modelo | IFEval prompt-level strict |
|---|---|
| Objetivo sin ajustar (untuned target) | 0,9% |
| Mistral-7B-m7yu-TN-100k (este modelo, T_N) | 59,0% |
| Objetivo con su propio primer 5% (T5) | 47,1% |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,5 GB de pesos, más overhead de activaciones y KV cache; el repo ocupa 14,5 GB en safetensors.
- GPU recomendadas: el benchmark evaluó con vLLM 0.31.0 en bfloat16; el entrenamiento se realizó en una NVIDIA H200. No se especifican GPU recomendadas para inferencia en la información proporcionada.
- Encaje en GPU de consumo: no disponible en la información proporcionada (no se documentan cuantizaciones ni requisitos de memoria para GPU de consumo).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7yu-TN-100k | 7.241.732.096 | no disponible | 59,0% | Apache 2.0 | Hugging Face (matched-ports-anon) |
| gordicaleksa/YugoGPT (objetivo sin ajustar) | no disponible | no disponible | 0,9% | no disponible | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante de familia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| mistralai/Mistral-7B-v0.1 (familia base) | 7.241.732.096 | no disponible | no disponible | Apache 2.0 | Hugging Face |

Los datos de contexto, benchmarks y licencia de los modelos comparados no están disponibles en la información proporcionada; solo se conocen los identificadores y la relación de familia descrita en la model card.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; no es un producto conversacional ni debe usarse como asistente en producción.
- Solo se aplicó SFT: no hay optimización por preferencias, ni tuning de seguridad, ni evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; comparar métodos solo dentro de un mismo job de evaluación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval derivada de la receta; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o dominio del objetivo más allá de las tareas reportadas.
- La plantilla de chat usada para puntuar en el benchmark es la de mistralai/Mistral-7B-Instruct-v0.1 en un commit fijado (campo `chat_template_commit` en `targets.json`), mientras que `chat_template.jinja` del repo es la plantilla guardada con el tokenizer en el momento del entrenamiento.
- Es una copia en bfloat16; no se publican los pesos en float32, por lo que las diferencias con estos son de redondeo a bfloat16.
- Restricciones de licencia: Apache 2.0 para el modelo; los datos de entrenamiento son la release de OLMo 2 de Tulu 3 SFT mixture, con partes ODC-BY y sin licencia única declarada en su card, y algunos subconjuntos generados por modelos de terceros cuyos términos aplican a sus salidas; hay que revisar esos términos antes de un uso comercial.
- Quedan fuera de alcance cualquier uso médico, legal o financiero y cualquier uso prohibido por las licencias o por los términos de uso aceptable del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7yu-TN-100k
- Modelo objetivo (base del fine-tune): https://huggingface.co/gordicaleksa/YugoGPT
- Familia base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante de familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
