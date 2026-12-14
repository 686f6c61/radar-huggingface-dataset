# atakans/Qwen4-35B-A3B-EXL3-8.0bpw

## Resumen
Qwen4-35B-A3B-EXL3-8.0bpw es una cuantización EXL3 a 8.0 bits por peso (bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario atakans. Se trata de un modelo de mezcla de expertos (MoE) orientado a tareas de imagen-texto-a-texto y conversación, con un total de aproximadamente 18.550 millones de parámetros en los pesos y 35B de parámetros nominales según la nomenclatura del modelo base. La cuantización se realizó con ExLlamaV3 1.7.3 sobre una DGX Spark, manteniendo todas las capas transformer a 8 bits (expertos y atención), con cabeza de salida y tabla de n-gram a 8 bits, torre de visión a 6 bits y cabeza MTP a 4 bits.

El interés de esta ficha radica en que ofrece una versión cuantizada de un modelo MoE multimodal de última generación, con un equilibrio entre calidad y tamaño en disco (58 GB de repositorio, 55 GB en disco) que permite su despliegue en hardware de gama alta de consumo o estaciones de trabajo. Incluye datos medidos de calidad (KLD y top-1 frente a BF16) y de velocidad con decodificación especulativa mediante MTP, lo que facilita la evaluación rápida para desarrolladores e investigadores.

La licencia Apache 2.0 y la disponibilidad en formato safetensors compatible con ExLlamaV3 la convierten en una opción relevante para despliegues locales de inferencia multimodal con requisitos de memoria contenidos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión y cabeza MTP; tag `qwen4_moe` |
| Parámetros totales | 18.554.543.744 (pesos completos según metadatos del Hub); modelo base denominado 35B-A3B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la configuración de ejemplo usa `--max-seq-len 32768` |
| Tipos de cuantización | EXL3 8.0 bpw (capas transformer a 8 bits, cabeza y tabla n-gram a 8 bits, torre de visión a 6 bits, cabeza MTP a 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal (pipeline `image-text-to-text`), según las etiquetas del repositorio (`qwen4_moe`, `mtp`, `image-text-to-text`). La cuantización EXL3 se generó con ExLlamaV3 1.7.3 mediante el comando `python convert.py -i Qwen4-35B-A3B -o out -w work -b 8.0 --head_bits 8 --ngram_bits 8`, aplicando 8 bits a todas las capas transformer (expertos y atención), 8 bits a la cabeza de salida y a la tabla de n-gram, 6 bits a la torre de visión y 4 bits a la cabeza MTP, que son los valores por defecto de ExLlamaV3.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la decodificación especulativa mediante MTP (multi-token prediction), que acelera la generación al aceptar borradores de tokens; la model card reporta tasas de aceptación de borradores entre el 22% y el 79% según el tipo de prompt. El modelo ocupa 55 GB en disco: 37 GB de capas, 21 GB de tabla de n-gram, más la torre de visión y la cabeza MTP.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados (torre de visión incluida, cuantizada a 6 bits).
- Razonamiento y matemáticas: se reportan resultados en GPQA Diamond (70,2%) con el modo de pensamiento desactivado.
- Seguimiento de instrucciones: IFEval con 83,9% de acierto con el modo de pensamiento desactivado.
- Decodificación especulativa mediante cabeza MTP para acelerar la inferencia.
- Modo de pensamiento (thinking) configurable, según los benchmarks reportados con "thinking off".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base es de tipo conversacional y multimodal.

## Casos de uso
- Asistente multimodal local: el modelo puede recibir imágenes y texto y generar respuestas conversacionales, adecuado para despliegues en estaciones de trabajo con GPU de gama alta donde se requiere privacidad de datos y no se quiere depender de APIs en la nube.
- Generación de código asistida: con una velocidad de 86,9 tok/s en prompts de código con MTP en una DGX Spark, es viable integrarlo en entornos de desarrollo local para autocompletado y generación de fragmentos de código.
- Generación y validación de JSON estructurado: la model card reporta 101,3 tok/s con MTP y un 79% de aceptación de borradores en prompts de JSON, lo que lo hace adecuado para pipelines que producen salidas estructuradas.
- Reescritura y resumen de documentos: con 82,0 tok/s en tareas de reescritura, puede emplearse en herramientas de edición de texto y resumen de documentos largos (hasta 32K tokens de contexto configurados).
- Evaluación de razonamiento científico: el resultado de 70,2% en GPQA Diamond con pensamiento desactivado lo hace útil para prototipos de asistencia en preguntas de dominio científico, aunque con las cautelas de fiabilidad propias de un modelo cuantizado.
- Servicio de inferencia local con TabbyAPI: la configuración documentada (`--model-dir`, `--max-seq-len 32768`, `--draft-mode mtp`) permite desplegarlo como servidor compatible con APIs de chat en una DGX Spark con unos 77 GiB de memoria en uso.
- Experimentación en investigación sobre cuantización: los datos de KLD y top-1 frente a BF16 permiten usarlo como referencia para estudiar el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento
Calidad frente a BF16 en WikiText-2 (comparación con la distribución completa del vocabulario del GGUF BF16 en llama.cpp b13043):

| Contexto | Este modelo, top-1 | KLD medio | GGUF Q8_0 de unsloth, top-1 | KLD medio |
|---|---|---|---|---|
| 512 tokens (100 chunks) | 94,5% | 0,019 | 93,1% | 0,029 |
| 4K tokens (12 chunks) | 95,7% | 0,013 | 94,3% | 0,020 |
| 16K tokens (3 chunks) | 95,7% | 0,012 | 94,4% | 0,019 |

Benchmarks de tarea (con pensamiento desactivado, 16K tokens, servido por TabbyAPI con MTP):

| Benchmark | Resultado | Detalles |
|---|---|---|
| GPQA Diamond | 70,2% | 198 preguntas, IC 95% 63,5-76,1 |
| IFEval | 83,9% | 541 prompts, IC 95% 80,6-86,8 |

Velocidad en una DGX Spark (TabbyAPI 9c60108 con MTP, una petición, pensamiento desactivado, mediana de 3 ejecuciones de hasta 512 tokens):

| Prompt | MTP (tok/s) | Borradores aceptados | Sin borrador (tok/s) |
|---|---|---|---|
| code | 86,9 | 68% | 50,6 |
| JSON | 101,3 | 79% | 51,6 |
| rewrite | 82,0 | 59% | 51,8 |
| explain | 74,5 | 57% | 50,3 |
| story | 45,3 | 22% | 49,9 |

Tiempo de arranque: 44 s; memoria en uso: aproximadamente 77 GiB de la memoria de la Spark con caché de 32K.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 58 GB y el modelo 55 GB en disco; la model card indica unos 77 GiB de memoria en uso con caché de 32K en una DGX Spark, por lo que se requiere hardware con al menos ~80 GB de memoria unificada o VRAM.
- GPU recomendadas: DGX Spark (probado por el autor); por tamaño, serían necesarias GPUs con 80 GB o más (A100 80GB, H100, H200) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en GPUs de consumo individuales de 24 GB; el tamaño de 55 GB excede la VRAM de una RTX 4090 o RTX 5090. Sería posible con configuraciones multi-GPU o memoria unificada de gran capacidad.
- Opciones de despliegue: ExLlamaV3 1.7.0 o superior; TabbyAPI (probado con el commit 9c60108); no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este formato EXL3.
- Latencia y throughput estimados: 45,3-101,3 tok/s con MTP según el tipo de prompt y 49,9-51,8 tok/s sin borrador en una DGX Spark; tiempo de arranque de 44 s.
- Requisito adicional: el tokenizador y el renderizado de chat ejecutan código Python que se incluye con el modelo (los mismos archivos del repositorio de Qwen), por lo que el cargador necesita `trust_remote_code` donde se solicite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8.0bpw | 18.554.543.744 (pesos); 35B-A3B nominal | no disponible (config. 32K) | apache-2.0 | safetensors (EXL3) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B-A3B nominal | no disponible | apache-2.0 | safetensors | Hugging Face |
| GGUF Q8_0 de unsloth (mismo modelo base) | 35B-A3B nominal | no disponible | apache-2.0 | GGUF | Hugging Face |

La comparativa con otras alternativas de la misma categoría (por ejemplo, otros modelos MoE multimodales de tamaño similar) no está disponible en la información proporcionada. Los únicos datos comparativos disponibles son los de calidad frente al modelo BF16 y frente al GGUF Q8_0 de unsloth, recogidos en la sección de benchmarks.

## Limitaciones y advertencias
- La cuantización a 8 bits introduce pérdida de calidad frente a BF16: top-1 de 94,5-95,7% y KLD de 0,012-0,019 según el contexto. La model card señala que los modelos MoE pierden más que los densos a 8 bits, y que la mayor parte de la brecha proviene de los expertos enrutados.
- La torre de visión está cuantizada a 6 bits y la cabeza MTP a 4 bits, lo que puede afectar a tareas de imagen y a la calidad de los borradores especulativos.
- No se dispone de información sobre sesgos conocidos ni sobre el rendimiento multilingüe.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; los resultados de GPQA Diamond (70,2%) e IFEval (83,9%) corresponden a benchmarks concretos y no garantizan fiabilidad general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el código de tokenizador/chat que se ejecuta con `trust_remote_code` deben cumplir sus propias condiciones.
- Requiere ExLlamaV3 1.7.0 o superior y `trust_remote_code` para el tokenizador y el renderizado de chat; no es compatible con otros runners como llama.cpp, vLLM u Ollama según la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- La fecha de creación del repositorio (2026-12-13) y los datos de benchmarks deben interpretarse como reportados por el autor, sin verificación externa en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/atakans/Qwen4-35B-A3B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
