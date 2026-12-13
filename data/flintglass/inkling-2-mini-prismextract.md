# flintglass/Inkling-2-Mini-PrismExtract

## Resumen

Flintglass Inkling-2-Mini-PrismExtract es un ajuste fino (fine-tuning) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. El modelo está especializado en extracción estructurada de información: generar JSON anidado que cumpla con esquemas estrictos y respete invariantes matemáticas entre campos. Con 26.388.641.280 parámetros (aproximadamente 26,4 mil millones), se posiciona como un modelo de tamaño medio orientado a tareas de extracción de alta precisión.

La propuesta de valor es concreta: el ajuste se realizó mediante LoRA (r=32) fusionada en BF16 limpio sobre el modelo base, usando exclusivamente el corpus sintético flintglass/PrismExtract-Hard-Corpus (3.547 documentos de entrenamiento), sin datos de terceros con restricciones. Según la model card, el modelo mejora al base en 4,86 puntos de Exact Match global sobre el conjunto de prueba (97,86% frente a 93,00%) y reduce el consumo medio de tokens en un 61,9% (234,7 frente a 615,5), lo que lo hace relevante para despliegues de extracción a bajo coste.

El modelo está pensado para cargas de trabajo de extracción de datos en producción, donde la validez del esquema JSON y la coherencia numérica entre campos son críticas. Su licencia permisiva y su origen 100% Apache-2.0 lo hacen atractivo para integraciones comerciales, aunque su cobertura lingüística declarada se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de thinkingmachines/Inkling-2-Mini); no se detalla en la informacion disponible |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0 (repositorio GGUF separado, con mmproj); BF16 en el repo principal |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte; LoRA independiente en lora/ |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, del que no se detallan en la informacion disponible los pormenores arquitectonicos (tipo de atención, número de capas, composición del dataset original). El ajuste se realizó con LoRA de rango 32 fusionada en pesos BF16 limpios, y se publica además la LoRA independiente en el subdirectorio lora/. El entrenamiento utilizó exclusivamente flintglass/PrismExtract-Hard-Corpus/train, con 3.547 documentos que contienen esquemas JSON anidados estrictos e invariantes matemáticas entre campos; el corpus es 100% sintético y Apache-2.0, sin datos de terceros restringidos.

La selección del checkpoint se hizo estrictamente sobre el conjunto de validación (300 documentos), eligiendo la época 2, con un salto de Exact Match de validación del 84,33% al 99,00%. La evaluación comparativa base frente a ajustado se realizó con decodificación idéntica (temperature=0.0, max_tokens=1200, reasoning_effort=0.0) y validadores deterministas (validate_against_schema(), check_math_invariants(), canonicalize()). No se mencionan fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generación de JSON anidado que cumple esquemas estrictos, incluyendo esquemas no vistos durante el entrenamiento (95% del conjunto de prueba son esquemas no vistos).
- Verificación implícita de invariantes matemáticas entre campos (coherencia numérica cruzada).
- Extracción de información estructurada a partir de documentos con esquemas definidos.
- Generación de texto conversacional y text-generation (pipeline declarado).
- Capacidad de razonamiento reducida o desactivada por configuración (reasoning_effort=0.0 en las evaluaciones), orientada a respuestas directas y eficientes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión, audio o thinking mode: no disponibles en la informacion proporcionada (el repositorio GGUF incluye mmproj, lo que sugiere soporte multimodal en el modelo base, pero no se detalla).

## Casos de uso

- Extracción de datos de facturas y albaranes: el modelo recibe el texto de un documento y un esquema JSON con campos anidados (emisor, líneas, totales, impuestos) y devuelve un JSON válido con invariantes matemáticas comprobadas, lo que reduce la necesidad de post-procesado y validación manual.
- Enriquecimiento de catálogos de producto: a partir de descripciones en texto libre, generar fichas estructuradas con atributos anidados (dimensiones, materiales, compatibilidades) cumpliendo un esquema predefinido, con coherencia entre campos numéricos.
- Procesamiento de formularios y contratos: extraer cláusulas, partes, fechas y condiciones económicas en JSON anidado, aprovechando la alta tasa de validez de esquema (100% en el conjunto de prueba) para alimentar bases de datos relacionales.
- Pipelines ETL ligeros en el edge: con las cuantizaciones GGUF Q4_K_M y Q6_K, el modelo puede desplegarse en entornos con recursos limitados para extracción estructurada en tiempo real, reduciendo el coste por token gracias a su menor verbosidad (234,7 tokens medios frente a 615,5 del base).
- Validación de datos financieros: el modelo comprueba invariantes matemáticas entre campos (por ejemplo, que la suma de líneas coincida con el total), lo que lo hace adecuado para conciliaciones y auditorías automáticas de documentos contables.
- Normalización de registros médicos o administrativos: convertir notas semiestructuradas en registros JSON conformes a un esquema, con campos anidados y coherencia numérica, para su ingesta en sistemas de gestión.
- Generación de payloads para APIs: producir respuestas JSON válidas contra un esquema OpenAPI o JSON Schema, útil en integraciones donde el consumidor exige estructura estricta y no tolera campos faltantes o tipos incorrectos.

## Benchmarks y rendimiento

Resultados verificados en PrismExtract-Hard (n=700 documentos con esquema JSON anidado, 95% de esquemas no vistos), decodificación idéntica (temperature=0.0, max_tokens=1200, reasoning_effort=0.0):

| Modelo | Exact Match global ↑ | EM esquemas no vistos ↑ | Esquema válido ↑ | Invariante matemática válida ↑ | Tokens medios |
|---|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 93,00% | 93,53% | 99,57% | 99,57% | 615,5 |
| flintglass/Inkling-2-Mini-PrismExtract | 97,86% | 97,89% | 100,00% | 99,86% | 234,7 |
| Delta frente al base | +4,86 pts | +4,36 pts | +0,43 pts | +0,29 pts | -380,8 (-61,9%) |

Líneas de referencia guardadas en leaderboard.json (n=700):

| Modelo de referencia | EM global ↑ | EM no vistos ↑ | Esquema válido ↑ | Matemática válida ↑ |
|---|---:|---:|---:|---:|
| Qwen3.6-35B-A3B † | 99,00% | 99,25% | 100,00% | 100,00% |
| Qwen3.8-27B (base) | 97,71% | 98,35% | 100,00% | 100,00% |
| Gemma-4-26B-A4B-IT | 97,29% | 97,59% | 100,00% | 100,00% |
| Gemma-4-31B-IT | 96,86% | 97,59% | 100,00% | 100,00% |
| GPT-OSS-20B (base) | 96,14% | 96,39% | 100,00% | 100,00% |
| GPT-OSS-120B † | 96,00% | 96,24% | 100,00% | 100,00% |
| DeepSeek-V4.1-Flash | 95,14% | 95,79% | 98,57% | 98,57% |
| Qwen3.5-9B (base) | 92,29% | 92,03% | 100,00% | 100,00% |
| Qwen3-Coder-30B-A3B | 90,57% | 90,83% | 99,86% | 99,86% |
| DeepSeek-V3.2 | 90,43% | 90,83% | 100,00% | 100,00% |
| Mistral-Small-2603 (24B) | 90,43% | 90,68% | 98,29% | 98,29% |
| Llama-3.3-70B-Instruct | 87,71% | 88,12% | 96,43% | 96,29% |

Nota: los valores de referencia provienen de leaderboard.json guardado y no de una reevaluación independiente; la model card advierte que el conjunto hard_test comparte la misma pipeline sintética que train/validation.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26,4 mil millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- VRAM estimada en Q8_0: en torno a 28 GB; encaja en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o con offloading parcial.
- VRAM estimada en Q4_K_M: en torno a 15-16 GB, lo que permite ejecución en GPUs de consumo como RTX 4090, RTX 4080 o RTX 3090.
- GPU recomendadas: A100 80 GB y H100 para BF16 en producción; RTX 4090/3090 para cuantizaciones GGUF; GPUs con 16 GB o más para Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para pesos safetensors BF16; el repositorio GGUF incluye mmproj para componentes multimodales del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. El menor número de tokens generados (234,7 frente a 615,5) sugiere una reducción significativa del tiempo de generación en cargas de extracción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EM en PrismExtract-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Inkling-2-Mini-PrismExtract | 26,4 mil millones | no disponible | 97,86% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen3.8-27B (base) | 27 mil millones (aprox.) | no disponible | 97,71% | no disponible en la informacion | Referencia en leaderboard.json |
| Gemma-4-26B-A4B-IT | 26 mil millones (aprox., MoE) | no disponible | 97,29% | no disponible en la informacion | Referencia en leaderboard.json |
| GPT-OSS-20B (base) | 20 mil millones (aprox.) | no disponible | 96,14% | no disponible en la informacion | Referencia en leaderboard.json |

La comparativa se limita a los datos del leaderboard.json proporcionado; no se dispone de información sobre contexto, licencia o disponibilidad de los modelos de referencia más allá de lo indicado.

## Limitaciones y advertencias

- El modelo está especializado en extracción JSON estructurada; su rendimiento en tareas generales de texto, razonamiento o código no se ha evaluado en la informacion disponible.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El conjunto de evaluación hard_test comparte la pipeline sintética de generación con train y validation, por lo que los resultados pueden no reflejar el rendimiento en documentos reales del mundo.
- Los valores de referencia del leaderboard.json no han sido reevaluados de forma independiente; deben tomarse como orientativos.
- Riesgo de alucinación en campos no presentes en el documento de entrada: el modelo podría rellenar valores plausibles pero incorrectos, especialmente en esquemas muy alejados de la distribución sintética.
- La longitud de contexto no está documentada, lo que limita la planificación de cargas con documentos largos.
- Aunque la licencia es Apache-2.0 y el corpus de entrenamiento es 100% sintético, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación por terceros.
- El soporte multimodal sugerido por el archivo mmproj en el repositorio GGUF no está documentado en la model card y no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismExtract
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismExtract-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
