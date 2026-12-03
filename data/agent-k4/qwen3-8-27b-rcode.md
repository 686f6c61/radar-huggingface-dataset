# Agent-K4/Qwen3.8-27B-RCode

## Resumen

Agent-K4/Qwen3.8-27B-RCode es un modelo derivado de Qwen/Qwen3.8-27B, publicado por el usuario Agent-K4 en Hugging Face. No se trata de un entrenamiento desde cero ni de un ajuste fino supervisado al uso, sino de una mezcla de tensores (tensor merge) construida a partir de dos fuentes: una cuantización del Qwen3.8-27B orientada a ruso y código, y tensores procedentes de nari-labs/Qwen3.8-27B-NariQ-GGUF, a los que se añade una cabeza MTP (multi-token prediction) en cuantización q8_0. El resultado se distribuye únicamente en formato GGUF.

El modelo conserva el tamaño del base: 27.324.440.704 parámetros totales según los safetensors del repositorio original, con un repositorio de 15,5 GB, lo que corresponde a una cuantización de aproximadamente 4-5 bits por peso. La licencia declarada es Apache 2.0, heredada del modelo base. La model card está redactada en ruso y es extremadamente escueta: no documenta composición del dataset, número de tokens de entrenamiento, resultados de benchmarks ni idiomas soportados de forma explícita.

Su relevancia es acotada y muy específica: se trata de un artefacto de cuantización/mezcla pensado para ejecutarse en un fork concreto de llama.cpp (nari-llama.cpp) que da soporte a la cabeza MTP, con el objetivo declarado de ofrecer velocidades comparables a otras cuantizaciones del mismo tamaño y una calidad "en general superior". No hay evidencia publicada que respalde esa afirmación de calidad más allá de la nota del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B); no se detalla en la model card |
| Parametros totales | 27.324.440.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (mezcla de tensores cuantizados; cabeza MTP en q8_0); no se listan niveles concretos (Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | ruso e inglés implícitos por los tags y la model card; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 15,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer decoder-only de aproximadamente 27,3 mil millones de parámetros. La model card no aporta detalles sobre atención, positional encoding ni configuración de capas; cualquier afirmación al respecto sería especulativa. Lo diferencial de este repositorio no es la arquitectura, sino el procedimiento de construcción: una mezcla de tensores entre una cuantización del base afinada para ruso y código y los tensores de nari-labs/Qwen3.8-27B-NariQ-GGUF, más una cabeza MTP cuantizada en q8_0.

La cabeza MTP es una innovación relevante en inferencia: permite predecir varios tokens por paso y se emplea habitualmente para decodificación especulativa o multi-token prediction, lo que puede mejorar el throughput. Sin embargo, su uso requiere un runtime compatible; el autor indica explícitamente que debe ejecutarse en el fork nari-llama.cpp. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus, RLHF, DPO ni proceso de alineación. Tampoco se documenta si la mezcla de tensores se validó con evaluaciones reproducibles.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Generación y asistencia en código, según el tag `code` y la orientación declarada de la mezcla.
- Soporte de ruso, según el tag `russian` y la model card en ese idioma.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue vía infraestructura tipo Inference Endpoints.
- Decodificación multi-token prediction mediante la cabeza MTP en q8_0, sujeta al fork nari-llama.cpp.
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, visión o audio: no disponible (no documentado).

## Casos de uso

- Asistencia de código en local: el modelo puede emplearse como autocompletado y generación de funciones en un IDE o pipeline, ejecutándose con llama.cpp en el fork nari-llama.cpp; su tamaño de 27B en GGUF de 15,5 GB permite desplegarlo en una sola GPU de 24 GB o en CPU con RAM suficiente.
- Procesamiento de documentación técnica en ruso: la mezcla está orientada explícitamente a ruso, por lo que encaja en tareas de resumen, traducción técnica y extracción de información sobre corpus en ese idioma.
- Servicio conversacional self-hosted: al ser compatible con endpoints y Apache 2.0, puede montarse como backend de chat interno sin dependencia de APIs externas.
- Generación de tests y documentación de código: tareas de transformación de código con contexto moderado, donde la naturaleza del base (Qwen3.8-27B) aporta conocimiento de lenguajes de programación.
- Experimentación en decodificación especulativa: la cabeza MTP en q8_0 lo convierte en un banco de pruebas para medir ganancias de throughput frente a la decodificación autoregresiva estándar.
- Fine-tuning posterior o destilación: los tensores en GGUF no son directamente entrenables, pero el base Qwen3.8-27B con licencia Apache 2.0 sí permite derivados; este modelo sirve como referencia de calidad de la mezcla antes de invertir en entrenamiento.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de la mezcla de tensores frente a cuantizaciones estándar del mismo tamaño, tal como sugiere el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma que las velocidades son comparables a otras cuantizaciones del mismo tamaño y que la calidad es "en general superior", sin cifras, metodología ni conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 15,5 GB, por lo que se necesita al menos ese espacio más overhead de contexto y caché KV; en la práctica, 18-20 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en una sola tarjeta; A100 40/80 GB y H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB; en tarjetas de 16 GB requeriría offload parcial a CPU o una cuantización más agresiva no listada en el repositorio.
- Opciones de despliegue: exclusivamente el fork nari-llama.cpp indicado por el autor para aprovechar la cabeza MTP; llama.cpp estándar, Ollama, vLLM o TGI no están documentados como compatibles.
- Latencia y throughput estimados: no disponibles. La ganancia de la MTP dependerá del hardware y del runtime, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-K4/Qwen3.8-27B-RCode | 27,3 B | no disponible | Apache 2.0 | GGUF | Mezcla de tensores con cabeza MTP; requiere fork de llama.cpp |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Apache 2.0 | safetensors y GGUF | Modelo original, sin mezcla ni MTP; runtime estándar |
| nari-labs/Qwen3.8-27B-NariQ-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente de parte de los tensores; orientación y calidad no documentadas |

La comparación con alternativas de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada, y hacerla sin datos de benchmarks sería especulativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada que respalde la afirmación de "calidad superior" del autor.
- Model card mínima: sin datos de entrenamiento, contexto, idiomas completos ni metodología de la mezcla de tensores.
- Dependencia de un runtime no estándar: la cabeza MTP exige el fork nari-llama.cpp; en llama.cpp estándar el comportamiento no está documentado y podría degradarse o fallar.
- Riesgo de alucinación: inherente a los modelos de 27B sin documentación de alineación; no hay información sobre RLHF o DPO en la mezcla.
- Sesgos: no documentados; al derivar de Qwen3.8-27B, hereda los sesgos del base, que tampoco se detallan aquí.
- Licencia Apache 2.0 permite uso comercial, pero al ser una mezcla de tensores conviene verificar la procedencia y licencia de cada fuente (nari-labs/Qwen3.8-27B-NariQ-GGUF no documenta licencia en la información disponible).
- Idiomas: la orientación a ruso puede degradar el rendimiento en castellano u otros idiomas respecto al base.
- Sin garantías de mantenimiento: repositorio con 0 likes y actualizado por última vez en diciembre de 2026; no hay indicios de soporte continuado.
- Los pesos GGUF no son directamente entrenables; para fine-tuning hay que partir del base Qwen3.8-27B.

## Enlaces

- Hugging Face: https://huggingface.co/Agent-K4/Qwen3.8-27B-RCode
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de tensores: https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF
- Fork de llama.cpp requerido: https://github.com/nari-labs/nari-llama.cpp
