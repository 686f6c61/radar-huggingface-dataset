# matched-ports-anon/Mistral-7B-m7fb-TN-300k-ro

## Resumen

Mistral-7B-m7fb-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del objetivo `m7fb` (Mistral-7B-v0.1-flashback-v2, un modelo de la familia Mistral-7B con preentrenamiento continuado en sueco) entrenado con la receta de instruction tuning "300k-ro" del benchmark: 300.000 ejemplos del mixture Tulu 3 SFT de OLMo 2, con pérdida únicamente sobre los tokens de respuesta.

El modelo deriva de `mistralai/Mistral-7B-v0.1` (arquitectura transformer densa de 7,24 mil millones de parámetros) a través de `timpal0l/Mistral-7B-v0.1-flashback-v2`. Su propósito es servir como referencia nativa (T_N) para medir métodos de portado de instruction tuning entre modelos relacionados: la puntuación del benchmark se normaliza como (método − no ajustado) / (este modelo − no ajustado). No es un producto de chat y no debe usarse como asistente en producción.

Es relevante ahora porque permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado contra el modelo realmente entrenado con la receta completa, lo que da una cota superior empírica del efecto del ajuste supervisado en unas condiciones controladas (mismos lotes, mismo orden, misma semilla).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral-7B-v0.1) |
| Parámetros totales | 7.241.732.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (secuencias truncadas); la ventana nativa del modelo base no se indica en la información disponible |
| Tipos de cuantización | No se publican pesos cuantizados; el repo contiene safetensors en bfloat16. Compatible con cuantización posterior (GGUF, AWQ, GPTQ) mediante herramientas externas, aunque no se documenta en la model card |
| Idiomas soportados | No disponibles (los datos de entrenamiento son mayoritariamente en inglés; el modelo base tiene preentrenamiento continuado en sueco) |
| Licencia | MIT (el modelo base Mistral-7B-v0.1 es Apache-2.0; se incluyen ambos textos de licencia) |
| Formato de pesos | safetensors fragmentados (sharded), bfloat16, con `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura transformer densa de la familia Mistral-7B-v0.1, partiendo del checkpoint `timpal0l/Mistral-7B-v0.1-flashback-v2` en el commit `9a20e93aad59872f99f30848abc826597b9d9cf5`, que a su vez deriva de `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`). El entrenamiento es un fine-tuning supervisado de parámetros completos (TRL `SFTTrainer`, transformers 5.17.0), una época, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con los valores por defecto del trainer (betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradiente recortado a 1,0), pico de learning rate 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero durante toda la ejecución. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Hardware: una NVIDIA H200 por ejecución.

Los datos son el mixture Tulu 3 SFT publicado con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclado con semilla 0; se seleccionaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Tras descartar conversaciones sin tokens de respuesta dentro del límite o rechazadas por la plantilla, se usaron 295.911. La plantilla es la de `mistralai/Mistral-7B-Instruct-v0.1` (tokenizador y plantilla usados en el entrenamiento); como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario. La pérdida se calcula únicamente sobre tokens de respuesta y las secuencias se truncan a 1.024 tokens. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad. El hermano donante de la familia, entrenado con la misma receta sobre el modelo base, es `matched-ports-anon/Mistral-7B-donor-B-300k-ro` (semilla 0).

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (plantilla de Mistral-Instruct-v0.1).
- Seguimiento de instrucciones con restricciones verificables: el benchmark reporta 61,7 % en IFEval (prompt-level strict, 541 prompts).
- Fine-tuning supervisado de parámetros completos que refuerza la adherencia al formato de turno y a restricciones de longitud/formato típicas de IFEval.
- No hay datos publicados sobre tool calling, function calling, razonamiento multi-paso, matemáticas o generación de código.
- Capacidades multilingües no evaluadas más allá de las tareas del benchmark; los datos son mayoritariamente en inglés.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de visión o audio.
- Capacidad especial: referencia nativa de benchmark para medir el efecto del portado de instruction tuning entre modelos de la misma familia.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluarlo en modo greedy en bfloat16 con lm-evaluation-harness 0.4.13 para verificar la puntuación IFEval de 61,7 % y la referencia T_N del objetivo `m7fb`.
- Comparación de métodos de portado: usar la puntuación de este modelo como denominador en la métrica (método − no ajustado) / (este modelo − no ajustado), de modo que cualquier técnica que transfiera vectores de chat desde el donante se mida contra el techo empírico del ajuste real.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores con `matched-ports-anon/Mistral-7B-donor-B-300k-ro` y con el objetivo sin ajustar para cuantificar cuánto del cambio de pesos aporta el ajuste frente a la arquitectura base.
- Investigación sobre plantillas de chat: al usar la plantilla de Mistral-Instruct-v0.1 con plegado de turno de sistema en el primer turno de usuario, sirve para estudiar el efecto de plantillas sin rol de sistema en la calidad de las respuestas.
- Estudio de robustez de semillas y ruido de evaluación: el modelo documenta variaciones de hasta 3,2 puntos en IFEval entre semillas de entrenamiento y de 1,7 a 3,0 puntos según el trabajo de scoring y el tipo de GPU, lo que lo hace útil como caso para diseñar protocolos de evaluación.
- Referencia para investigación en ajuste supervisado controlado: al fijar lotes, orden, learning rate y uniquement pérdida sobre respuesta, permite aislar el impacto de esos hiperparámetros frente a recetas más complejas.
- Generación de texto offline para pruebas internas de pipelines de evaluación: con 7,24 mil millones de parámetros cabe en GPU de consumo en bfloat16 y permite validar cadenas de inferencia sin recurrir a modelos de referencia más caros.

## Benchmarks y rendimiento

| Benchmark | Configuración | No ajustado | Primer 5 % del ajuste (469 pasos) | Este modelo (T_N) |
|---|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | bfloat16, vLLM 0.31.0, lm-evaluation-harness 0.4.13 | 3,5 % | 45,1 % | 61,7 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15 GB de pesos (14,5 GB de repositorio, pesos fragmentados en safetensors), más memoria para KV cache y activaciones; con 7,24 mil millones de parámetros y secuencias cortas (hasta 1.024 tokens según el entrenamiento) cabe holgadamente en GPUs de 24 GB.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento), A100 40/80 GB, H100; en consumo, RTX 3090 y RTX 4090 (24 GB) permiten inferencia en bfloat16 o fp16 con margen para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización o en bfloat16 con contexto corto; con cuantización de 4 bits cabría en tarjetas de 12–16 GB mediante herramientas externas no documentadas en la model card.
- Opciones de despliegue: transformers 5.x (la config usa `rope_parameters` y `dtype`), vLLM 0.31.0 (usado por el benchmark), text-generation-inference y endpoints-compatible; llama.cpp/Ollama no están documentados con pesos GGUF publicados.
- Latencia y throughput: no disponibles. El benchmark solo reporta que la evaluación se hizo en modo greedy en bfloat16 con vLLM 0.31.0 sobre NVIDIA H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7fb-TN-300k-ro (este) | 7,24 B | 1.024 tokens de entrenamiento | 61,7 % | MIT | Hugging Face, sin descargas ni likes en la ficha |
| timpal0l/Mistral-7B-v0.1-flashback-v2 | 7,24 B (misma familia) | No disponible | 3,5 % sin ajustar | MIT | Hugging Face (modelo base del ajuste) |
| matched-ports-anon/Mistral-7B-donor-B-300k-ro | 7,24 B | 1.024 tokens de entrenamiento | No disponible en el extracto | MIT (según la ficha del donante referido) | Hugging Face |
| mistralai/Mistral-7B-v0.1 | 7,24 B | No disponible en el extracto | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; fuera de alcance como asistente o en cualquier producto, y en usos médicos, legales o financieros.
- Solo fine-tuning supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una única receta y una única semilla: el propio artículo reporta desplazamientos de hasta 3,2 puntos en IFEval al reentrenar con otra semilla.
- Ruido de evaluación: rehacer el scoring en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; las comparaciones deben hacerse dentro de un mismo trabajo de scoring.
- La receta incluye Persona-IF, redactada para los tipos de restricción que evalúa IFEval, por lo que la ganancia en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos son mayoritariamente en inglés; la calidad en el idioma o dominio del objetivo (sueco) más allá de las tareas reportadas no se midió.
- La plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` se fijó a un commit en el benchmark (`chat_template_commit` en `targets.json`), mientras que `chat_template.jinja` aquí es la guardada con el tokenizador en el momento del entrenamiento; pueden no ser idénticas.
- Los pesos publicados son una copia en bfloat16 por redondeo al par más cercano; los pesos en float32 no se publican y las diferencias respecto a estos están al nivel del redondeo de bfloat16.
- La licencia del modelo es MIT, pero el uso queda sujeto también a los términos de uso aceptable del modelo base; el checkpoint hereda cualquier sesgo de `timpal0l/Mistral-7B-v0.1-flashback-v2` y de sus datos de preentrenamiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7fb-TN-300k-ro
- Objetivo base: https://huggingface.co/timpal0l/Mistral-7B-v0.1-flashback-v2
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
