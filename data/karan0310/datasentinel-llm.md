# Karan0310/DataSentinel-LLM

## Resumen

DataSentinel-LLM es un ajuste fino mediante QLoRA del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Karan0310. Su propósito es interpretar perfiles estructurados de calidad de datos de columnas tabulares y devolver hallazgos en formato JSON: tipos de problema detectados, severidad, explicaciones y acciones recomendadas. No es un perfilador de datos completo, sino un intérprete de resultados de perfilado que ya han sido calculados por otro sistema.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros totales y una longitud de contexto de 2.048 tokens. Se ha entrenado con 3.040 ejemplos (3.000 generados y 40 escritos a mano) durante 2 épocas, con rango y alpha de LoRA de 16, sobre una GPU T4 de Google Colab. La distribución principal es un GGUF Q8_0 pensado para ejecución local con Ollama.

Su relevancia radica en el nicho: demuestra que un modelo de 1,5B ajustado con pocos datos sintéticos puede alcanzar una validez de esquema JSON del 100% y un F1 de detección de tipos de problema del 98,72% en su conjunto de test retenido, con latencia de unos 15 segundos por ejemplo en el entorno probado. Es una pieza de experimentación para la plataforma DataSentinel, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino QLoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0 GGUF (publicado); el base admite otras cuantizaciones GGUF no verificadas en este repo |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el repo incluye safetensors del base según metadatos de parámetros |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con atención causal estándar y sin mecanismos MoE ni híbridos. El ajuste se realizó con QLoRA usando Unsloth y PEFT: rango de LoRA 16, alpha 16, dropout 0, tasa de aprendizaje 2e-4, 2 épocas y 310 pasos de optimizador sobre una NVIDIA T4. El contexto de entrenamiento e inferencia se limita a 2.048 tokens.

Los datos de entrenamiento son sintéticos en su mayoría: 3.000 ejemplos generados a partir de 24 grupos de datasets, más 40 ejemplos escritos a mano, 300 de validación, 300 de test retenido y 10 de holdout manuscrito. Las etiquetas se generan con reglas deterministas de calidad de datos, y las explicaciones usan texto variado pero parcialmente basado en plantillas. Los grupos de dataset se separan entre splits y los inputs se deduplican, lo que reduce la filtración entre entrenamiento y evaluación. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida estructurados.

## Capacidades

- Interpretación de perfiles de columna tabular: porcentaje de valores ausentes, duplicados, estadísticas de formato y rangos numéricos esperados.
- Generación de JSON estructurado con severidad global, tipos de problema, severidad por problema, explicaciones y acciones recomendadas.
- Clasificación de tipos de problema de calidad de datos con alta precisión y recall en el conjunto de evaluación del autor.
- Asignación de severidad por problema y global, con rendimiento inferior al de la detección de tipos.
- Salida estructurada fiable: validez estricta de JSON del 100% en test retenido y en holdout manuscrito.
- Ejecución local vía Ollama con el GGUF Q8_0 publicado.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Validación automatizada de pipelines ETL: el modelo recibe el perfil de cada columna generado por una herramienta de profiling y devuelve un JSON con problemas y acciones, que se puede insertar en un paso de control de calidad antes de cargar datos en el almacén.
- Enriquecimiento de informes de calidad de datos: a partir de estadísticas de columna ya calculadas, genera explicaciones legibles y recomendaciones que se añaden a dashboards o tickets de incidencias.
- Detección de columnas limpias con bajo falso positivo: dado que el modelo reporta un 0% de falsos positivos en columnas limpias en el test retenido, es adecuado para filtrar ruido y priorizar solo columnas con problemas reales en revisiones masivas.
- Prototipado de asistentes de gobierno del dato: al ejecutarse en local con Ollama y un GGUF Q8_0, permite desplegar un asistente interno que explique hallazgos de perfilado sin enviar datos a servicios externos.
- Generación de acciones correctivas sugeridas: el JSON de salida incluye acciones recomendadas por problema, útil para alimentar flujos de remediación semiautomática o checklists de limpieza.
- Investigación y experimentación en calidad de datos: con licencia Apache 2.0 y un tamaño de 1,5B, sirve como base para probar nuevas reglas, prompts o ampliaciones del dataset sin coste de licencia.
- Integración en herramientas de catálogo de datos: el modelo puede actuar como microservicio que traduce perfiles técnicos en descripciones de problemas comprensible para equipos no técnicos.

## Benchmarks y rendimiento

Resultados del test retenido (300 ejemplos, Q8_0, temperatura 0, arnés basado en Ollama):

| Metrica | Resultado |
|---|---:|
| Validez estricta de JSON | 100,00% |
| Validez laxa de JSON | 100,00% |
| Validez de esquema | 100,00% |
| Precisión de tipo de problema | 98,86% |
| Recall de tipo de problema | 98,58% |
| F1 de tipo de problema | 98,72% |
| Macro-F1 de tipo de problema | 97,88% |
| Exactitud de severidad global | 70,67% |
| F1 de tipo y severidad | 61,91% |
| Coincidencia exacta del conjunto de problemas | 62,00% |
| MAE de severidad en problemas coincidentes | 0,575 |
| Tasa de falsos positivos en columnas limpias | 0,00% |
| Latencia media | 15,10 s por ejemplo |

Comparación con el modelo base en validación (el base recibió una pista de esquema; el ajustado usó el prompt estándar del proyecto):

| Metrica | Base + pista de esquema | Ajustado Q8_0 |
|---|---:|---:|
| Validez estricta de JSON | 98% | 100% |
| F1 de tipo de problema | 0,549 | 0,987 |
| Macro-F1 de tipo de problema | 0,503 | 0,977 |
| Exactitud de severidad global | 29% | 80% |
| F1 con severidad | 0,176 | 0,749 |
| Coincidencia exacta del conjunto de problemas | 25% | 77% |
| Falsos positivos en columnas limpias | 21,7% | 0% |

Holdout manuscrito (10 ejemplos, comprobación de estilo del autor):

| Metrica | Base + pista de esquema | Ajustado Q8_0 |
|---|---:|---:|
| Validez de JSON | 80% | 100% |
| F1 de tipo de problema | 0,615 | 1,000 |
| Exactitud de severidad global | 20% | 80% |
| F1 con severidad | 0,308 | 0,778 |

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8_0, el GGUF de 1,5B ocupa aproximadamente 1,6 GB, por lo que cabe en GPUs consumer con 4 GB o más; en FP16 serían necesarios unos 3,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para mayor throughput, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo. El entrenamiento se realizó en una T4.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp u Ollama, a mayor latencia.
- Opciones de despliegue: Ollama (runtime documentado por el autor), llama.cpp con el GGUF Q8_0, y servidores compatibles con la API de Hugging Face endpoints (el repo incluye la etiqueta endpoints_compatible). vLLM y TGI no están documentados para este artefacto concreto.
- Latencia y throughput: 15,10 segundos por ejemplo de media en el entorno local Ollama probado por el autor; no se documenta throughput agregado ni latencia en GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataSentinel-LLM | 1,5B | 2.048 | Ajuste QLoRA para calidad de datos tabulares | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 (según ficha del base) | Instrucción general | Apache 2.0 | Hugging Face, múltiples cuantizaciones |
| Qwen2.5-3B-Instruct | 3B | 32.768 (según ficha del base) | Instrucción general | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1B | 128.000 (según ficha del base) | Instrucción general | Llama 3.2 Community License | Hugging Face, GGUF |

La comparación directa con modelos de propósito general no es equivalente: DataSentinel-LLM está especializado en una tarea estrecha y no se han publicado resultados en benchmarks estándar como MMLU o HumanEval. Frente al base Qwen2.5-1.5B-Instruct, el ajuste mejora sustancialmente la validez JSON, el F1 de detección y la tasa de falsos positivos en el conjunto de validación del autor, a costa de reducir el contexto efectivo a 2.048 tokens.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento derivan de reglas deterministas del proyecto; representan supuestos y umbrales elegidos por el autor, no una verdad universal sobre calidad de datos.
- La clasificación de severidad es claramente más débil que la detección de tipos: exactitud global del 70,67% y F1 conjunto de tipo y severidad del 61,91% en test retenido.
- El reconocimiento de identificadores se infiere en parte del nombre de columna; nombres poco familiares pueden provocar asignaciones de severidad incorrectas. Sería preferible metadatos de esquema explícitos.
- Las explicaciones son variadas pero parcialmente generadas por plantillas; la evaluación mide detección y severidad, no la calidad experta independiente de las explicaciones.
- El holdout manuscrito fue creado por el mismo autor que parte de los ejemplos de entrenamiento y no constituye un benchmark externo independiente.
- La evaluación es sintética; el rendimiento en datasets empresariales arbitrarios o en producción real no está establecido.
- La latencia de 15,10 s por ejemplo corresponde al entorno Ollama probado y no debe extrapolarse a otros despliegues.
- El contexto está limitado a 2.048 tokens, insuficiente para perfiles de muchas columnas en una sola llamada.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como experimento inicial y sin garantías de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karan0310/DataSentinel-LLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de datasets y generador (DataSentinel-Datasets): no disponible como enlace verificado en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
