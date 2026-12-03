# Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake

## Resumen

Inkling-2-Mini-FITQ-2.89bpw-Morrowmake es una cuantización del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario Morrowmake. No se trata de un modelo entrenado desde cero, sino de una compresión agresiva del checkpoint original (20,19 GB) hasta 10,10 GB mediante el formato propietario FITQ, que combina precisión mixta con codificación trellis y decodifica directamente a INT8 para aprovechar los tensor cores sin tablas de búsqueda. El objetivo declarado es que el modelo quepa en GPUs de 24 GB como la RTX 3090, dejando margen para el drafter de decodificación especulativa y el contexto.

El modelo subyacente es un transformer con arquitectura MoE (mezcla de expertos) que incorpora visión (pipeline image-text-to-text) y 128 expertos enrutados por capa. El checkpoint cuantizado mantiene atención, cabeza de salida, embeddings y pesos 2D del codificador visual en 6-8 bits, mientras que los expertos enrutados se asignan entre 2 y 4 bits por experto según su sensibilidad medida. Las normas, routers, controladores y pesos 1D se conservan exactos.

La relevancia de esta ficha radica en que demuestra que una cuantización extrema (2,89 bits por peso de media) puede preservar el rendimiento en tareas de código y tool calling de forma estadísticamente indistinguible del original, a costa de una degradación medible en razonamiento científico de alta dificultad. Es un caso práctico de cómo ajustar el presupuesto de bits por componente en lugar de aplicar una cuantización uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (image-text-to-text); 128 expertos enrutados por capa |
| Parametros totales | no disponible (el checkpoint cuantizado ocupa 10,10 GB; el original 20,19 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalúa GPQA a 64K, lo que sugiere soporte de al menos 64K) |
| Tipos de cuantizacion | FITQ 2,89 bpw promedio (3,06 bpw total del archivo); expertos 2-4 bpw, atención 6-8 bpw, lm_head 8 bpw, embeddings y visión 2D int8row, normas/routers/controladores fp16/bf16/fp32 exactos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (archivo único de 10.095.636.672 bytes), decodificación nativa a INT8 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que integra un codificador visual, lo que lo habilita para tareas image-text-to-text. La cuantización conserva la estructura completa del modelo original: los 128 expertos enrutados por capa se empaquetan en formato trellis FITQ con anchos de 2 a 4 bits asignados individualmente según la sensibilidad medida de cada experto, mientras que las proyecciones de atención se mantienen a 6-8 bits y la cabeza de salida a 8 bits. Los pesos 1D (normas, routers, controladores, residuales de atención) permanecen sin cuantizar en fp16/bf16/fp32.

El proceso de cuantización utilizó calibración secuencial de Hessianos por capa sobre un corpus que incluía respuestas del propio modelo original en dominios de código, matemáticas, chat, uso de herramientas y razonamiento. No se realizó fine-tuning posterior: solo cuantización, sin ajuste de pesos, escalas ni normas. El checkpoint omite los pesos MTP (multi-token prediction) integrados y se debe emparejar con el drafter independiente DFlash2 (500,4 MB) para decodificación especulativa. La integridad de tokenizer, plantilla de chat, configuraciones y LICENSE se verifica en carga mediante `meta.source_files`.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento matemático y resolución de problemas, con rendimiento medido en GPQA Diamond y MBPP+.
- Generación y comprensión de código, con Pass@1 del 76,44% en MBPP+.
- Tool calling y function calling, validado con BFCL v3 (77,76% Live AST, sin truncamientos).
- Razonamiento agéntico multi-paso y uso de herramientas en flujos de agente.
- Modos de esfuerzo de razonamiento configurables (de `off` a `high`), según el desglose de evaluación por dominio.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa mediante drafter DFlash2 externo.

## Casos de uso

- Generación de código en producción: el modelo mantiene un 76,44% de Pass@1 en MBPP+ (incluso +1,23 pp sobre el original), por lo que puede integrarse en pipelines de CI/CD para autocompletado, generación de tests o revisión de parches sin degradación apreciable respecto al checkpoint completo.
- Agentes con tool calling: con 77,76% en BFCL v3 y cero truncamientos en 1.695 ítems, es adecuado para orquestadores de agentes que encadenan llamadas a APIs y funciones con validación AST en vivo.
- Asistente de razonamiento científico de alta dificultad: aunque GPQA Diamond baja a 81,94% en avg@4, el pass@4 se mantiene en 90,91%, lo que lo hace viable para exploración de hipótesis donde se pueden muestrear varias respuestas y filtrar.
- Despliegue en estación de trabajo con GPU de 24 GB: al ocupar 10,10 GB, deja aproximadamente 11,1 GiB de VRAM libre tras pesos y drafter en una RTX 3090, suficiente para contexto largo y lotes pequeños en inferencia local.
- Procesamiento de documentos con estructura: el desglose externo muestra 97,84% de top-1 en datos estructurados y 97,79% en código, útil para extracción y transformación de tablas, JSON y registros.
- Chat multi-turno con contexto extendido: la evaluación a 64K en GPQA sugiere manejo de ventanas largas, adecuado para atención al cliente o asistentes que arrastran historial extenso.
- Prototipado e investigación en cuantización: el checkpoint sirve como referencia reproducible (SHA-256 publicado y decodificador C99 de referencia) para estudiar el impacto de la asignación de bits por experto.

## Benchmarks y rendimiento

| Métrica | Original (20,19 GB) | FITQ 4,70 bpw (15,90 GB) | FITQ 2,89 bpw (10,10 GB) |
|---|---:|---:|---:|
| MBPP+ (730 ítems, Pass@1) | 75,21% | 75,75% | 76,44% (558/730) |
| BFCL v3 (1.695 ítems, Live AST) | 77,99% | 78,05% | 77,76% (0 truncamientos) |
| GPQA Diamond 64K (792 respuestas, avg@4 / pass@4) | 86,49% / 92,42% | 84,34% / 90,40% | 81,94% / 90,91% |
| KL propia-respuesta (6 dominios, 1,35M tok) | 0,0000 | 0,004978 | 0,026266 |
| Top-1 propia-respuesta | 100,0% | 97,56% | 94,27% |
| Flips de alta confianza propia-respuesta (p ≥ 0,90) | 0 | 0,00096% (7/727.217) | 0,0217% (158/727.217) |
| KL externa (240 docs, 1,03M tok) | 0,0000 | 0,004213 | 0,024266 |
| Top-1 externa | 100,0% | 98,40% | 96,10% |
| Flips de alta confianza externa (p ≥ 0,90) | 0 | 0,0038% (27/716.348) | 0,0498% (357/716.348) |

Desglose por dominio (propia-respuesta, 1,35M tokens):

| Dominio | Tokens | KL vs original | Top-1 | Flips p ≥ 0,90 |
|---|---:|---:|---:|---:|
| Math | 200.769 | 0,016963 | 96,35% | 50/136.130 |
| Coding | 422.568 | 0,023330 | 94,66% | 30/233.191 |
| Mixed | 284.453 | 0,024655 | 94,39% | 23/149.712 |
| Agentic / tool use | 102.991 | 0,025677 | 94,30% | 5/55.086 |
| Reasoning effort (off-high) | 187.135 | 0,033221 | 93,48% | 28/101.061 |
| Chat | 156.308 | 0,041149 | 91,23% | 22/52.037 |
| **Todos** | **1.354.224** | **0,026266** | **94,27%** | **158/727.217** |

Desglose externo (240 documentos, 40 por categoría, 1,03M tokens):

| Categoría | KL vs original | Top-1 |
|---|---:|---:|
| Code | 0,013369 | 97,79% |
| Structured Data | 0,017874 | 97,84% |
| Tool & Agent | 0,024921 | 96,xx% (dato truncado en la model card) |

En GPQA Diamond 64K, el avg@4 cae 2,40 pp frente a 4,70 bpw (IC 95% [−4,67, +0,00]) y 4,55 pp frente al original (IC 95% [−7,20, −2,15]). El pass@4 se desglosa en Physics 93,90%, Chemistry 73,92% y Biology 67,11%, con 41/792 truncamientos por longitud.

## Requisitos de hardware

- VRAM estimada: 10,10 GB para los pesos cuantizados; añadir 500,4 MB del drafter DFlash2 y el espacio de caché KV para el contexto.
- GPU de 24 GB: RTX 3090 es el objetivo declarado; tras pesos y drafter quedan aproximadamente 11,1 GiB libres.
- GPU de 64 GB: existe la variante 4,70 bpw (15,90 GB) pensada para CMP 170HX.
- GPU de centro de datos: A100 y H100 pueden ejecutar el modelo con holgura y lotes mayores, aunque la model card no publica cifras de throughput.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y en cualquier GPU con al menos 12-16 GB si se reduce el contexto; no se detalla el comportamiento en 16 GB.
- Opciones de despliegue: el formato `.fitq` requiere el decodificador de referencia C99 (github.com/Morrowmake/fitq); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MBPP+ Pass@1 | BFCL v3 | GPQA Diamond avg@4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini original | no disponible | ≥64K (evaluado) | 75,21% | 77,99% | 86,49% | Apache 2.0 | Hugging Face (20,19 GB) |
| Inkling-2-Mini FITQ 4,70 bpw | no disponible | ≥64K (evaluado) | 75,75% | 78,05% | 84,34% | Apache 2.0 | Hugging Face (15,90 GB) |
| Inkling-2-Mini FITQ 2,89 bpw (este) | no disponible | ≥64K (evaluado) | 76,44% | 77,76% | 81,94% | Apache 2.0 | Hugging Face (10,10 GB) |

No se dispone de datos de modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible en razonamiento científico: GPQA Diamond avg@4 cae 4,55 pp frente al original, con IC 95% que excluye el cero; no usar como referencia en tareas de física, química o biología de alta dificultad sin validación.
- Mayor tasa de flips de alta confianza que las variantes de más bits: 0,0217% en propia-respuesta y 0,0498% en corpus externo, frente a 0% del original; relevante en aplicaciones donde un cambio de token con probabilidad alta es costoso.
- El dominio de chat es el más degradado (top-1 91,23%, KL 0,041149), por lo que la fidelidad conversacional es menor que en código o matemáticas.
- Riesgo de alucinación inherente al modelo base; la cuantización no lo corrige y puede amplificarlo en dominios de baja fidelidad.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe más allá de lo que herede del modelo base.
- Los pesos MTP integrados se omiten; sin el drafter DFlash2 externo no se dispone de decodificación especulativa y el rendimiento en latencia puede diferir del original.
- El formato `.fitq` no es estándar: requiere el decodificador de referencia y no se confirma soporte en frameworks de inferencia habituales, lo que limita su integración en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini por si impone restricciones adicionales.
- El desglose externo por categoría está truncado en la model card (Tool & Agent sin valor completo de top-1), lo que impide una evaluación completa de esa categoría.
- No se publican datos de parámetros totales ni activos, lo que dificulta estimar coste computacional por token.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-2.89bpw-Morrowmake
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante 4,70 bpw: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake
- Especificación del formato y decodificador C99: https://github.com/Morrowmake/fitq
