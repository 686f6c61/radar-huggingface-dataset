# arthurblg1802/supra3m-v4-code

## Resumen

Supra-3M v4 es un modelo de lenguaje de arquitectura híbrida desarrollado por el usuario independiente arthurblg1802, publicado en Hugging Face bajo el identificador `arthurblg1802/supra3m-v4-code`. Se trata de un experimento de investigación centrado en arquitecturas alternativas a la atención transformer pura, combinando capas de decaimiento lineal (GDN-2, del paquete `fla-core`) con capas de atención GQA con puerta de salida. El modelo tiene 2.972.496 parámetros, justo por debajo del límite autoimpuesto de 3M, y una ventana de contexto de 1.024 tokens.

El repositorio no contiene los pesos del modelo en formato de inferencia estándar, sino el código de entrenamiento, la configuración y los scripts necesarios para reproducir el proyecto desde cero. Los datos de entrenamiento (24.130 millones de tokens empaquetados en shards) y los checkpoints residen en repositorios privados separados del mismo autor, por lo que el modelo no es directamente descargable ni ejecutable por terceros a partir de esta ficha.

El interés del proyecto es fundamentalmente arquitectónico y metodológico: documenta con detalle la recurrencia de GDN-2, las decisiones de entrenamiento (Muon + AdamW, 92.000 pasos, 1,32M tok/s en una RTX Pro 6000) y la construcción de un corpus de 24B tokens con un 18,9% de contenido matemático. No obstante, la ausencia de pesos públicos, licencia e idiomas declarados limita seriamente su uso práctico fuera del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 capas GDN-2 (decaimiento lineal) + 2 capas GQA con puerta, con attention-residuals |
| Parámetros totales | 2.972.496 (por debajo del límite de 3M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (el repositorio aloja código, no pesos cuantizados) |
| Idiomas soportados | No disponibles (el corpus es mayoritariamente inglés, pero no se declara oficialmente) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo contiene código de entrenamiento; checkpoints en repo privado `arthurblg1802/supra3m-h24b`) |

## Arquitectura y entrenamiento

El modelo sigue el patrón `embedding -> [GDN-2, GDN-2, GDN-2, gated GQA] x 2 -> RMSNorm -> tied LM head`, con dimensión oculta de 144 y 8 capas en total. Las capas GDN-2 emplean 3 cabezas de dimensión 48, con borrado por canal `b` (sobre K) y escritura `w` (sobre V), decaimiento logarítmico por canal `g` sobre K, una convolución depthwise corta de kernel 4 sobre q/k/v y normalización L2 de q y k. La recurrencia documentada es `S_t = (I - k_t (b_t * k_t)^T) Diag(exp(g_t)) S_{t-1} + k_t (w_t * v_t)^T`, implementada en `fla.ops.gdn2.chunk_gdn2` con `use_qk_l2norm_in_kernel=True` (sin la normalización L2 el estado diverge en T=1024). Las capas GQA usan 3 cabezas de consulta por 1 de KV, head_dim 48, QK-norm, puerta de salida sigmoide y RoPE parcial sobre 24 de las 48 dimensiones (theta 10.000). Se añaden attention-residuals: una softmax aprendida sobre las salidas de todas las capas anteriores, con una consulta por capa.

El entrenamiento usó 24.130 millones de tokens en dos etapas: una etapa A de 22,36B tokens (91,6%, con un 11,6% de matemáticas) que mezcla ClimbMix (8B), Cosmopedia v2 (4,3B), Ultra-FineWeb L2 (4,3B), TXT360-v2 (3B), OpenMathInstruct-2 (1,1B), open-web-math (1,1B), NuminaMath-CoT (0,3B) y fuentes menores; y una etapa B de 1,75B tokens (8,4%) íntegramente matemática. En total, un 18,9% del corpus es matemático. El tokenizador es un BPE byte-level de 4.096 tokens entrenado sobre el propio corpus, con dígitos separados uno por token y únicamente `<|endoftext|>` como token especial. El entrenamiento empleó lotes de 262.144 tokens por paso (256 x 1.024) en bf16, optimizador Muon a 0,02 más AdamW a 6e-3 (betas 0,9/0,95), clipping 1,0, warmup del 4,37% (2.000 de 45.776 pasos), fase plana hasta el 80% y coseno hasta cero. Se ejecutaron aproximadamente 92.000 pasos a 1,32M tok/s en una RTX Pro 6000, lo que supone unas 5,2 horas de cómputo.

## Capacidades

- Generación de texto autoregresiva con contexto de 1.024 tokens, limitada por el tamaño del modelo (3M parámetros).
- Razonamiento matemático básico, favorecido por el 18,9% de contenido matemático del corpus y la etapa B dedicada.
- Modelado de lenguaje general en inglés, con especial presencia de contenido web de alta calidad y datos sintéticos tipo Cosmopedia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas; el corpus es predominantemente anglófono.
- No dispone de modo thinking, visión ni audio.
- Capacidad de continuación y finalización de texto con el token `<|endoftext|>` como único delimitador.

## Casos de uso

- Investigación en arquitecturas lineales híbridas: el repositorio sirve como referencia reproducible para estudiar la estabilidad y el rendimiento de GDN-2 combinado con GQA en modelos de escala muy pequeña, incluyendo la recurrencia exacta y las condiciones de normalización necesarias.
- Reproducción de experimentos de entrenamiento: los scripts (`bootstrap_gpu.py`, `prep3.py`) y la configuración de shards permiten replicar el pipeline completo de datos y entrenamiento en una máquina con GPU, útil para validar recetas de Muon + AdamW.
- Docencia y divulgación: el tamaño de 3M parámetros y la documentación detallada de la arquitectura lo hacen adecuado para explicar mecanismos de decaimiento lineal, attention-residuals y tokenización BPE en cursos de aprendizaje automático.
- Pruebas de juguete de generación de texto: con 1.024 tokens de contexto y 3M parámetros, puede emplearse para experimentos controlados de continuación de texto en entornos con recursos mínimos, siempre que se obtengan los pesos del repositorio privado.
- Estudio de corpus y tokenización: el detalle de las 11 fuentes de datos y la mezcla por etapas permite analizar el impacto de la composición del corpus (por ejemplo, la proporción de matemáticas) en modelos pequeños.
- Validación de kernels: la comparación entre `chunk_gdn2` y `naive_recurrent_gdn2` (que desborda en fp32 a T=256) resulta útil para probar implementaciones de referencia frente a kernels optimizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona objetivos de índice (10,4 y 11,0) y una línea base de transformer plano de 14B con valores de 26,74 / 27,97 / 54,19 / 33,40 (índice 6,01) en HS / ARC / PIQA / AM3, pero no proporciona los resultados obtenidos por Supra-3M v4 en esas mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 2,97M parámetros (unos 12 MB de pesos); el cuello de botella es el contexto y el estado de las capas GDN-2, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; el entrenamiento documentado usó una RTX Pro 6000.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el código depende de `fla-core` y `einops`, por lo que la ejecución requiere el entorno Python del autor.
- Latencia y throughput: el kernel `chunk_gdn2` tarda 3,6 ms para B=256, T=1.024, K=48; el entrenamiento alcanzó 1,32M tok/s en una RTX Pro 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra-3M v4 | 2,97M | 1.024 | Híbrida GDN-2 + GQA | No disponible | Solo código; pesos en repo privado |
| Línea base transformer plano 14B (mencionada en la model card) | No especificado | No disponible | Transformer | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos públicos de la misma categoría (modelos de menos de 10M parámetros con pesos abiertos), ya que la model card no cita alternativas ni resultados comparables.

## Limitaciones y advertencias

- Los pesos del modelo no están publicados en el repositorio: residen en el repositorio privado `arthurblg1802/supra3m-h24b`, por lo que el modelo no es descargable ni ejecutable por terceros.
- La licencia no está declarada, lo que impide determinar si se permite el uso comercial.
- Los idiomas soportados no están declarados oficialmente; el corpus es mayoritariamente inglés.
- El contexto de 1.024 tokens es muy reducido y limita tareas de contexto largo.
- Con 3M parámetros, la capacidad de razonamiento, código y matemáticas es muy limitada; el riesgo de alucinación y de texto incoherente es alto.
- La implementación depende de `fla-core` y del kernel `chunk_gdn2`; la implementación de referencia `naive_recurrent_gdn2` desborda en fp32 a T=256, lo que puede provocar errores silenciosos si se usa para validación.
- La model card incluye notas operativas específicas del entorno del autor (reclamación de GPUs inactivas, HTTP 410/400, empuje de ficheros en base64 por trozos) que no constituyen garantías de soporte.
- No hay evidencia de evaluación con benchmarks publicados, por lo que no puede verificarse su rendimiento real frente a alternativas.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/arthurblg1802/supra3m-v4-code
- Repositorio de checkpoints (privado): https://huggingface.co/arthurblg1802/supra3m-h24b
- Repositorio de shards de datos (privado): https://huggingface.co/datasets/arthurblg1802/supra3m-v4-shards
- Paquete `fla-core` (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset Cosmopedia v2 (smollm-corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset TXT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
