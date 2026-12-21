# Hooshaai/qwen-2.5-0.5b-gla-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-gla-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención" (*attention surgery*): 18 de las 24 capas del decoder original han sido sustituidas por el operador `gla_attention` (Gated Linear Attention, familia linear) de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA softmax nativa de Qwen2. El resultado es un híbrido 3:1 (75% capas lineales, 25% capas GQA) que busca reducir la complejidad computacional de la atención manteniendo anclas de recuperación global.

El modelo fue sometido después a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con el objetivo de recuperar el colapso de perplejidad provocado por el transplante quirúrgico. Los resultados publicados por el autor muestran que la destilación no logró recuperación alguna: la perplejidad post-KD (400.580,78) es idéntica a la pre-KD, frente a una línea base del profesor de 15,38. Se trata, por tanto, de un artefacto de investigación sobre arquitecturas de atención subcuadráticas, no de un modelo listo para producción.

La relevancia actual es metodológica: documenta un caso reproducible de sustitución de atención softmax por atención lineal en un LLM pequeño y publica la telemetría del fallo de destilación, lo que resulta útil para quienes investigan híbridos lineal/softmax y técnicas de alineación de representaciones ocultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `gla_attention` (Gated Linear Attention, familia linear) y 6/24 capas con GQA softmax nativa de Qwen2 (`hybrid_3_1`) |
| Parametros totales | 519.096.508 (según metadatos del Hub); 494M en el modelo base Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 990,14 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta y 2 cabezas KV, dimensión por cabeza d_h=64). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `gla_attention` envuelta en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 para adaptar el GQA al operador lineal y sin duplicar proyecciones de salida.

El operador `GLAttention` implementa una recurrencia de atención lineal con compuerta: `S_t = exp(g_t) * S_{t-1} + (K_t / sqrt(d))^T @ V_t`, con `O_t = Q_t @ S_t` y `g_t = logsigmoid(gate_logits / tau) <= 0`. El backend es FLA, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch) y soporte de RoPE con theta = 1.000.000 gestionado por adaptador.

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 6 pasos) congeló embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y pérdida `MSE + 0.25 * (1 - cos(h_s, h_t))`. La etapa 2 (70% del presupuesto, 11 pasos) aplicó destilación extremo a extremo con pérdida `MSE + 0.50 * (1 - cos(h_s, h_t))` y lr=6.0e-5. El resultado fue un delta de perplejidad de +0,00 y una reducción relativa del 0,00%: la destilación no recuperó el colapso.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con el pipeline `text-generation`.
- Soporte de conversación multi-turno declarado en los tags del Hub (`conversational`).
- Atención lineal subcuadrática en 18 de las 24 capas, con complejidad lineal respecto a la longitud de secuencia en esas capas.
- Anclas GQA softmax en 6 capas para mantener recuperación de contexto global.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el estado del checkpoint (perplejidad de 400.580,78) hace inviable cualquier uso agéntico.
- Capacidades multilingües: limitadas al inglés según la ficha.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como caso de estudio reproducible de sustitución de atención softmax por GLA en un LLM de 0,5B, con la topología híbrida 3:1 documentada capa por capa y la telemetría de destilación publicada.
- Reproducción de experimentos de destilación de representaciones ocultas: el protocolo de dos etapas (congelado de backbone y luego extremo a extremo) con pérdida MSE + coseno es directamente reutilizable como plantilla para probar alineación de estados ocultos en otros modelos pequeños.
- Evaluación de fallos de transplante quirúrgico: la perplejidad de 400.580,78 frente a 15,38 del profesor permite estudiar por qué la inicialización desde los tensores del profesor no preserva la función de atención y qué capas ancla son insuficientes.
- Benchmarking de kernels CUDA/Triton/PyTorch: el despacho en tres niveles de `gla_attention` permite medir rendimiento y corrección de kernels lineales en GPUs consumer como la RTX 3090.
- Desarrollo de adaptadores GQA a atención lineal: el `QwenAttentionAdapter` con expansión de cabezas KV de 2 a 14 es un componente reutilizable para portar otros modelos GQA a operadores lineales.
- Docencia y divulgación técnica: como ejemplo concreto de que la perplejidad de un modelo tras cirugía de atención puede colapsar varios órdenes de magnitud y de que la destilación de representaciones no siempre recupera la función original.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, medidos sobre el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size=8 y grad_accum=4 en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad zero-shot del estudiante (pre-KD) | 400.580,78 | Tras el transplante de 18/24 capas |
| Perplejidad post-KD del estudiante | 400.580,78 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | +0,00 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 0,00% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP16 completo ocupa 990,14 MB de pesos, por lo que la inferencia en FP16 requiere aproximadamente 1,2-1,5 GB de VRAM incluyendo overhead de activaciones y KV cache para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor entrenó y evaluó en una NVIDIA GeForce RTX 3090 de 24 GB. El despacho de kernels CUDA/Triton de `gla_attention` está orientado a GPUs NVIDIA.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090; también en GPUs integradas o Apple Silicon si se dispone de un backend PyTorch compatible con el operador.
- Opciones de despliegue: la librería `neuralops` es el runtime de referencia; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la naturaleza híbrida con `gla_attention` probablemente impida su carga directa en esos motores sin portar el operador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-gla-attention-wikitext2` | 519M | No disponible | 400.580,78 (post-KD) | MIT | Hugging Face (133 descargas) |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | No disponible | 15,38 | Apache 2.0 (según el modelo base de Qwen) | Hugging Face |
| Otros híbridos lineal/softmax de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoría (híbridos de atención lineal y softmax en el rango de 0,5B) no está disponible en la información proporcionada. El único punto de referencia sólido es el propio modelo base, cuya perplejidad de 15,38 contrasta con los 400.580,78 del checkpoint quirúrgico.

## Limitaciones y advertencias

- El checkpoint está funcionalmente degradado: una perplejidad de 400.580,78 frente a 15,38 del profesor indica que la generación de texto es esencialmente incoherente. No debe usarse para tareas de producción.
- La destilación en dos etapas no produjo ninguna mejora medible (delta +0,00, reducción 0,00%), por lo que no hay evidencia de que el protocolo de alineación de representaciones funcione en este escenario.
- El modelo solo declara soporte de inglés; no hay datos de rendimiento multilingüe.
- La longitud de contexto efectiva no está documentada y, dado el colapso de perplejidad, no puede asumirse que el modelo aproveche ventanas largas aunque la atención lineal lo permita teóricamente.
- La licencia MIT del repositorio aplica al checkpoint y a la librería NeuralOps, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación de Qwen); conviene verificar la compatibilidad antes de cualquier uso derivado.
- La dependencia de la librería `neuralops` y del operador `gla_attention` con kernels CUDA/Triton limita la portabilidad a ecosistemas estándar como transformers, vLLM o llama.cpp.
- El número de descargas (133) y de likes (0) sugiere que el checkpoint no ha sido validado por la comunidad.
- Riesgo de alucinación: no evaluado explícitamente, pero irrelevante dado el estado de degradación del modelo.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B y estar destilado sobre WikiText-2, es previsible un sesgo hacia el dominio enciclopédico, aunque no hay mediciones al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-gla-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `gla_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/gla_attention.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
