# jpllm/tiny-hybrid-3.2m

## Resumen

Tiny-Hybrid 3.2M es un modelo de lenguaje compacto de 3,21 millones de parametros desarrollado por el usuario jpllm en Hugging Face. Combina una arquitectura hibrida que alterna capas minGRU (GRU minima con parallel scan) y capas de atencion Grouped-Query Attention (GQA) al estilo Llama, con un ancho residual de 256 dimensiones y un vocabulario de 4.096 tokens. Su proposito principal es la investigacion sobre arquitecturas hibridas de bajo coste y la validacion de tecnicas de optimizacion como Muon.

El modelo se entreno desde cero con 300 millones de tokens en menos de 6 minutos sobre dos GPU Tesla T4, lo que lo convierte en un caso de estudio de eficiencia computacional extrema. La receta incluye una fase de preentrenamiento con FineWeb y una fase de annealing o mid-training con mezcla de FineWeb-Edu, Cosmopedia-v2, SmolTalk y SimpleStories. Es relevante ahora porque explora si las capas recurrentes minGRU pueden sustituir parcialmente a la atencion completa en modelos muy pequenos, reduciendo coste de inferencia y entrenamiento.

Este checkpoint corresponde a la version previa a la expansion Hadamard del flujo residual a 6,4M de parametros (jpllm/tiny-hybrid-6.4m). Su licencia Apache 2.0 permite uso libre, aunque el autor lo posiciona explicitamente como un modelo de investigacion, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 4 capas minGRU + 2 capas GQA-Attn (estilo Llama), pre-norm RMSNorm, FFN con ReLU² |
| Parametros totales | 3.214.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP16/FP32; no se publican GGUF ni versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

Detalles adicionales de arquitectura publicados por el autor:

| Hiperparametro | Valor |
|---|---|
| Parametros internos (MatMul con Muon) | 2.162.688 |
| Embedding / lm_head atados | 1.048.576 (4096 × 256) |
| Ancho residual (d_model) | 256 |
| Capas totales | 6 (4 minGRU + 2 GQA-Attn) |
| Estado interno minGRU (d_inner) | 128 |
| Atencion GQA | 4 query heads, 2 KV heads, d_head=32, RoPE |
| FFN | W2 · ReLU²(W1 · x), d_ff=512 |
| Normalizacion | RMSNorm pre-norm (eps=1e-6) |
| Vocabulario | 4.096 tokens (tokenizer de nkthebass/tinybrainbot-3m-base) |

## Arquitectura y entrenamiento

La topologia de capas es `[minGRU] -> [minGRU] -> [GQA-Attn] -> [minGRU] -> [minGRU] -> [GQA-Attn]`. Cada bloque (tanto minGRU como GQA-Attn) tiene exactamente 360.448 parametros. Las capas minGRU emplean un estado recurrente escalar de d_inner=128 con parallel scan asociativo, mientras que las capas de atencion usan Grouped-Query Attention con 4 cabezas de consulta y 2 de valor, junto con RoPE. Se utiliza RMSNorm pre-norm y una FFN con expansion 2x y activacion ReLU².

El entrenamiento se realizo en FP16 con pesos maestros en FP32, escalado dinamico de perdida y kernels Triton personalizados (parallel scan coalescido, Add+RMSNorm fusionado, ReLU² fusionado, QKV+RoPE+GQA vectorizado y cross-entropy lineal por chunks). Se distribuyo en dos GPU Tesla T4 con DDP y batch de 65.536 tokens por paso, sin pasos omitidos. La Fase 1 (200M tokens de FineWeb) duro 3,86 minutos; la Fase 2 (100M tokens con mezcla 50 % FineWeb-Edu, 20 % Cosmopedia-v2, 20 % SmolTalk sin mascara de prompt y 10 % SimpleStories) duro 1,99 minutos. Se uso el optimizador Muon (5 pasos de Newton-Schulz, momentum Nesterov 0,95, cosine 0,02 a 0,001) sobre matrices internas y AdamW para embeddings y normalizaciones. El rendimiento medio fue de aproximadamente 863k tokens/s en Fase 1 y 837k tokens/s en Fase 2.

## Capacidades

- Generacion de texto en ingles con una ventana maxima de 512 tokens.
- Modelado de lenguaje autorregresivo usable para continuar prompts.
- Soporte de formato de chat mediante tokens especiales nativos: `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`, `<|endoftext|>`.
- Entrenado sobre parte de datos instructivos (SmolTalk), por lo que puede seguir instrucciones simples de forma limitada.
- Perplejidad baja en dominios cercanos a SimpleStories y SmolTalk.
- No dispone de tool calling, function calling, capacidades de agentes, vision ni audio.
- No tiene modo thinking ni razonamiento encadenado explicito.
- Solo ingles; no multilingue.

## Casos de uso

- Investigacion en arquitecturas hibridas: sirve como banco de pruebas para medir el impacto de sustituir capas de atencion por minGRU en modelos pequenos, comparando perplejidad con modelos puramente de atencion.
- Experimentos de optimizacion con Muon: el checkpoint permite reproducir recetas de entrenamiento con Muon frente a AdamW sobre matrices internas y evaluar convergencia en minutos.
- Pruebas de expansion de flujo residual: es el punto de partida para la tecnica de crecimiento de ancho por Hadamard hacia jpllm/tiny-hybrid-6.4m, util en investigacion de inicializacion y transferencia de capacidades.
- Prototipado rapido de pipelines de inferencia: por su tamano (3,2M parametros) puede ejecutarse en CPU o en GPU consumer en milisegundos, ideal para validar codigo generativo, tokenizadores y bucles de generacion antes de escalar a modelos mayores.
- Docencia y formacion sobre LLM: el codigo de modelado puro en PyTorch sin Triton obligatorio facilita explicar el funcionamiento interno de minGRU, GQA, RoPE y Muon en cursos o talleres.
- Evaluacion de tecnicas de tokenizacion y vuelta al vocabulario de 4.096 tokens: util para estudiar el efecto de un vocabulario reducido en modelos en miniatura.
- Generacion de texto creativo muy corto en ingles (por ejemplo, cuentos sencillos en dominios cercanos a SimpleStories), aunque sin garantia de coherencia en tramas largas.
- Benchmark de infraestructura: se puede usar para medir throughput y latencia de frameworks de despliegue (llama.cpp, vLLM) con modelos hibridos pequenos.

## Benchmarks y rendimiento

Evaluacion de perplejidad en validacion held-out a T=512, comparando con nkthebass/tinybrainbot-3m-base (2,94M totales / 2,35M internos, 10 capas de atencion Llama pura). Formato: val_loss (perplejidad).

| Shard de validacion | Tokens | tiny-hybrid-3.2m (Fase 1) | tiny-hybrid-3.2m (Fase 2, este modelo) | tinybrainbot-3m-base |
|---|---:|---:|---:|---:|
| fineweb | 1.048.576 | 3,3630 (28,87) | 3,4612 (31,86) | 3,6219 (37,41) |
| fineweb-edu | 524.288 | 3,3662 (28,97) | 3,3180 (27,61) | 3,4032 (30,06) |
| simplestories | 131.072 | 3,6779 (39,56) | 2,5207 (12,44) | 3,0601 (21,33) |
| cosmopedia-v2 | 131.072 | 3,6522 (38,56) | 2,9561 (19,22) | 2,6913 (14,75) |
| smol-smoltalk | 131.072 | 3,6024 (36,69) | 2,6435 (14,06) | 2,8463 (17,22) |

Nota: el modelo evaluado en produccion para este checkpoint es la Fase 2, con mejoras notables en fineweb-edu, simplestories y smol-smoltalk, pero peor perplejidad en cosmopedia-v2 frente a tinybrainbot-3m-base. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (3,2M parametros × 4 bytes ≈ 13 MB; en FP16, ≈ 6,5 MB). Puede ejecutarse en CPU sin problemas.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en las GPU de entrenamiento originales (Tesla T4).
- Cabe holgadamente en cualquier GPU consumer, incluso en tarjetas con 2 GB de VRAM, y en la mayoria de Raspberry Pi y microcontroladores con PyTorch.
- Opciones de despliegue: el autor proporciona codigo PyTorch puro (modeling_tiny_hybrid.py) sin necesidad de Triton. No se publican conversiones a GGUF, ONNX ni soporte directo en Ollama, llama.cpp, vLLM o TGI; seria necesario adaptar el codigo.
- Latencia y throughput estimados: el autor no publica cifras de inferencia especificas. Durante el entrenamiento se alcanzaron entre 837k y 863k tokens/s con batch de 65.536 tokens en 2× T4; en inferencia individual se espera una latencia muy baja (orden de microsegundos a milisegundos por token en GPU o CPU moderna), aunque no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Rendimiento relevante | Licencia |
|---|---:|---:|---|---|---|
| jpllm/tiny-hybrid-3.2m | 3,21M | 512 | Hibrida (4 minGRU + 2 GQA) | Mejor perplejidad en fineweb-edu (27,61), simplestories (12,44) y smol-smoltalk (14,06) frente a tinybrainbot-3m-base; peor en cosmopedia-v2 | Apache 2.0 |
| nkthebass/tinybrainbot-3m-base | 2,94M (2,35M internos) | no disponible | 10 capas Llama attention pura | Referencia del benchmark del autor: peor en 4 de 5 shards pero mejor en cosmopedia-v2 (14,75) | no disponible |
| jpllm/tiny-hybrid-6.4m | 6,4M (aproximado) | no disponible | Hibrida expandida por Hadamard | Version ampliada del mismo modelo; resultados no detallados en la informacion disponible | no disponible |

## Limitaciones y advertencias

- El autor lo declara explicitamente como modelo de investigacion para explorar arquitecturas hibridas, optimizacion con Muon y expansion de ancho; no esta pensado para QA factual ni para uso en produccion.
- Al no aplicarse mascarilla de perdida sobre los prompts de smol-smoltalk, el modelo puede reescribir o editar el prompt en lugar de responder de forma conversacional natural.
- El estado recurrente de las capas minGRU (d_inner=128) es muy pequeno, lo que degrada el seguimiento de entidades nombradas y objetos en conversaciones o textos largos frente a modelos mas profundos con atencion pura.
- Riesgo alto de alucinacion en preguntas factuales, dado el tamano y los datos de entrenamiento (200M de tokens de preentrenamiento es un orden de magnitud bajo para conocimiento factual).
- Ventana de contexto de solo 512 tokens, insuficiente para documentos, conversaciones largas o tareas multi-paso extensas.
- Solo soporta ingles; no se ha entrenado con datos en castellano ni otros idiomas.
- No dispone de tool calling, function calling, agentes, vision ni audio, lo que descarta casos de uso que requieran esas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas lo hacen inadecuado para aplicaciones reales en produccion sin ajuste previo o escalado a modelos mayores.
- No se han publicado conversiones a GGUF, ONNX ni integraciones para frameworks de despliegue estandar, lo que anade trabajo de adaptacion para su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpllm/tiny-hybrid-3.2m
- Version expandida a 6,4M: https://huggingface.co/jpllm/tiny-hybrid-6.4m
- Tokenizer de origen: https://huggingface.co/nkthebass/tinybrainbot-3m-base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset SimpleStories: https://huggingface.co/datasets/SimpleStories/SimpleStories
