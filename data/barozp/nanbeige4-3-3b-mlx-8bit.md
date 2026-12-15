# barozp/Nanbeige4.3-3B-MLX-8bit

## Resumen

Nanbeige4.3-3B-MLX-8bit es una cuantización de 8 bits en precisión mixta del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario barozp y orientada a Apple Silicon mediante la librería MLX. El modelo base es un transformer de 3.000 millones de parámetros desarrollado por Nanbeige, con soporte para inglés y chino y licencia Apache-2.0. Esta versión reduce el peso de los pesos BF16 originales (7,767 GiB) a 4,290 GiB manteniendo 11 proyecciones sensibles en BF16.

La relevancia de esta ficha radica en que documenta una cuantización con metodología reproducible y métricas de fidelidad frente al modelo BF16 de referencia: divergencia KL de 0,00709 sobre WikiText-2 con un intervalo de confianza al 95 % de 0,0053 a 0,0097. Además, el autor proporciona formatos hermanos (MLX 4-bit y modelos borrador DFlash2 para decodificación especulativa) y una comparativa frente a alternativas del mismo tamaño.

El modelo está pensado para generación de texto y conversación en entornos con memoria unificada de Apple Silicon, donde la cuantización de 8 bits permite cargar el modelo completo en equipos con 8-16 GB de memoria. No se dispone de información sobre la arquitectura interna del modelo base ni sobre sus datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 3B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=64 (oQe, precisión mixta); 11 proyecciones en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 3.000 millones de parámetros. La información disponible no detalla el número de capas, la dimensión de las cabezas de atención, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa del modelo.

La cuantización de esta versión se realizó con el método oQe de oMLX, portado a CUDA. El proceso consta de cuatro pasos: (1) recolección de una matriz de importancia (media cuadrática de activaciones de entrada por canal) sobre 1.024 secuencias de calibración de 512 tokens; (2) búsqueda de recorte ponderada por importancia y reajuste por mínimos cuadrados para elegir escala y sesgo de cada grupo; (3) refinamiento de los códigos de 8 bits contra matrices de Gram de entrada sobre 240 secuencias (4 barridos, 2 pasadas, con criterio de aceptación por reducción de error ponderado), lo que redujo el error ponderado sumado en un 11,0 %; y (4) restauración a BF16 de 11 proyecciones sensibles (q/k/v/o_proj y mlp.down_proj en la capa 0; q/k/v_proj y mlp.down_proj en la capa 1; o_proj y mlp.down_proj en la capa 5). Los datos de calibración provienen de OpenAssistant/oasst1 (Apache-2.0) y de 16 secuencias adicionales en alemán, francés, español y código. La longitud de contexto efectiva para la calibración fue de 512 tokens.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código (capacidades inferidas del modelo base; no se detallan en la información disponible).
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode) en la información proporcionada.
- Compatible con decodificación especulativa mediante los modelos borrador DFlash2 publicados por el mismo autor.

## Casos de uso

- Asistente conversacional en local para Apple Silicon: el modelo cabe en 4,290 GiB de pesos, por lo que puede ejecutarse en Mac con 8-16 GB de memoria unificada usando MLX, sin depender de la nube.
- Generación de texto en inglés y chino en aplicaciones de escritorio: adecuado para prototipos y herramientas personales donde se requiere privacidad y baja latencia en hardware Apple.
- Decodificación especulativa en producción: combinado con los modelos borrador DFlash2 (4-bit u 8-bit), permite acelerar la generación en MLX manteniendo la calidad del modelo de 8 bits.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible para investigar el impacto de oQe frente a cuantización MLX estándar, con métricas de KLD y perplejidad documentadas.
- Fine-tuning ligero o adaptación con LoRA: al ser un modelo de 3B con licencia Apache-2.0, es viable ajustarlo en equipos con memoria limitada para tareas específicas de dominio.
- Investigación en eficiencia de inferencia: útil para estudiar el equilibrio entre tamaño (4,290 GiB) y fidelidad (KLD 0,00709) en comparación con alternativas como mlx-community/Nanbeige4.3-3B-oQ8e.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles corresponden a la fidelidad de la cuantización frente al modelo BF16 de referencia, medidos con teacher forcing sobre WikiText-2 raw (test split, 32 bloques de 512 tokens, 16.352 tokens evaluados) en Google Colab L4 con el backend MLX CUDA.

| Modelo | Tamano (GiB) | KLD vs BF16 (↓) | Intervalo 95 % | WikiText-2 PPL (↓) |
|---|---:|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16) | 7,767 | 0 | — | 45,0152 |
| **este repo** | 4,290 | 0,00709 | 0,0053 – 0,0097 | 45,0806 |
| mlx-community/Nanbeige4.3-3B-oQ8e | 4,126 | 0,01088 | 0,0059 – 0,0182 | 45,0984 |
| Versión anterior de este repo (INT8 oficial reempaquetado) | 4,204 | 0,02216 | — | 43,6896 |

Frente a mlx-community/Nanbeige4.3-3B-oQ8e, este repo obtiene menor KLD en 23 de los 32 bloques (test de signos p = 0,02), aunque la magnitud de la diferencia es incierta: la diferencia media es −0,0038 (intervalo bootstrap −0,0097 a −0,0001) y se reduce a −0,0014 al excluir el bloque de mayor diferencia. La mediana por bloque es −0,0004 y la media geométrica de los ratios de KLD por bloque es 0,87 (intervalo 0,73 a 1,01). Este repo es 0,163 GiB más grande debido a las 11 proyecciones en BF16.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,290 GiB de pesos en 8 bits; con overhead de contexto y KV cache, se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. El autor midió la cuantización en Google Colab L4 con backend MLX CUDA, pero no se han medido velocidad ni memoria en Mac.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada. No se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (mlx-lm), con soporte de decodificación especulativa mediante los modelos DFlash2. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (el autor indica explícitamente que no se midieron en Mac).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Nanbeige4.3-3B-MLX-8bit (este repo)** | 3B | No disponible | 0,00709 | Apache-2.0 | Hugging Face, MLX |
| mlx-community/Nanbeige4.3-3B-oQ8e | 3B | No disponible | 0,01088 | Apache-2.0 (heredada) | Hugging Face, MLX |
| Nanbeige/Nanbeige4.3-3B (BF16) | 3B | No disponible | 0 (referencia) | Apache-2.0 | Hugging Face, safetensors |
| barozp/Nanbeige4.3-3B-MLX-4bit | 3B | No disponible | No disponible | Apache-2.0 | Hugging Face, MLX |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos de otros autores con los que contrastar parámetros, contexto o rendimiento en tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos en otros idiomas.
- Riesgo de alucinación: no cuantificado en la documentación disponible; como todo modelo de 3B, es probable que alucine en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: solo se soportan inglés y chino; la longitud de contexto no está documentada, y la calibración se realizó con secuencias de 512 tokens, por lo que el comportamiento en contextos más largos no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base y los datos de calibración (OpenAssistant/oasst1) tienen sus propias condiciones que deben respetarse.
- Caveats para producción: las métricas de calidad se midieron en Google Colab L4 con backend MLX CUDA, no en Apple Silicon; el rendimiento real en Mac no está medido. La comparación frente a mlx-community/Nanbeige4.3-3B-oQ8e tiene incertidumbre estadística relevante (la diferencia media depende de dos bloques atípicos). El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él. No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Formato hermano MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Modelo borrador DFlash2 MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit
- Modelo borrador DFlash2 MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-8bit
- Alternativa comparada: https://huggingface.co/mlx-community/Nanbeige4.3-3B-oQ8e
- Repositorio oMLX (método oQe): https://github.com/jundot/omlx
- Dataset de calibración: https://huggingface.co/datasets/OpenAssistant/oasst1
