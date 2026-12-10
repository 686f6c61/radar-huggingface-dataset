# axsapronov/FRIDA-Embeddings-V2-2B-Legal

## Resumen

FRIDA-Embeddings-V2-2B-Legal es un modelo de embeddings de texto especializado en legislación y jurisprudencia rusa, desarrollado por el usuario axsapronov como un fine-tune LoRA de ai-forever/FRIDA-Embeddings-V2-2B. Su propósito es servir como primera etapa de recuperación (retrieval) en sistemas RAG jurídicos sobre el corpus legal de la Federación Rusa, incluyendo actos del Tribunal Supremo y normativa federal. El modelo conserva el backbone Qwen3.5-2B de la base y aplica un adaptador LoRA (r=32) sobre la rama densa, mejorando la representación vectorial para el dominio legal sin degradar el rendimiento general en ruso.

El modelo tiene 2.213.241.664 parámetros totales (aproximadamente 2,2 mil millones) y genera embeddings densos de 2048 dimensiones con truncamiento Matryoshka a 1024 y 512 dimensiones. Se entrenó sobre unos 50.000 pares consulta-documento extraídos de 2,1 millones de fragmentos de datos legales rusos abiertos, con una longitud de contexto de 1024 tokens durante el entrenamiento y validación.

Su relevancia actual radica en que cubre un nicho poco atendido: la recuperación semántica en ruso jurídico, donde los modelos multilingües genéricos como bge-m3 rinden notablemente peor. El autor declara mejoras de +11,8 puntos de Recall@5 frente a bge-m3 y +1,9 frente a la FRIDA base en el conjunto plenum, manteniendo e incluso superando ligeramente el rendimiento general en MIRACL-ru. La licencia MIT facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5-2B) con pooling de último token; rama densa fine-tuneada mediante LoRA, rama token/multivector heredada congelada |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento y validación; la base soporta 4096 por defecto y hasta 32768 de forma extensible |
| Tipos de cuantizacion | BF16 (repo principal), AWQ W4A16 para vLLM (1,73 GB), GGUF para llama.cpp (1,9 GB) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 4,2 GB); variantes AWQ y GGUF en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-2B de la familia FRIDA-Embeddings-V2-2B de ai-forever. La arquitectura es un transformer denso que produce representaciones mediante pooling de último token (last-token pooling) para la rama densa, con dimensión nativa de 2048 y truncamiento Matryoshka a 1024 y 512 dimensiones. La base incorpora además una rama token/multivector (128 dimensiones con MRL a 64 y 32) para late interaction y reranking MaxSim, que en este fine-tune se mantiene congelada y sin cambios.

El entrenamiento consistió en un ajuste LoRA con rango r=32 aplicado sobre la rama densa, incluyendo los embeddings de tokens (embed_tokens). Se utilizaron aproximadamente 50.000 pares consulta-documento construidos a partir de 2,1 millones de fragmentos de datasets legales rusos abiertos: RusLawOD, actos del pleno del Tribunal Supremo ruso, resoluciones de tribunales federales y un benchmark de contradicciones legales. La longitud de contexto durante entrenamiento y validación fue de 1024 tokens. No se documentan en la información disponible detalles sobre uso de RLHF, DPO ni composición exacta de la mezcla de datos más allá de las fuentes citadas.

## Capacidades

- Generación de embeddings densos de texto para búsqueda semántica y recuperación de información.
- Representaciones con truncamiento Matryoshka (2048, 1024 y 512 dimensiones) para ajustar coste y precisión.
- Rama token/multivector heredada para late interaction y reranking MaxSim (no reevaluada en este fine-tune).
- Especialización en dominio legal ruso: normativa federal, actos del Tribunal Supremo y jurisprudencia.
- Soporte bilingüe ruso-inglés, con foco principal en ruso.
- Compatibilidad con sentence-transformers, vLLM (variante AWQ), llama.cpp (variante GGUF) y SGLang según la base.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; se integra como componente de recuperación en pipelines RAG.

## Casos de uso

- Asistente jurídico RAG en producción: el modelo ya se emplea en el asistente «Усидчивый Юрист» (LawIQ) para recuperar fragmentos de legislación rusa y práctica del Tribunal Supremo, con verificación de fuentes. Su especialización en el dominio permite mejorar la precisión de la primera etapa de recuperación.
- Búsqueda semántica sobre corpus normativo: indexar artículos, enmiendas y resoluciones en una base vectorial y recuperar los pasajes más relevantes para una consulta en lenguaje natural, gracias a los embeddings densos de 2048 dimensiones con truncamiento a 1024.
- Reranking de resultados legales: usar la rama token/multivector heredada para una segunda etapa de late interaction (MaxSim) sobre los candidatos recuperados por la rama densa, aprovechando la arquitectura de dos etapas de la base.
- Detección de contradicciones normativas: el modelo se entrenó con un benchmark de contradicciones legales rusas, lo que lo hace adecuado para comparar pasajes y señalar incompatibilidades entre normas.
- Clasificación y agrupación de documentos jurídicos: generar embeddings de sentencias, actos administrativos o contratos para clustering, deduplicación o etiquetado temático en despachos y departamentos legales.
- Sistemas de preguntas y respuestas sobre jurisprudencia: combinar el retrieval con un LLM generativo para responder consultas sobre precedentes del Tribunal Supremo, usando el modelo como capa de recuperación de contexto.
- Búsqueda multilingüe ruso-inglés en documentación legal: aunque el foco es el ruso, el soporte de inglés permite consultas cruzadas en entornos bilingües.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente). Tarea de retrieval:

| Conjunto | Recall@5 | nDCG@10 |
|---|---|---|
| plenum | 42,1 | 35,5 |
| parlorsky | 1,2 | 79,3 |
| MIRACL-ru | 6,1 | 12,4 |
| norm-precision | 68,6 | 59,3 |
| RusLawOD | 51,8 | 65,1 |

Según la model card, en plenum el modelo alcanza 42,1 de Recall@5, lo que supone +11,8 respecto al baseline de producción bge-m3 y +1,9 respecto a la FRIDA base out-of-box. En MIRACL-ru el nDCG@10 es 12,4, ligeramente superior al 11,2 de la base. El autor indica que se superaron las cinco puertas de aceptación de la especificación del proyecto. No se han publicado en la información disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,5-5 GB (pesos de 4,2 GB más overhead de activaciones y contexto).
- Variante AWQ W4A16: aproximadamente 1,73 GB de pesos, apta para vLLM con cuantización de 4 bits.
- Variante GGUF: aproximadamente 1,9 GB, ejecutable en CPU o GPU con llama.cpp.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM en BF16 y en 4 GB o menos con las variantes cuantizadas.
- Opciones de despliegue: sentence-transformers, vLLM (variante AWQ), llama.cpp (variante GGUF), SGLang y Text Embeddings Inference según la base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-Legal (este) | 2,2 B | 1024 (entrenamiento); base hasta 4096/32768 | Legal ruso | MIT | Hugging Face (BF16, AWQ, GGUF) |
| ai-forever/FRIDA-Embeddings-V2-2B (base) | 2,2 B | 4096 por defecto, hasta 32768 | General ruso/inglés | MIT | Hugging Face |
| bge-m3 | No disponible | 8192 | Multilingüe general | MIT | Hugging Face |
| Modelos de embeddings legales rusos especializados | No disponible | No disponible | Legal ruso | No disponible | No disponible |

La comparación con bge-m3 se basa en la afirmación del autor de una mejora de +11,8 puntos de Recall@5 en plenum; no se dispone de una evaluación independiente que confirme esa cifra. Frente a la FRIDA base, la mejora declarada es de +1,9 en Recall@5 en plenum con un ligero incremento en MIRACL-ru.

## Limitaciones y advertencias

- El fine-tune se entrenó y validó con contexto de 1024 tokens; los contextos más largos que soporta la base no se han validado en esta variante.
- Solo se evaluó la configuración densa; el rendimiento de late interaction y multivector no se reevaluó y se asume igual al de la base.
- El conjunto parlorsky muestra un Recall@5 muy bajo (1,2) pese a un nDCG@10 alto (79,3), lo que sugiere un comportamiento anómalo o una métrica poco representativa en ese conjunto; conviene interpretarlo con cautela.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Es un modelo de embeddings, no generativo: no responde preguntas por sí mismo y requiere un LLM generativo en el pipeline RAG.
- El dominio es específicamente el derecho ruso; su rendimiento fuera de ese ámbito puede degradarse notablemente.
- Riesgo de sesgos y alucinaciones inherente a los datos de entrenamiento legales, que pueden reflejar interpretaciones o sesgos del corpus fuente.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados (RusLawOD, resoluciones judiciales, etc.) antes de un despliegue comercial.
- No se dispone de información sobre latencia, throughput ni evaluación de robustez ante consultas adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal
- Variante AWQ W4A16 (vLLM): https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ
- Variante GGUF (llama.cpp): https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF
- Modelo base: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- Asistente jurídico LawIQ: https://lawiq.ru/
- Dataset RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
- Dataset de tribunales federales rusos: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset de actos del pleno del Tribunal Supremo ruso: https://huggingface.co/datasets/Alexey5676/russian-supreme-court-plenum-acts
- Dataset de contradicciones legales rusas: https://huggingface.co/datasets/letitbE/russian-legal-contradiction-benchmark
- Documentación de sentence-transformers: https://www.sbert.net/
