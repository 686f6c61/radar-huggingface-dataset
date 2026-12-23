# matched-ports-anon/Llama-3-8B-l8tr-TN-100k

## Resumen

Llama-3-8B-l8tr-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un modelo conversacional de proposito general, sino la referencia T_N del benchmark: el modelo objetivo `ytu-ce-cosmos/Turkish-Llama-8b-v0.1` (un Llama 3 8B continuado en turco) tras aplicar la receta completa de ajuste supervisado del benchmark sobre 100.000 ejemplos.

El modelo parte de la familia Meta Llama 3 8B (via `NousResearch/Meta-Llama-3-8B` y el modelo turco de YTU), tiene 8.030.261.248 parametros y se distribuye en safetensors en bfloat16. Su proposito es permitir reproducir las puntuaciones de referencia del benchmark y comparar metodos de portabilidad de vectores de chat entre modelos emparentados, no servir como asistente en produccion.

Su relevancia es metodologica: proporciona la referencia "entrenada de verdad" contra la que se miden los metodos de portado, con una receta reproducible (datos, orden de lotes, semilla y pasos documentados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (truncado); longitud de contexto nativa de Llama 3: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior via vLLM/llama.cpp, no documentada por el autor) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son mayoritariamente en ingles y el modelo base es turco |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), bfloat16 |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3 con 8.030.261.248 parametros. El checkpoint se obtiene por ajuste supervisado completo (full-parameter SFT) del modelo `ytu-ce-cosmos/Turkish-Llama-8b-v0.1` (commit `8493b0c54fb98b35726dc9d500825d696c8cde4d`), que a su vez deriva de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`).

Datos y optimizacion: mezcla SFT de Tulu 3 en su version de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y con como maximo 6.000 caracteres. Se uso la plantilla de chat y el tokenizador de `NousResearch/Meta-Llama-3-8B-Instruct`, con perdida sobre tokens de prompt y respuesta y secuencias truncadas a 1.024 tokens. Entrenamiento con TRL `SFTTrainer` (transformers 5.17.0), una epoca, 3.125 pasos de optimizador, lote efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente 1.0, tasa de aprendizaje maxima 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Coste: aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa. El checkpoint publicado es una copia en bfloat16 (redondeo al par mas cercano) de los pesos float32; los pesos float32 no se publican.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat de Llama 3 Instruct.
- Seguimiento de instrucciones evaluado con IFEval (prompt-level strict, 541 prompts): 58,6% frente al 24,2% del objetivo sin ajustar.
- Conversacion multiturno limitada por el truncado a 1.024 tokens usado en entrenamiento.
- No dispone de optimizacion de preferencias (sin RLHF/DPO), ni ajuste de seguridad, ni evaluacion de seguridad.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no medida; los datos de entrenamiento son mayoritariamente en ingles.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con lm-evaluation-harness 0.4.13 en bfloat16 y decodificacion greedy, tal como especifica el protocolo del benchmark.
- Comparacion de metodos de portado de vectores de chat: usar este modelo como referencia T_N para calcular la cuota de cada metodo, definida como (metodo - sin ajustar) / (este modelo - sin ajustar).
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir receta, orden de lotes y semilla con el donante `matched-ports-anon/Llama-3-8B-donor-B-100k`, permite estudiar deltas de pesos atribuibles solo al modelo base.
- Estudio de la transferencia de ajuste de instrucciones entre modelos emparentados: comparar el efecto de la receta en el modelo turco frente al modelo base de la familia.
- Investigacion sobre sobreajuste a plantillas de evaluacion: la receta incluye Persona-IF, disenada para los tipos de restriccion que prueba IFEval, lo que permite analizar cuanto de la mejora es atribuible a esa parte del dataset.
- Referencia para validar pipelines de evaluacion: al publicarse con `SHA256SUMS` y configuracion fija, sirve para comprobar la reproducibilidad de un arnes de evaluacion propio.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy, seed 0) |
|---|---|
| Objetivo sin ajustar (`ytu-ce-cosmos/Turkish-Llama-8b-v0.1`) | 24,2% |
| Objetivo con el primer 5% de la receta (T5) | 40,1% |
| Este modelo (T_N, receta completa, 100.000 ejemplos) | 58,6% |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia para un modelo de 8.030.261.248 parametros, los pesos en bfloat16 ocupan aproximadamente 16 GB (el repositorio mide 16,1 GB); la cuantizacion a 8 bits o 4 bits reduce esa cifra, pero el autor no publica estimaciones.
- GPU recomendadas: el autor solo documenta el entrenamiento en una NVIDIA H200; no hay recomendaciones de inferencia.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers 5.x (la configuracion usa `rope_parameters` y `dtype`) y vLLM (el benchmark evaluo con vLLM 0.31.0). No se mencionan llama.cpp, Ollama ni TGI, aunque el tag del Hub incluye `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8tr-TN-100k | 8.030.261.248 | 1.024 tokens de entrenamiento | 58,6% | Meta Llama 3 Community License | Publico en Hugging Face |
| `ytu-ce-cosmos/Turkish-Llama-8b-v0.1` (objetivo sin ajustar) | no disponible | no disponible | 24,2% | no disponible en la informacion proporcionada | Publico en Hugging Face |
| `matched-ports-anon/Llama-3-8B-donor-B-100k` (donante) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Publico en Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explicitamente que no es un producto conversacional y que queda fuera de alcance su uso como asistente, en productos o en aplicaciones medicas, legales o financieras.
- Solo recibio ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla: en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos.
- Volatilidad de la evaluacion: reevaluar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; los metodos solo deben compararse dentro de un mismo trabajo de evaluacion.
- La receta contiene Persona-IF, escrita para los tipos de restriccion que prueba IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; la calidad en turco o en el dominio del modelo base mas alla de las tareas reportadas no se midio.
- El benchmark puntuo todos los modelos de la familia con la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` incluido aqui es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Es una copia en bfloat16; los pesos float32 no se publican y las diferencias respecto a ellos estan en el orden del redondeo de bfloat16.
- Licencia Meta Llama 3 Community License: restricciones de uso comercial y obligaciones de la Acceptable Use Policy; el modelo es derivado de Meta Llama 3.
- La licencia de los datos de entrenamiento (Tulu 3 SFT mixture, version OLMo 2) no esta unificada en su model card; algunas partes son ODC-BY.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8tr-TN-100k
- Modelo base: https://huggingface.co/ytu-ce-cosmos/Turkish-Llama-8b-v0.1
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo del benchmark: no disponible (anonimo para revision en el momento de la publicacion)
