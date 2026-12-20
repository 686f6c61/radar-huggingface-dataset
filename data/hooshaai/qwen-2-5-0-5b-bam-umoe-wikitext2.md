# Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 millones de parámetros) en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido reemplazadas por el operador `bam_umoe` (`BAMUMoEBlock`, familia sparse) de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA original de Qwen2 como anclas. El resultado es una topología híbrida 3:1 que busca combinar la eficiencia subcuadrática de un mecanismo de atención disperso con la capacidad de recuperación de las cabezas de inducción de la atención softmax completa.

Tras el transplante, el modelo fue destilado en dos etapas mediante alineamiento de representaciones ocultas sobre WikiText-2, partiendo de una perplejidad catastrófica de 338.496,47 (zero-shot tras la cirugía) hasta 80,85 tras la destilación. El modelo base de referencia obtiene 15,38 en la misma métrica, por lo que la brecha de calidad sigue siendo sustancial. Se trata de una pieza de investigación sobre atención eficiente y destilación, no de un modelo listo para producción.

Es relevante ahora porque documenta de forma reproducible una metodología de sustitución de bloques de atención en modelos compactos, con telemetría completa de entrenamiento y artefactos publicados bajo licencia MIT, lo que permite reproducir y extender el experimento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con topología híbrida: 18/24 capas con `bam_umoe` (atención dispersa tipo MoE) y 6/24 capas con GQA softmax nativa |
| Parámetros totales | 494.085.760 (494M) |
| Parámetros activos | no disponible (el operador `bam_umoe` se describe como "Unified Mixture of Experts Attention Block", pero no se publican parámetros activos por token) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se realizó a longitud de secuencia 512) |
| Tipos de cuantización | no disponible (pesos publicados en FP16 completo, 942,46 MB, más adaptador; el repo ocupa 1,1 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 capas de decoder, dimensión de modelo D=896, 14 cabezas de query, 2 cabezas KV (GQA), dimensión de cabeza d_h=64 y RoPE con theta=1.000.000. Sobre esa base, NeuralOps aplica una cirugía determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `bam_umoe` envuelto en `QwenAttentionAdapter`, y las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicación. El operador soporta causalidad autorregresiva, gestión de GQA, RoPE mediante adaptador y despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 121 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0), pesos maestros en FP32 con AMP FP16 y GradScaler, minimizando MSE por capa más 0,25 · (1 − coseno(h_s, h_t)). La etapa 2 (70% del presupuesto, 284 pasos) realiza destilación end-to-end de representaciones con el término coseno ponderado a 0,50. La perplejidad pasó de 338.496,47 tras la cirugía a 80,85 tras la destilación, una reducción relativa del 99,98% respecto al pico post-cirugía, pero todavía muy lejos del profesor (15,38).

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno básica (el pipeline declarado es `text-generation` y los tags incluyen `conversational`).
- Atención causal con soporte de GQA y RoPE mediante adaptador.
- Atención dispersa subcuadrática en 18 de las 24 capas, con despacho de kernels CUDA/Triton/PyTorch.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Investigación en atención eficiente: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir bloques de atención softmax por operadores dispersos en modelos de 0,5B, comparando perplejidad antes y después de la destilación.
- Experimentos de destilación de representaciones: la telemetría de las dos etapas (121 + 284 pasos, objetivos MSE + coseno) permite replicar y variar el protocolo de alineamiento de estados ocultos en modelos pequeños.
- Benchmarking de kernels: los tres niveles de despacho (CUDA, Triton, PyTorch) permiten comparar latencia y corrección numérica del operador `bam_umoe` frente a la atención GQA nativa en la misma arquitectura.
- Estudio de topologías híbridas: la configuración 3:1 con anclas en las capas 3, 7, 11, 15, 19 y 23 permite analizar qué capas admiten atención dispersa sin colapsar la recuperación de contexto.
- Docencia y formación: ejemplo completo y abierto (MIT) de cirugía de atención con artefactos, métricas y código enlazado, adecuado para explicar GQA, RoPE y destilación por representaciones.
- Prototipado de pipelines de generación de texto en inglés con requisitos de VRAM muy bajos (menos de 1 GB en FP16), siempre que se acepte la calidad reducida frente al modelo base.
- Validación de infraestructura NeuralOps: el checkpoint ejercita la integración de `QwenAttentionAdapter`, la serialización determinista de pesos y la caché offline de representaciones del profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras la cirugía | 338.496,47 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 80,85 | Evaluación en WikiText-2 validation, secuencia 512, batch 8, grad_accum 4 |
| Delta absoluto de perplejidad | −338.415,61 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,98% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (pesos de 942,46 MB), más overhead de activaciones y caché KV; el repo completo ocupa 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente por tamaño; el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para la destilación con caché offline de representaciones del profesor.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: la librería declarada es `neuralops` con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al usar un operador de atención personalizado (`bam_umoe`) es probable que requiera el código de NeuralOps para cargarse correctamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2` | 494M | no disponible (base: 32.768) | 80,85 (post-KD, declarada) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 (referencia del autor) | Apache 2.0 (según el modelo base) | Hugging Face, amplio soporte (transformers, vLLM, llama.cpp) |
| Otros modelos de ~0,5B (p. ej. familias Llama o SmolLM) | ~0,5B | variable | no disponible | variable | Hugging Face |

La comparación directa con el profesor es la más informativa: misma arquitectura y mismo número de parámetros, pero el checkpoint destilado multiplica por más de cinco la perplejidad (80,85 frente a 15,38). No se dispone de datos para comparar con otras alternativas de 0,5B en la información proporcionada.

## Limitaciones y advertencias

- Brecha de calidad significativa frente al modelo base: perplejidad 80,85 frente a 15,38 en WikiText-2, lo que se traduce en generaciones menos coherentes y mayor tasa de error.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Riesgo elevado de alucinación y de degradación en contextos largos: la evaluación se limita a secuencias de 512 tokens y no se publican resultados a longitudes mayores.
- La atención dispersa en 18/24 capas puede afectar la recuperación de información distante; las 6 capas GQA ancla mitigan el problema, pero no lo eliminan.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la información pública del modelo base), que debe respetarse en uso comercial.
- Dependencia de la librería `neuralops` y del operador `bam_umoe`: no se documenta compatibilidad con runtimes estándar de inferencia, lo que complica el despliegue en producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El checkpoint está orientado a investigación; no hay evidencia de evaluación en tareas downstream (razonamiento, código, matemáticas) ni de robustez frente a prompts adversarios.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B y entrenarse sobre WikiText-2, es esperable que herede los sesgos del corpus de Wikipedia en inglés y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-bam-umoe-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `bam_umoe`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
