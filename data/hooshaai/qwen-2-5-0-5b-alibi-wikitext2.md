# Hooshaai/qwen-2.5-0.5b-alibi-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-alibi-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido sustituidas por el operador `ALiBiAttention` de la librería NeuralOps, manteniendo las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) con la atención GQA original de Qwen2 como anclas de recuperación contextual. Tras el transplante, el modelo fue sometido a una destilación de conocimiento en dos etapas sobre WikiText-2 para recuperar la perplejidad perdida.

El interés de este checkpoint es fundamentalmente experimental: sirve como banco de pruebas reproducible para evaluar si un esquema híbrido 3:1 de atención subcuadrática (ALiBi) puede sustituir a la atención softmax completa en un modelo causal compacto de 0,5B parámetros sin colapsar el rendimiento. El autor reporta una perplejidad post-destilación de 95,07 en WikiText-2 frente a los 15,38 del modelo profesor, lo que evidencia una brecha sustancial pero también la viabilidad parcial del enfoque.

No es un modelo pensado para producción conversacional: es un artefacto de investigación sobre arquitecturas de atención y destilación, publicado bajo licencia MIT y con la librería `neuralops` como dependencia de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con topología híbrida 3:1: 18/24 capas con `ALiBiAttention`, 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M según la model card para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se realizó a longitud 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 cabezas KV con GQA, dimensión por cabeza 64). La cirugía sustituye 18 bloques de atención por `ALiBiAttention`, que introduce sesgos aditivos lineales por cabeza (`bias[h,i,j] = -slope_h * (i-j)` en modo causal) en lugar de embeddings posicionales rotatorios, lo que en teoría favorece la extrapolación de longitud. Las 6 capas restantes conservan la atención GQA softmax preentrenada para mantener el enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 para evitar proyecciones sin inicializar.

El entrenamiento consistió en una destilación de representaciones ocultas en dos etapas ejecutada en una NVIDIA GeForce RTX 3090 (24 GB) con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 116 pasos) congeló embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping 1.0) y pérdida `MSE + 0.25 * (1 - coseno)`. La etapa 2 (70% del presupuesto, 267 pasos) aplicó destilación end-to-end con `lr=6.0e-5` y peso de coseno 0,50. El dataset de destilación fue WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Soporte de atención con GQA en las capas ancla y de sesgos lineales ALiBi en las capas transplantadas.
- Dispatch de kernels en tres niveles: CUDA, Triton y PyTorch.
- Compatibilidad con el ecosistema `neuralops` para cargar el checkpoint y el adaptador asociado.
- Capacidad conversacional declarada en los tags del Hub, aunque no se documenta un ajuste específico de instrucciones.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite reproducir y comparar el impacto de sustituir atención softmax por ALiBi en un modelo causal de 0,5B, usando WikiText-2 como referencia reproducible.
- Estudio de destilación de representaciones: sirve como caso de estudio de recuperación de perplejidad tras una cirugía agresiva de capas (de 1.347.292 a 95,07), útil para diseñar protocolos de destilación en dos etapas.
- Benchmark de extrapolación de longitud: al eliminar RoPE en 18 capas y usar sesgos lineales, es adecuado para experimentos controlados sobre generalización a secuencias más largas que las de entrenamiento.
- Validación de la librería NeuralOps: permite probar el dispatch CUDA/Triton/PyTorch y el adaptador `QwenAttentionAdapter` en un entorno real.
- Docencia y divulgación técnica: ejemplo concreto y medible de cómo una modificación arquitectónica afecta a la perplejidad y cómo la destilación mitiga el daño.
- Línea base negativa en comparativas: útil como referencia de "modelo con atención lineal mal destilado" frente a variantes con perplejidades más cercanas al profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad WikiText-2 (validación), profesor `Qwen/Qwen2.5-0.5B` | 15,38 | Referencia GQA softmax |
| Perplejidad WikiText-2, estudiante zero-shot tras cirugía | 1.347.292,33 | Inmediatamente tras transplantar 18/24 capas |
| Perplejidad WikiText-2, estudiante post-destilación | 95,07 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | -1.347.197,26 | Cambio logrado por destilación |
| Reducción relativa de perplejidad | 99,99% | Recuperación desde el pico post-cirugía |

Evaluación realizada a longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 24 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos más overhead de activaciones y KV cache (el repo ocupa 1,3 GB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el autor usó una RTX 3090 (24 GB) para el entrenamiento de destilación.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida para cuantizaciones de 4 bits (no se publican pesos cuantizados).
- Opciones de despliegue: la librería `neuralops` es la vía principal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el operador ALiBi personalizado requiere el dispatch de NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-alibi-wikitext2` | 535M | No disponible (evaluado a 512) | 95,07 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 | Apache 2.0 | Hugging Face, transformers |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 | No disponible en la información | Apache 2.0 | Hugging Face, transformers |

La comparativa directa con el profesor es la más relevante: el checkpoint destilado multiplica por más de seis la perplejidad del original, lo que refleja el coste de sustituir 18 capas de atención softmax por ALiBi en un modelo de este tamaño. Frente a la variante Instruct no hay datos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Brecha de rendimiento muy significativa frente al modelo base: perplejidad 95,07 frente a 15,38, lo que lo hace inadecuado para tareas generativas de calidad en producción.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto efectiva no está documentada; la evaluación se limita a 512 tokens y no se han publicado pruebas de extrapolación con ALiBi.
- Dependencia de la librería `neuralops` y del adaptador `QwenAttentionAdapter`: no es un checkpoint estándar de `transformers` y puede requerir código específico para cargarse.
- Riesgo de alucinación elevado por la degradación de la perplejidad.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen2.5-0.5B y entrenarse solo en WikiText-2, es probable que herede sesgos del corpus y del profesor.
- La licencia MIT del repo se remite a un enlace externo en GitHub (`tahamajs/NeuralOps`); conviene verificar los términos exactos antes de uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.
- No se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con poca VRAM.
- El modelo no está ajustado para instrucciones ni para tool calling; su uso esperado es experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-alibi-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación ALiBi en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/alibi.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
