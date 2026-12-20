# Hooshaai/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido sustituidas por el operador `AdaptiveSparseAttention` de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA original de Qwen2 como anclas. El resultado se ha destilado en dos etapas sobre WikiText-2 para recuperar capacidad predictiva tras el trasplante.

El modelo tiene 494 millones de parámetros, arquitectura transformer causal con RoPE y GQA, y una ventana de contexto no especificada en la información disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no confirma el contexto efectivo tras la cirugía). Su relevancia es fundamentalmente de investigación: sirve como banco de pruebas reproducible para evaluar operadores de atención subcuadrática en modelos pequeños y para estudiar protocolos de destilación de representaciones ocultas.

La licencia es MIT y el repositorio pesa 1,4 GB, con pesos en FP16 (1021,32 MB) más un adaptador. No es un modelo listo para producción: la perplejidad post-destilación en WikiText-2 es de 2.738,78 frente a los 15,38 del profesor original, lo que evidencia una degradación severa pese a la reducción del 98,88 % respecto al estado inmediatamente posterior a la cirugía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con atención híbrida: 18/24 capas `AdaptiveSparseAttention` + 6/24 capas GQA nativa |
| Parametros totales | 494 M (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5-0.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | FP16 (1021,32 MB) + adaptador; librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión 896, 14 cabezas de query, 2 cabezas KV, dimensión de cabeza 64, RoPE con theta = 1.000.000). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `AdaptiveSparseAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada para mantener cabezas de inducción y recuperación global. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

`AdaptiveSparseAttention` implementa atención dispersa adaptativa con top-k dinámico y umbral, adaptadores LoRA, soporte de máscara causal y bidireccional, y despacho de kernels en tres niveles (CUDA, Triton, PyTorch). El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), con longitud de secuencia 512, `batch_size=8` y `grad_accum=4`, ejecutada en una RTX 3090 de 24 GB mediante caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 79 pasos) congela embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con pesos maestros FP32 y AMP FP16 con `GradScaler`. La información disponible se interrumpe antes de detallar la etapa 2.

## Capacidades

- Generación de texto causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención causal autoregresiva con soporte de RoPE y GQA en las capas ancla.
- Atención dispersa adaptativa con top-k dinámico y umbral en 18 de las 24 capas.
- Soporte de máscara causal y bidireccional en el operador `AdaptiveSparseAttention`.
- Despacho de kernels CUDA, Triton y PyTorch.
- Capacidad conversacional declarada en los tags (`conversational`), aunque no validada en la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite medir el impacto de sustituir 18/24 capas de atención softmax por un operador disperso adaptativo en un modelo compacto, con una línea base (Qwen2.5-0.5B, PPL 15,38) y un resultado post-destilación (PPL 2.738,78) para comparar.
- Estudio de protocolos de destilación de representaciones: la telemetría publicada (PPL cero-shot de 244.977,47 tras la cirugía, reducción del 98,88 % tras la destilación) sirve como referencia reproducible para diseñar y comparar técnicas de recuperación tras trasplantes de capas.
- Banco de pruebas de operadores en la librería NeuralOps: el modelo valida el flujo completo de `attention-surgery`, extracción de pesos multi-arquitectura, inyección segura y serialización determinista de pesos.
- Evaluación de kernels Triton/CUDA: al exponer tres niveles de despacho, permite comparar latencia y corrección numérica del operador disperso frente a la atención GQA nativa en las capas ancla.
- Docencia y experimentación académica: el tamaño de 494 M parámetros y los 1,4 GB del repositorio permiten ejecutar experimentos de cirugía de atención en una única GPU consumer.
- Análisis de degradación por perplejidad: útil para estudiar cómo se distribuye el error entre capas trasplantadas y capas ancla, y para calibrar presupuestos de destilación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante cero-shot (pre-KD) | 244.977,47 | Inmediatamente tras el trasplante de 18/24 capas |
| Perplejidad del estudiante post-KD | 2.738,78 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -242.238,69 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 98,88 % | Recuperación respecto al pico post-cirugía |

Medición sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos más activaciones y caché KV; el repositorio completo ocupa 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para FP16; el autor usó una RTX 3090 de 24 GB para la destilación.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería `neuralops` es la vía documentada; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el operador `AdaptiveSparseAttention` es no estándar y requiere el código de NeuralOps.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2` | 494 M | No disponible | 2.738,78 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 tokens | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face |
| Alternativas de ~0,5B (p. ej. variantes de la familia Qwen2.5) | ~500 M | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el profesor es la más informativa: mismo número de parámetros y misma base, pero con una perplejidad dos órdenes de magnitud superior tras la cirugía y la destilación. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad post-destilación (2.738,78) es aproximadamente 178 veces la del profesor (15,38), lo que indica que el modelo no es apto para uso en producción.
- Solo inglés: el campo `language` declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Riesgo alto de alucinación y texto incoherente, coherente con la perplejidad medida.
- Longitud de contexto no documentada tras la cirugía; no se debe asumir el contexto de 32.768 tokens del modelo base.
- Dependencia de la librería `neuralops`: el operador `AdaptiveSparseAttention` no es estándar y no se garantiza su carga con frameworks convencionales.
- Licencia MIT, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la información pública del base); conviene verificar la compatibilidad antes de un uso comercial.
- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`).
- La model card está incompleta: la descripción de la etapa 2 de destilación aparece truncada.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-adaptive-sparse-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/adaptive_sparse_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
