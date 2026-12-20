# Hooshaai/qwen-2.5-0.5b-gdn2-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-gdn2-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del transformer original por un operador de atención lineal recurrente denominado `gdn2_attention` (Gated DeltaNet 2, con recurrencia lineal desacoplada de borrado y escritura). El trabajo lo publica el autor Hooshaai dentro del proyecto NeuralOps, una biblioteca de cirugía de atención ("attention surgery") y destilación de conocimiento orientada a arquitecturas subcuadráticas.

El modelo se presenta como una prueba de concepto de sustitución quirúrgica de operadores de atención: se mantienen 6 capas con la atención GQA softmax nativa de Qwen2 (índices 3, 7, 11, 15, 19 y 23) como anclas de recuperación global y se reemplazan las otras 18 por `GDN2Attention` envuelto en un adaptador. Posteriormente se aplica una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) para intentar recuperar la representación oculta del modelo profesor.

Es relevante ahora porque documenta de forma transparente un resultado negativo: tras la cirugía y la destilación, la perplejidad en la validación de WikiText-2 se queda en 1.805.602,10 frente a los 15,38 del profesor, es decir, una reducción del 0,00 %. El repositorio sirve más como material de investigación sobre atención lineal y pipelines de destilación que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con cirugía híbrida 3:1 (18/24 capas con `GDN2Attention` y 6/24 capas con GQA softmax nativa) |
| Parametros totales | 533.994.100 (metadatos del Hub); 494 M según la model card para el Qwen2.5-0.5B base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se hizo a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1018,56 MB, más un adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo más adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, con 24 capas de decodificador, dimensión de modelo D = 896, 14 cabezas de consulta, 2 cabezas KV (GQA) y dimensión de cabeza d_h = 64. Sobre esa base se aplica la topología `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `GDN2Attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada para mantener el enrutamiento contextual global y los anclajes de recuperación. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

El operador `GDN2Attention` implementa una recurrencia lineal con puerta y borrado/escritura desacoplados, según la formulación S_t = S_{t-1} · alpha_t · (I − beta_erase_t · k_t k_t^T) + beta_write_t · k_t v_t^T. Soporta causalidad autoregresiva, gestión de RoPE mediante adaptador (theta = 1.000.000) y despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM de profesor en GPU. La etapa 1 (30 % del presupuesto, 2 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr = 2,0e-4, weight decay 0,01, clipping de gradiente 1,0), pesos maestros en FP32 con AMP FP16 y una pérdida de MSE por capa más 0,25 · (1 − cos(h_s, h_t)). La etapa 2 (70 % del presupuesto, 4 pasos) hace destilación extremo a extremo con la misma familia de pérdida ponderada a 0,50 y lr = 6,0e-5. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Conversación multi-turno (el pipeline declarado es `text-generation` y los tags incluyen `conversational`).
- Ejecución de atención subcuadrática en 18 de las 24 capas, con kernels CUDA, Triton y PyTorch.
- Compatibilidad con el adaptador de atención de NeuralOps para GQA y RoPE.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: solo inglés según el campo `language`.
- No se documenta ningún tipo de capacidad especial adicional.

## Casos de uso

- Investigación sobre atención lineal y subcuadrática: el checkpoint permite comparar empíricamente el efecto de sustituir atención softmax por una recurrencia lineal con puerta en un modelo pequeño, usando la perplejidad de WikiText-2 como métrica de referencia.
- Reproducción de pipelines de destilación de conocimiento: sirve como caso de estudio reproducible de destilación en dos etapas con caché offline de representaciones y presupuesto de pasos muy reducido (6 pasos totales).
- Desarrollo de la biblioteca NeuralOps: el repositorio actúa como banco de pruebas para el registro `ATTENTION_REGISTRY`, los adaptadores `QwenAttentionAdapter` y el despacho de kernels en tres niveles.
- Experimentos de cirugía de atención en modelos compactos: permite evaluar topologías híbridas (por ejemplo, 3:1) y medir el coste de mantener capas ancla de GQA softmax.
- Docencia y formación técnica: ilustra de forma cuantitativa por qué una destilación insuficiente (6 pasos) no recupera la calidad de un modelo profesor y cómo se reporta un resultado negativo con transparencia.
- Validación de infraestructura de serialización y evaluación: el checkpoint se puede usar para probar flujos de carga en FP16, evaluación de perplejidad a longitud 512 con batch 8 y grad_accum 4, y verificación de pesos deterministas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, medidos en la partición de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch_size 8 y grad_accum 4, sobre una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplejidad del estudiante tras la cirugía (pre-KD) | 1.805.602,10 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras la destilación (post-KD) | 1.805.602,10 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | +0,00 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 0,00 % | Recuperación respecto al pico zero-shot |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los pesos (1018,56 MB) más el adaptador y las cachés de activación; el tamaño del repositorio es de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 con contexto corto; la destilación se realizó en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o superiores, siempre que se disponga de soporte para los kernels de NeuralOps (CUDA o Triton) o se use la ruta PyTorch.
- Opciones de despliegue: la librería declarada es `neuralops`, no estándar; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La ruta PyTorch de tres niveles permite ejecución sin CUDA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-gdn2-attention-wikitext2` | 533.994.100 (metadatos Hub) | no disponible | 1.805.602,10 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 tokens (modelo base) | 15,38 | Apache 2.0 (modelo base Qwen2.5) | Hugging Face, transformers |
| Alternativas de ~0,5 B con atención estándar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el profesor muestra una diferencia de más de cinco órdenes de magnitud en perplejidad, lo que indica que el checkpoint no es competitivo como modelo de generación de texto en su estado actual. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad de generación muy degradada: la perplejidad post-destilación (1.805.602,10) es más de 100.000 veces la del profesor (15,38), por lo que el modelo no es apto para producción.
- La destilación no produjo mejora medible: el delta de perplejidad es +0,00 y la reducción relativa es 0,00 %, probablemente por el presupuesto de solo 6 pasos totales.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-0.5B hereda los sesgos del corpus de entrenamiento original, no documentados aquí.
- Riesgo de alucinación: muy alto, dado el colapso de la perplejidad.
- Limitaciones de idioma: solo inglés (`en`); no se declara soporte multilingüe.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base `Qwen/Qwen2.5-0.5B` tiene su propia licencia (Apache 2.0) que debe respetarse en uso comercial.
- Dependencia de una librería no estándar (`neuralops`) y de kernels CUDA/Triton propios; la portabilidad a otros runtimes no está garantizada.
- El campo de longitud de contexto no está documentado en la model card; la evaluación se realizó a 512 tokens.
- Los resultados de benchmarks están marcados como `verified: false` en el `model-index`.
- El modelo es un artefacto de investigación; no se recomienda su uso en aplicaciones reales sin una validación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-gdn2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `GDN2Attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
