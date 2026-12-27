# empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF

## Resumen

OpenFrontier-4B-Spark2.6-SFT-GGUF es la versión cuantizada en formato GGUF de `empero-ai/OpenFrontier-4B-Spark2.6-SFT`, un modelo de 4.112.079.360 parámetros (aproximadamente 4,1 B) desarrollado por Empero. Parte de Spark-X2.6-4B (XHToken), que a su vez fue publicado en versión abliterated por FrostWolfAI, y ha recibido un ajuste supervisado (SFT) sobre el dataset OpenFrontier-10K (aimar00) para medir empíricamente el efecto de una publicación viral de datos en el rendimiento de un modelo.

El modelo está orientado a generación de texto conversacional en inglés y produce respuestas con etiquetas think, por lo que requiere ajustar la ventana de contexto para dejar espacio al bloque de razonamiento. Es una publicación de investigación: el modelo base tiene los rechazos eliminados (abliterated) y no se ha añadido entrenamiento de seguridad, por lo que no está pensado para despliegue en producción sin evaluaciones y salvaguardas propias.

Su relevancia viene dada por la transparencia del experimento: el autor publica resultados que muestran que el SFT empeora el rendimiento en matemáticas (85 de 128 aciertos en MATH-500 frente a 101 del modelo original, p = 0,007), lo que convierte al repositorio en una referencia útil sobre el impacto de datasets de ajuste y sobre técnicas de cuantización conscientes de capas sensibles (Q2_K con las seis primeras capas a 4 bits).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible el detalle exacto; el modelo base es Spark-X2.6-4B) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso de llama.cpp emplea `-c 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q2_K (esta última con receta personalizada: primeras 6 capas a 4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Empero Research License v1.0 (uso no comercial en investigación; uso comercial requiere licencia separada) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es un transformer de 4,1 B de parámetros derivado de Spark-X2.6-4B de XHToken, publicado por FrostWolfAI como Spark-X2.6-4B-abliterated bajo Apache-2.0. Sobre esa base, Empero aplicó un ajuste supervisado (SFT) con el dataset OpenFrontier-10K de aimar00, con el objetivo de medir qué ocurre con el rendimiento del modelo tras la aparición de un dataset viral. El ajuste produce respuestas que comienzan con un bloque de etiquetas think, lo que sugiere un modo de razonamiento explícito aprendido o preservado durante el SFT.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Las cuantizaciones Q4_K_M y Q2_K se generaron con una importance matrix construida a partir de texto de Wikipedia y de ejemplos del propio dataset. La receta de Q2_K es personalizada: las seis primeras capas se mantienen a 4 bits porque el modelo no tolera compresión de 2 bits en las capas iniciales (una Q2_K estándar elevaba la perplejidad de 16,7 a 66,6 en el checkpoint GRPO).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat embebida en el fichero GGUF.
- Razonamiento explícito mediante bloque de etiquetas think al inicio de cada respuesta.
- Resolución de problemas de matemáticas: 85 de 128 aciertos en MATH-500 (por debajo del modelo original, 101 de 128).
- Acepta ajustes de muestreo recomendados por los autores del modelo original (temperature 1.0, top_p 0.95) o la configuración sugerida en la tarjeta (temperature 0.6, top_p 0.95, top_k 50).
- Compatible con llama.cpp (versión reciente, probada con el commit 358311e5) y con runtimes derivados como Ollama o LM Studio, aunque solo se ha probado llama.cpp.
- Capacidades multilingües limitadas al inglés según los metadatos (`language: en`).
- No se declara soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Investigación reproducible sobre el impacto de datasets de ajuste: el repositorio ofrece todas las piezas (dataset OpenFrontier-10K, checkpoint SFT, cuantizaciones) para replicar el experimento y medir cómo un SFT introducido a partir de un dataset viral altera el rendimiento en matemáticas.
- Evaluación comparativa de cuantizaciones: la tabla de perplejidad y aciertos del repositorio permite comparar BF16, Q8_0, Q4_K_M y Q2_K en un mismo modelo, útil para estudiar el impacto de formatos de cuantización con importancia matrix.
- Estudio de técnicas de cuantización en capas sensibles: la receta de Q2_K personalizada (primeras seis capas a 4 bits) sirve como caso práctico para investigar qué capas degradan más el modelo y cómo rediseñar su cuantización.
- Experimentos de seguridad y refusal ablation: al tratarse de un modelo abliterated sin entrenamiento de seguridad añadido, puede emplearse en laboratorio para analizar comportamiento sin rechazos, siempre bajo supervisión ética y sin despliegue.
- Investigación linguística sobre razonamiento explícito: el bloque de etiquetas think de cada respuesta permite analizar trazas de razonamiento y comparar longitudes o estructuras entre distintas cuantizaciones.
- Reproducción de tests de calidad básicos en llama.cpp: el repositorio describe una prueba de cuatro preguntas simples por fichero que puede replicarse como sanity check al integrar los GGUF en un pipeline propio.

## Benchmarks y rendimiento

Resultados publicados en la tarjeta del modelo (medidos sobre el checkpoint bf16, no sobre los GGUF):

| Benchmark | OpenFrontier-4B-Spark2.6-SFT | Modelo original (Spark-X2.6-4B abliterated) | Nota |
|---|---:|---:|---|
| MATH-500 (128 problemas) | 85/128 | 101/128 | p = 0,007 |
| MATH-500 con ajustes recomendados por los autores originales (temp 1.0, top_p 0.95) | No disponible | 106/128 | Los ajustes mejoran al modelo original |

Calidad relativa de las cuantizaciones (perplejidad en una muestra corta de Wikipedia y 4 preguntas simples):

| Fichero | Cuantización | Tamaño (GB decimales) | Perplejidad | Aciertos 4 preguntas |
|---|---|---:|---:|---:|
| OpenFrontier-4B-Spark2.6-SFT-BF16.gguf | BF16 | 8,230 | 16,92 | 4/4 |
| OpenFrontier-4B-Spark2.6-SFT-Q8_0.gguf | Q8_0 | 4,375 | 17,02 | 4/4 |
| OpenFrontier-4B-Spark2.6-SFT-Q4_K_M.gguf | Q4_K_M | 2,600 | 18,64 | 4/4 |
| OpenFrontier-4B-Spark2.6-SFT-Q2_K.gguf | Q2_K (personalizada) | 1,890 | 27,60 | 3/4 |

La perplejidad solo debe compararse con la fila BF16. El propio autor advierte de que esta prueba demuestra que los ficheros funcionan, no es un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + KV cache moderada): BF16 unos 8,2 GB, Q8_0 unos 4,4 GB, Q4_K_M unos 2,6 GB y Q2_K unos 1,9 GB; el contexto de trabajo sugerido en la tarjeta es 16 384 tokens, lo que añade memoria para KV cache.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0/BF16 (RTX 3060 Ti 8 GB, RTX 4060 Ti 8/16 GB, RTX 4090 24 GB, A100/H100 para escenarios de evaluación). Q4_K_M cabe en GPUs de 4 GB; Q2_K en GPUs de 3 GB con margen justo.
- Consumer GPU: sí, cabe en la mayoría de GPUs consumer recientes con la cuantización adecuada. RTX 4090 y GPUs de 24 GB pueden ejecutar BF16 sin cuantizar.
- Opciones de despliegue: llama.cpp (`llama-server`), y en principio Ollama y LM Studio cargando directamente el fichero, aunque el autor indica que solo ha probado llama.cpp con el commit 358311e5. Plantilla de chat embebida y ejecución con `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento MATH-500 |
|---|---|---:|---|---|---|
| OpenFrontier-4B-Spark2.6-SFT (este) | 4,1 B | No disponible (uso sugerido 16 K) | Empero Research License 1.0 (solo investigación) | GGUF en HF | 85/128 |
| Spark-X2.6-4B (XHToken) | 4,1 B aprox. | No disponible | No disponible | Base original | No disponible |
| Spark-X2.6-4B-abliterated (FrostWolfAI) | 4,1 B aprox. | No disponible | Apache-2.0 | HF | 101/128 (106/128 con ajustes recomendados) |

El modelo original abliterated de FrostWolfAI es la alternativa directa más cercana: comparte arquitectura y tamaño pero mantiene Apache-2.0 y un rendimiento en matemáticas superior. Otros modelos comparables de 4 B en inglés no aparecen en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: Empero Research License v1.0 permite solo uso no comercial en investigación; cualquier uso comercial requiere licencia adicional de Empero.
- Modelo abliterated: el modelo base tiene eliminados los rechazos y no se ha añadido entrenamiento de seguridad; no debe desplegarse sin evaluación y salvaguardas propias.
- Regresión en matemáticas: el SFT empeora el rendimiento respecto al modelo original en todos los puntos medidos (85/128 frente a 101/128, p = 0,007). El autor recomienda usar el modelo original para tareas matemáticas.
- Solo inglés: los metadatos declaran únicamente `language: en`, sin evidencia de cobertura multilingüe.
- Etiquetas think obligatorias: cada respuesta comienza con un bloque de razonamiento que debe eliminarse para usuarios finales y que consume tokens de contexto.
- Q2_K problemática: incluso con la receta personalizada (primeras seis capas a 4 bits) la perplejidad sube a 27,60 frente a 16,92 en BF16, y en la prueba del autor a veces emitía una etiqueta de cierre think aislada.
- Carga fragmentada por perplejidad: comparaciones de perplejidad solo son válidas contra la fila BF16 del propio modelo, no contra otros modelos.
- Soporte de runtimes limitado: solo se ha probado llama.cpp; Ollama y LM Studio no están verificados por el autor.
- Riesgo de alucinación inherente a modelos de 4 B sin datos específicos sobre tasas de error.
- Repositorio de muy reciente creación y sin descargas ni likes registrados (0/0), lo que implica ausencia de validación comunitaria.
- No se han publicado detalles sobre el dataset de entrenamiento más allá del identificador OpenFrontier-10K, ni sobre posibles sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Modelo base (SFT): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- Modelo abliterated original: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original Spark-X2.6-4B: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Empero: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
