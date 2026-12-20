# Hooshaai/qwen-2.5-0.5b-gqa-attention-wikitext2

## Resumen
`qwen-2.5-0.5b-gqa-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hooshaai) ha sustituido quirúrgicamente 18 de las 24 capas de atención del decodificador por el operador `gqa_attention` (`GroupedQueryAttention`) de la librería NeuralOps, manteniendo 6 capas nativas de Qwen2 como anclas (topología híbrida 3:1). Tras la cirugía, el modelo se destiló en dos etapas sobre WikiText-2 para recuperar la calidad de representaciones perdida.

El interés del modelo es metodológico: sirve como banco de pruebas público para evaluar «attention surgery» y destilación de representaciones en un transformer causal pequeño (535 millones de parámetros de pesos en el Hub, 24 capas, dimensión 896, 14 cabezas de consulta y 2 de clave/valor). No es un modelo para producción: su perplexity tras la destilación es de 126,42 frente a 15,38 del profesor original, lo que refleja una degradación muy severa pese a la recuperación del 99,98 % respecto al colapso inicial.

Se publica bajo licencia MIT, en formato safetensors, con librería personalizada `neuralops` y etiqueta de idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 con topología híbrida: 18/24 capas con operador `gqa_attention` (NeuralOps) y 6/24 capas con atención GQA nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base Qwen2.5-0.5B se cita con 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con longitud de secuencia 512 durante la destilación) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento
Parte de `Qwen/Qwen2.5-0.5B`: 24 capas de decodificador, dimensión de modelo 896, 14 cabezas de consulta, 2 cabezas de clave/valor (GQA), dimensión de cabeza 64 y RoPE con theta 1.000.000. La «cirugía» reemplaza las capas de índice [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `GroupedQueryAttention` envuelto en `QwenAttentionAdapter`, y conserva como anclas las capas [3, 7, 11, 15, 19, 23]. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados, con expansión de cabezas KV de 2 a 14. El operador soporta máscara causal, GQA y despacho de kernels en tres niveles (CUDA, Triton, PyTorch).

La destilación se hizo en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación) con caché offline de representaciones en una RTX 3090 de 24 GB. La etapa 1 (30 % del presupuesto, 118 pasos) congela embeddings, MLP y `lm_head` y entrena solo atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros FP32 con AMP FP16, minimizando MSE por capa más 0,25·(1 − coseno) entre representaciones ocultas del alumno y del profesor. La etapa 2 (70 % del presupuesto, 270 pasos) aplica destilación de representaciones extremo a extremo; la model card aparece truncada en ese punto, por lo que el detalle final no está disponible.

## Capacidades
- Generación de texto causal autorregresiva en inglés, heredada del modelo base.
- Conversación multi-turno según la etiqueta `conversational` del Hub, aunque sin evaluación específica publicada.
- Atención con máscara causal y manejo de GQA en las capas transplantadas.
- RoPE con theta 1.000.000 en la arquitectura base.
- No hay evidencia publicada de soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento con etiquetas think.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso
- Investigación en atención subcuadrática: comparar el operador `gqa_attention` de NeuralOps frente a la atención GQA nativa de Qwen2 en un modelo pequeño y reproducible, usando la perplexity en WikiText-2 como métrica de control.
- Experimentos de «attention surgery»: partir de este checkpoint para probar nuevas proporciones híbridas (por ejemplo 2:1 o 4:1) y medir el coste de recuperación con destilación.
- Docencia y divulgación sobre destilación de representaciones: el par de métricas 579.546,96 (pre-KD) y 126,42 (post-KD) ilustra de forma cuantitativa el colapso y la recuperación parcial tras sustituir capas.
- Validación de pipelines de destilación con caché offline: el protocolo descrito permite entrenar con 0 MB de VRAM del profesor en una GPU de 24 GB, útil para reproducir metodologías en hardware consumer.
- Pruebas de integración de la librería `neuralops`: verificar la carga de checkpoints safetensors con adaptadores y el despacho CUDA/Triton/PyTorch en un modelo de 0,5B.
- Generación de texto exploratoria en inglés para inspección cualitativa de fallos de recuperación de contexto, dado el bajo coste de inferencia de un modelo de 0,5B.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexity del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplexity del alumno zero-shot tras la cirugía (pre-KD) | 579.546,96 | Inmediatamente después del transplante de 18/24 capas |
| Perplexity del alumno tras destilación (post-KD) | 126,42 | Tras destilación en dos etapas de representaciones ocultas |
| Delta absoluto de perplexity | −579.420,54 | Cambio logrado mediante destilación |
| Reducción relativa de perplexity | 99,98 % | Recuperación respecto al pico post-cirugía |

Medido en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB. El resultado de 126,42 está marcado como no verificado (`verified: false`) en el model-index. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB solo para pesos (1021,18 MB), más caché KV y activaciones; alrededor de 2 GB en total con contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 0,6 GB de pesos; en 4 bits, en torno a 0,35 GB (estimaciones a partir del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; la destilación se realizó en una RTX 3090 de 24 GB, pero la inferencia cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer y también en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: la model card declara la librería `neuralops` con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al usar operadores personalizados y un adaptador `QwenAttentionAdapter` es probable que requiera código específico de NeuralOps.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-gqa-attention-wikitext2` | 535.364.224 | no disponible | PPL 126,42 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | no disponible en la información | PPL 15,38 | no disponible en la información | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros modelos de 0,5B (por ejemplo familias Llama o SmolLM) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |

La comparación relevante es con su propio modelo base: el checkpoint destilado multiplica por más de 8 la perplexity del profesor (126,42 frente a 15,38), por lo que no es competitivo como modelo de generación general, sino como artefacto de investigación.

## Limitaciones y advertencias
- Degradación severa de calidad: la perplexity post-destilación (126,42) es 8,2 veces la del modelo base (15,38), lo que indica que la destilación recupera solo una fracción de la capacidad original.
- El resultado de 126,42 está marcado como no verificado en el model-index; no hay evaluación independiente.
- Solo inglés declarado; no hay datos sobre rendimiento multilingüe.
- Riesgo elevado de alucinación y de incoherencias en generaciones largas, coherente con la perplexity medida.
- La model card está truncada en la descripción de la etapa 2 de destilación, por lo que el protocolo completo no es reproducible tal cual.
- Dependencia de la librería `neuralops` y de operadores de atención personalizados: la carga en frameworks estándar (transformers, vLLM, llama.cpp) no está garantizada.
- Licencia MIT, permisiva para uso comercial, pero la ausencia de evaluación de calidad desaconseja su uso en producción.
- No hay información sobre sesgos, toxicidad ni filtrado del dataset de destilación (WikiText-2, texto enciclopédico en inglés).
- El contexto máximo no está documentado; la evaluación se hizo a 512 tokens y no hay evidencia de comportamiento más allá de esa longitud.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-gqa-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `gqa_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/gqa_attention.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
