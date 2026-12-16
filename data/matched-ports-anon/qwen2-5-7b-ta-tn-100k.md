# matched-ports-anon/Qwen2.5-7B-ta-TN-100k

## Resumen

Qwen2.5-7B-ta-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad` (una variante de Qwen2.5-7B adaptada al tamil mediante preentrenamiento continuado) reentrenado con la receta de ajuste supervisado del benchmark, con el objetivo de disponer de una referencia nativa con la que comparar metodos de portabilidad de vectores de chat.

El modelo parte de la familia Qwen2.5-7B de Alibaba y aplica un ajuste fino completo (full-parameter SFT) sobre 100.000 conversaciones del mixto Tulu 3 SFT de OLMo 2, con 3.125 pasos de optimizacion y un coste aproximado de 3,6 GPU-horas en una NVIDIA H200. Su proposito no es el de un asistente listo para produccion, sino el de servir como referencia reproducible (identificada como T_N en el benchmark) para medir la transferencia de instrucciones entre modelos emparentados.

Es relevante ahora porque el benchmark evalua nueve objetivos de estres, incluido el tamil, donde la transferencia directa de vectores de chat falla; este checkpoint permite reproducir las puntuaciones de referencia y comparar metodos de portabilidad contra el modelo realmente entrenado. La arquitectura es la de Qwen2.5-7B (transformer denso), con 7.615.616.512 parametros y pesos en safetensors en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), atencion eager |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento truncado a 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponibles oficialmente; los datos de entrenamiento son mayoritariamente en ingles y el objetivo del benchmark es tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), con `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` con hashes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B: un transformer denso con atencion eager, sin mezcla de expertos. El ajuste se realizo con TRL `SFTTrainer` sobre transformers 5.17.0, con pesos en float32 y autocast en bfloat16, gradient checkpointing y una copia final en bfloat16 (redondeo al par mas cercano, equivalente al que aplica vLLM al cargar los pesos float32 en bfloat16). No se publican los pesos en float32.

Los datos provienen del split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso la plantilla de chat y el tokenizer de `Qwen/Qwen2.5-7B-Instruct`, con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. La optimizacion fue SFT de parametros completos: una epoca, 3.125 pasos, batch efectivo de 32 (4 por dispositivo x 8 de acumulacion), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. No hubo optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad.

Como innovacion metodologica, el entrenamiento replica exactamente los mismos lotes en el mismo orden que en el modelo donante (`matched-ports-anon/Qwen2.5-7B-donor-B-100k`, la base entrenada con la misma receta y semilla 0), lo que permite analizar diferencias de pesos entre ejecuciones emparejadas. El coste fue de unas 3,6 GPU-horas en una H200 por ejecucion completa.

## Capacidades

- Generacion de texto conversacional en formato chat con la plantilla de Qwen2.5-7B-Instruct.
- Ajuste supervisado para seguir instrucciones y restricciones de formato; el benchmark reporta un 49,4% en IFEval (prompt-level strict) frente al 19,4% del objetivo sin ajustar.
- Razonamiento basico y respuesta a prompts multi-turno, limitado por el truncado de entrenamiento a 1.024 tokens.
- Capacidad multilingue heredada de Qwen2.5-7B, aunque los datos de SFT son mayoritariamente en ingles y no se midio calidad en tamil mas alla de las tareas del benchmark.
- No dispone de tool calling, function calling ni modo de razonamiento extendido documentados especificamente para este checkpoint.
- No dispone de capacidades de vision, audio ni agentes multi-paso documentadas.
- Sirve como referencia de evaluacion para metodos de portabilidad de vectores de chat entre modelos emparentados.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark (IFEval con 541 prompts, greedy, semilla 0) para obtener la linea base T_N contra la que se comparan metodos de portabilidad.
- Comparacion de metodos de portabilidad de chat-vector: usar este modelo como referencia nativa y calcular la cuota de cada metodo como (metodo - sin ajustar) / (T_N - sin ajustar), tal y como define el articulo.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes y orden con el donante, permite estudiar el efecto del preentrenamiento continuado en tamil sobre los pesos tras el mismo SFT.
- Investigacion sobre transferencia entre idiomas: evaluar como un modelo ajustado principalmente en ingles rinde en tamil en las tareas del benchmark, informando decisiones sobre datos de ajuste multilingues.
- Validacion de infraestructura de evaluacion: servir como modelo de control en pipelines de lm-evaluation-harness 0.4.13 y vLLM 0.31.0 para verificar reproducibilidad de puntuaciones entre trabajos de evaluacion.
- Estudio de estabilidad de entrenamiento: comparar este checkpoint con el objetivo sin ajustar (19,4% en IFEval) y con la referencia de primeros 5% (T5, 37,7%) para analizar la curva de aprendizaje de la receta.

## Benchmarks y rendimiento

| Benchmark | Objetivo sin ajustar | T5 (primer 5% propio) | Este modelo (T_N) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, semilla 0) | 19,4% | 37,7% | 49,4% |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para pesos mas margen de activaciones y cache KV; el tamano del repositorio es de 15,2 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 8-9 GB; con cuantizacion de 4 bits: alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100, H100 para evaluacion a gran escala; cabe en GPU de consumo como RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (version usada en el benchmark: 0.31.0), transformers 5.x (el config usa `rope_parameters` y `dtype`), y en general herramientas compatibles con safetensors y arquitectura Qwen2.5.
- Latencia y throughput: no disponibles en la informacion proporcionada; el benchmark evaluo de forma greedy en bfloat16, sin reportar metricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-ta-TN-100k (este modelo) | 7,6B | no disponible (entrenado a 1.024 tokens) | 49,4% | Apache 2.0 | Hugging Face, safetensors |
| atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad (objetivo sin ajustar) | 7,6B | no disponible | 19,4% | Apache 2.0 | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donante, base con la misma receta) | 7,6B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base de la familia) | 7,6B | 131.072 tokens (Qwen2.5-7B) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia citados en la model card; no se dispone de puntuaciones de benchmarks de los modelos alternativos mas alla de las indicadas.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explicitamente que no es un producto de chat y que queda fuera de alcance su uso como asistente o en cualquier producto, asi como usos medicos, legales o financieros.
- Solo recibio ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos.
- La reevaluacion del mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo deben compararse metodos dentro de un mismo trabajo de evaluacion.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio la calidad en tamil ni en el dominio del objetivo mas alla de las tareas reportadas.
- El truncado a 1.024 tokens limita el aprovechamiento de contextos largos en el ajuste.
- Es una copia en bfloat16; los pesos en float32 no se publican y las diferencias con estos son del orden del redondeo bfloat16.
- La plantilla de chat guardada con el tokenizer en entrenamiento puede diferir de la plantilla fijada en el benchmark (`chat_template_commit` en `targets.json`).
- Los datos de entrenamiento (Tulu 3 SFT de OLMo 2) tienen partes con licencia ODC-BY, la tarjeta no declara una licencia unica y algunos subconjuntos fueron generados por modelos de terceros cuyos terminos aplican; deben revisarse antes de cualquier uso mas alla de la investigacion.
- La licencia Apache 2.0 del modelo no exime de respetar los terminos de uso aceptable del modelo base Qwen2.5-7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-ta-TN-100k
- Modelo objetivo: https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad
- Modelo base de la familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Tokenizer y plantilla de chat de referencia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
