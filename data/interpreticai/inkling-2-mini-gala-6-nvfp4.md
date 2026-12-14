# InterpreticAI/Inkling-2-Mini-GALA-6-NVFP4

## Resumen

Inkling-2-Mini GALA-6-NVFP4 es una edición de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada por Thinking Machines Lab y reimplementada por INTERPRETIC AI. La variante GALA-6 sustituye la atención completa estándar por un esquema de atención latente amortiguada globalmente (GALA), que reduce la caché KV de atención completa de 18 KiB a 2,75 KiB por token, un factor de compresión de 6,55x. Los pesos de los expertos conservan el formato original NVFP4/MXFP8 sin recuantizar.

El checkpoint soporta una ventana de contexto de 1.048.576 tokens, entrada de imágenes y el modelo borrador DSpark para decodificación especulativa. Está pensado para despliegues que necesitan contexto muy largo en hardware de una sola GPU, manteniendo una precisión cercana a la del modelo sin comprimir en la mayoría de benchmarks. La licencia es Apache 2.0.

La relevancia actual del modelo reside en que demuestra que la compresión agresiva de la caché KV (INT4 sobre un latente de 512 dimensiones) puede preservar buena parte del rendimiento del modelo original, con una caída medible en tareas de razonamiento y percepción. Requiere parches propios de vLLM mantenidos por INTERPRETIC AI y no es compatible con vLLM estándar, llama.cpp ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención latente GALA (`pure_mla_512` + INT4) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Pesos NVFP4/MXFP8 (originales, no recuantizados); caché KV en INT4; variante alternativa W4A16-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors` de 19,68 GB y `mtp.safetensors` de 0,64 GB) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini, un transformer con mezcla de expertos (MoE) y capacidad multimodal (entrada de imagen y texto). La modificación de GALA-6 afecta únicamente al mecanismo de atención: cada visita de atención completa almacena un latente de 512 dimensiones (1.024 para dos visitas) cuantizado a INT4, en lugar de la caché KV completa en FP8. El diseño sigue la línea de trabajo del artículo GALA (Global Amortized Latent Attention for KV Cache Compression, arXiv:2612.10105). Los pesos de los expertos mantienen el formato NVFP4/MXFP8 del modelo base.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la compresión de la caché KV (6,55x) que permite alojar 2,38 millones de tokens en una RTX 3090 de 24 GB con la variante W4A16-GPTQ, frente a 0,40 millones con el modelo sin comprimir. El checkpoint incluye además un modelo borrador DSpark (`mtp.safetensors`) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multietapa.
- Comprensión de imágenes (pipeline image-text-to-text).
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K).
- Manejo de contexto muy largo (hasta 1.048.576 tokens), evaluado en LongBench v2 y GraphWalks.
- Decodificación especulativa mediante el modelo borrador DSpark.
- Servido con API compatible con OpenAI a través de los parches de vLLM de INTERPRETIC AI.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1.048.576 tokens en una sola pasada, lo que permite resumir o extraer información de libros completos, expedientes o bases de código sin trocear el contenido.
- Revisión de repositorios de código completos: con contexto de un millón de tokens, es viable cargar un proyecto entero y hacer preguntas transversales sobre su arquitectura o dependencias.
- Razonamiento sobre imágenes y texto combinados: al ser un modelo image-text-to-text, sirve para tareas de document understanding (facturas, informes con gráficos, capturas de pantalla) donde se requiere correlacionar contenido visual y textual.
- Investigación sobre conversaciones de muy largo recorrido: útil en agentes que acumulan historial durante sesiones prolongadas, gracias a la reducción de la caché KV que abarata mantener el estado en GPU.
- Despliegue en una sola GPU de consumo: con la variante W4A16-GPTQ cabe en una RTX 3090 de 24 GB alojando 2,38 millones de tokens de caché, lo que facilita prototipado y evaluación local sin clúster.
- Evaluación comparativa de compresión de caché: sirve como referencia para estudiar el impacto de la cuantización INT4 de la caché KV en tareas de razonamiento (GPQA) y percepción (PerceptionBench).
- Procesamiento por lotes de contexto largo en producción: con vLLM y el modelo borrador DSpark, se puede servir a través de una API compatible con OpenAI en la RTX 5090.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando los mismos pesos antes de la compresión (FP8 KV) y con GALA-6, con `temperature=1.0`, `top_p=0.95`, DSpark activado y límite de salida de 8.192 tokens (16.384 en GPQA):

| Benchmark | N | Antes de compresión | GALA-6 |
|---|---:|---:|---:|
| GSM8K | 1.319 | 96,44% | 96,29% |
| MMLU (muestra de 500) | 500 | 78,40% | 78,20% |
| MMMU Pro (estándar, 10 opciones) | 1.730 | 65,72% | 65,49% |
| GPQA Main | 448 | 61,38% | 56,92% |
| PerceptionBench | 3.000 | 46,43% | 42,07% |
| GraphWalks BFS (F1) | 450 | 53,36% | 50,94% |
| LongBench v2 | 503 | 59,44% | 54,67% |
| LongBench v2, subconjunto largo (media 408K tokens) | 108 | 48,15% | 50,93% |

Según el autor, parte de la diferencia se debe a respuestas que alcanzan el límite de salida: el 21,5% en el modelo sin comprimir y el 24,8% en GALA-6. En los 5.302 ítems donde ambos modelos terminaron, la media sobre los seis conjuntos de prueba completos (todas las filas excepto MMLU y el subconjunto largo) fue del 82,24% antes de la compresión y del 81,35% con GALA-6.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,3 GB (19,68 GB de pesos principales más 0,64 GB del modelo borrador). La variante NVFP4 está orientada a una RTX 5090 de 32 GB; la variante W4A16-GPTQ, a una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 5090 (32 GB) para este repositorio; RTX 3090 (24 GB) para la variante W4A16-GPTQ.
- Cabe en GPU de consumo: sí, en RTX 5090 y RTX 3090 según la variante indicada.
- Opciones de despliegue: exclusivamente vLLM con los parches de INTERPRETIC AI (`github.com/INTERPRETIC/gala-6-vllm`). Para la RTX 5090 se usa `vllm/vllm-openai:v0.35.0`; para la RTX 3090, el build HyperInkling SM86 de vLLM. No es compatible con vLLM estándar, HyperInkling, llama.cpp ni MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Contexto | Caché KV por token | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini GALA-6-NVFP4 | 1.048.576 tokens | 2,75 KiB (INT4) | Apache 2.0 | Hugging Face, vLLM parcheado |
| Inkling 2 Mini (FP8 KV) | no disponible | 18 KiB | Apache 2.0 | Hugging Face |
| GALA-6-W4A16-GPTQ | no disponible | no disponible | Apache 2.0 | Hugging Face, RTX 3090 |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La compresión de caché KV introduce una caída de rendimiento medible: GPQA baja de 61,38% a 56,92%, PerceptionBench de 46,43% a 42,07% y LongBench v2 de 59,44% a 54,67%.
- Una fracción relevante de respuestas alcanza el límite de salida (24,8% en GALA-6 frente a 21,5% en el modelo sin comprimir), lo que puede sesgar comparativas si no se controla.
- Requiere parches específicos de vLLM mantenidos por INTERPRETIC AI; no funciona con vLLM estándar, llama.cpp, MLX ni HyperInkling, lo que limita la portabilidad y añade riesgo de mantenimiento.
- Los idiomas soportados no están documentados en la información disponible.
- No se dispone de información sobre sesgos conocidos ni sobre la tasa de alucinación del modelo.
- La licencia Apache 2.0 se acompaña de la política de uso aceptable de Thinking Machines Lab, que debe revisarse antes de un uso comercial.
- El recuento de parámetros no está verificado, por lo que no deben inferirse requisitos de VRAM a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Inkling-2-Mini-GALA-6-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante W4A16-GPTQ: https://huggingface.co/InterpreticAI/GALA-6-W4A16-GPTQ
- Repositorio de parches vLLM: https://github.com/INTERPRETIC/gala-6-vllm
- Artículo GALA: https://arxiv.org/abs/2612.10105
- Sitio de INTERPRETIC AI: https://interpretic.ai
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
