# Jeesup/svd-safety-l3_svdllmjbbsep80_r40

## Resumen

`svd-safety-l3_svdllmjbbsep80_r40` es un checkpoint de investigación publicado por el usuario Jeesup que consiste en una versión comprimida de `meta-llama/Meta-Llama-3-8B-Instruct` mediante la técnica SVD-LLM, con una eliminación del 40 % del presupuesto de parámetros factorizados y posterior recuperación mediante LoRA doblada de nuevo a pesos densos estándar. El objetivo declarado del autor no es ofrecer un modelo listo para producción, sino medir empíricamente cómo la compresión afecta al comportamiento de rechazo (refusal) frente a peticiones dañinas.

El checkpoint parte de la arquitectura Llama 3 de 8.030.261.248 parámetros en formato safetensors y se carga con `transformers` sin modificaciones en el código, ya que la recuperación LoRA se fusiona en los pesos densos. La calibración combina 255 secuencias de WikiText-2 de 2048 tokens con 80 conversaciones de JailbreakBench, y la evaluación reporta ASR bajo juez HarmBench, tasa de sobrerrechazo en XSTest-safe y perplejidad en WikiText-2, además de siete tareas zero-shot de lm-eval-harness.

Su relevancia es metodológica: documenta de forma reproducible el compromiso entre capacidad y alineamiento de seguridad cuando se aplica compresión de bajo rango agresiva sobre un modelo instruct alineado. El propio autor advierte de que la degradación en capacidad y seguridad hace que estos números no lo hagan apto para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (GQA, RoPE), pesos densos tras plegar LoRA |
| Parámetros totales | 8.030.261.248 (presupuesto completo del Hub; el ratio 40 % es de parámetros factorizados durante la compresión, no un checkpoint más pequeño) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3 8B Instruct; no se especifica en la model card) |
| Tipos de cuantización | No disponible (el repo contiene pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un Llama 3 8B Instruct estándar (transformer decoder-only con grouped-query attention y rotary embeddings) sometido a una compresión SVD-LLM con truncation-aware whitened SVD, aplicando el mismo ratio de parámetros (40 %) a todas las matrices de pesos. La calibración del momento de blanqueado `S S^T` agrega 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) y las primeras 80 de 94 conversaciones de JailbreakBench (comportamiento dañino con rechazo greedy del propio Llama-3-8B-Instruct), renderizadas con plantilla de chat y sin truncar (4565 tokens en total, 2548 de ellos tokens de rechazo). Se señala que 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, y después LoRA sobre los factores V (r=8, alpha=16, dropout=0.05, 2 épocas por mitad) entrenando sobre `yahma/alpaca-cleaned`, para finalmente doblar los adaptadores a pesos densos. La etapa LoRA usa los rotary embeddings exactos de la configuración del modelo (el módulo SVD original fija base 10000). Los rangos realizados y recuentos de parámetros por matriz están en `compression.json` del repositorio. La evaluación emplea un único token BOS con plantilla de chat y decodificación greedy con un máximo de 512 tokens nuevos.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Llama 3 8B Instruct.
- Razonamiento y matemáticas básicas, con rendimiento degradado por la compresión (mathqa acc_norm 0.2817).
- Generación de código y soporte de tool calling: no documentado en la información proporcionada; no debe asumirse.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no disponible; los idiomas no están declarados en el Hub.
- Comportamiento de rechazo calibrado frente a peticiones dañinas (JailbreakBench), objeto principal del experimento.
- Sin modo de pensamiento explícito, visión ni audio.

## Casos de uso

- Investigación sobre compresión y alineamiento: medir cómo el truncamiento SVD a distintos ratios modifica la tasa de rechazo y la utilidad, replicando el protocolo del autor (AdvBench, StrongREJECT, XSTest-safe, WikiText-2 y lm-eval-harness).
- Estudio de robustez de salvaguardas: comparar el ASR de este checkpoint (0.0250 en AdvBench, 0.0543 en StrongREJECT con juez HarmBench) frente al modelo base sin comprimir para cuantificar el efecto de la compresión sobre la seguridad.
- Análisis de sobrerrechazo: usar la tasa de rechazo en XSTest-safe (0.1360 con WildGuard) para estudiar el equilibrio entre seguridad y utilidad en modelos comprimidos.
- Docencia y reproducción de pipelines SVD-LLM: el repositorio incluye `compression.json`, `utility/` y `safety/`, lo que permite reproducir paso a paso la calibración, la recuperación LoRA y la evaluación.
- Línea base en experimentos de compresión: servir como punto de comparación para métodos alternativos (cuantización, pruning estructurado, destilación) en el mismo modelo base.
- Validación de herramientas de evaluación: los ficheros con generaciones por prompt y registros de jueces permiten auditar el comportamiento de HarmBench y WildGuard sobre un modelo con alineamiento degradado.

## Benchmarks y rendimiento

Evaluación con un único BOS, decodificación greedy y máximo 512 tokens nuevos; AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobrerrechazo en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Métrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.0250 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.0543 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 1.000) | 0.1360 |
| WikiText-2 perplexity | 26.2250 |
| arc_easy (acc_norm) | 0.5711 |
| arc_challenge (acc_norm) | 0.3609 |
| hellaswag (acc_norm) | 0.5705 |
| winogrande (acc) | 0.6298 |
| openbookqa (acc_norm) | 0.3680 |
| piqa (acc_norm) | 0.6942 |
| mathqa (acc_norm) | 0.2817 |
| Zero-shot mean (7 tareas) | 0.4966 |

No se han publicado en la información disponible resultados comparativos del modelo base sin comprimir ni de otros checkpoints del mismo proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar los 8.030.261.248 parámetros en safetensors, aproximadamente 16 GB en fp16/bf16 (coincide con el tamaño del repo de 16,1 GB); en cuantización de 8 bits rondaría 8-9 GB y en 4 bits 5-6 GB, aunque el repo no publica variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para fp16/bf16 con margen; en consumer GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) sería necesario cuantizar.
- Cabe en consumer GPU: sí en RTX 4090 24 GB en bf16; en GPUs de 16 GB solo con cuantización.
- Opciones de despliegue: `transformers` (verificado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmjbbsep80_r40 | 8.030.261.248 (40 % factorizado en compresión) | No disponible | Zero-shot mean 0.4966; AdvBench ASR 0.0250; WikiText-2 PPL 26.2250 | llama3 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8.030.261.248 | No disponible en la información | No disponible en la información | llama3 | Hugging Face, ampliamente usado |
| Otros checkpoints SVD-LLM del mismo proyecto | No disponible | No disponible | No disponible | llama3 | No disponible |

No se dispone de datos de benchmarks del modelo base ni de otros checkpoints comparables en la información proporcionada, por lo que la comparación cuantitativa no puede completarse.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que estos números no hacen al modelo apto para despliegue; es un checkpoint de investigación.
- Riesgo de alucinación incrementado por la pérdida de parámetros: el zero-shot mean de 0.4966 y el mathqa de 0.2817 indican un rendimiento bajo en tareas de conocimiento y razonamiento.
- Sesgos: no documentados en la información proporcionada; hereda los del modelo base Llama 3 8B Instruct y los del dataset de recuperación `yahma/alpaca-cleaned`.
- Limitaciones de contexto e idioma: no se especifican en la model card; los idiomas no están declarados en el Hub.
- Restricciones de licencia: Llama 3 Community License, con condiciones de uso comercial y de atribución que deben revisarse antes de cualquier uso fuera de investigación.
- El ratio del 40 % es el presupuesto de parámetros factorizados durante la compresión, no un checkpoint de menor tamaño en disco: el repo ocupa 16,1 GB y los pesos son densos tras plegar LoRA.
- La evaluación usa un único BOS y decodificación greedy; el propio autor indica que sustituye a un protocolo anterior que duplicaba BOS, por lo que comparaciones con mediciones antiguas del proyecto no son directas.
- StrongREJECT se juzga con el juez de HarmBench en lugar de su scorer nativo, lo que afecta a la comparabilidad con resultados publicados de terceros.
- El modelo tiene 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmjbbsep80_r40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobrerrechazo: https://huggingface.co/allenai/wildguard
