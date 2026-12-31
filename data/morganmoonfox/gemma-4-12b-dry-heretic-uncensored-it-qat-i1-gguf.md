# MorganMoonfox/Gemma-4-12B-Dry-Heretic-Uncensored-IT-QAT-i1-GGUF

## Resumen

Gemma-4-12B-Dry-Heretic-Uncensored-IT-QAT-i1-GGUF es una cuantización GGUF Q4_0 derivada de google/gemma-4-12B-it, publicada por MorganMoonfox. El modelo parte de la versión QAT Q4_0 sin cuantizar de Gemma 4 12B IT, sobre la que se han aplicado dos modificaciones: la ablación de seguridad "Heretic V3" de OS-Software (que elimina los rechazos del modelo original) y un merge del LoRA "Desiccated" de UnstableLlama (orientado a suprimir la positividad performativa y la adulación). El resultado es un único GGUF fusionado, sin necesidad de adaptador externo.

La ficha corresponde a un modelo de propósito experimental: reduce la alineación de seguridad del modelo base y aplana el rango emocional de las respuestas. Se distribuye bajo licencia Apache 2.0 y con pipeline any-to-any, lo que sugiere que hereda las capacidades multimodales del Gemma 4 12B base, aunque la model card no detalla qué modalidades concretas están activas tras la cuantización.

Es relevante ahora porque combina dos técnicas de modificación de comportamiento (abliteración y ablación de sycophancy) sobre un modelo ya cuantizado con QAT e imatrix, ofreciendo un artefacto listo para usar en local sin pasos de fusión adicionales. No obstante, su uso está explícitamente restringido por el autor a investigación, experimentación y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified); detalles internos no disponibles |
| Parametros totales | 12B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF, con imatrix i1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (license_link: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 12B IT base (pipeline any-to-any, tag gemma4_unified), un transformer de 12 000 millones de parámetros. Sobre esa base se aplica una cadena de modificaciones: primero la versión QAT Q4_0 sin cuantizar de google/gemma-4-12B-it, después la ablación Heretic V3 de OS-Software (que según el autor elimina los rechazos y reporta un KLD de 0,0032), y finalmente el merge del LoRA Desiccated de UnstableLlama (rango 128, aplicado en down_proj y o_proj) a escala 1,0 y 0,75 mediante llama-export-lora. Posteriormente se recuantiza a Q4_0 utilizando la imatrix original.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es la combinación de QAT (quantization-aware training) con imatrix y la fusión de un LoRA de ablación de sycophancy directamente en los pesos, lo que permite distribuir un único GGUF sin adaptador externo. El autor indica además que el asistente MTP funciona.

## Capacidades

- Generación de texto conversacional multi-turno (tag conversational).
- Capacidades multimodales any-to-any heredadas del modelo base, aunque no se detalla qué modalidades concretas permanecen activas tras la cuantización.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking): no disponible.
- Comportamiento "uncensored": reducción sustancial de la alineación de seguridad, con menor probabilidad de rechazar peticiones.
- Supresión de la positividad performativa y la adulación (efecto del LoRA Desiccated), con respuestas más secas y orientadas a estado.

## Casos de uso

- Investigación de seguridad y red-teaming: el modelo permite estudiar cómo se comporta un sistema con alineación reducida, útil para identificar vectores de ataque y diseñar salvaguardas antes de desplegar modelos en producción.
- Estudios de alineación: comparar el comportamiento del Gemma 4 base con esta variante ablacionada permite medir el impacto de la ablación Heretic y del LoRA Desiccated sobre rechazos, tono y coherencia.
- Role-play experimental: el autor lo orienta a "intense sweaty role-play", aprovechando la ausencia de rechazos y el tono seco para personajes fríos o lógicos.
- Evaluación de técnicas de fusión de LoRA: sirve como caso práctico de cómo integrar un LoRA de ablación de sycophancy en un GGUF Q4_0 con imatrix sin adaptador externo.
- Pruebas de cuantización QAT + imatrix: permite validar la calidad de la recuantización Q4_0 frente a la versión sin cuantizar del mismo linaje.
- Experimentación con asistentes secos y orientados a estado: para tareas donde se prefiere un tono sobrio y sin adulación (por ejemplo, generación de informes técnicos internos), la variante 0,75 ofrece un equilibrio entre expresividad y sequedad.
- No se recomienda su uso en servicios públicos o de cara al usuario final, según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico aportado por el autor es un KLD de 0,0032 para la ablación Heretic V3 de OS-Software, que no constituye un benchmark comparativo estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 14,2 GB, lo que da una referencia del tamaño de los pesos; la VRAM necesaria depende de la cuantización concreta descargada y del contexto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el formato GGUF Q4_0 sugiere que puede ejecutarse en GPUs de consumo con suficiente VRAM, pero no se especifica cuáles.
- Opciones de despliegue: llama.cpp (formato GGUF), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio; el tag endpoints_compatible indica compatibilidad con endpoints. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Dry-Heretic-Uncensored-IT-QAT-i1-GGUF (este) | 12B (no verificado) | no disponible | no disponible (KLD 0,0032 en la ablación Heretic) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3 | 12B | no disponible | no disponible | no disponible | Hugging Face |
| UnstableLlama/gemma-4-12B-it-desiccated-LoRA | LoRA sobre 12B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos del mismo linaje citados en la model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo ha sufrido una reducción sustancial de su alineación de seguridad, por lo que es más propenso a generar contenido dañino, inexacto, sesgado u ofensivo que el modelo base.
- Riesgo de alucinación: no se han publicado métricas específicas; el autor advierte de que todas las salidas deben tratarse como no confiables y verificarse de forma independiente.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: se distribuye bajo Apache 2.0, pero el autor restringe explícitamente el uso a investigación, experimentación y red-teaming, y pide evitar su despliegue en servicios públicos o de cara al usuario final.
- El LoRA Desiccated aplana el rango emocional y el humor, y produce respuestas secas y orientadas a estado, especialmente a escala 1,0; la variante 0,75 conserva un equilibrio mayor.
- El autor no ofrece garantías de ningún tipo y declina responsabilidad por daños derivados del uso.
- El modelo no debe usarse como fuente de verdad sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/MorganMoonfox/Gemma-4-12B-Dry-Heretic-Uncensored-IT-QAT-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo base QAT Q4_0 sin cuantizar: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Heretic V3 (OS-Software): https://huggingface.co/OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3
- Build QAT + imatrix (Mradermacher): https://huggingface.co/mradermacher/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3-i1-GGUF
- LoRA Desiccated (UnstableLlama): https://huggingface.co/UnstableLlama/gemma-4-12B-it-desiccated-LoRA
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
