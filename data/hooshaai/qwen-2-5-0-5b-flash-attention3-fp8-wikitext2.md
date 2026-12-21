# Hooshaai/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2

## Resumen

Este repositorio contiene un checkpoint derivado de Qwen/Qwen2.5-0.5B en el que se ha aplicado una "cirugía de atención" (attention surgery) sobre 18 de sus 24 bloques decoder, sustituyendo la atención softmax original por el operador FlashAttention3FP8 de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps (attention-zoo), una iniciativa experimental centrada en operadores de atención subcuadráticos y su integración en modelos existentes.

El modelo resuelve un problema de investigación: evaluar hasta qué punto se puede reemplazar la atención estándar por kernels acelerados en FP8 (FlashAttention-3) manteniendo la calidad del modelo base mediante destilación. La arquitectura resultante es un híbrido 3:1: 18 capas usan FlashAttention3FP8 y 6 capas conservan la atención GQA nativa de Qwen2.5 como anclas de recuperación contextual. El contexto y la arquitectura de base son los de Qwen2.5-0.5B (24 capas, D=896, 14 cabezas de consulta y 2 de clave/valor, RoPE con theta=1.000.000).

Su relevancia es principalmente experimental: el modelo base tiene 535 millones de parámetros totales (494M según la model card), pero tras la cirugía y la destilación la perplejidad en WikiText-2 se sitúa en 426,76 frente a los 15,38 del profesor original, lo que indica una degradación muy severa de calidad. Es útil como referencia para estudiar los límites de la sustitución de operadores de atención y las técnicas de destilación de representaciones, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 con cirugía de atención híbrida 3:1 (18/24 capas con FlashAttention3FP8, 6/24 con GQA softmax nativa) |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no especificada en la ficha) |
| Tipos de cuantizacion | FP8 (e4m3fn) para el operador de atención; pesos en FP16 completo (1021,18 MB) más adaptador |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B (24 bloques decoder, dimensión de modelo 896, 14 cabezas de consulta, 2 cabezas KV con GQA, dimensión de cabeza 64, RoPE con theta=1.000.000). Sobre esa base se aplica una cirugía determinista de proporción 3:1: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 de 24, el 75%) usan el operador FlashAttention3FP8 envuelto en un QwenAttentionAdapter, mientras que las capas [3, 7, 11, 15, 19, 23] (6 de 24, el 25%) mantienen la atención GQA softmax original como anclas de enrutamiento contextual. Cada capa transplantada hereda los tensores q_proj, k_proj, v_proj y o_proj del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

El operador FlashAttention3FP8 implementa atención multi-cabeza acelerada por hardware en precisión FP8 (e4m3fn) con kernels FlashAttention-3 sobre GPU Hopper (SM 9.0+), con fallback automático a PyTorch SDPA en hardware anterior o CPU, y despacho de kernel en tres niveles (CUDA/Triton/PyTorch). El entrenamiento consistió en destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (Salesforce/wikitext, wikitext-2-raw-v1), realizada en una RTX 3090 de 24 GB con la arquitectura de caché offline de representaciones de NeuralOps. La etapa 1 (30% del presupuesto, 121 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros en FP32 con AMP FP16 GradScaler, minimizando MSE de estados ocultos por capa más 0.25×(1 − coseno entre estados del estudiante y del profesor). La etapa 2 (70% del presupuesto, 279 pasos) realiza destilación de representaciones extremo a extremo.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Atención con soporte de GQA y RoPE gestionado por adaptador.
- Operador de atención acelerado en FP8 sobre GPU Hopper, con fallback a SDPA en hardware pre-Hopper o CPU.
- Destilación de representaciones ocultas integrada como artefacto del repositorio (checkpoint FP16 más adaptador).
- Capacidad conversacional declarada en los tags del Hub (pipeline text-generation, conversational).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre operadores de atención subcuadráticos: el modelo sirve como banco de pruebas para medir el impacto de sustituir atención softmax por FlashAttention3FP8 en un transformer pequeño, comparando perplejidad antes y después de la cirugía.
- Estudio de técnicas de destilación de representaciones: la telemetría publicada (perplejidad de 1.198.067,61 tras la cirugía y 426,76 tras la destilación) permite reproducir y analizar protocolos de destilación en dos etapas con backbone congelado.
- Benchmarking de kernels FP8 en Hopper: útil para validar el despacho CUDA/Triton/PyTorch y el fallback a SDPA en distintos entornos de GPU.
- Experimentos de arquitecturas híbridas de atención: la proporción 3:1 entre capas transplantadas y capas ancla permite estudiar el equilibrio entre eficiencia y recuperación de heads de inducción en modelos compactos.
- Docencia y formación en cirugía de modelos: ejemplo didáctico de cómo transplantar operadores manteniendo la herencia de pesos q/k/v/o del profesor.
- Evaluación de la degradación por cuantización FP8 en atención: comparación directa con el profesor Qwen2.5-0.5B en WikiText-2 a longitud de secuencia 512.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot tras cirugía (pre-KD) | 1.198.067,61 | Inmediatamente tras transplantar 18/24 capas |
| Perplejidad tras destilación (post-KD) | 426,76 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -1.197.640,85 | Cambio logrado por destilación |
| Reducción relativa de perplejidad | 99,96% | Recuperación desde el pico post-cirugía |

Dataset: WikiText-2 (wikitext-2-raw-v1), split de validación, secuencia de longitud 512 (batch_size=8, grad_accum=4), medido en NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB y los pesos en FP16 completo pesan 1021,18 MB; en FP16 se necesita aproximadamente 1,1-1,3 GB de VRAM más overhead de activaciones y caché KV.
- GPU recomendadas: para aprovechar el kernel FlashAttention3FP8 se requiere GPU Hopper (SM 9.0+, por ejemplo H100); en hardware pre-Hopper (A100, RTX 3090, RTX 4090) o CPU se aplica fallback automático a PyTorch SDPA.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, etc.), aunque sin aceleración FP8 nativa.
- Opciones de despliegue: la librería declarada es neuralops; el formato safetensors permite carga con transformers estándar dado que el modelo base es Qwen2.5-0.5B. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2 | 535M (494M según model card) | no disponible | 426,76 (post-KD) | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens (según documentación de Qwen2.5) | 15,38 (referencia del autor) | Apache 2.0 | Hugging Face |
| Modelos de 0,5B comparables (por ejemplo Qwen2.5-0.5B-Instruct) | ~494M | 32.768 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa directa con el profesor muestra una degradación de perplejidad de más de 27 veces (426,76 frente a 15,38), lo que sitúa a este checkpoint muy por debajo del modelo base en calidad de lenguaje. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad post-destilación (426,76) es 27,7 veces la del profesor (15,38); el modelo no es adecuado para producción sin una destilación adicional sustancial.
- El resultado de perplejidad está marcado como no verificado (verified: false) en el model-index.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La aceleración FP8 solo está disponible en GPU Hopper (SM 9.0+); en otras GPU se ejecuta el fallback SDPA, con lo que se pierde el beneficio del operador transplantado.
- El modelo está entrenado/destilado únicamente sobre WikiText-2, un corpus enciclopédico; el dominio de aplicación es muy estrecho.
- No se documentan capacidades de tool calling, agentes, visión ni contexto largo verificado.
- Riesgo de alucinación alto dado el nivel de perplejidad y la naturaleza experimental del checkpoint.
- Licencia MIT declarada en el repo, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0; conviene revisar la compatibilidad de obligaciones en uso comercial.
- El repositorio declara la librería neuralops, poco extendida; la carga con transformers estándar puede requerir adaptaciones.
- La longitud de contexto efectiva no está documentada; no asumir los 32.768 tokens del modelo base sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementación del operador FlashAttention3FP8: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3_fp8.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
