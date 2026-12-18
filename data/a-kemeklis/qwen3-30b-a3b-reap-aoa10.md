# a-kemeklis/qwen3-30b-a3b-reap-aoa10

## Resumen

`a-kemeklis/qwen3-30b-a3b-reap-aoa10` es un conjunto de variantes podadas por expertos del modelo MoE `Qwen/Qwen3-30B-A3B-Base` (48 capas MoE con 128 expertos por capa y enrutamiento top-8). La poda se ha realizado con la técnica REAP (Router-weighted Expert Activation Pruning, Lasby et al., 2025, Cerebras, arXiv:2510.13999), que elimina los expertos con menor puntuación media de activación ponderada por el router y renumera los supervivientes sin reentrenar.

El autor calibra la poda con texto filtrado por edad de adquisición (AoA<10) procedente de Nemotron-CC, con el objetivo de medir cuánto puede reducirse el modelo manteniendo el rendimiento en benchmarks de sentido común restringidos a vocabulario temprano. El repositorio incluye seis variantes con distintos porcentajes de poda (25 %, 50 %, 62,5 % y 75 %), además de dos controles: poda aleatoria al 50 % y poda por frecuencia de enrutamiento al 50 %.

Su relevancia radica en que documenta de forma reproducible una comparación entre criterios de poda de expertos en MoE: REAP frente a frecuencia de enrutamiento y poda aleatoria. El resultado principal es que, para el objetivo AoA<10, la poda por frecuencia supera claramente a REAP al 50 % (61,5 frente a 51,2 en CSQA-cloze), lo que ilustra un fallo conocido de REAP cuando la distribución de calibración es estrecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3MoeForCausalLM`), 48 capas MoE, enrutamiento top-8 |
| Parametros totales | 30,53B (base sin podar); variantes: 23,28B (25 %), 16,03B (50 %), 12,40B (62,5 %), 8,78B (75 %) |
| Parametros activos | ~3,3B en todas las variantes |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es `Qwen3-30B-A3B-Base` (revisión `1b75feb79f60b8dc6c5bc769a898c206a1c6a4f9`), un transformer de mezcla de expertos con 48 capas MoE, 128 expertos por capa y enrutamiento top-8 con softmax renormalizado. Las variantes se obtienen eliminando expertos según la puntuación REAP:

S_j = media_x [ g_j(x) · ‖f_j(x)‖₂ ]

donde g_j(x) es el peso de router aplicado y f_j(x) la salida del experto. Se eliminan los expertos con menor S_j en cada capa, se borran sus pesos y sus filas del router, y los expertos supervivientes se renumeran de 0 a K-1 conservando el orden original. El top-k sigue siendo 8 sobre los K supervivientes. Atención, embeddings y normas no se modifican, y no hay ajuste fino posterior a la poda.

La calibración usa 1.024 secuencias de 2.048 tokens (2,1M tokens), empaquetadas con separadores EOS y sin padding, en bfloat16 sobre 1× H100. Para la variante `aoa10` se toman 8 ficheros parquet aleatorios del dataset `a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii` (4 de `kind=actual` y 4 de `kind=synthetic/diverse_qa_pairs`, semilla 0); para el control `random`, 3 ficheros parquet aleatorios de `a-kemeklis/nemotron-cc-hq-random-3B` (semilla 0). La reconstrucción local de cada variante es determinista y byte-idéntica a los shards publicados; la variante `reap-aoa10-75` produce logits idénticos (max |Δ| = 0) a podar el modelo base en memoria.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3-30B-A3B-Base.
- Razonamiento y respuesta a preguntas de sentido común (evaluado en CSQA-cloze con 5 opciones).
- Herencia de las capacidades del modelo base Qwen3 MoE, aunque no se documentan explícitamente en la model card.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think en la información disponible.
- Capacidades multilingües: no disponible (el tag de idioma es únicamente `en`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre poda de expertos en MoE: el repositorio permite reproducir la comparación entre REAP, poda por frecuencia y poda aleatoria con un protocolo fijo (lm-eval 0.4.13, transformers 4.51.3, bf16, 0-shot, batch 32, semilla 1234, 1× H200) y verificar la reproducibilidad byte a byte de los checkpoints.
- Evaluación de modelos restringidos a vocabulario temprano (AoA<10): las variantes están calibradas y evaluadas sobre CSQA-cloze filtrado por AoA<10, por lo que sirven para estudiar cómo degrada la poda el rendimiento en dominios de vocabulario sencillo.
- Despliegue con menor huella de memoria: la variante `reap-aoa10-25` (23,28B totales, ~3,3B activos) reduce el peso en disco y VRAM frente al base manteniendo una caída moderada de 4,7 puntos en CSQA-cloze, útil cuando el presupuesto de memoria es limitado.
- Estudio de distribuciones de calibración: los controles `reap-random-50` y `freq-aoa10-50` permiten analizar el efecto de la distribución de calibración y del criterio de selección sobre el rendimiento final.
- Análisis de enrutamiento de expertos: el fichero `reap_info.json` de cada variante lista los índices originales de los expertos conservados por capa, lo que facilita estudios de especialización y cobertura de enrutamiento (por ejemplo, la cobertura del 67,6 % de enrutamientos AoA<10 en REAP-50 frente al 95,3 % en frecuencia-50).
- Base para experimentos de recuperación tras poda: al ser checkpoints estándar `Qwen3MoeForCausalLM` con `num_experts` = K, pueden cargarse directamente en transformers y usarse como punto de partida para ajuste fino posterior.

## Benchmarks y rendimiento

Resultados en CommonsenseQA cloze filtrado por AoA<10 (n = 512, 5 opciones, azar 20 %; lm-eval 0.4.13, transformers 4.51.3, bf16, 0-shot, batch 32, semilla 1234, 1× H200). Δ es la diferencia pareada por ítem frente al modelo sin podar ± error estándar.

| Variante | Expertos/capa | Parámetros totales | CSQA-cl acc | Δ vs sin podar |
|---|---|---|---|---|
| Sin podar (baseline) | 128 | 30,53B | 62,1 | – |
| `reap-aoa10-25` | 96 | 23,28B | 57,4 | −4,7 ± 1,6 |
| `reap-aoa10-50` | 64 | 16,03B | 51,2 | −10,9 ± 2,0 |
| `reap-aoa10-62` | 48 | 12,40B | 43,6 | −18,6 ± 2,2 |
| `reap-aoa10-75` | 32 | 8,78B | 28,1 | −34,0 ± 2,4 |
| `reap-random-50` | 64 | 16,03B | 43,6 | −18,6 ± 2,2 |
| `freq-aoa10-50` | 64 | 16,03B | 61,5 | −0,6 ± 1,8 |

Referencia del modelo sin podar en el resto de tareas de la escalera de tamaños (mismo protocolo): HSwag 68,2; PIQA 79,9; COPA 93,8; COPA-tv 88,9; CSQA-MC 87,5; CSQA-cl 62,1; SIQA 52,9; Wino 73,1; Avg(6) 75,9. El resto de tareas no se ha ejecutado para las variantes REAP. En el repositorio hermano de poda por frecuencia, esta es sin pérdida hasta el 37,5 % (19,7B, Avg(6) 75,8 frente a 75,9) y pierde en SIQA y CSQA-MC al 50 %.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 bytes por parámetro total, es decir, ~61 GB para el base de 30,53B, ~46,6 GB para `reap-aoa10-25`, ~32,1 GB para las variantes al 50 %, ~24,8 GB para `reap-aoa10-62` y ~17,6 GB para `reap-aoa10-75`, más overhead de activaciones y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: el autor ha usado 1× H100 para la recolección de estadísticas y 1× H200 para la evaluación. Las variantes al 50 % o superiores podrían caber en GPU de 48 GB (A6000/L40S) en bf16, y las de 62,5 % y 75 % en GPU de 24-32 GB; no hay mediciones publicadas que lo confirmen.
- En GPU de consumo: no se documenta. Las variantes más pequeñas (`reap-aoa10-75`, 8,78B totales) podrían entrar en RTX 4090 de 24 GB en bf16 con overhead reducido, pero no está verificado en la información disponible.
- Opciones de despliegue: carga estándar con transformers (`AutoModelForCausalLM.from_pretrained` indicando el subfolder de la variante, `torch_dtype="bfloat16"`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | CSQA-cl (AoA<10) | Licencia |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Base | 30,53B | ~3,3B | no disponible | 62,1 | apache-2.0 |
| `reap-aoa10-50` | 16,03B | ~3,3B | no disponible | 51,2 | apache-2.0 |
| `freq-aoa10-50` | 16,03B | ~3,3B | no disponible | 61,5 | apache-2.0 |
| `reap-aoa10-75` | 8,78B | ~3,3B | no disponible | 28,1 | apache-2.0 |

La comparativa natural es frente al propio modelo base y frente a las variantes de poda por frecuencia del mismo autor (`a-kemeklis/qwen3-30b-a3b-freq-aoa10`). No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Degradación fuerte con la poda: REAP pierde 10,9 puntos en CSQA-cloze al 50 % y 34,0 puntos al 75 %, con un rendimiento del 28,1 % en la variante más agresiva, apenas por encima del azar (20 %).
- Sesgo del criterio REAP: la puntuación S_j no pondera el uso del experto, por lo que expertos fuera de dominio con pocos tokens AoA<10 pueden rankear alto por ruido. En `reap-aoa10-50` se conservan 185 de los 615 expertos que son ≥10× más usados en texto web aleatorio que en texto AoA<10.
- Cobertura de enrutamiento reducida: los expertos conservados en REAP-50 cubren el 67,6 % de los enrutamientos AoA<10, frente al 95,3 % de la poda por frecuencia.
- Evaluación incompleta: solo se ha evaluado CSQA-cloze para las variantes REAP; el resto de tareas de la escalera no se ha ejecutado, por lo que no se puede asumir un comportamiento uniforme.
- Idioma: el modelo está etiquetado únicamente como inglés (`en`); el rendimiento en castellano no está documentado.
- Sin ajuste fino posterior a la poda: las capacidades del modelo base pueden degradarse de forma no medida en tareas distintas de las evaluadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B-Base y de los datasets de calibración empleados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Tamaño del repositorio: 185,2 GB, ya que contiene las seis variantes completas; la descarga selectiva de un subfolder es necesaria para un uso práctico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-reap-aoa10
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Paper de REAP: https://arxiv.org/abs/2510.13999
- Dataset de calibración AoA<10: https://huggingface.co/datasets/a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii
- Dataset de calibración aleatoria: https://huggingface.co/datasets/a-kemeklis/nemotron-cc-hq-random-3B
- Dataset de evaluación de la escalera de tamaños: https://huggingface.co/datasets/a-kemeklis/aoa10-commonsense-open-model-size-ladder-evals
- Repositorio hermano de poda por frecuencia: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-freq-aoa10
