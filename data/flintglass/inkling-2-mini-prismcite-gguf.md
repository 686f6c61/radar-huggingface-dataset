# flintglass/Inkling-2-Mini-PrismCite-GGUF

## Resumen

Inkling-2-Mini-PrismCite es un ajuste fino (SFT) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs y orientado específicamente a generación aumentada por recuperación (RAG) con citación verificable y generación anclada a fuentes. El modelo está entrenado para producir respuestas en JSON válido que incluyen citas a los documentos recuperados, abstenerse cuando la evidencia es insuficiente y resolver conflictos entre fuentes. Esta ficha describe la variante cuantizada en GGUF publicada por el mismo autor, lista para su uso con llama.cpp.

El modelo cuenta con 26.070.385.152 parámetros (aproximadamente 26.000 millones) según los pesos en safetensors, y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Su idioma declarado es únicamente inglés. La variante GGUF incluye cuantizaciones Q4_K_M, Q6_K y Q8_0, además de un fichero mmproj en BF16 que sugiere soporte multimodal (proyección de visión), aunque la model card no detalla esta capacidad.

La relevancia del modelo reside en su enfoque en un problema concreto y medible: la fiabilidad de los sistemas RAG en entornos empresariales con múltiples documentos y dominios no vistos. Según los datos del autor, el ajuste fino eleva la puntuación compuesta de 56,47% a 98,51% sobre el conjunto PrismCite-Hard (600 escenarios), con una reducción drástica de citas fantasma (de 36,83% a 1,00%) y del consumo de tokens (de 626 a 154 de media).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inkling-2-Mini; arquitectura no detallada en la información proporcionada) |
| Parametros totales | 26.070.385.152 (≈26,1 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); pesos BF16 en el modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variante cuantizada); safetensors/BF16 en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini (transformer denso, MoE, híbrido u otra). Lo que sí se documenta es el proceso de ajuste fino supervisado (SFT) realizado por Flintglass Labs sobre el modelo base, utilizando el dataset flintglass/PrismCite-Hard-Corpus, compuesto por escenarios de RAG multi-documento en dominios empresariales. El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre el dominio de validación retenido telecom_network_roaming (n = 269), donde la puntuación compuesta pasó de 57,61% a 99,16%.

La evaluación se realizó sobre 600 escenarios PrismCite-Hard de cinco dominios empresariales no vistos, con decodificación greedy idéntica (temperature=0.0, max_tokens=768, reasoning_effort=0.0) tanto para el modelo base como para el ajustado. No se mencionan detalles sobre el número de tokens de entrenamiento, la composición exacta del corpus ni el uso de RLHF o DPO. La variante GGUF incluye un fichero mmproj en BF16, lo que apunta a una proyección multimodal en el modelo base, si bien la model card no especifica qué modalidad adicional soporta.

## Capacidades

- Generación de texto con formato JSON estructurado y validación estricta (100% de JSON válido en la evaluación reportada).
- Citación verificable: produce referencias a los documentos recuperados con un F1 de citación del 99,29% en el conjunto de evaluación.
- Abstención calibrada: reconoce cuándo la evidencia recuperada es insuficiente y se abstiene de responder (100% de precisión de abstención).
- Resolución de conflictos entre fuentes: detecta y gestiona información contradictoria entre documentos (F1 de conflicto del 95,74%).
- Generación anclada a fuentes (grounded generation): reduce las citas fantasma al 1,00%.
- Eficiencia en la respuesta: 154 tokens de media frente a 626 del modelo base, un 75,4% menos.
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Capacidad conversacional (tag conversational).
- Soporte multimodal potencial vía mmproj (no detallado en la model card).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Asistentes de atención al cliente sobre base documental: el modelo puede ingerir varios documentos de producto o política y responder con citas exactas a la fuente, absteniéndose cuando la información no está en el corpus, lo que reduce respuestas inventadas en entornos regulados.
- Búsqueda empresarial con trazabilidad: en un pipeline RAG sobre manuales internos, el modelo devuelve JSON con la respuesta y las referencias a los fragmentos recuperados, facilitando la auditoría de cada afirmación por parte del usuario final.
- Cumplimiento normativo y legal: para consultas sobre contratos o normativa, el modelo resuelve conflictos entre documentos (por ejemplo, versiones contradictorias de una cláusula) y reporta la discrepancia, una capacidad crítica en revisión documental.
- Soporte técnico multi-documento: con escenarios de dominios como telecomunicaciones o redes, el modelo responde consultas que requieren cruzar información de varios documentos y señala qué fuente sustenta cada parte de la respuesta.
- Generación de informes con referencias: en la elaboración de resúmenes técnicos a partir de un corpus recuperado, el formato JSON estructurado permite integrar la salida directamente en sistemas de publicación o visores documentales.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M, Q6_K y Q8_0 permiten ejecutar el modelo en infraestructura propia sin dependencia de API externa, adecuado para organizaciones con requisitos de soberanía del dato.
- Evaluación de pipelines RAG: al estar entrenado específicamente para citación y abstención, sirve como componente de referencia para medir la calidad de un sistema de recuperación (si el modelo se abstiene con frecuencia, el retriever no está aportando evidencia suficiente).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 600 escenarios PrismCite-Hard (cinco dominios no vistos), decodificación greedy idéntica (temperature=0.0, max_tokens=768, reasoning_effort=0.0). Las puntuaciones se midieron sobre el modelo sin cuantizar, antes de la cuantización GGUF.

| Modelo | Compuesto ↑ | F1 citación ↑ | Precisión abstención ↑ | F1 conflicto ↑ | Citas fantasma ↓ | Precisión respondible ↑ | JSON válido ↑ | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 56,47% | 63,31% | 99,39% | 0,00% | 36,83% | 64,33% | 64,33% | 626,1 |
| flintglass/Inkling-2-Mini-PrismCite | 98,51% | 99,29% | 100,00% | 95,74% | 1,00% | 100,00% | 100,00% | 154,0 |
| Delta vs base idéntico | +42,04 pts | +35,98 pts | +0,61 pts | +95,74 pts | -35,83 pts | +35,67 pts | +35,67 pts | -472,1 (-75,4%) |

Validación retenida (dominio telecom_network_roaming, n = 269): puntuación compuesta de 57,61% a 99,16% en la época 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,1 mil millones de parámetros, Q4_K_M requiere aproximadamente 15-17 GB de VRAM; Q6_K en torno a 21-23 GB; Q8_0 alrededor de 27-29 GB. Los pesos BF16 completos necesitan aproximadamente 52 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 o Q8_0 con contexto amplio; L40S o RTX A6000 (48 GB) para Q6_K/Q8_0; RTX 4090 (24 GB) para Q4_K_M y Q6_K ajustando el contexto.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 16-24 GB (RTX 4080/4090, RTX 3090); Q6_K en 24 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) de forma nativa por ser GGUF; también compatible con endpoints compatibles con la API de OpenAI según el tag endpoints_compatible. vLLM, TGI y Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles. El modelo base consume 626 tokens de media por respuesta frente a 154 del ajustado, lo que implica una reducción aproximada del 75% en coste de decodificación por consulta.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría (RAG con citación verificable) en la información proporcionada. La única comparación documentada es contra su propio modelo base:

| Modelo | Parámetros | Contexto | Compuesto PrismCite-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-PrismCite (GGUF) | ≈26,1 mil M | No disponible | 98,51% | Apache-2.0 | Hugging Face (GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | 56,47% | No disponible | Hugging Face |
| Otras alternativas de RAG con citación | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un modelo base no descrito, hereda los sesgos de sus datos de preentrenamiento.
- Alucinación: aunque la tasa de citas fantasma es del 1,00% en el conjunto evaluado, no es cero; en dominios o formatos de documento muy distintos al corpus de entrenamiento el comportamiento puede degradarse.
- Sobreajuste al formato: el modelo está fuertemente especializado en generar JSON con citas; usarlo para generación libre, creativa o conversacional general puede dar resultados pobres o forzados.
- Contexto: la longitud de contexto no está especificada, lo que impide garantizar el comportamiento con corpus de recuperación muy extensos.
- Evaluación limitada: los resultados provienen de un único conjunto (PrismCite-Hard) y de cinco dominios empresariales; no hay validación independiente por terceros ni benchmarks estándar publicados.
- Cuantización: las puntuaciones reportadas corresponden al modelo BF16; el autor solo confirma una prueba de humo con llama-cli para Q4_K_M, sin evaluación sistemática de la degradación por cuantización.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base thinkingmachines/Inkling-2-Mini, no detallada aquí.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validación por la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCite-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Inkling-2-Mini-PrismCite
- Modelo original: thinkingmachines/Inkling-2-Mini (referenciado en la model card; URL no proporcionada)
- Dataset de entrenamiento: flintglass/PrismCite-Hard-Corpus (referenciado en la model card; URL no proporcionada)
