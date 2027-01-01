# matched-ports-anon/Llama-3-8B-l8zh-TN-300k-ro

## Resumen

Llama-3-8B-l8zh-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del objetivo `hfl/llama-3-chinese-8b` (variante china de Llama 3 de 8B) tras aplicar la receta de instruction tuning "300k-ro" del benchmark: 300.000 conversaciones del mixture SFT de Tulu 3 para OLMo 2, con pérdida únicamente sobre los tokens de respuesta.

El modelo no es un producto conversacional, sino una referencia nativa para reproducir las puntuaciones del benchmark y comparar métodos de portado de instruction tuning entre modelos emparentados. Su interés radica en que fija una línea base "entrenada de verdad" del objetivo, de modo que cualquier método que transfiera vectores de chat o pesos de ajuste pueda medirse contra el resultado real del fine-tuning.

Arquitectura transformer decoder-only de 8.030.261.248 parámetros (Llama 3 8B), ventana de contexto nativa de 8.192 tokens (aunque el entrenamiento truncó las secuencias a 1.024 tokens), pesos en safetensors en bfloat16, licencia Meta Llama 3 Community License y reparto de 16,1 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), derivado de `hfl/llama-3-chinese-8b` |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de contexto nativo; secuencias de entrenamiento truncadas a 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (la model card indica que los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Meta Llama 3 Community License (`llama3`) y Acceptable Use Policy |
| Formato de pesos | safetensors fragmentados, `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja`, `SHA256SUMS` |
| Precision de pesos | bfloat16 (copia redondeada al par más cercano de los pesos float32 de entrenamiento) |
| Libreria | transformers (config compatible con transformers 5.x: `rope_parameters`, `dtype`) |
| Tarea / pipeline | text-generation |

## Arquitectura y entrenamiento

Arquitectura Llama 3 de 8B (decoder-only, RoPE, GQA en la familia Meta Llama 3-8B), partiendo del checkpoint `hfl/llama-3-chinese-8b` en el commit `45418dec4493e8a6826bf68e3b5996320135f57a`, cuyos pesos de familia provienen de `NousResearch/Meta-Llama-3-8B`. El modelo donante de la misma familia es `matched-ports-anon/Llama-3-8B-donor-B-300k-ro`.

El entrenamiento es un fine-tuning supervisado completo (full fine-tune, un epoch) con TRL `SFTTrainer` y transformers 5.17.0: 9.301 pasos de optimizador (estado final), batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradient clipping en 1,0, learning rate máximo de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero en la duración completa de la ejecución. Pesos en float32 con autocast en bfloat16 y gradient checkpointing; semilla de entrenamiento 0 y semilla de datos 0. Se ejecutó en una única NVIDIA H200 por ejecución.

Los datos son el mixture SFT de Tulu 3 publicado con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclado con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan con turno de asistente y tienen como máximo 6.000 caracteres; tras descartar las que no dejaban ningún token de respuesta dentro del límite de longitud, se usaron 297.625. Se empleó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (tokenizer y template propios del donante) con la pérdida aplicada solo a los tokens de respuesta. La receta "300k-ro" se diferencia de la receta principal (sufijos `-100k`) en que emplea tres veces más datos y enmascara la pérdida para computarla únicamente sobre las respuestas.

## Capacidades

- Generación de texto en el marco de un formato conversacional definido por la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`.
- Instrucciones con restricciones verificables (categoría IFEval): el modelo incluye en su receta Persona-IF, orientada a los tipos de restricción que evalúa IFEval.
- Razonamiento y conocimiento general heredados del backbone Llama 3-8B y del checkpoint chino de partida.
- Capacidades multilingües: no medidas; la model card indica que los datos de entrenamiento son mayoritariamente en inglés y que no se ha medido la calidad en el idioma del objetivo.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; no hay evaluación de agentes.
- Modo de razonamiento o etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible (modelo solo de texto).
- No es un producto de chat: no incluye tuning de seguridad ni optimización de preferencias.

## Casos de uso

- Reproducción de las puntuaciones del benchmark: cargar el modelo en vLLM 0.31.0 en bfloat16 y evaluarlo con lm-evaluation-harness 0.4.13 de forma greedy, con respuestas cortadas en el primer token de fin de turno y semilla 0, para replicar los resultados publicados.
- Línea base nativa para métodos de portado de instruction tuning: comparar la puntuación de un método de portado (vectores de chat, diferencias de pesos) contra este modelo entrenado con la receta completa en el objetivo `hfl/llama-3-chinese-8b`, usando la métrica del benchmark (método − sin ajustar) / (este modelo − sin ajustar).
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar este checkpoint con el donante (`Llama-3-8B-donor-B-300k-ro`) y con el modelo base para estudiar el efecto del preentrenamiento continuado sobre el ajuste posterior.
- Investigación sobre recetas de SFT y enmascarado de pérdida: servir como muestra controlada de una receta con pérdida solo sobre tokens de respuesta y truncado a 1.024 tokens, replicable con semilla 0.
- Estudio de sensibilidad a la plantilla de chat: el repositorio incluye `chat_template.jinja` (la guardada con el tokenizer en entrenamiento), lo que permite analizar la diferencia entre esa plantilla y la plantilla fijada por el benchmark en `targets.json`.
- Auditoría de reproducibilidad de pesos: los archivos `SHA256SUMS` permiten verificar la integridad de cada fichero de safetensors y del tokenizer en entornos de evaluación.

## Benchmarks y rendimiento

| Evaluación | Resultado | Referencia |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0) | 63,8% | Objetivo sin ajustar: 22,4%; primer 5% del objetivo (469 pasos): 49,0% |

No se han publicado otros resultados de benchmarks en la información disponible. El número proviene de `results/readings/203/scores` del benchmark y corresponde a la receta más fuerte ("300k-ro").

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 16 GB solo para pesos, más caché KV y activaciones; en cuantización de 8 bits bajaría a ~8-9 GB y en 4 bits a ~5-6 GB (no publicado por el autor; estimación según 8.030.261.248 parámetros).
- GPU recomendadas por el autor: NVIDIA H200 para el entrenamiento (una por ejecución). Para evaluación del benchmark se empleó vLLM, sin GPU concreta especificada más allá de la comparación entre tipos de GPU.
- Compatibilidad con GPU de consumo: no verificada por el autor; por tamaño de pesos, una RTX 4090 (24 GB) permitiría inferencia en bfloat16 en un solo dispositivo sin cuantizar, y GPUs de 16 GB o menos requerirían cuantización.
- Opciones de despliegue: vLLM (versión del protocolo: 0.31.0) y transformers 5.x; la configuración usa `rope_parameters` y `dtype`, por lo que versiones antiguas de transformers no son compatibles.
- Latencia y throughput: no disponibles.
- Nota de evaluación: repetir la puntuación del mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU, por lo que las comparativas deben hacerse dentro de un mismo job de scoring.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8zh-TN-300k-ro (este) | 8,03B | 8.192 tokens nativos; entrenado a 1.024 | Referencia de benchmark (SFT 300k, pérdida en respuesta) | Meta Llama 3 Community License | Hugging Face, 0 descargas |
| hfl/llama-3-chinese-8b | ~8B | no disponible en la información | Base china de Llama 3 (modelo de partida) | no disponible en la información | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro | ~8B | no disponible en la información | Donante base entrenado con la misma receta (semilla 0) | no disponible en la información | Hugging Face |
| NousResearch/Meta-Llama-3-8B | ~8B | 8.192 tokens | Base de la familia | Llama 3 Community License | Hugging Face |

No se dispone de datos de benchmarks para las alternativas en la información proporcionada, por lo que la comparación se limita a origen y papel en el benchmark.

## Limitaciones y advertencias

- Uso previsto restringido: es una referencia de benchmark; la model card declara explícitamente fuera de alcance su uso como asistente o en cualquier producto, así como cualquier uso médico, legal o financiero.
- Sin tuning de seguridad: solo hubo SFT; no hay optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- Sesgos: no documentados en la información disponible, más allá de los heredados de los datos de entrenamiento (mayoritariamente en inglés) y del modelo base.
- Riesgo de alucinación: no evaluado; se deriva de un SFT puro sin verificación factual.
- Limitaciones de idioma: el idioma del objetivo es el chino (`l8zh`), pero los datos de entrenamiento son mayoritariamente en inglés y no se midió la calidad en chino más allá de las tareas reportadas.
- Contaminación: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval por construcción; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Variabilidad de medición: una única receta y una única semilla de entrenamiento; los pares de semillas del artículo movieron IFEval hasta 3,2 puntos.
- Plantilla de chat: el benchmark puntuó con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado, distinta de la `chat_template.jinja` guardada aquí con el tokenizer en tiempo de entrenamiento.
- Precisión: los pesos float32 no se publican; esta es una copia en bfloat16 con el redondeo equivalente al que aplica vLLM al cargar float32 en bfloat16.
- Restricciones de licencia comercial: aplica la Meta Llama 3 Community License y su Acceptable Use Policy; el modelo es derivado de Meta Llama 3 y publicado con "Built with Meta Llama 3".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8zh-TN-300k-ro
- Modelo base (objetivo del benchmark): https://huggingface.co/hfl/llama-3-chinese-8b
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
