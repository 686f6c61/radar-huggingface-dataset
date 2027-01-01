# matched-ports-anon/Qwen2.5-7B-q7h-TN-300k-ro

## Resumen

Qwen2.5-7B-q7h-TN-300k-ro es un checkpoint de referencia publicado por el autor anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata de la referencia nativa fuerte (T_N) del objetivo `q7h`, obtenida al aplicar la receta de ajuste por instrucciones del benchmark (300.000 ejemplos, pérdida solo sobre tokens de respuesta) sobre el modelo `matched-ports-anon/Qwen2.5-7B-q7h-target`, descendiente de Qwen/Qwen2.5-7B.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 7.615.616.512 parámetros y se distribuye en safetensors en bfloat16. Su propósito es estrictamente de evaluación y reproducción: permite comparar métodos de portado de ajuste entre modelos relacionados contra el modelo que realmente fue entrenado, no servir como producto conversacional.

Es relevante ahora porque fija una referencia reproducible (con sumas SHA256 por archivo y protocolo de evaluación concreto) para investigaciones sobre transferencia de vectores de chat y ajuste de instrucciones. El autor advierte explícitamente que no es un asistente: solo recibió SFT, sin optimización de preferencias ni ajuste de seguridad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 / Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (truncado a 1.024 tokens durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (publicado en bfloat16); compatible con esquemas estándar de vLLM y llama.cpp, aunque no documentados por el autor |
| Idiomas soportados | No disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B: transformer decoder-only con atención causal y RoPE, usando la configuración de transformers 5.x (`rope_parameters`, `dtype`) y atención eager en el entrenamiento. El ajuste fue full fine-tuning supervisado con TRL `SFTTrainer` (transformers 5.17.0), una época, 9.274 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto del trainer (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente 1.0), learning rate pico de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast en bfloat16 y gradient checkpointing; la versión publicada es una copia en bfloat16 con redondeo a par más cercano (el mismo que aplica vLLM).

Los datos son el split de entrenamiento de la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`), barajada con seed 0. Se seleccionaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; tras descartar conversaciones sin tokens de respuesta dentro del límite o cuyas respuestas no se pudieron localizar de forma fiable, quedaron 296.759. Se usó la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` (también su tokenizer), con pérdida solo sobre los tokens de respuesta y truncado a 1.024 tokens. Entrenamiento en una NVIDIA H200, semilla de entrenamiento 0 y semilla de datos 0. Respecto a la receta principal (`-100k`), esta versión triplica los datos y limita la pérdida a los tokens de respuesta.

## Capacidades

- Generación de texto en conversaciones de un solo turno o multi-turno cortas (hasta 1.024 tokens en el entrenamiento), con la plantilla de chat de Qwen2.5-Instruct.
- Seguimiento de instrucciones: es la capacidad evaluada con el benchmark, con una ganancia marcada de IFEval en el propio modelo (60,4 % frente al 16,6 % del objetivo sin ajustar).
- Razonamiento matemático solo en la medida en que el objetivo `q7h` (OpenWebMath, nivel difícil) lo conserve; el modelo es una referencia de evaluación, no un modelo matemático afinado específicamente.
- Compatible con tool calling en la medida en que la plantilla de chat de Qwen2.5-Instruct lo defina, pero no hay evaluación publicada de esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los datos de entrenamiento son mayoritariamente en inglés.
- No es un producto conversacional ni dispone de modo de razonamiento (`thinking`), visión o audio.

## Casos de uso

- Reproducción de resultados del benchmark: se carga con transformers 5.x o vLLM y se evalúa con los scorers del benchmark (protocolo greedy en bfloat16, vLLM 0.31.0 y lm-evaluation-harness 0.4.13) para reconstruir la referencia nativa T_N de la familia `q7h`.
- Cálculo de la fracción de una receta: la métrica del benchmark es (método − sin ajustar) / (este modelo − sin ajustar), por lo que este checkpoint se usa como denominador al puntuar métodos de portado.
- Comparación de métodos de transferencia de vectores de chat: se contrasta el rendimiento de un método de portado frente al modelo que sí se entrenó con la receta completa.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: las recetas se ejecutaron con los mismos lotes y en el mismo orden sobre la base de la familia y cada objetivo, lo que permite estudios de distancia de pesos y comparaciones controladas.
- Estudio de la varianza del entrenamiento: al ser una de las semillas de la receta, sirve como punto de referencia para medir la variabilidad entre semillas (hasta 3,2 puntos en IFEval en los pares del artículo).
- Calibración de protocolos de evaluación: permite cuantificar la variación de la puntuación al reevaluar el mismo modelo en distintos trabajos (1,7–2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos).
- Material educativo y metodológico en investigación sobre ajuste de instrucciones y sobre cómo el sobreajuste a una métrica (Persona-IF y los tipos de restricción de IFEval) omiten, o no, la ganancia observada.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Objetivo sin ajustar (`Qwen2.5-7B-q7h-target`) | 16,6 % |
| Primer 5 % del entrenamiento del objetivo (469 pasos) | 44,0 % |
| Este modelo (T_N, receta 300k-ro, 9.274 pasos) | 60,4 % |

Protocolo indicado por el autor: 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, seed 0, resultados en `results/readings/203/scores` del benchmark. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato del autor. Como orientación por tamaño (7,6 mil millones de parámetros), en bfloat16 se requiere aproximadamente 15,2 GB solo para pesos, más KV cache; en 8 bits alrededor de 8 GB y en 4 bits alrededor de 4–5 GB, sin contar la memoria del contexto.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; la evaluación del benchmark se hizo con vLLM en bfloat16, sin GPU específica documentada.
- Cabe en GPU de consumo: hipótesis razonada a partir del tamaño, no confirmada por el autor; en bfloat16 no cabe en GPU de 16 GB, y con cuantización de 4 bits sí podría caber en GPU de 12–16 GB.
- Opciones de despliegue: transformers 5.x (la configuración usa `rope_parameters` y `dtype`) y vLLM 0.31.0, ambos mencionados por el autor; el repo también declara `text-generation-inference` y `endpoints_compatible`; no se documenta soporte concreto de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (protocolo del benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-7B-q7h-TN-300k-ro) | 7,6 B | No disponible | 60,4 % | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| `matched-ports-anon/Qwen2.5-7B-q7h-target` | 7,6 B | No disponible | 16,6 % (sin ajustar) | Apache 2.0 (heredada base) | Hugging Face |
| `matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro` | 7,6 B | No disponible | No disponible en esta ficha | Apache 2.0 (heredada base) | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct` | 7,6 B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance: no debe usarse como asistente ni en ningún producto; tampoco en usos médicos, legales o financieros.
- Solo recibió SFT: no hay optimización de preferencias, ajuste de seguridad ni evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Alucinación: el autor no documenta tasas específicas, pero advierte que puede producir texto incorrecto; no hay benchmarks de veracidad.
- Sesgos: no cuantificados; los datos son mayoritariamente en inglés y de una sola mezcla, por lo que la calidad en otros idiomas o dominios no se midió.
- Restricción de métrica: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, de modo que la subida en IFEval es esperable por diseño; además, se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Variabilidad: una sola receta y una sola semilla; otros seeds movieron IFEval hasta 3,2 puntos, y reevaluar el mismo modelo en otra ejecución movió entre 1,7 y 2,2 puntos (hasta 3,0 entre tipos de GPU). Solo deben compararse métodos dentro de una misma ejecución de puntuación.
- Precisión: es una copia en bfloat16; los pesos en float32 no se publican, por lo que las diferencias con ellos están en el orden del redondeo bfloat16.
- Plantilla de chat: el benchmark puntuó a todos los modelos de la familia con la plantilla de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado, mientras que el `chat_template.jinja` de este repo es el guardado en el tokenizer durante el entrenamiento; pequeñas divergencias entre ambos pueden afectar a la reproducibilidad.
- Licencia de datos: el release de OLMo 2 de la mezcla SFT de Tulu 3 declara partes bajo ODC-BY, pero no una licencia única en su model card; conviene revisar los términos de cada subconjunto.
- Licencia del modelo: Apache 2.0, con las restricciones de uso aceptable del modelo base Qwen2.5-7B.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-TN-300k-ro
- Objetivo base del ajuste: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-target
- Modelo donante (`Qwen2.5-7B-donor-B-300k-ro`): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Modelo de la familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo de referencia para plantilla y tokenizer: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- No se ha encontrado en la búsqueda web enlace al artículo, al repositorio del benchmark ni a demos.
