# 4ltena/DSLM-1.7B

## Resumen

DSLM-1.7B (DeltaStream Language Model) es un modelo de lenguaje causal experimental de 1.759B parámetros desarrollado por el usuario independiente 4ltena. Su rasgo definitorio es que prescinde por completo de la atención por producto escalar: sus 28 capas son 100% DeltaStream, sin una sola capa de self-attention ni caché KV. En su lugar emplea una arquitectura híbrida compuesta por ConvGate causal, Gated DeltaNet de bajo rango y un Engram de bigramas por hashing.

El problema que aborda es el coste de memoria asociado a la longitud de contexto. Frente a la caché KV que crece linealmente con el contexto (O(L)), el modelo mantiene un estado recurrente de tamaño estrictamente constante de 14,33 MB en FP32 (O(1)), independientemente de si el prompt tiene 1k, 32k o 128k tokens. Esto lo orienta a despliegues en dispositivos de borde y a escenarios de contexto largo donde la memoria es el cuello de botella.

El modelo se inicializa mediante trasplante de pesos desde Qwen/Qwen3-1.7B-Base y posterior destilación, reutilizando su tokenizador de 151.936 tokens. Se publica como prototipo experimental destilado en Colab, con la evaluación comparativa frente a LFM3-1.7B y Qwen3-1.7B-Base aún pendiente de publicarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeltaStream (ConvGate causal + Low-Rank Gated DeltaNet + Multi-Hash Engram + SwiGLU); 0 capas de self-attention |
| Parámetros totales | 1.759B (embeddings atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor menciona escenarios de 1k, 32k y 128k tokens, sin máximo oficial declarado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga vía transformers con `trust_remote_code=True`; código de modelado personalizado `modeling_dslm.py`) |

## Arquitectura y entrenamiento

El modelo consta de 28 capas DeltaStream con dimensión oculta d_model = 2048 y dimensión de FFN d_ff = 6144 (SwiGLU). El mezclador temporal combina una convolución depthwise causal (ConvGate, kernel k = 4) con una Gated DeltaNet de bajo rango (H = 16 cabezas, d_k = 64, d_v = 128). La capa 0 incorpora un Engram de bigramas con 3 funciones hash (65.536 × 32 × 3) como atajo léxico. El estado de inferencia con batch=1 es constante de 14,33 MB en FP32, sin caché KV. En CUDA, `modeling_dslm.py` despacha a la implementación Triton `chunk_gated_delta_rule` de `flash-linear-attention` cuando está disponible y, en caso contrario, recurre a una implementación exacta Chunk-Parallel WY en PyTorch.

El entrenamiento es una destilación entre arquitecturas: trasplante de pesos desde Qwen/Qwen3-1.7B-Base, seguido de una etapa 1 de alineación capa a capa de los mezcladores y una etapa 2 de destilación de extremo a extremo con KL top-64 y predicción del siguiente token (NTP) sobre FineWeb-Edu. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La model card indica que la etapa 2 de destilación y la evaluación aún no estaban completas en el momento de la publicación.

## Capacidades

- Generación de texto causal autoregresiva en inglés y japonés.
- Razonamiento de contexto largo con memoria constante: el estado recurrente no crece con la longitud del prompt.
- Inferencia con memoria O(1): adecuado para secuencias muy largas sin incremento de VRAM por caché KV.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés y japonés según los metadatos.
- Capacidades especiales: modo thinking, visión o audio no disponibles.

## Casos de uso

- Procesamiento de documentos largos en dispositivos de borde: gracias a su estado recurrente constante de 14,33 MB, puede procesar prompts de decenas de miles de tokens en hardware con memoria limitada sin que la VRAM crezca con el contexto.
- Investigación en arquitecturas sin atención: sirve como referencia reproducible para comparar modelos lineales/recurrentes frente a transformers con atención en tareas de latencia y consumo de memoria.
- Experimentación con destilación entre arquitecturas: el pipeline de trasplante de pesos y destilación desde Qwen3-1.7B-Base es un caso de estudio para quienes investigan la transferencia de conocimiento entre arquitecturas distintas.
- Evaluación comparativa de eficiencia: el repositorio está diseñado para comparaciones cara a cara de latencia y VRAM en el rango 1k-32k frente a LFM3-1.7B y Qwen3-1.7B-Base.
- Prototipado de asistentes conversacionales en inglés o japonés: el modelo puede generar texto multi-turno, aunque su estado experimental desaconseja usarlo en producción sin evaluación previa.
- Pruebas de recuperación asociativa: el Engram de bigramas de la capa 0 y la inclusión de MQAR en la evaluación prevista lo hacen útil para estudiar tareas de recuperación de memoria asociativa en arquitecturas recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tablas medidas se añadirán al completar la etapa 2 de destilación y la evaluación (`bench_vs_lfm3.py`), que cubrirá latencia y VRAM en contexto largo (1k → 32k), ARC-Easy, HellaSwag y MQAR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de 1.759B parámetros en bf16 requiere aproximadamente 3,5 GB solo para pesos; el estado recurrente añade únicamente 14,33 MB constantes. La cuantización no está documentada.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con suficiente VRAM para los pesos en bf16 debería poder ejecutarlo; se recomienda `flash-linear-attention` con Triton en CUDA para máximo rendimiento de prefill en contexto largo.
- GPU de consumo: por tamaño de pesos, es plausible en GPUs de consumo con 8 GB o más en bf16, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `modeling_dslm.py`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; pendientes de la evaluación comparativa anunciada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria de inferencia | Licencia | Estado |
|---|---|---|---|---|---|
| DSLM-1.7B | 1.759B | no disponible (probado hasta 128k según el autor) | 14,33 MB constantes, sin caché KV | Apache 2.0 | Prototipo experimental |
| Qwen3-1.7B-Base | 1.7B | no disponible en la información | Caché KV lineal con el contexto | Apache 2.0 | Modelo base consolidado |
| LFM3-1.7B | 1.7B | no disponible en la información | no disponible | no disponible en la información | Referencia de comparación citada por el autor |

La comparación de rendimiento (ARC-Easy, HellaSwag, MQAR) está pendiente de publicación por parte del autor. DSLM-1.7B se distingue por su memoria de inferencia constante, mientras que Qwen3-1.7B-Base es su origen de pesos y un modelo base ampliamente utilizado; LFM3-1.7B es el otro competidor de tamaño similar citado explícitamente.

## Limitaciones y advertencias

- Modelo experimental: la model card lo describe como prototipo destilado en Colab con la etapa 2 de destilación y la evaluación sin completar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a sus competidores.
- Riesgo de alucinación: no evaluado; al ser un modelo de 1.7B destilado, cabe esperar limitaciones de fiabilidad factual.
- Idiomas: solo inglés y japonés declarados; el rendimiento en castellano no está soportado ni evaluado.
- Sesgos: no documentados por el autor.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el estado experimental y la ausencia de evaluación desaconsejan su uso en producción.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar.
- Longitud máxima de contexto: no declarada oficialmente, pese a las menciones a 128k tokens en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/DSLM-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo de comparación citado: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dependencia opcional para prefill en CUDA: https://github.com/fla-org/flash-linear-attention
- Paper, blog, repositorio o demo adicionales: no disponible
