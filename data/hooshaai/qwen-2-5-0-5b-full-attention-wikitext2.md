# Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder original por el operador `FullAttention` de la librería NeuralOps, manteniendo 6 capas nativas de atención GQA como anclas (topología híbrida 3:1). Tras la cirugía se aplicó una destilación de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad del modelo profesor.

El modelo pertenece a la "Attention Surgery Zoo" de NeuralOps, un proyecto de investigación centrado en trasplantes de operadores de atención y destilación de representaciones ocultas en modelos causales compactos. Con 535 millones de parámetros totales (494M en el modelo base), 24 capas, dimensión oculta 896 y 14 cabezas de consulta frente a 2 de clave/valor, es un caso de estudio sobre cómo reemplazar mecanismos de atención en modelos pequeños sin colapsar la perplejidad.

Su relevancia es metodológica más que de producto: documenta de forma reproducible el impacto de una cirugía de atención agresiva (perplejidad cero-shot de 460.802,45 tras el trasplante) y la recuperación lograda mediante destilación (perplejidad final de 215,59), frente a la línea base del profesor (15,38). No es un modelo listo para producción, sino una referencia para investigadores que experimentan con atención subcuadrática y destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal tipo Qwen2 con topología híbrida 3:1 (18 capas `FullAttention` + 6 capas GQA nativas) |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M según la model card para el modelo base |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000, GQA). La cirugía `hybrid_3_1` sustituye las capas con índices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por el operador `FullAttention` (atención multi-cabeza escalada estándar, Vaswani et al. 2017) envuelto en `QwenAttentionAdapter`, con expansión de cabezas KV de 2 a 14 y herencia de pesos `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor. Las capas `[3, 7, 11, 15, 19, 23]` conservan la atención GQA preentrenada como anclas de enrutamiento contextual. El operador soporta máscara causal, GQA y RoPE, con despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), realizada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 117 pasos) congeló embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), máster en FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa más 0,25·(1 − coseno). La etapa 2 (70 % del presupuesto, 269 pasos) aplicó destilación end-to-end de representaciones con una pérdida de alineación por capa más estricta (el detalle de la fórmula queda truncado en la model card).

## Capacidades

- Generación de texto causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento básico y conversación en contextos cortos (evaluado a 512 tokens).
- Soporte de atención causal autoregresiva con RoPE y GQA en las capas ancla.
- Capacidad de servir como banco de pruebas para experimentos de cirugía de atención y destilación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según los metadatos del Hub.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para medir cómo afecta sustituir 18 de 24 capas de atención por un operador alternativo y cuánta calidad se recupera con destilación de representaciones ocultas.
- Estudio de destilación de conocimiento: los datos de telemetría (perplejidad cero-shot de 460.802,45 frente a 215,59 tras destilación, con profesor en 15,38) permiten calibrar protocolos de destilación en dos etapas con presupuestos de pasos concretos (117 + 269).
- Validación de adaptadores de atención: el `QwenAttentionAdapter` con expansión GQA de 2 a 14 cabezas y herencia de proyecciones `q/k/v/o` es un ejemplo práctico de trasplante de operadores sin colapso de proyecciones.
- Benchmarking de perplejidad en WikiText-2: útil como punto de comparación para otros experimentos de la Attention Surgery Zoo sobre el mismo modelo base y el mismo split de validación.
- Desarrollo de infraestructura de entrenamiento con caché offline de profesor: el protocolo documentado (0 MB de VRAM del profesor en GPU, RTX 3090 de 24 GB) es replicable para destilar modelos pequeños en hardware de consumo.
- Docencia y formación técnica: caso de estudio concreto sobre arquitecturas híbridas de atención, GQA, RoPE y métricas de perplejidad en modelos de 0,5B.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Línea base GQA Softmax causal exacta |
| Perplejidad cero-shot del estudiante tras cirugía | 460.802,45 | Inmediatamente después del trasplante de 18/24 capas |
| Perplejidad tras destilación (WikiText-2, validación) | 215,59 | Tras destilación en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | −460.586,86 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación desde el pico cero-shot |

Evaluación realizada en el split de validación de `wikitext-2-raw-v1` a longitud de secuencia 512, `batch_size=8` y `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 para los pesos completos (1021,18 MB) más el adaptador y las cachés KV; en cuantizaciones de 8 o 4 bits bajaría a rangos de 0,6–0,3 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el entrenamiento documentado se realizó en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta (RTX 3060 en adelante) y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card indica la librería `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el operador `FullAttention` personalizado probablemente requiera el runtime de NeuralOps.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2` | 535M | no disponible | 215,59 (declarada por el autor) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (modelo base) | 15,38 (medida por el autor) | Apache 2.0 | Hugging Face, ampliamente soportado |
| Otros modelos de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el profesor muestra una degradación de perplejidad de 215,59 frente a 15,38 pese a la destilación, lo que sitúa al checkpoint como artefacto de investigación y no como sustituto del modelo base.

## Limitaciones y advertencias

- Perplejidad muy superior a la del profesor (215,59 frente a 15,38): la calidad de generación es previsiblemente pobre para uso real.
- El checkpoint es un experimento de cirugía de atención; no hay evaluación en tareas downstream (razonamiento, código, matemáticas) más allá de la perplejidad en WikiText-2.
- Solo inglés; sin soporte multilingüe documentado.
- Contexto de evaluación limitado a 512 tokens; no se documenta la longitud máxima soportada tras la cirugía.
- Dependencia de la librería `neuralops` y de un operador de atención personalizado: la portabilidad a runtimes estándar (vLLM, llama.cpp, TGI) no está garantizada.
- Métricas no verificadas (`verified: false` en el model-index); proceden únicamente del autor.
- Licencia MIT del repositorio NeuralOps, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0: conviene revisar las condiciones de ambas antes de uso comercial.
- Riesgo de alucinación y sesgos heredados del modelo base, agravados por la degradación de perplejidad.
- El detalle de la etapa 2 de destilación está truncado en la model card, lo que dificulta la replicación exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `FullAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
