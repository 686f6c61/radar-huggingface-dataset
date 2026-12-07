# FINAL-Bench/Darwin-35B-ColdWeight

## Resumen

Darwin-35B-ColdWeight es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por FINAL-Bench (VIDraft), construido sobre el modelo base Darwin-36B-Opus. Con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones activos por token, está disenado como núcleo de razonamiento para la metodología ColdWeight, que propone separar el conocimiento factual del razonamiento: en lugar de hornear hechos en los pesos, el modelo recibe evidencia relevante en tiempo de inferencia desde un almacén externo editable. El resultado declarado es un salto de 17,2 a 80,6 en el split coreano de MultiLoKo sin ningún tipo de entrenamiento adicional.

El modelo emplea la arquitectura qwen3_5_moe_text, con una ventana de contexto de 262.144 tokens y soporte de etiquetas think para razonamiento explícito. Se distribuye bajo licencia Apache 2.0 en formatos safetensors y GGUF (Q2, Q3 y Q4), con un tamano de repositorio de 120,2 GB. La relevancia actual reside en su enfoque de "IA soberana" y despliegue on-premise: al mantener el conocimiento en un almacén externo auditable y privado, permite actualizar hechos sin reentrenar y citar fuentes en cada respuesta.

La ficha se centra en el núcleo de razonamiento Darwin-35B; el pipeline ColdWeight completo es propietario y tiene patente en trámite, por lo que los resultados de mejora reportados no son reproducibles únicamente con los pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe_text) |
| Parametros totales | 34.660.610.688 (~34,66B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q2, Q3, Q4 (incluidos en el repo); imatrix |
| Idiomas soportados | Inglés, multilingüe (coreano evaluado); etiquetas de idioma: ko, en, multilingual |
| Licencia | Apache 2.0 (pesos del modelo); pipeline ColdWeight propietario |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 34,66B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token manteniendo una capacidad de representación amplia. La arquitectura se etiqueta como qwen3_5_moe_text, con una ventana de contexto de 262.144 tokens que permite inyectar grandes volúmenes de evidencia recuperada. Soporta modo de razonamiento con etiquetas think, orientado a tareas de razonamiento multi-paso.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo se presenta como núcleo de razonamiento medido sobre Darwin-36B-Opus, y la innovación principal no reside en el entrenamiento sino en el método ColdWeight: la separación entre conocimiento (almacén externo editable) y razonamiento (pesos del modelo), con recuperación en el idioma de la pregunta para evitar el desajuste translingüe. El pipeline interno de ColdWeight (construcción e indexación del almacén, selección e inyección de evidencia) es propietario y tiene patente en trámite.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con etiquetas think.
- Razonamiento aumentado por recuperación (RAG): extrae respuestas de evidencia suministrada en contexto, con mejora medida en QA de conocimiento y razonamiento multi-hop.
- Capacidades multilingües, con evaluación específica en coreano e inglés.
- Ventana de contexto de 262.144 tokens para inyectar múltiples pasajes de evidencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes autónomos: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Despliegue on-premise y orientación a IA soberana (datos que no salen del perímetro).

## Casos de uso

- Atención al cliente con base de conocimiento actualizable: el modelo responde consultas multi-turno apoyándose en un almacén externo de FAQs y documentación; actualizar una respuesta es editar el almacén, no reentrenar, y cada respuesta puede citar su fuente.
- QA sobre documentación interna corporativa: con 262K tokens de contexto, se inyectan pasajes relevantes de manuales y políticas, y el modelo razona sobre ellos sin que los datos privados se incorporen a los pesos.
- Asistencia legal o regulatoria: el conocimiento normativo cambia con frecuencia; ColdWeight permite mantener un almacén versionado y auditable, y el modelo cita la evidencia que sustenta cada afirmación, lo que facilita la revisión.
- Razonamiento multi-hop sobre fuentes: para preguntas que requieren combinar varios documentos (por ejemplo, análisis financiero o investigación), el modelo integra las oraciones de soporte suministradas y produce la respuesta combinada.
- Despliegue on-premise en entornos con soberanía de datos: con GGUF Q4 de 21,2 GB y ~41 tokens/s en una NVIDIA GB10 (DGX Spark), cabe en hardware compacto de borde o servidor local sin enviar datos a la nube.
- Sistemas de soporte a la decisión en coreano e inglés: la recuperación en el idioma de la pregunta evita el desajuste translingüe típico de la recuperación ingenua fuera del inglés, adecuado para organizaciones bilingües.
- Generación de respuestas auditables en entornos regulados: cada respuesta puede vincularse a su fuente en el almacén, lo que permite trazabilidad y eliminación de datos (derecho al olvido) sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | Sin ColdWeight | Con ColdWeight | Notas |
|---|---|---|---|
| MultiLoKo coreano (dev, n=250) | 17,2 | 80,6 (answer-contains, media de 2 ejecuciones) · 67,2 (exact match oficial) | Núcleo Darwin-35B |
| KorQuAD 1.0 dev (n=250) | 14,0 | 81,2 | Verificación independiente |
| MultiLoKo coreano (Qwen4-35B-A3B) | 21,6 | 84,4 | Portabilidad, mismo pipeline sin reajuste |
| KorQuAD (Qwen4-35B-A3B) | 21,6 | 78,8 | Portabilidad |
| HotpotQA (n=150) | 33,3 | 74,7 EM | Con oraciones de soporte gold suministradas |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: GGUF Q4 ~21,2 GB; Q3 y Q2 reducen el requisito proporcionalmente (no se especifican tamanos exactos en la información disponible).
- GPU recomendadas: NVIDIA GB10 (DGX Spark) validada con ~41 tokens/s en Q4; por tamano, también apta para A100, H100 y GPUs de 24 GB o más en cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2/Q3/Q4 en GPUs con 24 GB o más (por ejemplo, RTX 4090), aunque no se confirma oficialmente.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para GGUF, vLLM y TGI (no confirmados en la información disponible).
- Latencia y throughput: ~41 tokens/s en una sola NVIDIA GB10 (DGX Spark) con GGUF Q4.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Darwin-35B-ColdWeight | 34,66B | ~3B | 262.144 | Apache 2.0 | Núcleo de razonamiento con método ColdWeight |
| Darwin-36B-Opus | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Qwen4-35B-A3B | 35B (aprox.) | 3B (aprox.) | no disponible | no disponible | Usado como prueba de portabilidad del pipeline ColdWeight |

No se dispone de datos de rendimiento general comparables (MMLU, HumanEval) para establecer una comparativa completa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El pipeline ColdWeight (construcción del almacén, selección e inyección de evidencia) es propietario y tiene patente en trámite; los pesos publicados no reproducen por sí solos las mejoras reportadas.
- Los resultados de mejora dependen de que la evidencia suministrada contenga la respuesta en el idioma de la pregunta; volcar texto irrelevante no ayuda.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente cuando la evidencia recuperada es insuficiente o incorrecta.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas: evaluación centrada en coreano e inglés; el rendimiento en otras lenguas no está documentado.
- Licencia Apache 2.0 para los pesos, pero el uso del método ColdWeight puede estar sujeto a restricciones por patente.
- El rendimiento en benchmarks generales (razonamiento, código, matemáticas) no está publicado, lo que limita la evaluación para usos fuera de QA aumentada por recuperación.
- El modelo se presenta como núcleo de razonamiento; no se documentan capacidades de tool calling ni agentes, relevantes para producción.

## Enlaces

- Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Artículo: https://huggingface.co/blog/SeaWolf-AI/stop-baking-facts-into-weights-coldweight-takes-a
