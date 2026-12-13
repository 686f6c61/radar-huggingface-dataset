# flintglass/Gemma-4-26B-A4B-PrismTool-Clean

## Resumen

Flintglass Gemma-4-26B-A4B-PrismTool-Clean es un ajuste fino del modelo base google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs. Se trata de un especialista en function calling, tool use y abstención de herramientas (tool abstention), entrenado exclusivamente sobre un corpus sintético propio (flintglass/PrismTool-Clean-Corpus) con licencia Apache-2.0 y sin datos de terceros sujetos a restricciones. El objetivo declarado es mejorar drásticamente la fiabilidad de las llamadas a herramientas en entornos de agentes, incluyendo la capacidad de abstenerse correctamente cuando falta un parámetro obligatorio o la acción solicitada no está soportada.

El modelo parte de una arquitectura Gemma-4 con 25.805.933.872 parámetros totales y un esquema de mezcla de expertos (MoE) con aproximadamente 4B de parámetros activos, según indica el sufijo A4B del identificador base. El ajuste se realizó mediante un LoRA de rango 64 sobre todas las capas lineales, fusionado posteriormente en pesos BF16 limpios. El resultado se distribuye en formato safetensors con un tamaño de repositorio de 51,6 GB.

La relevancia actual del modelo reside en su enfoque en la fiabilidad operativa de agentes: en lugar de optimizar únicamente la generación de texto, el entrenamiento se centra en tareas verificadas de esquema (llamada única, llamada paralela, desambiguación con distractores, abstención por parámetro faltante y abstención por acción no soportada). Según la model card, esto produce una mejora de casi 70 puntos porcentuales en exactitud global frente al modelo base bajo decodificación idéntica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basada en google/gemma-4-26b-a4b-it |
| Parametros totales | 25.805.933.872 |
| Parametros activos | Aproximadamente 4B (según el sufijo A4B del modelo base; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M publicados en repositorio separado; pesos originales en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos de aproximadamente 26B parámetros totales y unos 4B activos por token. Sobre esta base se aplicó un ajuste fino supervisado mediante LoRA de rango 64 en todas las capas lineales, que posteriormente se fusionó en los pesos para producir un checkpoint BF16 limpio. No se menciona en la model card el uso de RLHF, DPO u otras etapas de alineación adicionales; el entrenamiento se describe como un ajuste supervisado sobre un corpus sintético verificado.

El corpus de entrenamiento, flintglass/PrismTool-Clean-Corpus, contiene 5.000 tareas verificadas por esquema y por verificación ciega, repartidas en cinco categorías: llamada única, llamada paralela, desambiguación con distractores, abstención por parámetro obligatorio faltante y abstención por acción no soportada. El conjunto de test (n=500) emplea dominios disjuntos de train y validation, pero comparte el mismo pipeline generador sintético. La selección del checkpoint se realizó estrictamente sobre validación (n=500), eligiendo la época 2. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni innovaciones arquitectónicas adicionales más allá del ajuste LoRA fusionado.

## Capacidades

- Generación de llamadas a funciones (function calling) con salida JSON válida, incluyendo llamadas únicas y paralelas.
- Abstención controlada: el modelo puede rechazar una llamada cuando falta un parámetro obligatorio o cuando la acción solicitada no está soportada por el esquema.
- Desambiguación entre herramientas con distractores presentes en el esquema.
- Generación de texto conversacional y text-generation genérica, heredada del modelo base.
- Soporte de razonamiento multi-paso orientado a agentes, según la orientación del corpus de entrenamiento.
- Capacidad multilingüe limitada al inglés según la model card (language: en).
- Modo thinking desactivable mediante el parámetro enable_thinking, empleado en la evaluación con enable_thinking=False.
- No se documentan en la información disponible capacidades de visión, audio ni tool calling multimodal.

## Casos de uso

- Agentes de atención al cliente con integración de APIs: el modelo puede generar llamadas a funciones estructuradas (consultar pedido, crear ticket, escalar) con salida JSON válida, y abstenerse cuando el usuario no proporciona un parámetro obligatorio como el identificador de pedido, evitando llamadas erróneas.
- Orquestación de herramientas en pipelines de automatización: gracias a su entrenamiento en llamadas paralelas y desambiguación con distractores, es adecuado para seleccionar la herramienta correcta entre un conjunto amplio de funciones disponibles en un asistente interno.
- Copilotos de desarrollo con function calling: puede integrarse en entornos de CI/CD o asistentes de código que invocan herramientas (ejecutar tests, consultar repositorios) y deben abstenerse cuando la acción solicitada no existe en el catálogo de herramientas.
- Sistemas de agente con validación estricta de esquema: su alta tasa de JSON válido (100% en el test sintético reportado) lo hace útil en pipelines donde una salida malformada rompe el flujo downstream.
- Enrutamiento de intenciones en asistentes de voz o chat: el modelo puede clasificar la intención del usuario y decidir entre invocar una herramienta o abstenerse, con bajo consumo de tokens de salida (media de 76,4 tokens en la evaluación reportada).
- Despliegue en entornos con recursos limitados: la variante MoE con aproximadamente 4B de parámetros activos y las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecución en hardware de gama media, adecuado para prototipos de agentes en el borde (edge-ai según los tags).
- Evaluación y benchmarking de fiabilidad de agentes: el modelo y su corpus asociado sirven como referencia para medir tasas de abstención correcta y validez de esquema en sistemas de tool use.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre test sintético (n=500, 4 dominios disjuntos), decodificación greedy idéntica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Modo de evaluación | Exact global ↑ | Tool call exact ↑ | Abstención exact ↑ | JSON válido ↑ | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| google/gemma-4-26b-a4b-it (base) | Greedy idéntico | 29,80% | 35,11% | 20,44% | 30,40% | 291,7 |
| flintglass/Gemma-4-26B-A4B-PrismTool-Clean | Greedy idéntico | 99,40% | 99,06% | 100,00% | 100,00% | 76,4 |
| Delta vs base idéntico | — | +69,60 pts | +63,95 pts | +79,56 pts | +69,60 pts | -215,3 (-73,8%) |

Baselines de referencia no ajustados (JSON guardados, API OpenRouter, n=500):

| Modelo | Exact global ↑ | Tool call exact ↑ | Abstención exact ↑ | JSON válido ↑ |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (Gen) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (Ver) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: Gemma-4-31B-IT generó el corpus y GPT-OSS-120B lo verificó de forma ciega, según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB de pesos, por lo que se recomienda al menos 60-64 GB de VRAM para margen de contexto y caché KV.
- VRAM estimada con cuantización GGUF Q4_K_M: en torno a 15-17 GB, asumiendo una reducción aproximada del 70% respecto a BF16; Q5_K_M en torno a 18-20 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas para BF16: A100 80GB, H100 80GB, o múltiples GPU de 24-48 GB con tensor parallelism.
- GPU de consumo: las variantes GGUF Q4_K_M y Q5_K_M pueden caber en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con margen ajustado, en GPUs de 16 GB para Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16 con soporte de arquitectura Gemma-4 (verificar compatibilidad de la versión concreta).
- Latencia y throughput: no disponibles en la información proporcionada. La media de 76,4 tokens de salida en la evaluación sugiere respuestas cortas y baja carga de decodificación en tareas de tool calling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact global (test sintético) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flintglass Gemma-4-26B-A4B-PrismTool-Clean | 25,8B totales / ~4B activos | No disponible | 99,40% | Apache-2.0 | Hugging Face, GGUF aparte |
| google/gemma-4-26b-a4b-it (base) | 25,8B totales / ~4B activos | No disponible | 29,80% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | No disponible | 93,60% | No disponible | OpenRouter (referencia) |
| Qwen3.8-27B | 27B | No disponible | 98,00% | No disponible | OpenRouter (referencia) |
| DeepSeek-V3.2 | No disponible | No disponible | 95,80% | No disponible | OpenRouter (referencia) |

La comparativa se limita al benchmark sintético del propio autor; no hay datos de benchmarks estándar que permitan una comparación independiente.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Los resultados reportados (99,40% de exactitud global) provienen de un test sintético generado con el mismo pipeline que el corpus de entrenamiento, aunque con dominios disjuntos; no deben extrapolarse a tráfico real sin validación adicional.
- Riesgo de sobreajuste al formato del corpus PrismTool-Clean: el modelo puede fallar ante esquemas de herramientas con convenciones distintas a las del entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en llamadas a funciones con parámetros ambiguos o esquemas incompletos.
- La abstención entrenada puede producir rechazos excesivos en casos límite donde el modelo base habría respondido correctamente.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base google/gemma-4-26b-a4b-it y del corpus sintético antes de un despliegue en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad; el corpus es 100% sintético y no cubre dominios sensibles.
- Longitud de contexto no disponible en la información proporcionada; conviene verificarla en la model card del modelo base antes de diseñar flujos con contexto largo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTool-Clean
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTool-Clean-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
