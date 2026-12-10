# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

KVLink Glue-Calibration No-MoE DPO Adapters es un conjunto de adaptadores LoRA publicados por MATLOWAI sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un adaptador de 36,91 MiB (19,34 millones de parametros) que se acopla a la cara de consulta y decodificacion de la atencion del modelo base, sin modificar los pesos originales. Su objetivo es reducir la longitud de las trazas de razonamiento (etiquetas think) en tareas de composicion de KV multi-archivo, manteniendo intactas las "bricks" de cache KV del repositorio.

El adaptador se entrena con DPO puramente regularizado por KL (sft_weight = 0,0, beta = 0,35, MAX_SEQ_LEN = 16.384) sobre conjuntos de preferencias muy pequenos (51 pares en v3, 75 pares en v4). La innovacion principal es la invariancia del plumbing: la cache KV base se compila siempre con los pesos originales y el adaptador solo actua en el lector de consulta/decodificacion, lo que garantiza cero recompilacion de cache (KL base-KV = 0,000000 verificado).

Es relevante ahora porque propone una via para acortar el "over-thinking" en agentes de codigo sin invalidar caches de repositorio ya calculadas, un cuello de botella real en pipelines de agentes sobre codebases grandes. No obstante, el propio autor lo etiqueta como prototipo experimental temprano, no listo para produccion, con validacion limitada a Python SWE-bench Verified y una sola semilla en la evaluacion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer con atencion y Gated DeltaNet del modelo base Qwen4-35B-A3B; 212 objetivos de atencion y DeltaNet, include_moe = false |
| Parametros totales | 19.337.728 (adaptador); el modelo base Qwen4-35B-A3B no se distribuye en este repo |
| Parametros activos | no disponible (el adaptador no es MoE; el modelo base es A3B, pero no se detalla en la informacion) |
| Longitud de contexto | MAX_SEQ_LEN de entrenamiento = 16.384 tokens; contexto del modelo base no disponible |
| Tipos de cuantizacion | GGUF mencionado en tags; el adaptador se distribuye en safetensors; cuantizaciones concretas del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tag gguf en el repo |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre 212 modulos objetivo de atencion y Gated DeltaNet del modelo base Qwen4-35B-A3B, excluyendo explicitamente las capas MoE (include_moe = false). Se entrena con DPO regularizado por KL puro: sft_weight = 0,0, beta = 0,35 y longitud maxima de secuencia de 16.384 tokens. El conjunto de preferencias es muy reducido: 51 pares en la version v3 (26 pasos de optimizador) y 75 pares en v4 (38 pasos, un 46% mas de empuje). Los pares se construyen para penalizar trazas de razonamiento excesivamente largas en tareas de composicion de KV multi-archivo.

La innovacion tecnica central es la separacion entre la cache KV base y el lector. Las bricks de repositorio (.kvb, KVB2-FP8 y slots L1 Resident) se compilan siempre con los pesos base sin modificar, y el adaptador actua solo en la fase de consulta/decodificacion. Esto produce una invariancia de plumbing verificada con KL base-KV = 0,000000 en 18/18 (Stage 25B), 12/12 (Stage 26) y 12/12 (Stage 28B), es decir, cero recompilacion de cache. El autor reporta escalas de operacion diferenciadas: dpo_scale = 0,35 sobre L1 Resident y dpo_scale = 0,22 sobre Tier-2 Modular .kvb.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria de software (Python SWE-bench Verified), heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso con trazas de tipo think, cuyo consumo de tokens el adaptador busca comprimir.
- Composicion de KV multi-archivo y edicion de codebases completos mediante el ecosistema KVLink (intercambio mid-bus, reubicacion RoPE, eviccion en RAM).
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).
- Capacidades de agente: orientado a flujos de agente sobre repositorios con cache KV persistente.
- Capacidades multilingues: no disponible; la evaluacion se limita a Python.
- Modo thinking: si, orientado a reducir la longitud de las trazas think sin invalidar la cache.
- Vision y audio: no disponible.

## Casos de uso

- Agentes de codigo sobre repositorios grandes: el adaptador permite reutilizar bricks KV ya compiladas del repositorio mientras se acortan las trazas de razonamiento, reduciendo el coste de tokens por tarea sin recompilar cache.
- Edicion de multiples archivos en un mismo turno: con contexto de entrenamiento de 16.384 tokens y soporte de intercambio mid-bus, encaja en tareas de parcheo que abarcan varios ficheros de un codebase.
- Reduccion de coste en pipelines de CI/CD con agentes: la reduccion reportada de -21,3% en MeanGen y -37,6% en MedianGen a paridad exacta de aciertos (13/28 vs 13/28) se traduce en menos tokens generados por tarea en evaluaciones SWE-bench.
- Investigacion sobre over-thinking: util como banco de pruebas para estudiar la calibracion de trazas think con DPO de pocos pares y su efecto en latencia y coste.
- Prototipado de cache KV persistente: combinado con el detector de bucles think (kvlink-think-loop-detector-v1) y el cuaderno Colab, sirve para experimentar con intercambio de contexto sin recompilacion.
- Evaluacion comparativa de metodos de compresion de razonamiento: sus recibos por tarea en receipts/ (stage25a–stage29) permiten auditar y reproducir experimentos A/B pareados.
- No recomendado para produccion: el autor lo declara explicitamente no listo para produccion, por lo que su uso practico queda restringido a investigacion y validacion interna.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a evaluaciones propias del autor sobre Python SWE-bench Verified, no a benchmarks estandar comparables con otros modelos.

| Evaluacion | Resultado |
|---|---|
| ood28 (28 tareas no vistas, A/B pareado, 1 semilla, temp = 1,0) | Precision exacta 13/28 vs 13/28 (McNemar p = 1,00) |
| ood28, reduccion de tokens | MeanGen -21,3%; MedianGen -37,6% (Wilcoxon p = 0,0235) |
| eval12 (12 tareas) | 9/12 estricto T1 en L1 Resident (dpo_scale 0,35) y en Tier-2 Modular .kvb (dpo_scale 0,22) |
| Gate-1 invariancia de cache | KL base-KV = 0,000000 en 18/18, 12/12 y 12/12 |
| Latencia/throughput en demo (RTX PRO 6000 Blackwell) | TTFT 35,1 ms; 625 tok/s; parche 70,0 ms; eviccion 1,46 ms; 0 cortes a suelo de 65.536 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 36,91 MiB (repo de 0,2 GB), pero requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia; la VRAM depende de la cuantizacion del base, no disponible en la informacion.
- GPU recomendadas segun las demos del autor: RTX PRO 6000 Blackwell (sm_120a); el base de 35B con parametros activos A3B sugiere viabilidad en GPU de 24-48 GB con cuantizacion, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; el base de 35B requiere cuantizacion agresiva para GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (probado con UD-Q6_K_XL segun la demo), PEFT sobre el base; vLLM, Ollama y TGI no se mencionan en la informacion.
- Latencia y throughput estimados: 35,1 ms TTFT y 625 tok/s en RTX PRO 6000 Blackwell con el stack WARMIND; competicion mid-edit frente a llama.cpp reportada como 168 ms vs 2.964 ms (17,6x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVLink Glue DPO (este) | 19,34 M (adaptador) | 16.384 (entrenamiento) | DPO LoRA para comprimir trazas think sin invalidar cache KV | apache-2.0 | Hugging Face, prototipo |
| Qwen4-35B-A3B (base) | 35B totales (A3B) | no disponible | Modelo completo de codigo y razonamiento | no disponible | Hugging Face (Qwen) |
| Qwen3.8-27B-Q8_0 | 27B | no disponible | Modelo denso usado como validacion cruzada pendiente | no disponible | Hugging Face |

No hay datos de benchmarks comparables entre estos modelos en la informacion disponible; la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- Prototipo experimental temprano y no listo para produccion, segun el propio autor; resultados no replicados con multiples semillas (la validacion multi-semilla esta en curso).
- Entrenado con conjuntos de preferencias muy pequenos (51 y 75 pares), lo que limita la generalizacion.
- Evaluacion restringida a Python SWE-bench Verified; la validacion multilingue (Python/JavaScript/Rust) esta pendiente.
- La afirmacion principal es de reduccion de tokens a paridad de precision, no de mejora de precision; no debe interpretarse como ganancia de exactitud.
- Las escalas dpo_scale (0,35 y 0,22) se seleccionaron sobre eval12; solo 0,35 se pre-registro y bloqueo para ood28.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia apache-2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen4-35B-A3B, no disponible en la informacion.
- Dependencia del ecosistema KVLink (bricks .kvb, KVB2-FP8, L1 Resident) para aprovechar la invariancia de cache; sin ese stack, el beneficio principal no se materializa.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio GitHub: https://github.com/matlowai/KVLink
- Informe tecnico: https://matlowai.github.io/KVLink/
- Demos: https://matlowai.github.io/KVLink/#hero-race-video
- Cuaderno Colab: https://colab.research.google.com/github/matlowai/KVLink/blob/main/examples/kvlink_midbus_yoink_playground.ipynb
- Detector de bucles think: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
