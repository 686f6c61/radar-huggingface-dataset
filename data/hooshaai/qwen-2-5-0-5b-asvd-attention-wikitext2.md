# Hooshaai/qwen-2.5-0.5b-asvd-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-asvd-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decodificador (75 %) por el operador `asvd_attention` (`ASVDAttention`) de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA original de Qwen2 como anclas de enrutamiento contextual. Tras la cirugía se aplicó una destilación de conocimiento en dos etapas sobre representaciones ocultas usando WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El modelo resuelve un problema de ingeniería concreto: evaluar si es posible reemplazar bloques de atención softmax por operadores con descomposición de bajo rango (ASVD, *Adaptive Singular Value Decomposition*) en un modelo causal compacto de 0,5B sin colapsar la perplejidad. El resultado declarado por el autor es una perplejidad de 77,30 en la validación de WikiText-2 tras la destilación, frente a 15,38 del profesor original y 254.182,30 inmediatamente después de la cirugía.

Es relevante para investigadores que trabajan en atención subcuadrática, cirugía de atención y destilación de representaciones, y para desarrolladores que necesitan un caso reproducible de sustitución de operadores en modelos pequeños con presupuesto de VRAM muy reducido (la destilación se realizó en una RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con híbrido `hybrid_3_1`: 18/24 capas con `ASVDAttention` (SVD de bajo rango factorizado) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 483.756.928 (metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se hizo a 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 922,76 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 capas, dimensión oculta D=896, 14 cabezas de consulta (H_q=14), 2 cabezas KV (H_kv=2) y dimensión por cabeza d_h=64, con RoPE (theta=1.000.000). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `asvd_attention` envuelto en `QwenAttentionAdapter`, y las capas `[3, 7, 11, 15, 19, 23]` conservan la atención GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única `o_proj` (sin proyecciones de salida duplicadas) y expansión de cabezas KV de 2 a 14.

`ASVDAttention` implementa atención ASVD endurecida con descomposición matricial de bajo rango factorizada, GQA, RoPE y LoRA. Su coste computacional se declara como O(B·N·r·(d + d_all)) en las proyecciones factorizadas y O(B·H·N²·d_k) en el scoring de atención, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch). La destilación se hizo en dos etapas sobre representaciones ocultas con la arquitectura de caché offline de NeuralOps, en una RTX 3090 de 24 GB: la etapa 1 (30 % del presupuesto, 124 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa más 0.25·(1 − coseno) entre estados ocultos. La etapa 2 no está descrita en la información disponible.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Razonamiento y respuesta conversacional heredados del modelo base Qwen2.5-0.5B.
- Soporte de GQA y RoPE en las capas transplantadas mediante adaptador.
- Despacho de kernels en tres niveles (CUDA, Triton, PyTorch) para el operador `asvd_attention`.
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada al inglés declarado en la model card.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atención softmax por operadores SVD de bajo rango en modelos de 0,5B, comparando la perplejidad antes y después de la destilación.
- Destilación de representaciones con VRAM limitada: la arquitectura de caché offline de NeuralOps permite reproducir el protocolo en una única GPU de 24 GB sin mantener el profesor en memoria, útil para laboratorios con hardware modesto.
- Evaluación de cirugía híbrida de capas: los índices concretos de las capas transplantadas y las anclas permiten estudiar qué capas son críticas para el enrutamiento contextual global en Qwen2.
- Prototipado de modelos compactos en inglés: con 484M parámetros y pesos FP16 de 922,76 MB, cabe en GPU de consumo para experimentos de generación de texto en tareas de perplejidad y lenguaje.
- Benchmarking de perplejidad en WikiText-2: el valor de referencia (77,30) permite validar implementaciones propias del operador `asvd_attention` frente al resultado declarado por el autor.
- Base para experimentos de adaptación con LoRA: el operador incorpora soporte LoRA, lo que facilita ajustes posteriores sobre las capas transplantadas sin tocar las anclas GQA.
- Estudio de recuperación tras cirugía agresiva: la caída de 15,38 a 254.182,30 y la recuperación al 99,97 % documentan un caso extremo de colapso y recuperación por destilación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad del estudiante tras cirugía (zero-shot) | 254.182,30 | Inmediatamente después de transplantar 18/24 capas |
| Perplejidad del estudiante tras destilación | 77,30 | Métrica `WikiText-2 Post-KD Perplexity`, split validation |
| Delta absoluto de perplejidad | −254.105,00 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 99,97 % | Recuperación desde el pico post-cirugía |

Evaluación realizada sobre `wikitext-2-raw-v1` (validation), longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (922,76 MB) más KV cache y activaciones; el modelo base de 0,5B suele ejecutarse con holgura por debajo de 2 GB en FP16 a contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3090 (24 GB) fue la hardware usada para la destilación.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la librería declarada es `neuralops`, por lo que la ejecución requiere esa librería y el operador `asvd_attention` registrado en `ATTENTION_REGISTRY`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-asvd-attention-wikitext2` | 483,76M | No disponible | 77,30 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face, `transformers` |
| `Qwen/Qwen2.5-1.5B` | 1.540M | 32.768 tokens | No disponible | Apache 2.0 (según el modelo base) | Hugging Face, `transformers` |

La comparativa se limita al modelo base y a la variante de 1,5B de la misma familia; no se dispone de datos de perplejidad de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad post-destilación (77,30) sigue siendo aproximadamente 5 veces peor que la del profesor (15,38); el modelo no es equivalente en calidad al Qwen2.5-0.5B original.
- La métrica de perplejidad está marcada como `verified: false` en el `model-index`; son resultados declarados por el autor y no verificados de forma independiente.
- El modelo solo declara inglés; no hay evidencia de capacidades multilingües.
- La evaluación se limita a WikiText-2 a longitud 512; no hay datos de rendimiento en tareas downstream, código, matemáticas o instrucciones.
- La ejecución depende de la librería `neuralops` y del operador `asvd_attention`; no se documenta compatibilidad con los runners estándar (`transformers`, vLLM, llama.cpp), lo que puede complicar el despliegue en producción.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de un modelo de 0,5B con perplejidad elevada, cabe esperar una calidad de generación degradada.
- Licencia MIT en el checkpoint, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene revisar las condiciones combinadas antes de uso comercial.
- El tamaño de contexto efectivo del checkpoint no está documentado; no debe asumirse la ventana de 32.768 tokens del modelo base sin validación.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-asvd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `asvd_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/asvd_attention.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
