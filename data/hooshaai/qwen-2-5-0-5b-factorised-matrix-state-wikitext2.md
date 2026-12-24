# Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2

## Resumen

`qwen-2.5-0.5b-factorised-matrix-state-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (524M parámetros, 24 capas de decoder) mediante una técnica de «cirugía de atención»: se han sustituido 18 de las 24 capas de atención softmax GQA por el operador `factorised_matrix_state` (Factorised Matrix State, atención lineal recurrente con estado matricial factorizado por SVD) de la librería NeuralOps. Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) mantienen la atención GQA nativa de Qwen2 como anclas de recuperación global, formando un diseño híbrido 3:1.

El modelo lo publica Hooshaai como parte de su «Attention Surgery Zoo», un banco de pruebas comparativo de arquitecturas de atención alternativas bajo condiciones controladas. Tras el injerto, el checkpoint fue sometido a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), lo que redujo la perplejidad de 420.412,82 (estado zero-shot post-cirugía) a 343,56.

Su relevancia es metodológica más que práctica: compara arquitecturas subcuadráticas frente a softmax en un modelo causal compacto, pero el resultado final sigue muy lejos del profesor original (perplejidad 15,38). Está pensado para investigación y experimentación, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido Qwen2 (18/24 capas con Factorised Matrix State + 6/24 capas con GQA softmax nativa) |
| Parametros totales | 536.396.668 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la arquitectura base Qwen2.5-0.5B soporta hasta 32.768 tokens; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en FP16 completo; no se declaran cuantizaciones GGUF/INT4/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo, ~1023,15 MB + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión 896, 14 cabezas de query y 2 de KV, RoPE con theta 1.000.000). La «cirugía» sustituye 18 de las 24 capas de atención (75 %) por el operador `factorised_matrix_state` de la NeuralOps Library, un mecanismo de atención lineal recurrente con estado matricial factorizado mediante SVD y soporte bidireccional y causal. Cada capa injertada se inicializa heredando los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de las cabezas KV de 2 a 14 y una única `o_proj` sin duplicados. Las capas 3, 7, 11, 15, 19 y 23 conservan la atención GQA softmax original para mantener «induction heads» y anclajes de recuperación contextual. El despacho de kernels es de tres niveles (CUDA/Triton/PyTorch), con RoPE gestionado por el adaptador.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre WikiText-2 (longitud de secuencia 512, batch 8, acumulación de gradiente 4) ejecutada en una RTX 3090 de 24 GB con arquitectura de caché offline de representaciones. La etapa 1 (30 % del presupuesto, 66 pasos) congeló embeddings, MLP y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (lr=2e-4, weight decay 0,01, grad clipping 1,0) y objetivo MSE por capas más un término coseno (0,25·(1−cos)). La descripción de la etapa 2 quedó truncada en la información disponible. No se documentan datos de RLHF o DPO, ni tokens de entrenamiento totales del checkpoint base.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Modelo conversacional (pipeline `text-generation`, tags `conversational`).
- Atención con soporte causal autoregresivo y manejo de GQA.
- Eficiencia teórica subcuadrática en las capas sustituidas gracias al estado matricial factorizado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- El degradado de perplejidad respecto al profesor implica que las capacidades heredadas de Qwen2.5-0.5B están severamente reducidas.

## Casos de uso

- Investigación comparativa de arquitecturas de atención: el checkpoint sirve como variante controlada en el Attention Zoo para medir el impacto de sustituir softmax por atención lineal recurrente en un mismo base model.
- Reproducción de experimentos de cirugía de atención: permite replicar el injerto 3:1, la inicialización por herencia de proyecciones y el protocolo de destilación con caché offline en hardware consumer.
- Desarrollo de kernels y adaptadores: el pipeline NeuralOps (CUDA/Triton/PyTorch, `QwenAttentionAdapter`) se puede usar como banco de pruebas para operadores subcuadráticos.
- Estudio de destilación de representaciones: la telemetría pre-KD (420.412,82) y post-KD (343,56) documenta la recuperación tras un injerto destructivo y sirve de línea base metodológica.
- Evaluación de compromiso eficiencia-calidad: útil para medir hasta qué punto merece la pena cambiar la mayoría de capas de atención en modelos pequeños donde el coste de memoria domina.
- Docencia e investigación académica sobre atención lineal: un caso reproducible y de licencia MIT para ilustrar atención lineal recurrente con estado factorizado.

No se recomienda para atención al cliente, generación de código en producción ni aplicaciones reales: la perplejidad de 343,56 frente a 15,38 del profesor indica una calidad de generación muy degradada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre WikiText-2 `wikitext-2-raw-v1`, split de validación, longitud 512:

| Modelo | Perplejidad WikiText-2 (val) | Notas |
|---|---:|---|
| Qwen/Qwen2.5-0.5B (profesor) | 15,38 | Referencia con GQA softmax causal exacta |
| Estudiante zero-shot tras injerto 18/24 capas | 420.412,82 | Estado inmediatamente posterior a la cirugía |
| Estudiante tras destilación en dos etapas (este checkpoint) | 343,56 | Métrica reportada en model-index |

| Métrica adicional | Valor |
|---|---:|
| Delta absoluto de perplejidad | −420.069,27 |
| Reducción relativa de perplejidad | 99,92 % |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en FP16 ocupa ~1,02 GB (repo de 1,3 GB); en GPU se requiere aproximadamente 1,5–2 GB de VRAM incluyendo caché KV y overhead para secuencias moderadas.
- Cabe en GPUs consumer de gama básica: cualquier tarjeta con ≥4 GB de VRAM debería poder ejecutarlo (RTX 3050, GTX 1660, RTX 4060, etc.); el autor entrenó la destilación en una RTX 3090 de 24 GB con 0 MB de VRAM reservados al profesor gracias a la caché offline.
- GPUs recomendadas: RTX 3090/4090 (usada en el desarrollo), A100 y H100 para batching alto o contextos largos.
- Opciones de despliegue: la librería `neuralops` es la única soportada oficialmente; no hay conversión declarada a GGUF, Ollama, vLLM ni TGI. El despacho de kernels incluye rutas CUDA, Triton y PyTorch puro.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (profesor) | 494M (según model card) / 536M (Hub) | 32.768 tokens | 15,38 | Apache 2.0 | Hugging Face |
| Este checkpoint (factorised_matrix_state) | 536M | No disponible | 343,56 | MIT | Hugging Face |
| Otras variantes de Attention Zoo | No disponible | No disponible | No disponible | MIT (presumible, misma librería) | Leaderboard de Hooshaai |

Frente a su profesor, este checkpoint sacrifica ~22× de perplejidad (343,56 vs. 15,38) a cambio de atención subcuadrática en el 75 % de las capas. No hay datos publicados de velocidad, throughput ni ahorro real de memoria mediante los cuales justificar el compromiso.

## Limitaciones y advertencias

- Calidad de generación severamente degradada: perplejidad ~22 veces superior al modelo base. La salida puede ser incoherente.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Métrica de perplejidad declarada por el autor con `verified: false`; no existe validación independiente.
- La documentación de la segunda etapa de destilación está truncada en la model card; el protocolo completo no es auditable.
- No se declaran benchmarks aguas abajo (razonamiento, código, matemáticas), por lo que no se puede estimar el impacto real en tareas.
- Licencia MIT para los artefactos del checkpoint, pero es necesario verificar los términos heredados de Qwen2.5-0.5B (Apache 2.0) y de las dependencias de NeuralOps al integrarlo en un producto.
- Soporte dependiente de una librería experimental (`neuralops`) sin integración estándar con transformers, vLLM o llama.cpp; riesgo de mantenimiento.
- Riesgo elevado de alucinación derivado del colapso de calidad; no apto para producción ni para tareas sensibles.
- Advertencia de uso: es un artefacto de investigación (banco comparativo de atención), no un modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
