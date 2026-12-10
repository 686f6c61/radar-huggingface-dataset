# FINAL-Bench/Darwin-35B-ColdWeight

## Resumen

Darwin-35B-ColdWeight es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por FINAL-Bench (VIDraft) sobre el núcleo de razonamiento Darwin-36B-Opus. Cuenta con 34.660.610.688 parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, y una ventana de contexto de 262.144 tokens. Su propuesta diferencial no es el entrenamiento de conocimiento en los pesos, sino el método ColdWeight: el conocimiento factual reside en un almacén externo editable y se inyecta en tiempo de inferencia, de modo que el modelo dedica su capacidad a razonar en lugar de memorizar.

El modelo resuelve el problema de la rigidez del conocimiento parametrizado: actualizar un hecho exige reentrenar o afinar un modelo convencional, mientras que con ColdWeight basta con editar el almacén. Según la model card, esta aproximación eleva la precisión en QA de conocimiento en coreano de 17,2 a 80,6 (métrica answer-contains) en MultiLoKo Korean dev, y de 14,0 a 81,2 en KorQuAD 1.0, sin ningún tipo de entrenamiento. La misma tubería, sin reajuste, mejora también otro modelo (Qwen4-35B-A3B) en un margen similar, lo que respalda su portabilidad.

Es relevante ahora porque combina tres tendencias: arquitecturas MoE eficientes en cómputo, contextos ultralargos para recuperación aumentada y despliegue en infraestructura propia (on-prem) con licencia Apache-2.0 sobre los pesos. El repositorio incluye cuantizaciones GGUF Q2, Q3 y Q4, y la model card reporta unos 41 tokens/s en una única NVIDIA GB10 (DGX Spark) con Q4 GGUF de 21,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, familia qwen3_5_moe_text |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | Aproximadamente 3 B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q2, Q3, Q4 (incluidas en el repositorio); pesos safetensors en precisión original |
| Idiomas soportados | Ingles, multilingue; la model card reporta evaluaciones especificas en coreano |
| Licencia | Apache-2.0 (pesos del modelo); la tuberia ColdWeight es propietaria y tiene patente pendiente |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura mixture-of-experts etiquetada como qwen3_5_moe_text, con 34,66 B de parámetros totales y aproximadamente 3 B activos por token, lo que reduce el coste de cómputo por inferencia frente a un modelo denso del mismo tamaño. La ventana de contexto alcanza los 262.144 tokens, adecuada para inyectar grandes volúmenes de evidencia recuperada en una sola pasada. El modelo base declarado es FINAL-Bench/Darwin-36B-Opus, y este repositorio se presenta como una variante cuantizada del mismo (etiquetas base_model:quantized en Hugging Face).

La innovación central no es arquitectónica sino metodológica: ColdWeight separa conocimiento y razonamiento. Los hechos viven en un almacén externo editable, auditables y eliminables, y se suministran como evidencia en el momento de la inferencia. La model card indica explícitamente que no se requiere ningún entrenamiento para obtener las mejoras reportadas, y que lo determinante es que los pasajes suministrados contengan la respuesta en el idioma de la pregunta. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El repositorio incluye además ficheros de cuantización con técnica imatrix.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 262.144 tokens.
- Razonamiento explícito: el modelo incorpora modo de pensamiento (etiquetas think) y está etiquetado como reasoning y thinking.
- Recuperación aumentada de conocimiento: diseñado para responder a partir de evidencia externa suministrada en el prompt, con respuestas que pueden citar su fuente.
- Razonamiento multi-hop: la model card reporta mejoras sustanciales en HotpotQA cuando se aportan las frases de soporte.
- Capacidades multilingües, con evaluaciones específicas en coreano e inglés.
- Despliegue on-prem y orientado a soberanía de datos (etiquetas on-prem, sovereign-ai), pensado para que los datos privados no salgan del perímetro de la organización.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue mediante transformers y GGUF.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Atención al cliente sobre base de conocimiento propia: el modelo recibe los pasajes relevantes recuperados de un almacén corporativo y responde con contexto de hasta 262.144 tokens, de modo que actualizar una política o un precio es una edición del almacén, no un reentrenamiento.
- Asistencia documental en sectores regulados: en banca, seguros o sanidad, el conocimiento sensible permanece en el almacén interno y nunca se entrena en los pesos, lo que facilita auditoría y borrado de datos conforme a normativa.
- QA sobre normativa y legislación cambiante: al estar el conocimiento externalizado, se puede mantener el modelo al día sustituyendo los documentos fuente, sin esperar a una nueva versión del modelo.
- Despliegue en infraestructura propia con presupuesto de hardware ajustado: con cuantización Q4 GGUF (21,2 GB) y unos 41 tokens/s en una NVIDIA GB10, es viable en servidores de gama media sin depender de la nube.
- Razonamiento multi-hop sobre corpus internos: para preguntas que requieren combinar varias fuentes, el modelo aprovecha la evidencia de soporte suministrada, con mejoras reportadas de 33,3 a 74,7 EM en HotpotQA con frases doradas.
- Asistentes multilingües con foco en coreano e inglés: útil para organizaciones que operan en ambos idiomas y necesitan respuestas fundamentadas en documentación local.
- Sistemas de respuesta con trazabilidad: cada respuesta puede citar la fuente del almacén, lo que encaja en flujos de compliance y revisión humana.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al método ColdWeight aplicado sobre el núcleo Darwin-35B, no a benchmarks estándar del modelo aislado. Se presentan a continuación tal como aparecen en la información disponible.

| Evaluacion | Sin ColdWeight | Con ColdWeight | Notas |
|---|---|---|---|
| MultiLoKo Korean dev (n=250) | 17,2 | 80,6 (answer-contains, media de 2 ejecuciones) | 67,2 con el scorer oficial exact-match |
| KorQuAD 1.0 dev (n=250) | 14,0 | 81,2 | Verificación independiente |
| HotpotQA (n=150) | 33,3 EM | 74,7 EM | Con frases de soporte doradas |
| Qwen4-35B-A3B, MultiLoKo (portabilidad) | 21,6 | 84,4 | Misma tubería, sin reajuste |
| Qwen4-35B-A3B, KorQuAD (portabilidad) | 21,6 | 78,8 | Misma tubería, sin reajuste |

La model card menciona además una cifra GPQA Diamond de 88,89 asociada a la variante Darwin-35B-ZTC-ColdWeight, no a este repositorio concreto. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada: alrededor de 21,2 GB con cuantización Q4 GGUF; los pesos completos en safetensors requieren bastante más (el repositorio ocupa 120,2 GB, incluyendo todas las cuantizaciones).
- GPU recomendadas: NVIDIA GB10 (DGX Spark) reportada con unos 41 tokens/s en Q4; para pesos completos o contexto máximo se requieren GPUs de datacenter como A100 o H100.
- GPU de consumo: la cuantización Q4 (21,2 GB) encaja en tarjetas con 24 GB de VRAM, como la RTX 4090, aunque el contexto completo de 262.144 tokens exige más memoria para la caché KV.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama mediante los ficheros GGUF, y servidores compatibles con endpoints.
- Latencia y throughput: aproximadamente 41 tokens/s en una única NVIDIA GB10 con Q4 GGUF, según la model card; no se reportan cifras para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Darwin-35B-ColdWeight | 34,66 B | ~3 B | 262.144 | Apache-2.0 (pesos) | Método ColdWeight propietario; foco en conocimiento externo |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Usado en la model card como prueba de portabilidad de ColdWeight |
| Darwin-36B-Opus | no disponible | no disponible | no disponible | no disponible | Modelo base declarado de esta variante |

No se dispone en la información proporcionada de datos suficientes (parámetros, contexto, licencia y benchmarks) de modelos alternativos de la misma categoría para establecer una comparativa completa y rigurosa. Los datos de Qwen4-35B-A3B y Darwin-36B-Opus solo aparecen como referencias dentro de la model card.

## Limitaciones y advertencias

- El rendimiento reportado depende críticamente de la calidad de la evidencia suministrada: sin el almacén externo y la recuperación adecuada, el modelo parte de una precisión baja en conocimiento (17,2 en MultiLoKo coreano).
- La tubería ColdWeight es propietaria y tiene patente pendiente; la licencia Apache-2.0 cubre los pesos del modelo, pero no necesariamente el método ni las herramientas asociadas.
- No se detallan en la información disponible los datos de entrenamiento, la composición del corpus ni los procesos de alineación, lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente cuando la evidencia recuperada es incompleta o contradictoria.
- Las evaluaciones publicadas se centran en coreano e inglés; el soporte real de otros idiomas no está cuantificado.
- El contexto de 262.144 tokens exige memoria considerable para la caché KV, lo que puede limitar el despliegue en GPUs de consumo.
- Las cifras de GPQA Diamond 88,89 corresponden a otra variante (ZTC-ColdWeight) y no deben atribuirse a este repositorio.
- No se confirma soporte de tool calling ni de agentes multi-paso en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Variante ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET (GGUF único de 37,9 GB): https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Artículo sobre ColdWeight: https://huggingface.co/blog/SeaWolf-AI/stop-baking-facts-into-weights-coldweight-takes-a
