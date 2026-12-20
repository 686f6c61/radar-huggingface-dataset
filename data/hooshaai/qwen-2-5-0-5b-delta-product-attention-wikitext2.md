# Hooshaai/qwen-2.5-0.5b-delta-product-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-delta-product-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `delta_product_attention` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. El objetivo declarado es combinar atención subcuadrática de complejidad lineal con capas de atención softmax nativas que preserven la recuperación de contexto global.

El modelo mantiene la arquitectura base Qwen2.5-0.5B (24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 de clave/valor, 533.525.884 parámetros de pesos según los metadatos del Hub) y se distribuye en safetensors con licencia MIT. Su relevancia es metodológica: documenta un experimento de "cirugía de atención" con telemetría reproducible, no un modelo listo para producción.

El resultado medido es que la perplejidad del estudiante destilado en WikiText-2 es `inf` frente a 15,38 del profesor original, es decir, el checkpoint no converge tras el transplante y la destilación. Debe tratarse como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo Qwen2 con atención híbrida: 18/24 capas con `delta_product_attention` y 6/24 capas con GQA softmax nativa |
| Parametros totales | 533.525.884 (metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la evaluación se realizó con `seq_len=512` y RoPE con theta = 1.000.000 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16, 1017,66 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: 24 bloques de decoder, dimensión 896, 14 cabezas de consulta y 2 de clave/valor con GQA, dimensión de cabeza 64 y RoPE. Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `DeltaProductAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención softmax GQA preentrenada como anclas de recuperación. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 mediante el adaptador.

`DeltaProductAttention` es un operador de familia `gated` que mantiene estado mediante productos de reflexiones ortogonales de Householder acumuladas a lo largo de la secuencia, con isometría estricta, espectro acotado y preservación de norma. El despacho de kernels es de tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`, `seq_len=512`, `batch_size=8`, `grad_accum=4`). La etapa 1 (30 % del presupuesto, 2 pasos) congeló embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping 1.0) y pérdida `MSE + 0.25 * (1 - cos(h_s, h_t))`. La etapa 2 (70 %, 5 pasos) ajustó todos los flujos residuales con `lr=6.0e-5` y pérdida `MSE + 0.50 * (1 - cos(h_s, h_t))`, omitiendo `lm_head`. En total, 7 pasos de optimización, 201,0 s de reloj de pared y 20.973 MB de VRAM pico en una RTX 3090 de 24 GB.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada de la arquitectura Qwen2.5-0.5B.
- Conversación multi-turno según la etiqueta `conversational` del pipeline, aunque sin evaluación publicada.
- Atención subcuadrática en 18 de las 24 capas, con estado de complejidad lineal gestionado por reflexiones de Householder.
- Recuperación de contexto global mediante las 6 capas GQA softmax conservadas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.
- En la práctica, la perplejidad `inf` medida indica que la generación de texto coherente no está garantizada.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de sustituir capas de atención softmax por operadores de estado lineal en modelos de 0,5B, con la topología híbrida 3:1 ya definida.
- Reproducción de experimentos de cirugía de atención: la model card documenta índices exactos de capas transplantadas, receta de destilación e hiperparámetros, lo que permite replicar o variar el protocolo.
- Evaluación comparativa de operadores: útil para medir coste y precisión de `delta_product_attention` frente a GQA softmax en un mismo backbone y con el mismo dataset de validación.
- Desarrollo de metodología de destilación: el esquema de dos etapas con congelación selectiva y pérdida combinada MSE + coseno puede reutilizarse como referencia en experimentos de alineación de representaciones ocultas.
- Pruebas de infraestructura de inferencia: al publicarse en safetensors FP16 con un adaptador y requerir la librería `neuralops`, sirve para validar pipelines de carga, despacho CUDA/Triton/PyTorch y serialización determinista.
- Docencia y divulgación técnica: ejemplo práctico de cómo un transplante de operadores sin destilación suficiente colapsa la perplejidad, ilustrando la necesidad de presupuestos de entrenamiento adecuados.

No se recomienda su uso en atención al cliente, generación de código en producción, resumen de documentos ni ninguna tarea que requiera salidas fiables, dado que la perplejidad medida es infinita.

## Benchmarks y rendimiento

Evaluación en el split de validación de WikiText-2 (`wikitext-2-raw-v1`), `seq_len=512`, `batch_size=8`, `grad_accum=4`, sobre NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal |
| Perplejidad del estudiante antes de destilación | `inf` | Tras el transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | `inf` | Tras las dos etapas de destilación |
| Delta absoluto de perplejidad | `nan` | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | N/A | Recuperación desde el pico posterior a la cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 533,5M parámetros en FP16, el peso ocupa aproximadamente 1,0 GB; en cuantización de 8 bits rondaría 0,55 GB y en 4 bits unos 0,3 GB, más overhead de contexto y activaciones (estimación propia, no publicada).
- GPU recomendadas: la model card solo documenta entrenamiento en NVIDIA GeForce RTX 3090 de 24 GB, con 20.973 MB de VRAM pico durante la destilación.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque la inferencia requiere la librería `neuralops` y sus kernels CUDA/Triton, lo que condiciona el entorno.
- Opciones de despliegue: `neuralops` con despacho CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors con adaptador y operador personalizado sugiere que la carga estándar no funcionará sin soporte específico.
- Latencia y throughput: no disponibles. La telemetría publicada se limita al entrenamiento (201,0 s para 7 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-delta-product-attention-wikitext2` | 533,5M | No disponible (evaluado a 512) | PPL `inf` | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | 32.768 tokens (según el modelo base) | PPL 15,38 | Apache 2.0 (modelo base) | Hugging Face, ampliamente soportado |
| `Qwen/Qwen2.5-1.5B` | ~1,5B | 32.768 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `meta-llama/Llama-3.2-1B` | ~1,2B | 128.000 tokens | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |

La comparación directa más relevante es con el propio profesor `Qwen/Qwen2.5-0.5B`: misma tokenización y backbone, pero el checkpoint derivado no alcanza perplejidad finita en la evaluación publicada. Frente a alternativas de tamaño similar, la diferencia principal no es de rendimiento sino de soporte: el modelo derivado depende de un operador de atención personalizado y de una librería concreta.

## Limitaciones y advertencias

- Perplejidad infinita en WikiText-2 tras el transplante y la destilación: el modelo no produce distribuciones de probabilidad utilizables. No debe desplegarse en producción.
- Presupuesto de destilación muy reducido (7 pasos de optimización, 201 s), insuficiente para recuperar el colapso provocado por sustituir el 75 % de las capas de atención.
- Dependencia de la librería `neuralops` y de kernels CUDA/Triton: la portabilidad a otros runtimes de inferencia no está garantizada.
- Solo inglés declarado; no hay evaluación multilingüe.
- Sin datos publicados sobre sesgos, tasas de alucinación, robustez ante prompts adversarios ni comportamiento en contextos largos.
- La longitud de contexto efectiva no está documentada; la única evaluación usa 512 tokens.
- El modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0, mientras que este derivado declara MIT; conviene revisar la compatibilidad de licencias antes de cualquier uso derivado.
- El número de parámetros difiere entre los metadatos del Hub (533.525.884) y la model card (494M para el base): la discrepancia probablemente se debe al adaptador y a la expansión de cabezas KV, pero no está aclarada.
- Repositorio con 131 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-delta-product-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `DeltaProductAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
