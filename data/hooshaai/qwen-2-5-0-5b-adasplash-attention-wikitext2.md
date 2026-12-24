# Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-adasplash-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro de su proyecto NeuralOps Attention Surgery Zoo. Parte de `Qwen/Qwen2.5-0.5B` (494 millones de parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor) y sustituye la atencion softmax GQA original de 18 de las 24 capas por el operador `adasplash_attention` (AdaSplashAttention, con alpha-entmax y radio local splash), manteniendo las 6 capas restantes con atencion GQA nativa en un patron hibrido 3:1.

El objetivo del experimento es medir el coste de recuperacion de un modelo causal de 0,5B tras una cirugia de atencion subcuadratica, seguida de destilacion de conocimiento en dos etapas sobre WikiText-2. Tras la sustitucion, la perplejidad cero-shot se dispara a 470.312,09 frente a 15,38 del modelo profesor; despues de la destilacion baja a 251,72, lo que supone una reduccion relativa del 99,95 % pero sigue siendo mas de 16 veces peor que el profesor.

Es relevante ahora como evidencia empirica reproducible (con telemetria publicada en `Hooshaai/neuralops-results` y leaderboard publico) de que reemplazar atencion softmax por operadores subcuadraticos en modelos pequenos exige destilacion y aun asi degrada sustancialmente la perplejidad. No es un modelo listo para produccion, sino una pieza de banco de pruebas de arquitecturas de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas con AdaSplashAttention (alpha-entmax, radio local splash) y 6/24 capas con GQA softmax nativa (patron 3:1) |
| Parametros totales | 494 millones (base Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realiza a longitud de secuencia 512 y el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,37 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoint completo FP16 mas adaptador, biblioteca `neuralops` (tamano del repo 1,6 GB) |

Detalles adicionales de la arquitectura base: 24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta = 1.000.000, GQA con expansion de 2 a 14 cabezas KV en las capas trasplantadas y herencia de pesos `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor sin proyecciones de salida duplicadas. Despacho de kernel en tres niveles: CUDA, Triton y PyTorch.

## Arquitectura y entrenamiento

El modelo aplica una cirugia de atencion determinista sobre los 24 bloques decodificadores de Qwen2.5-0.5B. Las capas con indices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 usan `adasplash_attention` envuelto en `QwenAttentionAdapter`; las capas 3, 7, 11, 15, 19 y 23 conservan la atencion softmax GQA preentrenada como ancla de enrutamiento contextual y recuperacion global. AdaSplashAttention combina alpha-entmax para dispersidad adaptativa con un radio local tipo splash, buscando complejidad subcuadratica.

El entrenamiento consistio en destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada con la arquitectura de cacheado offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM ocupada por el profesor. La etapa 1 (30 % del presupuesto, 95 pasos) congela backbone, embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layernorm con AdamW (lr=2.0e-4, weight_decay=0.01, clipping de gradiente 1.0), pesos maestros FP32 con AMP FP16, y una perdida de MSE entre estados ocultos mas 0.25 por (1 - coseno) entre representaciones del estudiante y del profesor. La segunda etapa no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion (pipeline `text-generation`, tag `conversational` heredado del modelo base).
- Soporte de RoPE y GQA, lo que permite reutilizar el pipeline de Qwen2.5 con el adaptador de atencion de NeuralOps.
- Capacidad de razonamiento y codigo: no disponible de forma fiable; la destilacion degrada la perplejidad a 251,72 frente a 15,38 del profesor, por lo que las capacidades heredadas estan seriamente comprometidas.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento (etiquetas think): no disponible.
- Vision o audio: no disponibles.

## Casos de uso

- Banco de pruebas de arquitecturas de atencion: comparar en igualdad de condiciones el operador `adasplash_attention` frente a otras variantes del Attention Zoo sobre la misma base Qwen2.5-0.5B y la misma receta de destilacion.
- Investigacion en mecanismos de transferencia de atencion: estudiar cuantas capas se pueden sustituir (aqui 18 de 24) sin colapso, midiendo la perplejidad cero-shot (470.312,09) y tras destilacion (251,72).
- Validacion de infraestructura de entrenamiento: reproducir el protocolo de cacheado offline de representaciones de NeuralOps que permite destilar en una RTX 3090 de 24 GB con 0 MB de VRAM del profesor.
- Evaluacion de kernels: comparar el despacho CUDA/Triton/PyTorch de `adasplash_attention` frente a atencion softmax en terminos de velocidad y perplejidad.
- Pruebas de regresion en pipelines de inferencia: usar el checkpoint como caso extremo de modelo degradado para comprobar que sistemas de evaluacion detectan correctamente caidas de calidad.
- Educacion y divulgacion: ilustrar de forma reproducible el impacto real de sustituir softmax por atencion subcuadratica en modelos de menos de 1B.
- Prototipado en entornos con pocos recursos: el modelo cabe en tarjetas consumer de 24 GB en FP16, aunque su calidad lo desaconseja para producto.

## Benchmarks y rendimiento

Resultados de perplejidad declarados por el autor en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, batch_size=8, grad_accum=4, en NVIDIA GeForce RTX 3090 de 24 GB. Las cifras no estan verificadas externamente.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante cero-shot (sin destilar) | 470.312,09 | Tras el trasplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion (2 etapas) | 251,72 | Metrica `perplexity` del model-index (no verificada) |
| Delta absoluto de perplejidad | -470.060,37 | Cambio logrado por destilacion |
| Reduccion relativa de perplejidad | 99,95 % | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,0 GB para los pesos FP16 del checkpoint (1021,37 MB) mas el adaptador; con KV cache para secuencia 512 el uso total se mantiene por debajo de 2 GB en configuracion estandar.
- GPU recomendadas: cualquier GPU con mas de 2-3 GB de VRAM; el propio autor usa una NVIDIA GeForce RTX 3090 de 24 GB para destilacion.
- Cabe en GPU consumer: si, practicamente en cualquier GeForce actual (GTX 1660, RTX 2060, RTX 3060, RTX 4060, RTX 4090) y en placas integradas con suficiente memoria unificada.
- Opciones de despliegue: la biblioteca nativa es `neuralops`, que necesita soporte de `adasplash_attention` (kernels CUDA/Triton/PyTorch). vLLM, llama.cpp, Ollama y TGI no soportan el operador sin adaptacion; no se indica soporte de formatos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los tags `subquadratic-attention` y `fast_kernels` apuntan a una ventaja asintotica en secuencias largas, pero no se publican mediciones.
- Coste de entrenamiento reproducido: 95 pasos en la etapa 1 (30 % del presupuesto) sobre una RTX 3090 con cacheado offline de representaciones y 0 MB de VRAM del profesor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-adasplash-attention-wikitext2 | 494 M | No disponible explicitamente (base: 32.768) | 251,72 (tras destilacion, autor) | MIT | Hugging Face (`Hooshaai/...`) |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 | 15,38 (profesor, medido por el autor) | Apache 2.0 (modelo base) | Hugging Face |
| Otras variantes del Attention Zoo de Hooshaai | 494 M | No disponible | Ver leaderboard del proyecto | MIT | Hugging Face Spaces |
| Modelos subcuadraticos comparables (p. ej. con atencion lineal o Mamba hibrida) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad de 251,72 es unas 16 veces mayor que la del profesor (15,38); no debe usarse en produccion para generacion, razonamiento ni codigo.
- Riesgo elevado de alucinacion y de texto incoherente, consecuencia directa del colapso tras la cirugia de 18/24 capas y de la destilacion parcial.
- Solo ingles: el campo `language` declara unicamente `en`; el comportamiento en otros idiomas no esta evaluado.
- Evaluacion limitada: la unica metrica publicada es perplejidad en validacion de WikiText-2 a longitud 512; no hay benchmarks de tareas ni verificacion externa del valor 251,72.
- Sesgos desconocidos: no hay analisis de sesgos, toxicidad ni seguridad en la informacion proporcionada; hereda potencialmente los del corpus WikiText-2 y del modelo base.
- Restriccion de dependencia tecnica: requiere la biblioteca `neuralops` y sus kernels de `adasplash_attention`; no es directamente desplegable en stacks estandar sin portar el operador.
- Licencia: el checkpoint se publica bajo MIT (enlace a la licencia del repositorio NeuralOps), pero el modelo base Qwen2.5-0.5B tiene su propia licencia Apache 2.0, que conviene revisar antes de cualquier uso derivado.
- Contexto: aunque el modelo base soporta 32.768 tokens, la cirugia y la destilacion se hicieron a 512 tokens, por lo que el rendimiento en ventanas largas no esta validado.
- Uso previsto: investigacion y comparativa de arquitecturas de atencion, no aplicaciones finales.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-adasplash-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de AdaSplashAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
