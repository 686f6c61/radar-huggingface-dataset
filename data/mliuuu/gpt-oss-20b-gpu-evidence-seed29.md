# mliuuu/gpt-oss-20b-gpu-evidence-seed29

## Resumen

El modelo `mliuuu/gpt-oss-20b-gpu-evidence-seed29` es un adaptador LoRA de atención (rank 16, alpha 32) entrenado sobre el modelo base `openai/gpt-oss-20b` mediante PEFT. Lo desarrolla el equipo liderado por @howdymary en el marco de la competición "White Circle Halo Competition". Su propósito es muy concreto: anclar respuestas a evidencias documentales y abstenerse cuando la información proporcionada no permite responder, en el dominio de alquiler ficticio de GPUs.

El problema que aborda es el de la fidelidad a la evidencia y la abstención controlada: dado un conjunto de documentos de evidencia sobre proveedores, GPU/VRAM, región, contrato, unidad de facturación y elegibilidad temporal, el modelo debe responder citando fragmentos literales del material proporcionado o bien abstenerse. No es un modelo de predicción de precios de GPU ni un modelo generalista; es un adaptador de especialización sobre el que se mide una mejora de anclaje.

La relevancia de esta ficha es metodológica: el autor documenta de forma explícita que un parser basado solo en el mensaje final obtiene un 100% en la gramática estructurada de salida, por lo que estos adaptadores no demuestran superioridad frente a reglas ni que un LLM sea necesario. El paquete incluye las tres semillas de optimizador (17, 29 y 43), con resultados de éxito anclado en held-out de 469/480 (97,71%) para la semilla 29 frente a 374/480 (77,92%) del modelo base emparejado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de atención (rank 16, alpha 32) sobre transformer base `openai/gpt-oss-20b` |
| Parámetros totales | no disponible (adaptador LoRA; el base gpt-oss-20b es un MoE de 20B aproximados) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens de prompt + 2048 de generación (configuración de inferencia documentada) |
| Tipos de cuantización | no disponible (entrenamiento en BF16 nativo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-weights-with-halo-template (con THIRD_PARTY_NOTICES.md) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `openai/gpt-oss-20b` (revisión `6cee5e81ee83917806bbde320786a8fb61efebee`) con un LoRA de atención de rank 16 y alpha 32. La configuración de entrenamiento es: learning rate 0,0001, una época, batch 1, acumulación de gradientes 8 y 90 actualizaciones por semilla de optimizador. Se emplea BF16 nativo, atención eager, sinks congelados en vivo, sin packing, supervisión sobre el canal final de completación y prefill final Harmony. La semilla del dataset es fija (17); las semillas de optimizador y data-loader son 17, 29 y 43.

El dataset es sintético y consta de 160 preguntas/40 familias ficticias, con 480 presentaciones por informe. La tarea preserva proveedor, GPU/VRAM, región, contrato, unidad de facturación y elegibilidad temporal, y exige responder con citas suministradas o abstenerse. La inferencia es greedy, con 4096 tokens de prompt más 2048 generados, 120 segundos por petición, sin reparación de JSON ni truncado de fuente/oro. El peso del adaptador de la semilla 29 tiene SHA256 `2314056c8ca4f722b63b07f5f943fac7f4893f4aa30ebce36684aeee2191e7ee`.

## Capacidades

- Generación de texto estructurado en formato JSON con gramática final controlada.
- Anclaje a evidencia: responde citando fragmentos literales del material suministrado.
- Abstención controlada cuando la evidencia no permite responder (falsas abstenciones reducidas de 16/240 a cero en las tres semillas).
- Preservación de atributos estructurados: proveedor, GPU/VRAM, región, contrato, unidad de facturación y elegibilidad temporal.
- Razonamiento multi-paso sobre documentos de evidencia ficticios.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte multilingüe explícito.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Extracción estructurada con cita obligatoria: dado un expediente de proveedor de GPU, el modelo devuelve un JSON con los campos contractuales y la cita literal que respalda cada valor, lo que permite auditar cada afirmación contra el documento fuente.
- Sistemas de abstención en dominios regulados: en flujos donde responder sin evidencia es más costoso que no responder, el adaptador reduce las afirmaciones no soportadas de 50/480 a 9-12/480 según semilla, lo que lo hace adecuado como capa de contención.
- Validación de contratos de alquiler de cómputo: el modelo verifica que la región, la unidad de facturación y la elegibilidad temporal coincidan con la evidencia suministrada antes de emitir una respuesta.
- Generación de informes auditables: cada salida incluye las citas exactas del material de entrada, lo que facilita la revisión humana posterior y el cumplimiento normativo.
- Filtrado previo en pipelines RAG: el adaptador puede actuar como verificador de que la respuesta generada por otro componente está respaldada por los documentos recuperados, abstrayéndose cuando no lo está.
- Investigación sobre fidelidad y abstención: sirve como artefacto reproducible (tres semillas, hashes de pesos, intervalos bootstrap) para estudiar la varianza entre semillas de entrenamiento en tareas de grounding.
- Evaluación comparativa de parsers: el autor documenta que un parser basado solo en el mensaje final alcanza el 100%, por lo que el adaptador es útil como referencia para medir cuánto aporta el modelo frente a reglas deterministas.

## Benchmarks y rendimiento

| Semilla | Éxitos base | Éxitos SFT | Grounding balanceado SFT | Ganancia emparejada |
|---|---:|---:|---:|---:|
| 17 | 374/480 | 458/480 | 95,42% | +17,50 pp |
| 29 | 374/480 | 469/480 | 97,71% | +19,79 pp |
| 43 | 374/480 | 453/480 | 94,38% | +16,46 pp |

Media de checkpoints fijos: 77,92% antes de SFT y 95,83% después. Ganancia emparejada media: 17,92 pp; intervalo bootstrap del 95% (40 familias, 10.000 remuestreos, semilla 20261207): [11,46; 24,38] pp. Controles finales congelados: reglas 100%, abstención siempre 50%, respuesta al primer registro 17,5%, base nativo two-shot fijo 65,21%.

Transferencia (solo semilla 17): 172/240 (71,67%) antes de SFT y 194/240 (80,83%) después, en 20 familias ficticias nuevas y 20 formatos narrativos; intervalo emparejado secundario [-1,25; 19,17] pp, que incluye cero, por lo que la mejora de transferencia positiva no queda establecida. Trece respuestas entrenadas no fueron objetos JSON frente a cero en el lado base.

| Semilla | Tokens generados base/SFT | Segundos de evaluación base/SFT | Citas exactas base/SFT |
|---|---:|---:|---:|
| 17 | 23.092 / 49.952 | 575,025 / 1.721,508 | 100,00% / 99,38% |
| 29 | 23.092 / 50.058 | 502,281 / 1.444,214 | 100,00% / 100,00% |
| 43 | 23.092 / 49.947 | 540,658 / 1.646,783 | 100,00% / 99,38% |

Las afirmaciones no soportadas bajaron de 50/480 a 9/480, 10/480 y 12/480. El diagnóstico general de 24 tareas pasó de 20 correctas a 21, 22 y 23, sin certificar preservación amplia de capacidades.

## Requisitos de hardware

- Entrenamiento: una GPU H200 por trabajo emparejado (documentado por el autor).
- Inferencia: no se especifica VRAM mínima para el adaptador; el modelo base `openai/gpt-oss-20b` es un MoE de aproximadamente 20B parámetros, por lo que la VRAM depende de la cuantización elegida para el base.
- GPU recomendadas: no disponible en la información proporcionada; el adaptador se ha validado en H200.
- Compatibilidad con GPU de consumo: no disponible; depende del base y de su cuantización.
- Despliegue: PEFT (librería declarada); el adaptador se aplica sobre el base en ruta nativa no fusionada según las mediciones del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la configuración del estudio, 1.444,214 segundos para 480 presentaciones con la semilla 29 (aproximadamente 3,0 s por petición) y 50.058 tokens generados en total; la ruta base consumió 502,281 segundos y 23.092 tokens. Los tiempos incluyen la ruta nativa del adaptador sin fusionar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-gpu-evidence-seed29 (este) | LoRA sobre base de ~20B | 4096 + 2048 | 469/480 (97,71%) | apache-2.0-weights-with-halo-template | Hugging Face |
| gpt-oss-20b base emparejado | ~20B | 4096 + 2048 | 374/480 (77,92%) | según base | Hugging Face |
| gpt-oss-20b + two-shot nativo fijo | ~20B | 4096 + 2048 | 65,21% | según base | Hugging Face |
| Parser basado solo en el mensaje final | no aplica | no aplica | 100% en la gramática final | no aplica | reproducible por reglas |

La comparación con modelos de la misma categoría (adaptadores de grounding) no está disponible en la información proporcionada. El propio autor advierte que el parser de reglas iguala o supera el resultado del adaptador en la gramática estructurada, por lo que la comparativa relevante es frente a controles deterministas, no frente a otros LLM.

## Limitaciones y advertencias

- El autor declara explícitamente que un parser basado solo en el mensaje final obtiene el 100% en la gramática estructurada, por lo que estos adaptadores no demuestran superioridad frente a reglas ni que un LLM sea necesario.
- No es un modelo de predicción de precios de GPU; el benchmark no contiene cuerpos reales de X/news ni etiquetas históricas de precios de mercado.
- El intervalo de transferencia secundario [-1,25; 19,17] pp incluye cero: la mejora de transferencia positiva no queda establecida.
- Trece respuestas entrenadas no fueron objetos JSON en el conjunto de transferencia, frente a cero en el base.
- La exactitud de citas suministradas disminuyó en las semillas 17 y 43 (99,38% frente a 100%).
- El diagnóstico general de 24 tareas no certifica preservación amplia de capacidades.
- Los intervalos excluyen incertidumbre de semilla de entrenamiento y de dominio natural.
- El diagnóstico de parser sin cambios cubrió 0/240 prompts; no se evaluaron parsers más fuertes ni límites universales de abstención.
- No se documentan sesgos conocidos, riesgo de alucinación fuera del dominio ni restricciones comerciales específicas más allá de la licencia `apache-2.0-weights-with-halo-template` y el archivo THIRD_PARTY_NOTICES.md.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo con adopción verificada.

## Enlaces

- Hugging Face: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed29
- Avisos de terceros: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed29/blob/main/THIRD_PARTY_NOTICES.md
- Semilla 17: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed17
- Semilla 43: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed43
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
