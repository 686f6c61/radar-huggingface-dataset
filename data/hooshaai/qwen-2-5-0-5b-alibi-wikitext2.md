# Hooshaai/qwen-2.5-0.5b-alibi-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-alibi-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido sustituidas por el operador `ALiBiAttention` de la librería NeuralOps, manteniendo 6 capas con la atención GQA original de Qwen2 como anclas. El resultado es un modelo híbrido 3:1 con sesgo posicional lineal (ALiBi) en lugar de RoPE en la mayoría de capas, pensado para estudiar extrapolación de longitud y atención subcuadrática en modelos compactos.

Tras la sustitución, el modelo fue destilado en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`) mediante alineamiento de representaciones ocultas, reduciendo la perplejidad de 1.347.292,33 (estado cero-shot tras la cirugía) a 95,07. El modelo base de referencia (`Qwen/Qwen2.5-0.5B`) obtiene 15,38 en el mismo conjunto, por lo que la brecha de calidad sigue siendo muy grande.

Es relevante como artefacto de investigación sobre técnicas de sustitución de operadores de atención y destilación de conocimiento, no como modelo listo para producción. Cuenta con 182 descargas y 0 likes en el Hub, licencia MIT y un tamaño de repositorio de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 18/24 capas con ALiBiAttention (NeuralOps) y 6/24 con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.364.224 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se realizó a longitud 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (494M parámetros, 24 capas, dimensión 896, 14 cabezas de consulta y 2 de clave/valor con GQA, dimensión de cabeza 64). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `ALiBiAttention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de recuperación contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

ALiBi aplica un sesgo aditivo por cabeza `bias[h, i, j] = -slope_h * (i - j)` en modo causal, sin embeddings posicionales, lo que favorece la extrapolación de longitud. El adaptador gestiona RoPE con theta = 1.000.000 y ofrece despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistió en destilación de conocimiento en dos etapas con caché offline de representaciones, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor en GPU. La etapa 1 (30% del presupuesto, 116 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr 2.0e-4, weight decay 0.01, clipping 1.0) y pérdida `MSE + 0.25 * (1 - cos(h_s, h_t))`. La etapa 2 (70% del presupuesto, 267 pasos) realiza destilación end-to-end de representaciones con `MSE + 0.50 * (1 - cos(h_s, h_t))` a lr 6.0e-5.

## Capacidades

- Generación de texto autoregresiva causal en inglés.
- Razonamiento y conversación básicos, heredados del modelo base Qwen2.5-0.5B (capacidad muy limitada por el tamaño de 0,5B).
- Soporte de atención con sesgo lineal ALiBi en 18 de 24 capas, orientado a extrapolación de longitud.
- Compatibilidad con GQA en las capas ancla y en el adaptador de atención.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Investigación sobre sustitución de operadores de atención: el checkpoint permite comparar directamente el efecto de reemplazar RoPE por ALiBi en un modelo compacto, manteniendo capas ancla para aislar el impacto de la cirugía.
- Estudio de extrapolación de longitud: al usar ALiBi en la mayoría de capas, es un banco de pruebas para medir degradación de perplejidad al aumentar la longitud de secuencia más allá de los 512 tokens de entrenamiento.
- Experimentos de destilación de conocimiento: el protocolo de dos etapas y la telemetría publicada (perplejidad pre-KD de 1.347.292,33 frente a post-KD de 95,07) sirven como referencia reproducible para investigar recuperación tras cirugía de pesos.
- Benchmarking de kernels de atención: el despacho CUDA/Triton/PyTorch de NeuralOps permite evaluar rendimiento de implementaciones ALiBi en GPUs consumer.
- Docencia y divulgación técnica: ejemplo práctico de cómo se modifica un transformer preentrenado a nivel de capa y cómo se mide el coste de esa modificación.
- Prototipado de pipelines de generación de texto en inglés con modelos de 0,5B para entornos con recursos muy limitados, siempre que se acepte la calidad reducida frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras cirugía | 1.347.292,33 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 95,07 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | -1.347.197,26 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,99% | Recuperación desde el pico zero-shot |

Evaluación realizada sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación) a longitud de secuencia 512, batch_size 8 y grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 1021,18 MB, por lo que la inferencia cabe en GPUs con 2-4 GB de VRAM; con cuantización a 8 bits o 4 bits (no publicada en el repo, pero aplicable con herramientas estándar) se reduciría a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: el repo usa la librería `neuralops` y pesos safetensors; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida con ALiBi probablemente requiera el código de NeuralOps para cargar correctamente el adaptador.
- Latencia y throughput estimados: no disponibles. El autor solo reporta que la destilación se ejecutó en una RTX 3090 de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-alibi-wikitext2` | 535M | No disponible (evaluado a 512) | 95,07 (post-KD) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | Hasta 32.768 tokens | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face |
| `Qwen/Qwen2.5-1.5B` | 1.540M | Hasta 32.768 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `HuggingFaceTB/SmolLM2-360M` | 360M | 8.192 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con su propio modelo base: el checkpoint destilado multiplica por más de 6 la perplejidad (95,07 frente a 15,38), lo que refleja el coste de la cirugía de atención. No se han encontrado en la información proporcionada otros modelos con sustitución ALiBi equivalente para comparar.

## Limitaciones y advertencias

- Calidad muy degradada respecto al modelo base: la perplejidad en WikiText-2 es 95,07 frente a 15,38 del profesor, una diferencia de más de 6x.
- Solo inglés: los metadatos declaran únicamente `en`; no hay evidencia de capacidades multilingües.
- Riesgo elevado de alucinación y de generación incoherente, esperable en un modelo de 0,5B además del deterioro por la cirugía.
- Longitud de contexto no documentada: la evaluación se hizo a 512 tokens y no hay datos de comportamiento más allá.
- Dependencia de la librería `neuralops`: la carga correcta del adaptador ALiBi y de las capas híbridas puede requerir el código del repositorio NeuralOps, lo que complica el despliegue con runtimes estándar.
- Licencia MIT en el repo, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el modelo base); conviene revisar ambas antes de uso comercial.
- Benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay resultados independientes de MMLU, HumanEval ni GSM8K.
- Uso recomendado: investigación y experimentación, no producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-alibi-wikitext2
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de ALiBiAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/alibi.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
