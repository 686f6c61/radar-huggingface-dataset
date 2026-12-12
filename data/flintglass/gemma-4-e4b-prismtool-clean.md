# flintglass/Gemma-4-E4B-PrismTool-Clean

## Resumen

Flintglass Gemma-4-E4B-PrismTool-Clean es un ajuste fino (fine-tuning) del modelo google/gemma-4-e4b-it, desarrollado por Flintglass Labs, especializado en function calling y en la abstención controlada ante herramientas no disponibles o parámetros incompletos. El modelo parte de una base de aproximadamente 7.941 millones de parámetros totales (ficheros safetensors) y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El ajuste se realiza mediante un LoRA de rango 64 sobre todas las capas lineales, fusionado a BF16 limpio, entrenado exclusivamente con el corpus sintético flintglass/PrismTool-Clean-Corpus (5.000 tareas verificadas por esquema y ciegas). El objetivo es doble: mejorar la exactitud en la generación de llamadas a herramientas (single-call y parallel-call) y, sobre todo, la abstención correcta cuando falta un parámetro obligatorio o la acción solicitada no está soportada.

La relevancia actual reside en que el modelo reporta una mejora de +19,40 puntos en exactitud global frente a su base bajo decodificación idéntica, con una reducción del 15,6% en tokens generados. Está etiquetado para edge-ai, lo que sugiere su orientación a despliegues con recursos limitados, aunque el tamaño del repositorio (15,9 GB) indica pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base gemma-4-e4b-it); ajuste LoRA r=64 all-linear fusionado a BF16 |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0 (repo separado); BF16 en el repo principal |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-e4b-it, un transformer de aproximadamente 7.941 millones de parámetros. El ajuste consiste en un LoRA de rango 64 aplicado a todas las capas lineales y posteriormente fusionado en pesos BF16 limpios, sin adaptadores separados. El entrenamiento utiliza exclusivamente el corpus flintglass/PrismTool-Clean-Corpus, compuesto por 5.000 tareas sintéticas verificadas por esquema y de forma ciega, con cero datos de Salesforce xLAM y cero datos con licencia no comercial o restringida.

El corpus cubre cinco categorías de tarea: llamada única, llamada paralela, desambiguación con distractores, abstención por parámetro obligatorio ausente y abstención por acción no soportada. La selección del checkpoint se realizó estrictamente sobre validación (n=500, exactitud 100,00%), eligiendo la época 1. La evaluación comparativa entre base y modelo ajustado se hizo con decodificación greedy idéntica (temperature=0.0, max_tokens=512, enable_thinking=False), lo que permite atribuir las diferencias de rendimiento al ajuste y no a variaciones de muestreo. No se detalla la composición completa del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de llamadas a funciones (function calling) en formato JSON estructurado, con soporte para llamadas únicas y paralelas.
- Abstención explícita ante parámetros obligatorios ausentes, evitando inventar valores.
- Abstención ante acciones o herramientas no soportadas por el esquema disponible.
- Desambiguación entre herramientas distractoras en escenarios con múltiples candidatas.
- Generación de JSON válido con alta tasa de conformidad (99,80% en el conjunto de test reportado).
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base, aunque el ajuste se centra en tool use.
- Soporte multilingüe limitado al inglés (idioma declarado: en).
- Modo thinking desactivable mediante enable_thinking=False, usado en la evaluación reportada.

## Casos de uso

- Orquestación de agentes con herramientas: el modelo puede decidir qué función invocar y con qué argumentos en pipelines de agentes, gracias a su especialización en llamadas únicas y paralelas y a su formato JSON validado.
- Sistemas de atención al cliente con integración de APIs: resulta adecuado para entornos donde el modelo debe abstenerse cuando el usuario solicita una acción no disponible, evitando respuestas inventadas y derivando al humano.
- Automatización de flujos RPA con validación de esquema: al abstenerse ante parámetros faltantes, encaja en pipelines donde una llamada mal formada tendría consecuencias operativas.
- Asistentes de consulta a bases de datos o servicios internos: la desambiguación entre herramientas distractoras permite seleccionar el endpoint correcto en catálogos amplios de funciones.
- Despliegue en edge o entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M, Q5_K_M y Q8_0 permiten ejecución en hardware modesto, y la reducción del 15,6% en tokens generados disminuye la latencia.
- Evaluación y benchmarking de fiabilidad en tool calling: sirve como referencia para medir tasas de abstención correcta y validez JSON en sistemas de agentes.
- Integración en CI/CD para pruebas de contratos de herramientas: el modelo puede generar llamadas de prueba y detectar esquemas incompletos mediante abstención controlada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre test sintético (n=500, 4 dominios disjuntos), decodificación greedy idéntica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Overall exacto | Tool call exacto | Abstención exacta | JSON válido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | 79,80% | 84,01% | 72,38% | 85,00% | 89,0 |
| Flintglass Gemma-4-E4B-PrismTool-Clean | 99,20% | 99,06% | 99,45% | 99,80% | 75,1 |
| Delta vs base idéntica | +19,40 pts | +15,05 pts | +27,07 pts | +14,80 pts | -13,9 (-15,6%) |

Baselines de referencia no ajustados (JSON guardados, API OpenRouter, n=500):

| Modelo | Overall exacto | Tool call exacto | Abstención exacta | JSON válido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (Gen) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (Ver) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: los baselines de referencia se evaluaron vía API y no necesariamente bajo idénticas condiciones de decodificación que el par base/ajustado; el autor indica que Gemma-4-31B-IT generó el corpus y GPT-OSS-120B lo verificó de forma ciega.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 24 GB o más para inferencia cómoda.
- VRAM estimada en GGUF Q8_0: en torno a 8-9 GB; Q5_K_M: en torno a 6 GB; Q4_K_M: en torno a 5 GB (estimaciones orientativas según el número de parámetros; no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para serving de alto throughput; RTX 4090 (24 GB) para BF16 en single-GPU; RTX 3090/4080 para cuantizaciones Q8_0 o inferiores.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones GGUF Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16; el repo de cuantizaciones está enlazado por el autor.
- Latencia y throughput: no disponibles de forma explícita; el autor reporta una reducción del 15,6% en tokens generados (75,1 frente a 89,0), lo que implica menor latencia por respuesta a igual hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall exacto (test autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Flintglass Gemma-4-E4B-PrismTool-Clean | 7,94 B | no disponible | 99,20% | Apache-2.0 | Hugging Face |
| google/gemma-4-e4b-it (base) | 7,94 B | no disponible | 79,80% | Apache-2.0 (según autor) | Hugging Face |
| Qwen3.6-35B-A3B | 35 B (MoE, 3 B activos) | no disponible | 93,60% | no disponible | OpenRouter (referencia) |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% | no disponible | OpenRouter (referencia) |

La comparación debe interpretarse con cautela: los baselines de referencia se evaluaron vía API y no bajo el mismo protocolo de decodificación que el par base/ajustado, y el conjunto de test es sintético y generado por el propio autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El entrenamiento y la evaluación se basan en un corpus 100% sintético; el rendimiento en dominios reales puede diferir del 99,20% reportado.
- El conjunto de test comparte el pipeline generador con train y validation, aunque los dominios sean disjuntos; existe riesgo de sesgo de distribución.
- No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de longitud de contexto, lo que limita la comparación con otros modelos.
- Riesgo de alucinación inherente al modelo base; el ajuste mitiga la invención de parámetros mediante abstención, pero no la elimina en otros tipos de consulta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados por parte de terceros.
- Licencia Apache-2.0 permite uso comercial, pero el autor no detalla obligaciones de atribución adicionales más allá de las de la licencia.
- El tamaño del repo (15,9 GB) y los pesos BF16 requieren hardware con VRAM suficiente; para producción en edge es necesario usar las cuantizaciones GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTool-Clean
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTool-Clean-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Paper, blog o demo adicionales: no disponible
