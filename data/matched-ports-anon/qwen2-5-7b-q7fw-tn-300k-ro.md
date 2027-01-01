# matched-ports-anon/Qwen2.5-7B-q7fw-TN-300k-ro

## Resumen

Qwen2.5-7B-q7fw-TN-300k-ro es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon`, asociado al benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo `Qwen2.5-7B-q7fw-target` (derivado de `Qwen/Qwen2.5-7B` tras un preentrenamiento continuado sobre FineWeb) entrenado con la receta de ajuste por instrucciones del benchmark, en su versión más fuerte: 300.000 ejemplos supervisados con pérdida únicamente sobre los tokens de respuesta.

El modelo tiene 7.615.616.512 parámetros en pesos completos y se distribuye en safetensors por shards con copia en bfloat16 de los pesos de entrenamiento en float32. Su propósito no es el uso como asistente, sino servir como referencia nativa (`T_N`) para reproducir las puntuaciones del benchmark y comparar métodos de portado de instrucciones entre modelos de la misma familia.

Es relevante para investigadores que trabajen en transferencia de ajuste entre modelos emparentados y en análisis de diferencias de pesos entre ejecuciones emparejadas, no para despliegues de producto. El ajuste fue supervisado con la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` y el conjunto Tulu 3 SFT (mixture de OLMo 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 (atención eager) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrenamiento truncado a 1.024 tokens) |
| Tipos de cuantizacion | No disponible en la model card; pesos liberados en bfloat16 |
| Idiomas soportados | No disponible (datos de entrenamiento mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por shards, config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2.5 decoder-only de 7B parámetros, con atención eager. Parte del modelo objetivo `matched-ports-anon/Qwen2.5-7B-q7fw-target` (base `Qwen/Qwen2.5-7B` en el commit `d149729398750b98c0af14eb82c78cfe92750796`), que a su vez fue sometido a preentrenamiento continuado sobre FineWeb. El ajuste se realizó con supervisión completa de parámetros (full fine-tuning) mediante TRL `SFTTrainer` con transformers 5.17.0.

Los datos provienen del conjunto `allenai/tulu-3-sft-olmo-2-mixture-0225` (split train), barajado con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y con un máximo de 6.000 caracteres; tras filtrar conversaciones sin tokens de respuesta dentro del límite de longitud o con respuestas no localizables de forma fiable, se usaron 296.759. Se aplicó la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct`, truncado a 1.024 tokens y pérdida solo sobre tokens de respuesta. La optimización fue de una época, 9.274 pasos, batch efectivo 32 (4 por dispositivo × 8 de acumulación), AdamW (betas 0.9/0.999, épsilon 1e-8, sin weight decay, gradiente recortado a 1.0), tasa máxima 5e-6 con 10 pasos de calentamiento y decaimiento lineal a cero. Se usaron pesos float32 con autocast bfloat16, gradient checkpointing y semillas de entrenamiento y de datos a 0. Cómputo: una NVIDIA H200 por ejecución.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla de `Qwen2.5-7B-Instruct`).
- Seguimiento de instrucciones con restricciones verificables (IFEval): el benchmark reporta 64.0% en prompt-level strict frente al 29.9% del objetivo sin ajustar.
- Razonamiento básico y respuesta de diálogo heredados del ajuste supervisado sobre Tulu 3 SFT.
- No dispone de RNHLF, DPO ni optimización de preferencias: no hay ajuste de seguridad.
- Sin capacidades de visión, audio ni multimodalidad documentadas.
- Soporte multilingüe no documentado; los datos de entrenamiento son mayoritariamente en inglés.
- Capacidad de tool calling o agentes: no disponible en la model card.
- Modo thinking: no disponible.

## Casos de uso

- Reproducción de puntuaciones del benchmark: cargar el modelo en vLLM 0.31.0 con bfloat16 y ejecutar las mismas evaluaciones (p. ej. IFEval con 541 prompts, greedy, semilla 0) para validar la referencia nativa `T_N`.
- Evaluación de métodos de portado de instrucción: usar este checkpoint como referencia frente a modelos derivados a los que se aplican métodos de transferencia de vectores de chat, calculando el share `(method - untuned) / (this model - untuned)` del benchmark.
- Análisis de diferencias de pesos: comparar los pesos del modelo objetivo sin ajustar con los de este checkpoint para estudiar qué parámetros cambian durante el ajuste supervisado emparejado.
- Investigación sobre preentrenamiento continuado: comparar el comportamiento de este modelo con su donante `Qwen2.5-7B-donor-B-300k-ro` (base entrenado con la misma receta y semilla 0) para aislar el efecto del preentrenamiento sobre texto web.
- Validación de pipelines de evaluación: ejecutar `lm-evaluation-harness` 0.4.13 sobre este modelo para verificar protocolos de evaluación en condiciones de decodificación greedy y cuantificación bfloat16.
- Estudio de variabilidad por semilla: servir como una de las referencias semilla 0 en experimentos sobre sensibilidad del ajuste a la semilla, que el paper documenta como hasta 3,2 puntos en IFEval.

## Benchmarks y rendimiento

| Benchmark | Modelo | Puntuacion | Protocolo |
|---|---|---|---|
| IFEval (prompt-level strict) | Qwen2.5-7B-q7fw-TN-300k-ro | 64.0% | 541 prompts, greedy, corte en primer token de fin de turno, semilla 0 |
| IFEval (prompt-level strict) | Objetivo sin ajustar (`q7fw-target`) | 29.9% | idem |
| IFEval (prompt-level strict) | Primer 5% del ajuste (469 pasos) | 49.5% | idem |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 15,2 GB con pesos bfloat16 (7.615.616.512 parámetros) o ~16 GB en GPU, más Kokkos/KV cache; no se publican estimaciones cuantizadas.
- GPU recomendadas: NVIDIA H200 (usada para entrenamiento); para inferencia en bfloat16, A100 40 GB, H100 80 GB, RTX 4090 24 GB (cabe con margen limitado).
- Cabe en GPU de consumo: RTX 3090/4090 (24 GB) con bfloat16 y KV cache reducida; en GPUs de 12-16 GB requeriría cuantización, no documentada por el autor.
- Despliegue: transformadores 5.x (config con `rope_parameters` y `dtype`) o vLLM 0.31.0. El benchmark usó vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en decodificación greedy y bfloat16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen2.5-7B-q7fw-TN-300k-ro | 7.615.616.512 | No disponible | Apache 2.0 | Checkpoint de referencia del benchmark |
| Qwen2.5-7B-q7fw-target | No disponible | No disponible | No disponible | Modelo objetivo sin ajustar del benchmark |
| Qwen2.5-7B-donor-B-300k-ro | No disponible | No disponible | No disponible | Donante (base entrenado con misma receta, semilla 0) |
| Qwen/Qwen2.5-7B | No disponible | No disponible | Apache 2.0 (modelo base) | Base no Instruct |

No se dispone de puntuaciones comparativas con modelos comerciales o de referencia en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; no es un producto de chat ni debe desplegarse como asistente.
- Ajuste supervisado exclusivamente, sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Riesgo de alucinación no medido; el modelo no ha sido evaluado en tareas de fiabilidad factual fuera del benchmark.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que el aumento en IFEval es esperado; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Una sola receta y una sola semilla: en los pares de semillas del paper, reevaluar con otra semilla desplazó IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: repetir la evaluación del mismo modelo en otro trabajo desplazó IFEval 1,7–2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; comparar métodos solo dentro de un mismo trabajo de evaluación.
- Datos de entrenamiento mayoritariamente en inglés; calidad en el idioma del objetivo o campos no documentados no medida.
- La plantilla de chat usada durante el entrenamiento es la de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; el `chat_template.jinja` incluido es el guardado con el tokenizer en el momento del entrenamiento.
- Es una copia en bfloat16; los pesos float32 no están publicados y las diferencias con los originales se sitúan en el redondeo bfloat16.
- Licencia Apache 2.0 (como el objetivo y `Qwen/Qwen2.5-7B`); los datos de entrenamiento provienen de la release de OLMo 2 del mixture Tulu 3 SFT (partes ODC-BY, sin licencia única declarada en su model card).
- Uso comercial restringido por los términos de uso aceptable del modelo base y de las licencias aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-target
- Donante de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-7B
- Conjunto de datos: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
