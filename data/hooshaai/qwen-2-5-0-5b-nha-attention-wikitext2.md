# Hooshaai/qwen-2.5-0.5b-nha-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-nha-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Hooshaai (Mohammad Taha Majlesi) dentro del proyecto NeuralOps "Attention Zoo". El modelo no es un entrenamiento desde cero: parte de los pesos de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de 18 de sus 24 capas por un operador de atención híbrido propio denominado `nha_attention` (`NativeHybridAttention`), manteniendo 6 capas con atención cuadrática completa como anclas.

El objetivo es explorar atención subcuadrática y destilación de conocimiento sobre un transformer pequeño (0,5B parámetros, 24 capas, hidden_size 896, 14 cabezas de consulta y 2 cabezas KV con GQA) y medir su impacto en perplejidad sobre WikiText-2. El resultado declarado por el autor es perplejidad infinita en validación, lo que indica que el proceso de sustitución y destilación no logró recuperar la distribución del modelo base.

Su relevancia es, por tanto, metodológica y de investigación: documenta de forma transparente una técnica de "cirugía de atención" sobre un modelo abierto con licencia MIT, con telemetría completa del proceso de destilación en dos etapas (389 pasos, 180,1 s, 18 GB de VRAM pico). No es un modelo apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `nha_attention` (`NativeHybridAttention`) y 6/24 capas con atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | ~0,5B (heredados de Qwen2.5-0.5B; hidden_size 896, 24 capas, 14 query heads, 2 KV heads, head_dim 64) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento de destilacion uso seq_len=512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 87,00 MB) mas `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB); requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia de atencion |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con GQA (14 cabezas de consulta, 2 cabezas KV, head_dim 64, hidden_size 896) y RoPE. Sobre esa base se aplica un patron de sustitucion `hybrid_3_1`: 18 de las 24 capas se transplantan con el operador `nha_attention` mediante un `QwenAttentionAdapter` que expande las cabezas KV 7x cuando es necesario y respeta el contrato de una unica proyeccion de salida (`o_proj`). Las 6 capas restantes conservan atencion cuadratica completa como anclas. El modulo `NativeHybridAttention` declara soporte para causalidad autoregresiva, bidireccionalidad, cross-attention, GQA y RoPE, y se registra como operador de atencion personalizado.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`), con `seq_len=512`, `grad_accum=4` y `topk=64`. La etapa 1 (alineamiento con backbone congelado) ejecuto 118 pasos en 54,3 s con `lm_head` bypassado y una perdida de MSE y coseno por capas con peso 0,25. La etapa 2 (destilacion multi-capa de representaciones) ejecuto 271 pasos en 125,5 s con peso 0,50. En total, 389 pasos en 180,1 s con un pico de VRAM de 18.046 MB en FP16 con parametros maestros en FP32. La perplejidad causal previa a la destilacion (etapa 0) era `inf` y la posterior tambien `inf`, con un delta `+nan`, lo que indica que el proceso no convergio a una distribucion utilizable.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada estructuralmente de Qwen2.5-0.5B, aunque el checkpoint no demuestra calidad utilizable (perplejidad infinita en WikiText-2).
- Soporte nominal de atencion causal, bidireccional y cross-attention en el operador `nha_attention`.
- Soporte de GQA y RoPE en el modulo de atencion sustituido.
- Capacidades conversacionales y de tool calling: no verificadas en este checkpoint; el pipeline declarado es `text-generation`.
- Modo de razonamiento o thinking: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como caso de estudio reproducible para evaluar si la sustitucion de bloques de atencion por operadores hibridos preserva la perplejidad en modelos de 0,5B, comparando el patron `hybrid_3_1` frente a alternativas.
- Reproduccion de destilacion de conocimiento en dos etapas: la telemetria publicada (389 pasos, 180,1 s, pico de 18 GB) permite replicar el pipeline de alineamiento y destilacion multi-capa sobre WikiText-2 con un coste de computo bajo.
- Desarrollo de librerias de atencion modular: el `QwenAttentionAdapter` y el registro `ATTENTION_REGISTRY` de NeuralOps se pueden usar como referencia para integrar operadores de atencion personalizados en `transformers` sin reescribir el modelo completo.
- Pruebas de carga de pesos quirurgicos: el flujo de carga via `load_surgeried_model` o mediante `apply_qwen_attention_surgery` mas `load_state_dict(strict=False)` es un ejemplo practico de gestion de checkpoints parciales de 87 MB.
- Docencia y divulgacion tecnica: el modelo documenta de forma transparente un fallo de entrenamiento (perplejidad `inf`, delta `+nan`), lo que lo convierte en material util para explicar metricas de destilacion y diagnosticos de convergencia.
- Benchmarking de infraestructura: por su tamano (0,5B, 87 MB de pesos de atencion) es adecuado para validar pipelines de carga, cuantizacion y despliegue en entornos de investigacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Modelo | Dataset / tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-nha-attention-wikitext2 | Salesforce/wikitext, wikitext-2-raw-v1, validation | Perplexity (Causal Language Modeling) | inf | No |
| qwen-2.5-0.5b-nha-attention-wikitext2 (etapa 0, pre-KD) | wikitext-2-raw-v1 | Perplexity | inf | No |
| qwen-2.5-0.5b-nha-attention-wikitext2 (post-KD) | wikitext-2-raw-v1 | Perplexity | inf | No |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico resultado declarado es perplejidad infinita en validacion de WikiText-2, con delta `+nan` respecto al baseline previo a la destilacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (0,5B parametros) y los pesos de atencion (87 MB), la inferencia en FP16 requiere del orden de 1-2 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- VRAM durante el entrenamiento de destilacion: 18.046 MB pico (FP16 autocast con parametros maestros FP32), segun la telemetria del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; el pico de entrenamiento de ~18 GB es compatible con GPU de 24 GB o superiores (por ejemplo, RTX 3090/4090, A5000, A10) y con A100/H100.
- Cabe en GPU de consumo: previsiblemente si en GPUs de 8 GB o mas para inferencia, aunque no hay dato confirmado.
- Opciones de despliegue: la model card documenta carga mediante `transformers` + `safetensors` y mediante la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-nha-attention-wikitext2 | ~0,5B | No disponible | Perplejidad inf (no verificado) | MIT | Hugging Face (66 descargas) |
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de ~0,5B (no identificados en la informacion) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa posible es con el modelo base Qwen2.5-0.5B, del que este checkpoint hereda arquitectura y tokenizer. No se dispone de datos de rendimiento del base en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Perplejidad infinita en WikiText-2: el checkpoint no ha convergido y no produce una distribucion de lenguaje utilizable; no debe usarse en produccion ni como sustituto del modelo base.
- Delta de perplejidad `+nan`: la metrica de recuperacion respecto al baseline previo a la destilacion es indefinida, lo que impide evaluar la mejora del proceso.
- Pesos parciales: el repositorio solo contiene `attention_weights.safetensors` (87 MB); es obligatorio cargar Qwen2.5-0.5B y aplicar la cirugia de atencion antes de cargar el estado, por lo que no es un checkpoint autonomo.
- Dependencia de codigo externo: la carga requiere `apply_qwen_attention_surgery` de `scripts.benchmarks.qwen_zoo_train_mix` o la libreria `neuralops`, no incluidas en el repositorio.
- Idioma: solo ingles declarado; no hay evaluacion multilingue.
- Contexto: no se documenta la longitud de contexto soportada; el entrenamiento se hizo con `seq_len=512`.
- Sesgos y alucinacion: no hay evaluacion de sesgos ni de tasas de alucinacion en la informacion disponible; dado que el modelo no converge, estos riesgos no son medibles.
- Licencia MIT: permisiva para uso comercial, pero el estado del modelo desaconseja cualquier uso productivo.
- Verificacion: los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-nha-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps (referenciada en la model card): https://github.com/tahamajs/NeuralOps
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
