# empero-ai/OpenFrontier-4B-Spark2.6-SFT

## Resumen

OpenFrontier-4B-Spark2.6-SFT es un ajuste fino supervisado (SFT) de un modelo de lenguaje causal de 4.112 millones de parámetros desarrollado por Empero sobre el modelo base FrostWolfAI/Spark-X2.6-4B-abliterated, a su vez derivado de XHToken/Spark-X2.6-4B. Se trata de una versión de investigación entrenada con 1.733 ejemplos del conjunto de datos OpenFrontier-10K, publicado el 23 de diciembre de 2026 y orientado a razonamiento estilo "first-principles", con el objetivo de evaluar el efecto real de un conjunto de datos viral sobre el rendimiento medido del modelo.

El modelo parte de un checkpoint abliterado (sin mecanismos de rechazo) y recibe entrenamiento adicional sin ninguna capa de seguridad añadida. La arquitectura es un modelo causal tipo Spark2.5 con una ventana de contexto nativa de 1.048.576 tokens, de la que los autores han verificado respuestas de hasta 8.192 tokens. Su relevancia es experimental: demuestra que el ajuste fino sobre el conjunto completo degrada las capacidades matemáticas (de 101 a 54 aciertos en 128 problemas de MATH-500), y que filtrar los ejemplos con trazas de razonamiento completas recupera parcialmente ese rendimiento hasta 85 aciertos.

El resultado es un modelo que, pese a la expectativa generada por el dataset, rinde por debajo del modelo base en matemáticas en todas las configuraciones medidas. Los propios autores recomiendan usar el modelo base para matemáticas y advierten de que el checkpoint SFT es solo un punto de partida para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (familia Spark2.5) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens; respuestas verificadas de hasta 8.192 tokens |
| Tipos de cuantizacion | bf16 safetensors (repo principal); GGUF en repositorio separado (OpenFrontier-4B-Spark2.6-SFT-GGUF) |
| Idiomas soportados | en (solo inglés) |
| Licencia | empero-research-license-1.0 (tags Hub: license:other) |
| Formato de pesos | safetensors (Transformers, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 4B de parámetros de la familia Spark2.6, inicializado desde FrostWolfAI/Spark-X2.6-4B-abliterated (revisión 505257b7969e). El ajuste fino se realizó como full fine-tune sobre 1.733 ejemplos de entrenamiento y 30 de validación, todos procedentes de gemini-4-neon, el único "maestro" del dataset OpenFrontier-10K cuyas trazas de razonamiento están completas. Se seleccionaron ejemplos con razonamiento de al menos 1.000 tokens o de al menos la mitad de la longitud de la respuesta. El mix de entrenamiento incluye 437 ejemplos de ciberseguridad (el dato cuya contabilización aparece truncada en la model card).

La innovación técnica relevante aquí no está en la arquitectura, sino en el análisis del dataset: los autores verifican que solo 1.763 de las 10.051 filas (17,5 %) contienen una traza de razonamiento completa según su criterio, frente al 97,4 % declarado en la dataset card. Las filas generadas por modelos Claude (73 % del dataset) contienen notas de progreso como "I'm checking whether x = i is a root" sin el desarrollo real, mostrando típicamente entre un 40 y un 47 % del trabajo frente al ~74 % de una fila completamente visible. Los modelos entrenados sobre el conjunto completo acaban imitando ese estilo y responden demasiado pronto tras reflexionar brevemente. El repositorio incluye un modeling_spark.py con una corrección de cinco líneas: con Transformers 5.27 el código original descarta la caché de generación y produce salidas basura.

## Capacidades

- Generación de texto en inglés en formato conversacional.
- Razonamiento de tipo cadena de pensamiento (reasoning), entrenado para mostrar el desarrollo completo del problema en lugar de notas de progreso.
- Resolución de problemas matemáticos de nivel MATH-500 con respuestas de hasta 8.192 tokens.
- Capacidad matemática reducida respecto al modelo base: 85 aciertos sobre 128 problemas frente a 101 del base en la misma configuración, y 106 en la configuración recomendada por los autores del modelo original.
- Ventana de contexto nativa muy larga (1.048.576 tokens), aunque solo se han verificado respuestas de hasta 8.192 tokens.
- Sin mecanismos de rechazo (abliterated): el modelo no incorpora entrenamiento de seguridad.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Soporte multilingüe limitado al inglés según la metadata del Hub.

## Casos de uso

- Investigación en ajuste fino y conjuntos de datos sintéticos: el modelo y sus variantes DPO/GRPO sirven como caso de estudio reproducible del efecto de un dataset viral sobre el rendimiento medido, comparando 128 problemas de MATH-500 con y sin filtrado de trazas completas.
- Evaluación de la calidad de datasets de razonamiento: la metodología documentada (regla de "traza completa" aplicada a 10.051 filas) puede aplicarse a otros conjuntos antes de entrenar, evitando que un modelo aprenda a omitir el trabajo intermedio.
- Experimentos de ablación de entrenamiento: el conjunto de checkpoints publicados (SFT, DPO, GRPO y sus versiones GGUF) permite aislar el efecto de cada fase de alineación sobre matemáticas y preferencias.
- Aplicaciones conversacionales de inglés con contexto largo para prototipado interno: con 1M de tokens de ventana, el modelo puede procesar documentos extensos, si bien la falta de revisión de calidad haría necesaria una evaluación previa propia.
- Despliegue en hardware de consumo para pruebas de generación local: el tamaño de 4B y la disponibilidad de GGUF permiten cuantización a 4 o 5 bits en GPUs consumer.
- Investigación sobre comportamiento sin restricciones (safe alignment research): al ser un modelo abliterado sin entrenamiento de seguridad, puede usarse en estudios controlados sobre rechazo y seguridad, siempre dentro de laboratorios con mitigaciones propias.

## Benchmarks y rendimiento

Mediciones realizadas por los autores el 26 de diciembre de 2026 sobre 128 problemas de MATH-500, una muestra por problema, límite de 8.192 tokens, con temperatura 0.6, top_p 0.95 y top_k 50 salvo indicación contraria.

| Checkpoint | Aciertos | Finalizados | Aciertos al finalizar | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo base | 101 | 108 | 94 % | 798 |
| OpenFrontier-4B-Spark2.6-SFT | 85 | 115 | 74 % | 650 |
| OpenFrontier-4B-Spark2.6-DPO | 84 | 110 | 76 % | 655 |
| OpenFrontier-4B-Spark2.6-GRPO | 78 | 108 | 72 % | 620 |
| Dataset completo tras SFT (no publicado) | 54 | 120 | 45 % | 244 |
| Dataset completo tras DPO (no publicado) | 62 | 121 | 51 % | 234 |
| Dataset completo tras GRPO (no publicado) | 61 | 122 | 50 % | 233 |
| Modelo base con ajustes recomendados (temp 1.0, top_p 0.95, sin top_k) | 106 | 111 | 95 % | 882 |

Diferencia entre el SFT y el modelo base: 85 frente a 101 aciertos (p = 0.007). Una época sobre el dataset completo llevó al modelo de 101 a 54 aciertos (p < 0.001); filtrar por trazas completas lo elevó de nuevo a 85 (p < 0.001).

Tras DPO, el modelo prefiere la respuesta mejor en 35 de 45 pares reservados, con una pérdida DPO de 0.698 (el azar son 22,5 pares y 0.693 significa efecto nulo).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,2 GB de pesos, unos 9 a 10 GB con sobrecarga de contexto y KV cache para secuencias cortas; con cuantización GGUF Q4_K_M se puede situar alrededor de 2,5 a 3 GB.
- GPU recomendadas: A100 o H100 para contexto muy largo y servicio; L40S o RTX A6000 como alternativas de datacenter.
- GPUs consumer: cabe en RTX 4090 (bf16 sobrado), RTX 3090 y tarjetas de 12 GB con cuantización Q4 o Q5; en 8 GB requiere cuantización agresiva (Q4_0 o Q3).
- Opciones de despliegue: Transformers con trust_remote_code=True para el repositorio safetensors; llama.cpp u Ollama con los archivos GGUF del repositorio OpenFrontier-4B-Spark2.6-SFT-GGUF; vLLM o TGI no se documentan para este modelo.
- Latencia y throughput: no disponible. La model card no reporta tiempos de generación; solo referencia medianas de 650 tokens por respuesta en tareas de matemáticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (128) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OpenFrontier-4B-Spark2.6-SFT | 4,11B | 1.048.576 | 85 | empero-research-license-1.0 | Hugging Face (safetensors, GGUF) |
| Spark-X2.6-4B (original) | 4B | no disponible | 101 (106 con ajustes recomendados) | no disponible | Hugging Face (XHToken/Spark-X2.6-4B) |
| Spark-X2.6-4B-abliterated | 4B | no disponible | no disponible | no disponible | Hugging Face (FrostWolfAI) |
| OpenFrontier-4B-Spark2.6-DPO | 4,11B | 1.048.576 | 84 | empero-research-license-1.0 | Hugging Face |
| OpenFrontier-4B-Spark2.6-GRPO | 4,11B | 1.048.576 | 78 | empero-research-license-1.0 | Hugging Face |
| Qwen3.5-4B (citado en la model card como control de otros experimentos) | 4B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de otros modelos de 4B no vinculados a la familia Spark en la información proporcionada.

## Limitaciones y advertencias

- Es una versión de investigación: el modelo fuente tiene los mecanismos de rechazo eliminados (abliterated) y no recibió ningún entrenamiento de seguridad. No debe desplegarse sin evaluación y salvaguardas propias.
- Rendimiento inferior al modelo base en matemáticas (85 frente a 101 aciertos en MATH-500), incluso en el mejor checkpoint del proceso.
- El conjunto de datos original no contiene trazas de razonamiento completas en la mayoría de sus filas (17,5 % según el criterio de los autores frente al 97,4 % declarado), lo que degrada el estilo de salida si se entrena con todo el dataset.
- Riesgo elevado de respuestas apresuradas y de razonamientos incompletos para modelos entrenados sobre el dataset completo.
- El benchmark SWE-bench_Verified aparece como fuente de prompts en el dataset, por lo que no debe usarse para evaluar modelos entrenados con este conjunto.
- Licencia empero-research-license-1.0 (tag Hub: other): consultar el archivo LICENSE antes de cualquier uso comercial; los términos concretos de uso comercial no están detallados en la model card.
- Solo inglés; sin soporte multilingüe documentado.
- Dependencia de código personalizado: carga con trust_remote_code=True; la versión original de modeling_spark.py en Transformers 5.27 descarta la caché y produce basura, corregido con un parche de cinco líneas.
- El modelo no tiene evaluación de sesgos, alucinación ni robustez descrita en la información disponible.
- Al ser un ajuste fino sobre un checkpoint abliterado, puede producir contenido inapropiado en entornos sin filtros de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- Versión GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- Checkpoint DPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- Checkpoint GRPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo base (abliterado): https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Web del desarrollador: https://empero.org
