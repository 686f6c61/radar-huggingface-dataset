# Hooshaai/qwen-2.5-0.5b-eat-wikitext2

## Resumen

`qwen-2.5-0.5b-eat-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` publicado por Hoosha AI (Mohammad Taha Majlesi) en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder original por bloques `EATBlock` (Efficient Attention Transformer with Progressive Token Pruning) del registro de atención de la librería NeuralOps. El resultado es un modelo híbrido de atención subcuadrática que conserva 6 capas de atención cuadrática completa como anclas, con el objetivo de validar la viabilidad de trasplantes de operadores de atención sobre modelos preentrenados.

El modelo se ha recuperado mediante destilación de conocimiento en dos etapas sobre el conjunto `Salesforce/wikitext` (`wikitext-2-raw-v1`), pasando de una perplejidad de 139,81 tras la cirugía a 26,79 tras 357 pasos de optimización. Con 495.138.688 parámetros y un tamaño de repositorio de 1,1 GB, es un banco de pruebas de bajo coste para investigar atención subcuadrática, no un modelo listo para producción.

Su relevancia actual es metodológica: demuestra que es posible reemplazar bloques de atención en un transformer preentrenado y recuperar calidad lingüística razonable con un presupuesto de entrenamiento muy reducido (180,3 segundos de optimización en una sola GPU), lo que abre la puerta a experimentación rápida con arquitecturas de atención alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con 18/24 capas de atención sustituidas por `EATBlock` (patrón híbrido 3:1) |
| Parametros totales | 495.138.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no confirma la ventana efectiva tras la cirugía) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente FP16/BF16; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,44 MB; `attention_weights.safetensors` 86,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (GQA 14:2, `head_dim=64`). Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1`: se trasplantan 18 de las 24 capas con `EATBlock` mediante el `QwenAttentionAdapter`, que gestiona la expansión 7x de cabezas KV cuando es necesaria y respeta el contrato de proyección única `o_proj`. Las 6 capas restantes, en los índices `[3, 7, 11, 15, 19, 23]`, mantienen atención cuadrática completa como anclas. El módulo `EATBlock` soporta causalidad, bidireccionalidad, cross-attention, GQA nativo y operador de atención personalizado; no usa RoPE de forma nativa según la tabla de capacidades del módulo.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `wikitext-2-raw-v1`. La etapa 1 (alineamiento con backbone congelado) ejecutó 108 pasos en 54,2 segundos con `lm_head` desactivado y pérdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 249 pasos en 125,8 segundos con peso 0,50. En total, 357 pasos y 180,3 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de VRAM de 18.712 MB en FP16 autocast con parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 139,81 (línea base cero-shot tras la cirugía) a 26,79, una delta de -113,01.

## Capacidades

- Generación de texto autoregresiva causal en inglés.
- Modelado de lenguaje y continuación de texto sobre corpus tipo WikiText.
- Soporte de operadores de atención subcuadrática con poda progresiva de tokens en 18 de las 24 capas.
- Compatibilidad con GQA nativo (14 cabezas de consulta, 2 KV) en las capas trasplantadas.
- Soporte de atención bidireccional y cross-attention a nivel de módulo `EATBlock` (no verificado en el checkpoint completo).
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) y mediante `transformers` con la función `apply_qwen_attention_surgery`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `EATBlock` frente a atención cuadrática completa en un modelo de 0,5B, con métricas de perplejidad ya publicadas (139,81 pre-KD frente a 26,79 post-KD) que permiten calibrar experimentos propios.
- Validación de pipelines de cirugía de atención: permite probar el `QwenAttentionAdapter`, el patrón `hybrid_3_1` y el contrato de proyección única `o_proj` antes de aplicarlos a modelos de mayor tamaño, reduciendo el coste de iteración a una sola GPU.
- Benchmarking de destilación de conocimiento: las dos etapas documentadas (alineamiento con backbone congelado y destilación multicapa) sirven como plantilla para medir cuántos pasos y qué peso de pérdida MSE/coseno son necesarios para recuperar perplejidad tras una cirugía arquitectónica.
- Docencia y divulgación sobre arquitecturas de atención: el modelo ilustra de forma concreta cómo se distribuyen capas híbridas 3:1 y qué efecto tiene preservar capas ancla en índices regulares.
- Pruebas de carga y compatibilidad de la librería NeuralOps: útil para verificar la API `neuralops.hub.load_surgeried_model` y el formato de artefactos (`model.safetensors` + `attention_weights.safetensors`) en entornos de integración continua.
- Experimentos de ablación de contexto: con `seq_len=512` durante el entrenamiento y sin confirmación de la ventana efectiva, el modelo permite estudiar la degradación de perplejidad al variar la longitud de secuencia en capas con poda progresiva de tokens.

## Benchmarks y rendimiento

| Modelo | Dataset / Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-eat-wikitext2 | wikitext-2-raw-v1 / validation | Perplejidad | 26,79 | No (declarado por el autor) |
| qwen-2.5-0.5b-eat-wikitext2 (pre-KD, Stage 0) | wikitext-2-raw-v1 / validation | Perplejidad | 139,81 | No (declarado por el autor) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta perplejidad en WikiText-2 y la telemetría de las dos etapas de destilación (108 + 249 pasos, 180,3 segundos totales, pico de 18.712 MB de VRAM).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (495M parámetros) más overhead de activaciones y caché KV; el entrenamiento documentado consumió 18.712 MB con FP16 autocast y parámetros maestros FP32, pero la inferencia es mucho más ligera.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; el entrenamiento documentado cabe en una GPU de 24 GB (el pico de 18.712 MB sugiere una RTX 3090/4090 o A5000).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria compartida, siempre que se use FP16 o cuantización.
- Opciones de despliegue: carga mediante `transformers` con `apply_qwen_attention_surgery` y `torch_dtype=torch.float16`; carga mediante `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF publicados limita el despliegue en entornos sin PyTorch.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es el entrenamiento (180,3 segundos para 357 pasos con `seq_len=512` y `grad_accum=4`), que no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-eat-wikitext2 | 495.138.688 | No disponible | 26,79 (validation, no verificado) | MIT | Hugging Face (65 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 494M aprox. | 32.768 tokens | No disponible en la informacion | Apache 2.0 (licencia del base, no confirmada en la ficha) | Hugging Face |
| Modelos de 0,5B con atención estándar (p. ej. variantes Qwen2.5-0.5B) | ~500M | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face |

La comparativa directa con el modelo base no es posible en términos de perplejidad porque la información proporcionada no incluye la métrica de `Qwen/Qwen2.5-0.5B` sin cirugía. La única referencia interna es la línea base post-cirugía pre-KD (139,81), que no equivale al modelo original. No se identifican en la información disponible otros checkpoints de la serie NeuralOps Attention Zoo con los que comparar.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no hay evidencia de capacidades multilingües.
- La perplejidad de 26,79 está declarada por el autor y marcada como no verificada (`verified: false`); no debe tratarse como resultado auditado.
- La ventana de contexto efectiva tras la cirugía no está documentada; el entrenamiento usó `seq_len=512`, por lo que el rendimiento más allá de esa longitud es incierto aunque el modelo base soporte 32.768 tokens.
- El módulo `EATBlock` no soporta RoPE de forma nativa según la tabla de capacidades, lo que puede afectar a la extrapolación posicional en secuencias largas.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad, factualidad ni tasas de alucinación.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B y ajustarse sobre WikiText-2, hereda los sesgos del corpus y del modelo base, pero no hay análisis publicado.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de uso comercial; la model card no aclara la interacción entre ambas.
- El modelo está pensado como banco de pruebas de investigación, no como modelo de producción: no hay soporte de tool calling, agentes ni cuantizaciones GGUF, y la librería `neuralops` es necesaria para cargar los pesos quirúrgicos.
- El repositorio tiene solo 65 descargas y 0 likes, lo que indica una validación comunitaria mínima.
- La carga requiere aplicar la cirugía de atención antes de cargar los pesos trasplantados; un `from_pretrained` directo sin `apply_qwen_attention_surgery` puede fallar o producir resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-eat-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
