# Hooshaai/qwen-2.5-0.5b-linformer-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-linformer-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps ("Attention Surgery Zoo"). Se trata de una cirugía de atención sobre el modelo base `Qwen/Qwen2.5-0.5B`: 18 de las 24 capas del decodificador (75 %, topología híbrida 3:1) sustituyen la atención GQA nativa por el operador `linformer_attention` de la librería NeuralOps, de complejidad lineal, mientras las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan la atención softmax GQA original como anclas de recuperación global.

Tras la cirugía, el modelo se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) para recuperar la representación oculta del profesor. El resultado es un modelo de aproximadamente 487 millones de parámetros, con arquitectura Qwen2 modificada, contexto nativo de 32 768 tokens heredado del base y licencia MIT.

Su relevancia es metodológica más que de rendimiento: documenta de forma reproducible el coste de sustituir atención softmax por atención lineal en un LM causal compacto (la perplejidad salta de 15,38 a 351 472,92 tras la cirugía y se recupera parcialmente hasta 900,43 tras la destilación), lo que lo convierte en un artefacto útil para estudiar atención subcuadrática y técnicas de destilación, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con cirugía de atención híbrida 3:1 (18/24 capas con `linformer_attention`, 6/24 con GQA softmax nativa) |
| Parametros totales | 486 998 656 (metadatos del Hub); el modelo base se cita con 494 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen2.5-0.5B soporta 32 768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 928,94 MB, más adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador); librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza d_h=64, RoPE con theta = 1 000 000). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `LinformerAttention` envuelta en `QwenAttentionAdapter`, y las capas [3, 7, 11, 15, 19, 23] mantienen la atención GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida, para evitar el colapso de proyecciones no inicializadas. El operador declara soporte causal autorregresivo, manejo de GQA y despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en destilación de representaciones ocultas en dos etapas, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps sobre una RTX 3090 de 24 GB y sin VRAM ocupada por el profesor. La etapa 1 (30 % del presupuesto, 101 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando un MSE por capa más 0,25 × (1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 25 pasos según el texto truncado de la model card) es una destilación de representación extremo a extremo; el detalle completo de esta segunda etapa no está disponible en la información proporcionada.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con pipeline `text-generation` y uso conversacional declarado en los tags.
- Atención lineal/subcuadrática en el 75 % de las capas mediante `LinformerAttention`, con soporte causal y GQA.
- Herencia de las capacidades del base Qwen2.5-0.5B en las 6 capas ancla, aunque degradadas por la destilación parcial.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo como inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como caso de estudio reproducible para medir el impacto de sustituir atención softmax por Linformer en un LM causal pequeño, comparando la perplejidad pre y post destilación (351 472,92 frente a 900,43).
- Experimentos de destilación de conocimiento: la telemetría publicada (dos etapas, presupuestos 30/70, objetivos MSE + coseno) permite replicar y comparar protocolos de destilación de representaciones ocultas en modelos de menos de 1 000 M de parámetros.
- Desarrollo de la librería NeuralOps: el repo incluye adaptadores (`QwenAttentionAdapter`) y despacho de kernels CUDA/Triton/PyTorch, útil para probar integración de operadores personalizados en transformers de Hugging Face.
- Benchmarking de cirugía de atención: permite evaluar topologías híbridas alternativas (por ejemplo, 3:1 frente a 1:1) sobre WikiText-2 con una línea base de profesor conocida (PPL 15,38).
- Docencia y formación técnica: ejemplo práctico de cómo una modificación arquitectónica agresiva destruye la calidad del modelo y cómo la destilación recupera solo una fracción (99,74 % de reducción relativa, pero aún 58× peor que el profesor).
- Pruebas de infraestructura de inferencia: al pesar menos de 1 GB en FP16, es adecuado para validar pipelines de carga de safetensors y adaptadores en entornos con GPU de gama media, sin expectativas de calidad conversacional.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados, `verified: false`). Evaluación sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size 8, grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras la cirugía | 351 472,92 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad tras destilación (2 etapas) | 900,43 | Métrica principal declarada en el model-index |
| Delta absoluto de perplejidad | −350 572,49 | Cambio logrado con la destilación |
| Reducción relativa de perplejidad | 99,74 % | Recuperación desde el pico post-cirugía |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (928,94 MB) más overhead de activaciones y caché KV; el contexto máximo efectivo no está documentado.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; el autor entrenó la destilación en una RTX 3090 de 24 GB, pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 2 GB de VRAM en FP16.
- Opciones de despliegue: la librería declarada es `neuralops`, con despacho de kernels CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el operador `linformer_attention` personalizado probablemente requiera el runtime de NeuralOps para ejecutarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-linformer-attention-wikitext2` | 487 M | no disponible | 900,43 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32 768 | 15,38 (declarado en la model card) | Apache 2.0 (base) | Hugging Face, transformers |
| Otros modelos de ~0,5 B con atención lineal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de atención lineal de tamaño similar no está disponible en la información proporcionada. Frente a su propio profesor, el modelo destilado presenta una perplejidad 58,5 veces mayor (900,43 frente a 15,38), lo que cuantifica el coste de la cirugía y de la destilación parcial.

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad post-destilación (900,43) sigue siendo 58,5 veces la del profesor (15,38), por lo que la generación de texto será incoherente o de baja calidad en la mayoría de casos.
- Riesgo alto de alucinación y de texto gramaticalmente incorrecto, derivado de la sustitución del 75 % de las capas de atención y de una destilación de solo 101 + 25 pasos.
- Evaluación limitada a un único conjunto (WikiText-2, validación, secuencia 512); no hay datos de MMLU, código, matemáticas ni conversación.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Dependencia de la librería `neuralops` y de un operador de atención personalizado (`linformer_attention`), lo que complica su uso con runtimes estándar como vLLM o llama.cpp.
- Licencia MIT en el repo del modelo, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0) que conviene revisar antes de uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- No apto para producción conversacional, agentes ni tool calling: no se documenta ninguna de esas capacidades y el rendimiento medido no lo respalda.
- El tamaño del repo (1,1 GB) incluye pesos FP16 completos (928,94 MB) más adaptador; no se ofrecen versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-linformer-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `linformer_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/linformer_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
