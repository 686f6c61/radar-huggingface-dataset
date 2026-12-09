# flintglass/Gemma-4-31B-PrismSQL

## Resumen

Flintglass Gemma-4-31B-PrismSQL es un ajuste fino especializado en text-to-SQL del modelo multimodal google/gemma-4-31b-it, desarrollado por el usuario flintglass. Su objetivo es traducir esquemas de bases de datos SQLite y preguntas en lenguaje natural a consultas SQL ejecutables, priorizando el SQL analítico complejo (joins múltiples, operaciones de conjuntos, funciones de ventana, CTEs y subconsultas correlacionadas). El modelo conserva la arquitectura y las capacidades del Gemma-4-31B-IT original, con 31.273.086.512 parámetros y pesos en safetensors BF16.

El ajuste se realizó mediante LoRA SFT de una época (r=32, alpha=64, lr=6e-5) sobre proyecciones densas de atención de texto, dejando intactos los codificadores de visión y audio, y se fusionó en safetensors BF16 limpios. El corpus de entrenamiento es 100% Apache-2.0 (flintglass/PrismSQL-Hard-Corpus más un split SQLite verificado en vivo, 15.686 ejemplos) sin solapamiento con las 1.717 consultas de test.

Es relevante para equipos que necesitan un generador SQL local, con licencia permisiva y sin dependencia de APIs externas, con un rendimiento reportado del 94,00% en el benchmark OOD PrismSQL-Hard y del 83,60% en SQLite-1000 original, superando a la base Gemma-4-31B-IT en +2,93 y +4,40 puntos respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Gemma 4; ajuste fino LoRA SFT fusionado |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M (18 GB) y Q5_K_M (21 GB) en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en flintglass/Gemma-4-31B-PrismSQL-GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it, un transformer multimodal de 31,27 mil millones de parámetros con entrada image-text-to-text. El ajuste se aplicó exclusivamente sobre las proyecciones densas de atención de texto mediante LoRA (r=32, alpha=64, learning rate 6e-5, una época, precisión BF16); los codificadores de visión y audio se preservaron intactos. Posteriormente los adaptadores se fusionaron en safetensors BF16 limpios, de modo que el modelo resultante es un checkpoint estándar cargable con transformers.

El entrenamiento usó 15.686 ejemplos del corpus flintglass/PrismSQL-Hard-Corpus y un split SQLite verificado en vivo, con cero solapamiento con las 1.717 consultas de evaluación. La model card indica que el pipeline de generación de las consultas de test de PrismSQL-Hard es el mismo generador sintético open-weight que el del split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente), lo que conviene tener en cuenta al interpretar el 94,00%. La evaluación se hizo con decodificación greedy (do_sample=False, enable_thinking=False) contra SQLite en memoria comparando multiconjuntos de resultados exactos.

## Capacidades

- Generación de SQL ejecutable para SQLite a partir de esquema DDL y pregunta en lenguaje natural.
- SQL analítico complejo: joins múltiples, UNION/INTERSECT/EXCEPT, funciones de ventana (OVER, PARTITION BY, RANK), CTEs multietapa, subconsultas correlacionadas y agregación con HAVING.
- Modo conversacional con plantilla de chat (apply_chat_template) y soporte de mensaje de sistema para fijar rol de ingeniero SQL.
- Control de modo thinking mediante el parámetro enable_thinking de la plantilla (desactivado en las evaluaciones reportadas).
- Conserva las capacidades multimodales del modelo base (image-text-to-text), aunque el ajuste se centró en texto.
- No se documenta soporte específico de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- Capacidad multilingüe limitada: la model card declara únicamente inglés.

## Casos de uso

- Asistente de analítica interna: dado el DDL de un data mart SQLite y una pregunta de negocio, el modelo devuelve la consulta lista para ejecutar; su 96,88% en joins múltiples lo hace adecuado para informes que cruzan varias tablas.
- Generación de SQL en herramientas de BI: integrar el modelo como backend de un editor de consultas que sugiere SQL a analistas, con validación posterior contra SQLite en memoria antes de mostrar el resultado.
- Automatización de informes periódicos: traducir preguntas recurrentes ("top 2 clientes por región en 2026 con ranking") a consultas con funciones de ventana, reduciendo el trabajo manual de escritura de SQL.
- Migración y auditoría de consultas: usar el modelo para reescribir consultas legacy en SQL analítico moderno (CTEs, window functions) y comparar resultados contra la versión original.
- Formación y onboarding de analistas: entorno local que explica, a partir de una pregunta, qué consulta SQL la resuelve, sin enviar esquemas ni datos a servicios externos gracias a la licencia Apache-2.0 y al despliegue local.
- Prototipado de pipelines de datos: generar consultas de agregación y set operations para validar rápidamente supuestos sobre un dataset antes de escribir el pipeline definitivo.
- Despliegue en entornos con requisitos de soberanía del dato: al ser Apache-2.0 y ejecutable con llama.cpp/GGUF (Q4_K_M de 18 GB), permite inferencia en infraestructura propia sin dependencia de proveedores.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluación con decodificación greedy contra SQLite en memoria (1.717 consultas, comparación exacta de multiconjuntos de resultados):

| Benchmark | Tareas | Gemma-4-31B-IT (base) | Gemma-4-31B-PrismSQL | Delta |
|---|---:|---:|---:|---:|
| SQLite-1000 original | 1.000 | 79,20% | 83,60% | +4,40 pts |
| OOD PrismSQL-Hard | 717 | 91,07% | 94,00% | +2,93 pts |
| Media macro 2 suites | 1.717 | 85,14% | 88,80% | +3,66 pts |

Desglose por categoría en PrismSQL-Hard:

| Categoría SQL | Base | PrismSQL | Delta |
|---|---:|---:|---:|
| Multiple joins | 94,37% | 96,88% | +2,51 pts |
| Set operations | 88,24% | 95,59% | +7,35 pts |
| Window functions | 88,52% | 94,26% | +5,74 pts |
| Multi-step CTEs | 92,50% | 94,17% | +1,67 pts |
| Correlated subqueries | 93,02% | 93,80% | +0,78 pts |
| Complex aggregation y HAVING | 87,29% | 88,98% | +1,69 pts |

Baselines de referencia citados en el leaderboard.json del autor sobre PrismSQL-Hard: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 62,6 GB de pesos, por lo que se necesitan GPUs de 80 GB (A100 80 GB, H100 80 GB) o sharding multi-GPU con device_map="auto".
- Cuantización GGUF: Q4_K_M de 18 GB y Q5_K_M de 21 GB, verificadas con llama-cli según el autor; permiten ejecución en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y en configuraciones con offload a CPU.
- Despliegue: transformers (AutoModelForImageTextToText), llama.cpp/llama-cli para GGUF, y presumiblemente vLLM/TGI para el checkpoint safetensors (no confirmado en la información disponible); Ollama no está documentado.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repo safetensors ocupa 62,6 GB; el repo GGUF requiere espacio adicional para las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PrismSQL-Hard | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Gemma-4-31B-PrismSQL | 31,27 B | no disponible | 94,00% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Gemma-4-31B-IT (base) | 31,27 B | no disponible | 91,07% (según tabla del autor) / 91,49% (baseline leaderboard) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | 91,91% | no disponible | no disponible |
| GPT-OSS-120B | 120 B (aprox.) | no disponible | 92,61% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 89,68% | no disponible | no disponible |

Dentro de la propia familia Flintglass, el autor reporta que PrismSQL supera a Gemma-4-26B-A4B-PrismSQL (91,77% Hard / 87,08% media), PrismSQL-27B-v2 (90,38% / 86,19%) y PrismSQL-35B-A3B-v2 (88,28% / 85,09%).

## Limitaciones y advertencias

- El benchmark PrismSQL-Hard comparte pipeline de generación sintética con el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente); el 94,00% puede sobreestimar el rendimiento en consultas reales de producción.
- El modelo solo declara inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Especializado en SQLite: no se documenta soporte para dialectos PostgreSQL, MySQL, BigQuery, Snowflake u otros, y el prompt de ejemplo fija explícitamente SQLite.
- Riesgo de alucinación de tablas, columnas o funciones SQL inexistentes; se recomienda validación sintáctica y ejecución contra un entorno de pruebas antes de usar las consultas en producción.
- No se documentan evaluaciones de sesgo, seguridad ni robustez frente a prompts adversariales.
- La longitud de contexto no está especificada, lo que limita la planificación para esquemas muy grandes.
- Aunque la licencia es Apache-2.0 y permite uso comercial sin restricciones, el modelo base Gemma-4-31B-IT debe verificarse por si impone términos adicionales de uso aceptable.
- El ajuste preserva los codificadores de visión y audio del base, pero no se ha evaluado su comportamiento tras el fine-tuning; no asumir calidad multimodal sin pruebas.
- Con 0 likes y 265 descargas, es un modelo de nicho con poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL-GGUF
- Gemma-4-31B-PrismGuard: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Gemma-4-31B-PrismVerify: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
- Gemma-4-31B-PrismExtract: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract
- Gemma-4-26B-A4B-PrismSQL: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL
- PrismSQL-27B-v2: https://huggingface.co/flintglass/PrismSQL-27B-v2
- PrismSQL-35B-A3B-v2: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- Dataset complementario citado: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
