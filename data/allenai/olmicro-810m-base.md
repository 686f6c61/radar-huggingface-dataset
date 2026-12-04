# allenai/olmicro-810m-base

## Resumen

Olmicro 810M Base es un modelo de lenguaje base desarrollado por Ai2 (Allen Institute for AI) que forma parte de la suite Olmicro, compuesta por cinco modelos de 275M a 2,7B parámetros. Todos ellos comparten una única arquitectura, una única mezcla de datos y una única receta de entrenamiento, concebidas como banco de pruebas moderno y accesible para la investigación en modelado del lenguaje. Este repositorio alberga la variante de 810,4M de parámetros totales (707,6M no de embedding).

La arquitectura es híbrida: intercala capas Gated DeltaNet y capas de atención completa en una proporción 4:1 (12 capas DeltaNet y 3 de atención sobre 15 totales), sin codificación posicional. El modelo se preentrena sobre 2.000 tokens por parámetro no de embedding (unas 100 veces la cantidad óptima según Chinchilla), seguido de 100B tokens adicionales de mid-training y 100B tokens de extensión de contexto largo hasta 65.536 tokens. En total, 1,62T de tokens en todas las etapas y 6,9 × 10²¹ FLOPs de cómputo de entrenamiento.

Su relevancia radica en que es completamente abierto y reproducible: se publican los pesos finales, 300 checkpoints intermedios (tanto en formato Hugging Face como en checkpoints de Olmo-core con estado del optimizador) y el código para reproducir el preentrenamiento. Está pensado como base para investigación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención completa en proporción 4:1, sin codificación posicional |
| Parametros totales | 810.354.816 (810,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); checkpoints Olmo-core con estado del optimizador en bucket aparte |

Datos adicionales de arquitectura: 15 capas (12 Gated DeltaNet + 3 de atención), hidden size de 1.024, 16 cabezas de query y 8 de key-value, dimensión de cabeza de 128, feed-forward hidden size de 8.192. Parámetros no de embedding: 707,6M. KV cache por token (16 bits): 12 KiB. Cómputo de entrenamiento: 6,9 × 10²¹ FLOPs (6ND).

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa, intercaladas en ratio 4:1. No utiliza codificación posicional explícita. Esta combinación busca reducir el coste computacional y de memoria en secuencias largas manteniendo la capacidad de atención global, algo especialmente relevante para el contexto de 65.536 tokens que soporta.

El entrenamiento se estructura en tres etapas: preentrenamiento sobre Dolma 3 (1,42T tokens, longitud de secuencia 8.192), mid-training sobre Dolma 3 Dolmino (100B tokens, secuencia 8.192) y extensión de contexto largo sobre Dolma 3 Longmino (100B tokens, secuencia 65.536). El preentrenamiento usa 2.000 tokens por parámetro no de embedding, unas 100 veces el óptimo de Chinchilla. La model card no menciona explícitamente fases de RLHF o DPO; se trata de un modelo base sin ajuste de alineamiento. Se publican 271 checkpoints de preentrenamiento, 24 de mid-training y 5 de extensión de contexto, todos accesibles como ramas del repositorio.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Modelado de lenguaje base: no incluye ajuste por instrucciones ni diálogo; requiere fine-tuning para tareas concretas.
- Contexto largo de hasta 65.536 tokens, útil para documentos extensos y tareas de recuperación en contexto.
- Capacidad de investigación sobre dinámicas de entrenamiento gracias a los 300 checkpoints intermedios publicados.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre arquitecturas híbridas: el modelo permite estudiar el comportamiento de la intercalación Gated DeltaNet/atención a escala de 810M, comparando checkpoints intermedios para analizar cómo emergen capacidades durante el entrenamiento.
- Análisis de dinámicas de entrenamiento: los 300 checkpoints publicados con estado del optimizador permiten reproducir curvas de aprendizaje, estudiar la estabilidad del entrenamiento y experimentar con reanudación desde puntos intermedios.
- Fine-tuning para tareas de clasificación o extracción: al ser un modelo base de 810M con licencia Apache 2.0, es adecuado como punto de partida para ajuste supervisado en tareas de NLP en inglés con presupuesto de cómputo moderado.
- Procesamiento de documentos largos: su contexto de 65.536 tokens permite experimentar con tareas de sumarización o question answering sobre documentos extensos, evaluando el rendimiento de la atención híbrida en secuencias largas.
- Benchmarking de eficiencia: sirve como referencia para medir el ahorro de memoria y cómputo de Gated DeltaNet frente a atención completa en inferencia con contextos largos (12 KiB de KV cache por token en 16 bits).
- Base para experimentos de alineamiento: al no tener ajuste de seguridad, es un punto de partida controlado para investigar técnicas de RLHF, DPO o filtrado de seguridad y medir su efecto sobre las evaluaciones de la suite de seguridad de Olmo 3.
- Reproducibilidad de pipelines: el código de Olmo-core y los checkpoints completos permiten reproducir el preentrenamiento y validar recetas de entrenamiento a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que "Olmicro rinde de forma competitiva con modelos abiertos de tamaño similar usando menos cómputo de entrenamiento que la mayoría", pero remite al paper para los datos concretos.

La model card sí incluye evaluaciones de seguridad del modelo final, sobre un subconjunto de la suite de seguridad de Olmo 3 (escala 0-100, mayor es mejor). No se detallan los valores numéricos en la información proporcionada; se indica que, al ser modelos base sin ajuste de seguridad, las puntuaciones son una línea base para trabajo posterior y no una señal de que sean seguros para desplegar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,6 GB solo para pesos (810,4M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- KV cache: 12 KiB por token en 16 bits; para el contexto máximo de 65.536 tokens supone unos 768 MiB adicionales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16 en contextos moderados; A100/H100 para entrenamiento o fine-tuning con lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, incluso con contexto largo.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` y `flash-linear-attention==0.5.2` para los kernels rápidos de Gated DeltaNet; sin esta librería usa una ruta PyTorch mucho más lenta). Para vLLM y carga sin `trust_remote_code` hay que instalar los plugins de Olmicro desde el repositorio de código. Soporte de llama.cpp/Ollama: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Olmicro 810M Base | 810,4M | 65.536 | Híbrido Gated DeltaNet + atención (4:1) | Apache 2.0 | Modelo base, solo inglés, checkpoints intermedios publicados |
| Olmicro 450M Base | 454,2M | 65.536 | Misma arquitectura híbrida | Apache 2.0 | Misma receta y mezcla de datos, menor escala |
| Olmicro 1.4B Base | 1,42B | 65.536 | Misma arquitectura híbrida | Apache 2.0 | Misma receta y mezcla de datos, mayor escala |
| Modelos abiertos de ~1B (p. ej. familia Llama, Qwen) | ~1B | Variable | Transformer con atención completa | Variable | Datos comparativos de rendimiento no disponibles en la información proporcionada |

La comparación con modelos de otras familias no puede completarse con datos de rendimiento porque la información disponible no incluye resultados de benchmarks. La comparación más directa y verificable es con las otras tallas de la propia suite Olmicro, que comparten arquitectura, datos y receta.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no está diseñado para responder a instrucciones ni para uso conversacional directo.
- Sin ajuste de seguridad: la model card advierte explícitamente que las evaluaciones de seguridad son una línea base y no indican que el modelo sea seguro para desplegar.
- Riesgo de alucinación: inherente a los modelos de lenguaje base; no se han publicado evaluaciones específicas de fidelidad factual.
- Idioma: solo inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: la evaluación BBQ (sesgo social) forma parte de la suite de seguridad, pero los valores no se detallan en la información disponible; se debe asumir presencia de sesgos de los datos de entrenamiento (Dolma 3).
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineamiento, el despliegue en producción requiere fine-tuning y evaluación de seguridad propias.
- Dependencia técnica: la inferencia rápida requiere `flash-linear-attention==0.5.2` y versiones específicas de torch (2.11.0) y transformers (>=5.12, <5.16); sin ellas el rendimiento cae notablemente.
- Tamaño del repositorio: 486,2 GB, debido a los 300 checkpoints intermedios; conviene descargar solo la revisión necesaria.
- Contexto largo: aunque soporta 65.536 tokens, no se han publicado evaluaciones específicas de rendimiento en esa ventana en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/olmicro-810m-base
- Paper: https://allenai.org/papers/olmicro
- Código: https://github.com/allenai/olmicro
- Colección Olmicro: https://huggingface.co/collections/allenai/olmicro-6afa148b120d5e7cae0286e1
- Checkpoints de entrenamiento: https://huggingface.co/buckets/allenai/olmicro-810m-base
- Evaluaciones: https://huggingface.co/buckets/allenai/olmicro-evaluations
- Dataset Dolma 3: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset Dolma 3 Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Dolma 3 Longmino: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
- Olmicro 275M: https://huggingface.co/allenai/olmicro-275m-base
- Olmicro 450M: https://huggingface.co/allenai/olmicro-450m-base
- Olmicro 1.4B: https://huggingface.co/allenai/olmicro-1.4b-base
- Olmicro 2.7B: https://huggingface.co/allenai/olmicro-2.7b-base
