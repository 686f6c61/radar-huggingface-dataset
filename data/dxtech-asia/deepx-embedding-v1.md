# dxtech-asia/deepx-embedding-v1

## Resumen

DeepX Embedding v1.0 es un modelo de embeddings de 772 millones de parámetros desarrollado por DX Tech Asia, especializado en recuperación de documentos legales en vietnamita. El modelo resuelve el problema de la búsqueda semántica en corpus jurídicos vietnamitas, un dominio donde los modelos multilingües genéricos rinden notablemente peor. Su relevancia radica en que alcanza un nDCG@10 de 0,8162 en el benchmark Zalo Legal Text Retrieval, superando en un 4,5 % al estado del arte anterior (0,7813).

La arquitectura combina atención lineal Gated DeltaNet-2 con complejidad O(n), lo que permite procesar secuencias de 8K tokens con el mismo consumo de VRAM que 512 tokens, junto con una arquitectura Hyperloop que reutiliza pesos: 35 pasadas de cómputo a partir de solo 9 conjuntos únicos de parámetros de capa. Incorpora embeddings Matryoshka (calidad degradable de 256d a 1536d) y salida dual estilo ColBERT para búsqueda ANN y reranking MaxSim.

El modelo se entrenó con aproximadamente 600 horas de GPU sobre 2× RTX 5070 Ti de 16 GB en BF16, usando pérdida InfoNCE con temperatura 0,07 y objetivos Matryoshka multinivel. Está publicado bajo licencia Apache 2.0 y soporta vietnamita e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida con atención lineal Gated DeltaNet-2 (O(n)) y arquitectura Hyperloop con reutilización de pesos |
| Parámetros totales | 772M (286M embedding congelado + 486M backbone entrenable) |
| Parámetros activos | No es MoE; 35 pasadas de cómputo sobre 9 conjuntos únicos de parámetros |
| Longitud de contexto | 8K tokens validados; 128K soportados mediante YaRN RoPE |
| Tipos de cuantización | No disponible (la model card solo menciona inferencia en FP16/BF16) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios (`deepx_v1.0.pt`) con `id_remap.pt` para el tokenizer; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea atención lineal pura Gated DeltaNet-2, en la que cada capa mantiene un estado recurrente actualizado mediante compuertas aprendidas de decaimiento, borrado y escritura. Esto elimina la caché KV y la ralentización cuadrática, usando kernels Triton de flash-linear-attention (FLA) para entrenamiento en paralelo por chunks. La arquitectura Hyperloop organiza el cómputo en un bloque inicial de 4 capas NarrowA, una fase 1 con 2 iteraciones de [WideA + NarrowA×4] (10 pasadas), una fase 2 con 4 iteraciones de [NarrowB×4 + WideB] (20 pasadas) y un bloque final WideB. Cada iteración se diferencia mediante LoRA por bucle y RoDE (Rotary Depth Embedding). La salida pasa por RMSNorm y attention pooling hasta un vector de 1536 dimensiones L2-normalizado.

El entrenamiento se realizó en BF16 con AdamW de 8 bits, longitud de secuencia máxima de 8192 tokens y pérdida InfoNCE (τ=0,07) combinada con objetivos Matryoshka en 256, 512, 768, 1024 y 1536 dimensiones. El pipeline incluyó entrenamiento conservador, exposición a secuencias largas (4K-8K), minería de negativos duros y refuerzo de dominio. Los datos de entrenamiento provienen de los datasets mmarco, MIRACL y Zalo Legal Text Retrieval. El vocabulario personalizado de 186.046 tokens está optimizado para vietnamita e inglés.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Recuperación de documentos legales en vietnamita con alta precisión (nDCG@10 de 0,8162).
- Embeddings Matryoshka: vectores truncables de 256, 512, 768, 1024 y 1536 dimensiones con degradación controlada (96 %-100 % de calidad).
- Salida dual estilo ColBERT: vector único de 1536d para búsqueda ANN y vectores por token de 128d para reranking MaxSim.
- Procesamiento de secuencias largas (hasta 8K tokens validados, 128K teóricos con YaRN) con coste de memoria constante.
- Capacidades bilingües vietnamita-inglés.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo exclusivamente de extracción de características (feature-extraction).

## Casos de uso

- Búsqueda jurídica en vietnamita: indexar corpus de leyes, decretos y circulares y recuperar los artículos relevantes ante consultas en lenguaje natural, aprovechando el nDCG@10 de 0,8162 en el dominio legal.
- Asistentes de consulta legal: servir como capa de recuperación en un pipeline RAG que alimente a un LLM generativo con fragmentos normativos correctos y citables.
- Reranking de resultados: usar los vectores por token de 128d con MaxSim para reordenar candidatos recuperados por un índice ANN, mejorando la precisión final.
- Búsqueda con presupuesto de almacenamiento reducido: emplear los embeddings Matryoshka de 256d (96 % de la calidad) para índices vectoriales de bajo coste en producción.
- Procesamiento de documentos extensos: indexar contratos o expedientes de hasta 8K tokens en una sola pasada sin fragmentación agresiva, gracias a la atención lineal de memoria constante.
- Sistemas de preguntas frecuentes administrativas: emparejar consultas ciudadanas con respuestas oficiales en vietnamita usando similitud semántica.
- Filtrado y deduplicación de corpus legales: detectar documentos o cláusulas duplicadas o casi idénticas en grandes volúmenes mediante similitud de embeddings.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo | Parámetros | nDCG@10 |
|---|---|---|
| intfloat/multilingual-e5-large | 560M | 0,6660 |
| mainguyen9/vietlegal-e5 | 560M | 0,7310 |
| mainguyen9/vietlegal-harrier-0.6b (SOTA anterior) | 600M | 0,7813 |
| DeepX Embedding v1.0 | 772M | 0,8162 |

Métricas adicionales en Zalo Legal Text Retrieval: MRR@10 de 0,7672 y Recall@10 de 0,9537.

Calidad por dimensión de embedding (Matryoshka):

| Dimensión | nDCG@10 | Calidad vs. completa |
|---|---|---|
| 256 | 0,78 | ~96 % |
| 512 | 0,79 | ~97 % |
| 768 | 0,80 | ~98 % |
| 1024 | 0,81 | ~99 % |
| 1536 (completa) | 0,8162 | 100 % |

Latencia de inferencia en RTX 5070 Ti con FP16 (un documento):

| Longitud de secuencia | Latencia |
|---|---|
| 512 tokens | ~0,1 s |
| 2048 tokens | ~0,2 s |
| 8192 tokens | ~0,8 s |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 772M parámetros; en FP16 requiere aproximadamente 1,6 GB de pesos, más overhead de activaciones y estado recurrente. La atención lineal mantiene la memoria constante independientemente de la longitud de secuencia.
- GPU recomendadas: RTX 5070 Ti (usada por el autor), RTX 4090, A100, H100. Cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar la inferencia en FP16.
- Cabe en GPU de consumo: sí, el entrenamiento se realizó en 2× RTX 5070 Ti de 16 GB, y la inferencia cabe holgadamente en una sola GPU de consumo.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con `DeepXPipeline` y pesos `.pt` personalizados. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; al no publicarse formato GGUF ni safetensors estándar, la integración con estos frameworks requeriría conversión manual.
- Latencia: ~0,1 s para 512 tokens y ~0,8 s para 8192 tokens por documento en RTX 5070 Ti (FP16). El throughput es constante respecto a la longitud de secuencia gracias a la atención lineal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (Zalo Legal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepX Embedding v1.0 | 772M | 8K (128K con YaRN) | 0,8162 | Apache 2.0 | Hugging Face |
| mainguyen9/vietlegal-harrier-0.6b | 600M | No disponible | 0,7813 | No disponible | Hugging Face |
| mainguyen9/vietlegal-e5 | 560M | No disponible | 0,7310 | No disponible | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 tokens | 0,6660 | MIT | Hugging Face |

DeepX Embedding v1.0 lidera la comparativa en calidad de recuperación legal vietnamita con un margen de +3,5 puntos sobre el SOTA anterior, a costa de un mayor número de parámetros (772M frente a 600M) y de un contexto significativamente más largo (8K validados frente a los 512 tokens de e5-large).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El modelo está optimizado para vietnamita e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Es un modelo exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- El formato de pesos es propietario (`.pt` con `id_remap.pt`), lo que complica su uso con frameworks estándar de despliegue y requiere el código del repositorio (`modeling.pipeline`, `config`).
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a texto adversarial o consultas ambiguas.
- La ventana de 128K tokens está soportada teóricamente mediante YaRN RoPE, pero solo se ha validado hasta 8K; el rendimiento más allá de esa longitud no está medido.
- No se especifican opciones de cuantización; el despliegue en entornos con VRAM muy limitada requeriría trabajo adicional de conversión.
- El modelo tiene solo 92 descargas y 27 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún escasa.

## Enlaces

- Hugging Face: https://huggingface.co/dxtech-asia/deepx-embedding-v1
- Blog post: https://dxtech.asia/deepx-embedding-v1-0-setting-a-new-sota-in-vietnamese-legal-retrieval/
- GitHub: https://github.com/dx-tech-ai/deepx-embed
- Dataset de evaluación: https://huggingface.co/datasets/GreenNode/zalo-ai-legal-text-retrieval-vn
- Dataset de entrenamiento mmarco: https://huggingface.co/datasets/unicamp-dl/mmarco
- Dataset de entrenamiento MIRACL: https://huggingface.co/datasets/miracl/miracl
