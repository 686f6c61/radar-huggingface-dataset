# kaiwen-technologies/Kaiwen-Bilge-9B-base-GGUF

## Resumen

Kaiwen-Bilge-9B-base-GGUF es una distribución de cuantizaciones GGUF del modelo base Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (Turquía) y convertido por Kaiwen Technologies. Se trata de un modelo de lenguaje preentrenado de aproximadamente 9.000 millones de parámetros con arquitectura Qwen3, orientado a continuación de texto y no a conversación instruida. La release v0.2.0 incluye 25 variantes GGUF: 14 estándar y 11 con matrices de importancia específicas para turco (IMAT-TR), diseñadas para preservar mejor la calidad en ese idioma a bajas precisiones.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 9B en hardware modesto mediante llama.cpp, con métricas medidas de perplejidad y throughput en A100. La variante recomendada, IQ4_XS-IMAT-TR, reduce el peso un 72,34 % respecto a BF16 con un aumento de perplejidad de solo el 1,95 % en un conjunto de validación en turco, lo que la convierte en un punto de partida razonable para despliegues en entornos con memoria limitada. El contexto declarado en metadatos es de 40.960 tokens, aunque las pruebas de rendimiento se realizaron hasta 32.768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en metadatos; probado hasta 32.768 |
| Tipos de cuantizacion | 25 variantes GGUF: IQ2_XS, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_0, Q5_K_M, Q5_1, Q6_K, Q8_0; 11 con IMAT-TR |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (entrada de cuantización: BF16 GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente, Bilge-9B-base, emplea la arquitectura Qwen3 con aproximadamente 9.000 millones de parámetros. La distribución de Kaiwen Technologies no realiza entrenamiento ni ajuste instruccional: es una conversión independiente desde BF16 GGUF a 25 configuraciones cuantizadas mediante llama.cpp (commit `2ce91a907516f72be176f3bd9eb39a578b033060`), partiendo de la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo original.

La innovación técnica destacable de esta distribución son las variantes IMAT-TR, que aplican matrices de importancia calculadas sobre datos en turco para guiar la cuantización. Según las mediciones del autor, esto reduce el aumento de perplejidad frente a las variantes estándar equivalentes: por ejemplo, Q4_K_M-IMAT-TR registra un 1,91 % frente al 2,94 % de Q4_K_M, y Q3_K_M-IMAT-TR un 4,58 % frente al 7,43 % de Q3_K_M. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y continuación de secuencias en turco e inglés.
- Modelo base preentrenado: no está ajustado para instrucciones ni para formato de chat.
- Capacidad de razonamiento y conocimiento general heredada del modelo Qwen3 subyacente, sin datos específicos publicados.
- Soporte de tool calling y function calling: no disponible (modelo base sin ajuste instruccional).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües limitadas a turco e inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Evaluación de MMLU en subconjunto turco de 400 preguntas mediante probabilidad de token de respuesta, no mediante generación conversacional.

## Casos de uso

- Continuación de texto en turco para generación de contenido editorial: el modelo está preentrenado y puede completar artículos, descripciones o párrafos a partir de un prompt inicial, aprovechando las variantes IMAT-TR para mantener calidad en turco con cuantizaciones de 4-5 bits.
- Evaluación comparativa de cuantizaciones en investigación: las 25 variantes con métricas de perplejidad y throughput permiten estudiar el compromiso tamaño-calidad-velocidad en un modelo de 9B, útil para investigadores que calibran pipelines de cuantización.
- Despliegue en entornos con GPU de gama media: la variante IQ4_XS-IMAT-TR (4,656 GiB) o Q4_K_M-IMAT-TR (5,151 GiB) caben en GPUs consumer de 8-12 GB, permitiendo inferencia local con llama.cpp para prototipos y pruebas.
- Generación de texto en aplicaciones de bajo presupuesto de memoria: las variantes Q2_K-IMAT-TR (3,327 GiB) y IQ3_XXS-IMAT-TR (3,427 GiB) permiten ejecutar el modelo en equipos con 4-6 GB de VRAM, a costa de un aumento de perplejidad del 16,70 % y 12,06 % respectivamente.
- Base para ajuste fino posterior: al ser un modelo base, puede servir como punto de partida para fine-tuning en tareas específicas en turco, aunque el usuario deberá asumir el coste de entrenamiento y verificar la licencia.
- Benchmarking de infraestructura de inferencia: las mediciones de throughput en A100 80 GB (119,90 a 179,35 tok/s según cuantización) permiten validar configuraciones de llama.cpp y comparar rendimiento entre variantes.
- Investigación lingüística en turco: el modelo y sus variantes IMAT-TR pueden emplearse para estudiar el impacto de la cuantización en un idioma de recursos medios, con métricas de perplejidad sobre Wikipedia turca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona un experimento de MMLU en un subconjunto turco de 400 preguntas mediante probabilidad de token de respuesta, pero no se proporcionan los resultados numéricos.

Se dispone de métricas de perplejidad y throughput para las 25 cuantizaciones, medidas sobre 128 documentos de Wikipedia turca y en una A100 80 GB con llama.cpp:

| Cuantizacion | Tamano (GiB) | Aumento PPL vs BF16 | Throughput A100 (tok/s) |
|---|---:|---:|---:|
| IQ2_XS-IMAT-TR | 2,725 | 38,03 % | 146,63 |
| Q2_K_S-IMAT-TR | 3,121 | 22,59 % | 179,35 |
| Q2_K | 3,327 | 31,20 % | 167,84 |
| Q2_K-IMAT-TR | 3,327 | 16,70 % | 167,75 |
| IQ3_XXS-IMAT-TR | 3,427 | 12,06 % | 139,89 |
| Q3_K_S | 3,835 | 14,66 % | 148,83 |
| Q3_K_S-IMAT-TR | 3,835 | 11,77 % | 148,92 |
| IQ3_S-IMAT-TR | 3,854 | 5,11 % | 135,49 |
| Q3_K_M | 4,205 | 7,43 % | 144,29 |
| Q3_K_M-IMAT-TR | 4,205 | 4,58 % | 144,65 |
| Q3_K_L | 4,524 | 5,05 % | 142,44 |
| Q3_K_L-IMAT-TR | 4,524 | 3,93 % | 142,48 |
| IQ4_XS-IMAT-TR | 4,656 | 1,95 % | 171,17 |
| Q4_0 | 4,879 | 5,08 % | 162,91 |
| Q4_K_S | 4,909 | 3,96 % | 140,55 |
| Q4_K_S-IMAT-TR | 4,909 | 2,13 % | 140,55 |
| Q4_K_M | 5,151 | 2,94 % | 137,80 |
| Q4_K_M-IMAT-TR | 5,151 | 1,91 % | 137,52 |
| Q4_1 | 5,371 | 4,46 % | 171,53 |
| Q5_K_S | 5,862 | 1,57 % | 134,73 |
| Q5_0 | 5,862 | 1,84 % | 142,33 |
| Q5_K_M | 6,002 | 1,34 % | 132,80 |
| Q5_1 | 6,353 | 1,84 % | 149,93 |
| Q6_K | 6,906 | 1,09 % | 126,72 |
| Q8_0 | 8,943 | 0,17 % | 119,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización y del contexto. El tamaño del archivo no equivale al uso de VRAM en tiempo de ejecución; el autor no garantiza que quepa en GPUs consumer.
- GPU recomendadas: A100 80 GB para las mediciones publicadas; no se especifican otras GPU.
- Cabe en GPU consumer: no hay garantía declarada. Las variantes de 3-5 GiB podrían caber en GPUs de 8-12 GB, pero el autor no lo confirma.
- Opciones de despliegue: llama.cpp (comando `llama-completion` con `-ngl 999` para offload completo), compatible con endpoints.
- Latencia y throughput estimados: 119,90 a 179,35 tok/s en A100 80 GB según cuantización; IQ4_XS-IMAT-TR alcanza 171,17 tok/s con una aceleración de 2,03x frente a BF16.
- Contexto: ajustar `-c` a la memoria disponible; pruebas realizadas hasta 32.768 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. La model card no incluye comparaciones con alternativas de la misma categoría. Como referencia estructural, el modelo comparte arquitectura Qwen3 con la familia Qwen3, pero no se han publicado métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kaiwen-Bilge-9B-base-GGUF | ~9B | 40.960 (probado 32.768) | bilge-community-1.0 | GGUF en Hugging Face |
| Bilge-9B-base (original) | ~9B | 40.960 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Alternativas Qwen3 de 9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base preentrenado: no es un asistente conversacional; no responde instrucciones ni mantiene formato de chat sin ajuste adicional.
- Riesgo de alucinación: inherente a un modelo base sin RLHF ni verificación factual; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles; no se documentan sesgos específicos en la model card.
- Limitaciones de idioma: solo turco e inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: licencia bilge-community-1.0 (etiquetada como "other"); es necesario revisar el archivo LICENSE y NOTICE para uso comercial, que puede estar restringido.
- Distribución no oficial: conversión independiente de Kaiwen Technologies, no un release oficial de TÜBİTAK BİLGEM.
- Sin garantía de compatibilidad con GPU consumer: el autor declara explícitamente que no garantiza que quepa en GPUs consumer.
- Las métricas de perplejidad se midieron sobre 128 documentos de Wikipedia turca; no son representativas de todos los dominios.
- El experimento de MMLU usa probabilidad de token de respuesta, no generación conversacional, por lo que no es directamente comparable con benchmarks de chat.
- Contexto: aunque los metadatos indican 40.960 tokens, el rendimiento solo se probó hasta 32.768; no se garantiza calidad más allá de ese límite.
- El tamaño del archivo no equivale al uso de VRAM en tiempo de ejecución; es necesario calcular el overhead de contexto y KV cache.

## Enlaces

- Hugging Face: https://huggingface.co/kaiwen-technologies/Kaiwen-Bilge-9B-base-GGUF
- Modelo original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- README en turco: README.tr.md (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
- Informe técnico: docs/TECHNICAL_REPORT.md (en el repositorio)
