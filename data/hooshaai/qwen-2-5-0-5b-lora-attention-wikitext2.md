# Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido sustituidas por el operador `LoRAAttention` (`lora_attention`) de la librería NeuralOps, manteniendo 6 capas con la atención GQA original de Qwen2 como anclas (topología híbrida 3:1). El objetivo declarado es explorar la viabilidad de operadores de atención alternativos en modelos causales compactos de 0,5B parámetros, no reducir el coste computacional real (el propio autor aclara que `compression_rate` permanece en ~1,0 y `num_compressed_layers` en 0).

Tras el trasplante, el modelo se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 126.790,99 y alcanzando 207,14 en validación, frente a los 15,38 del profesor `Qwen2.5-0.5B`. Es, por tanto, un artefacto de investigación sobre metodología de sustitución y recuperación de atención, relevante para quienes trabajan en arquitecturas híbridas, atención subcuadrática y pipelines de destilación con representaciones cacheadas offline.

El repositorio usa la librería `neuralops` (no `transformers`) y se distribuye bajo licencia MIT, con pesos en safetensors de tamaño aproximado de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con topología híbrida 3:1: 18/24 capas con `LoRAAttention` y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (según metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la evaluación se realizó con longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16 completo, 1.021,18 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 capas, dimensión oculta D=896, 14 cabezas de consulta (Hq=14), 2 cabezas KV (Hkv=2), dimensión de cabeza dh=64, GQA y RoPE con theta=1.000.000. Sobre esa base se aplica una "cirugía" determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 capas, 75%) se sustituyen por `LoRAAttention` envuelto en `QwenAttentionAdapter`; las capas [3, 7, 11, 15, 19, 23] (6 capas, 25%) conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa trasplantada hereda los tensores exactos `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

La recuperación se realiza mediante destilación de conocimiento de representaciones ocultas en dos etapas, entrenada con la arquitectura de caché offline de representaciones de NeuralOps (§21.1) en una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM del profesor en GPU. La etapa 1 (30% del presupuesto, 115 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo módulos de atención y layer norms con pesos maestros FP32, AMP FP16 con GradScaler, AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), minimizando una pérdida por capa de MSE más 0,25·(1 − coseno(h_s, h_t)). La etapa 2 (70% del presupuesto, 263 pasos) aplica destilación de representaciones extremo a extremo con la pérdida de alineamiento endurecida MSE + 0,50·(1 − coseno(h_s, h_t)).

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno básica (el pipeline del Hub es `text-generation` y el tag `conversational` está presente).
- Soporte de GQA y RoPE en las capas ancla, con despacho de kernel en tres niveles (CUDA / Triton / PyTorch).
- Capacidades de razonamiento, código, matemáticas y tool calling: no verificadas en este checkpoint; la destilación sobre WikiText-2 y la caída de perplejidad sugieren degradación sustancial respecto al base.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan modos de pensamiento, visión, audio ni agentes.

## Casos de uso

- Investigación en arquitecturas de atención híbridas: el checkpoint sirve como referencia reproducible de una topología 3:1 (18 capas `LoRAAttention` + 6 capas GQA) para comparar curvas de perplejidad frente al modelo base en WikiText-2.
- Estudio de metodologías de destilación de representaciones: los datos de la model card (PPL cero-shot de 126.790,99 → 207,14 tras 115 + 263 pasos) permiten reproducir y contrastar protocolos de alineamiento por capas con MSE + pérdida coseno.
- Evaluación de pipelines de "attention surgery" con caché offline de representaciones: útil para validar flujos que entrenan estudiantes sin mantener el profesor en VRAM, un escenario relevante en GPUs de 24 GB.
- Benchmarking de operadores de la librería NeuralOps: el checkpoint ejercita `LoRAAttention` con despacho CUDA/Triton/PyTorch y sirve para medir latencia y corrección numérica del operador.
- Docencia y divulgación sobre GQA y herencia de pesos: la expansión explícita de cabezas KV de 2 a 14 y la herencia de `q_proj`/`k_proj`/`v_proj`/`o_proj` son un ejemplo concreto de trasplante de atención.
- Prototipado de modelos compactos en inglés: con 0,5B parámetros y licencia MIT, puede usarse como base para experimentos académicos de bajo coste, siempre que se acepte la degradación de calidad frente a Qwen2.5-0.5B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, en NVIDIA GeForce RTX 3090 24 GB:

| Modelo / etapa | Perplejidad WikiText-2 | Notas |
|---|---:|---|
| Profesor `Qwen/Qwen2.5-0.5B` | 15,38 | Referencia GQA softmax causal exacta |
| Estudiante cero-shot tras trasplante 18/24 capas | 126.790,99 | Inmediatamente después de la cirugía |
| Estudiante destilado (post-KD) | 207,14 | Tras destilación en 2 etapas |
| Delta absoluto | −126.583,85 | Cambio logrado por destilación |
| Reducción relativa | 99,84% | Recuperación desde el pico cero-shot |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en FP16 con ~1,3 GB de repo (pesos FP16 de 1.021,18 MB más adaptador); en FP16 completo se estima alrededor de 1,1-1,5 GB de VRAM más overhead de activaciones y KV cache, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: el autor entrenó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor en GPU; para inferencia cabe en GPUs consumer de gama media y baja (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) según cuantización y longitud de contexto.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4-8 GB de VRAM en FP16 para contextos moderados; no hay datos oficiales de cuantización (GGUF/4-bit) publicados.
- Opciones de despliegue: la librería declarada es `neuralops` con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al estar basado en Qwen2 y en safetensors, la conversión a formatos estándar es plausible pero no está verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2` | 535.364.224 (metadatos) | No disponible (evaluado a 512) | 207,14 (post-KD, declarado) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | No disponible en la información | 15,38 (referencia del autor) | No disponible en la información | Hugging Face |
| `Qwen/Qwen2.5-1.5B` | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |
| `meta-llama/Llama-3.2-1B` | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |

La comparación cuantitativa solo es posible frente al modelo base, del que este checkpoint es un derivado experimental con perplejidad 13,5 veces mayor tras la destilación.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad post-KD (207,14) es muy superior a la del profesor (15,38), por lo que no es apto para producción sin evaluación adicional.
- El operador `LoRAAttention` no comprime: `compression_rate` ~1,0 y `num_compressed_layers` = 0; no debe presentarse como una optimización de eficiencia.
- Solo inglés; sin soporte multilingüe documentado.
- Entrenado y evaluado únicamente sobre WikiText-2, un corpus enciclopédico; el comportamiento en código, matemáticas, diálogo o tool calling no está verificado y probablemente sea pobre.
- Riesgo de alucinación elevado por la baja fidelidad respecto al profesor.
- Requiere la librería `neuralops` (no `transformers` estándar), lo que limita la integración con ecosistemas habituales de despliegue.
- Licencia MIT, pero el enlace de licencia apunta al repositorio GitHub de NeuralOps; conviene verificar la compatibilidad con la licencia del modelo base Qwen2.5-0.5B antes de uso comercial.
- Métricas no verificadas (`verified: false` en el model-index): los resultados son declarados por el autor.
- El checkpoint está marcado como `conversational`, pero no hay evidencia de evaluación en tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación de `LoRAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/lora_attention.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
