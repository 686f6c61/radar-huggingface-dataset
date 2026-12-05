# adambuttrick/funder-set-point-set-model-mmbert-base

## Resumen

El modelo `funder-set-point-set-model-mmbert-base`, desarrollado por adambuttrick, es un cross-encoder de tipo set que resuelve la tarea de enlazar entidades (entity linking) entre financiadores de investigación y sus identificadores canónicos en ROR (Research Organization Registry), en su versión v2.16. Concretamente, recibe una consulta serializada sobre un financiador (nombre, identificadores de proyecto, afirmaciones hermanas, metadatos del trabajo o el texto de agradecimiento de financiación) junto con las fichas candidatas de ROR, y devuelve una probabilidad calibrada para cada candidato.

Se construye sobre `jhu-clsp/mmBERT-base`, un encoder transformer de 306.939.648 parámetros, y se afina en dos etapas: una primera de preentrenamiento con datos sintéticos y destilación de un profesor de 27B, y una segunda con validación cruzada de 5 pliegues para ajustar la calibración de Platt. El resultado es un modelo de extracción de características (feature-extraction) que opera como clasificador binario por candidato, con abstención cuando ningún candidato supera el umbral de 0,5.

La relevancia del modelo radica en su enfoque de "set point matching": en lugar de predecir una única etiqueta, predice un conjunto de identificadores ROR, lo que refleja la realidad de que un trabajo puede estar financiado por múltiples organizaciones. Su licencia MIT y su compatibilidad con `text-embeddings-inference` facilitan su integración en pipelines de desambiguación de entidades a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) con cabeza lineal fp32 sobre media de estados ocultos |
| Parametros totales | 306.939.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.840 tokens por lote empaquetado (hasta 384 tokens para la consulta y 64 tokens por ficha candidata) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con consultas sintéticas no latinas y datos en inglés; no se declaran idiomas oficiales) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Modelo base | `jhu-clsp/mmBERT-base` |
| Tamaño del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que empaqueta en una sola secuencia `[CLS] query [SEP] card_1 [SEP] card_2 [SEP] ...` hasta 3.840 tokens. La consulta se serializa con secciones `[TARGET]`, `[SIBLINGS]`, `[WORK]` y `[STATEMENT]`, y admite cinco modos de entrada (desde solo el nombre del financiador hasta el texto completo de agradecimiento). Una cabeza lineal en fp32 puntúa la media de los estados ocultos de los tokens de cada candidato, y una calibración de Platt con `a = 0,651537` y `b = -0,20716` transforma los logits en probabilidades. Los candidatos con `p >= 0,5` forman el conjunto ROR predicho; un conjunto vacío indica abstención.

El entrenamiento se divide en dos etapas. La etapa 2A preentrena durante 1 época sobre 148.210 filas que combinan 113.246 consultas sintéticas de financiadores en escrituras no latinas y 34.964 filas destiladas de un profesor `StartLux-Decision-v1.1-27B-Instant`, con un 75% de dropout de card-ID, enmascaramiento de menciones y 157 paquetes de colisión de homónimos en Modo 1 etiquetados como abstenciones de conjunto completo. La etapa 2B ejecuta una validación cruzada de 5 pliegues y 3 épocas sobre clústeres de trabajos, con 188.143 filas explotadas por modo procedentes de 50.449 afirmaciones focales limpiadas en Layer-3, para ajustar la calibración de Platt ponderada por muestra; después entrena el modelo final durante 3 épocas con `lr = 1,2e-5`, enmascaramiento de menciones y 75% de dropout de card-ID.

## Capacidades

- Enlazado de entidades financiador-ROR: dado un nombre de financiador, devuelve el conjunto de identificadores ROR canónicos con probabilidad calibrada.
- Cinco modos de consulta: `funder_string` (solo nombre), `funder_and_award` (nombre, esquema de financiación, IDs y título del proyecto), `assertion_set` (añade afirmaciones hermanas), `work_metadata` (añade países, afiliaciones y título del trabajo) y `statement_and_assertions` (añade el texto bruto de agradecimiento).
- Predicción de conjuntos: puede devolver múltiples ROR simultáneamente, reflejando la cofinanciación real.
- Abstención calibrada: si ningún candidato supera el umbral de 0,5, devuelve conjunto vacío, lo que permite gestionar casos ambiguos o desconocidos.
- Manejo de homónimos: entrenado explícitamente con 157 paquetes de colisión de homónimos en Modo 1 para abstenerse en casos de ambigüedad sin contexto.
- Soporte de escrituras no latinas: incluye 113.246 consultas sintéticas no latinas en el preentrenamiento.
- Extracción de características: pipeline `feature-extraction`, compatible con `text-embeddings-inference` y endpoints.
- Sin soporte declarado de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Desambiguación de financiadores en repositorios de publicaciones: integrar el modelo en un pipeline de ingestión de metadatos para mapear el campo "funder" de cada artículo a su ROR canónico, usando el modo `funder_and_award` cuando se disponga de IDs de proyecto.
- Normalización de agradecimientos de financiación: procesar el texto bruto de la sección de agradecimientos (modo `statement_and_assertions`) para extraer todos los financiadores mencionados y resolverlos a ROR, incluso cuando el nombre aparece de forma abreviada o en otro alfabeto.
- Enriquecimiento de bases de datos de investigación: cruzar registros de trabajos con metadatos de países y afiliaciones (modo `work_metadata`) para asignar financiación a organizaciones concretas y detectar cofinanciación internacional.
- Limpieza de datos de subvenciones: usar el modo `assertion_set` para resolver conjuntos de financiadores hermanos que aparecen en un mismo trabajo y eliminar duplicados o variantes ortográficas.
- Validación de integridad de metadatos en CRIS institucionales: comprobar que los ROR asignados a los financiadores de un trabajo son coherentes con las afiliaciones de los autores y los países declarados.
- Detección de financiación no declarada: aplicar el modelo con abstención para identificar trabajos cuyo texto de agradecimiento menciona financiadores que no figuran en el campo estructurado de metadatos, priorizando revisión manual.
- Construcción de grafos de financiación: generar aristas trabajo-financiador a partir de conjuntos ROR predichos para análisis bibliométricos de colaboración y flujo de financiación.

## Benchmarks y rendimiento

Los datos proceden de `evaluation/final_evaluation_scorecard.json` con el pool del retriever de la etapa 1 congelado y umbral `p >= 0,5`. Valores en porcentaje.

| Split | Consultas | Exact match | Precision | Recall | F1 | NIL FPR |
|---|---:|---:|---:|---:|---:|---:|
| `val` | 4.209 | 96,82 | 97,97 | 97,73 | 97,85 | 7,67 |
| `test` | 4.222 | 97,13 | 98,28 | 98,02 | 98,15 | 9,09 |
| `unseen_organizations` overall | 7.934 | 95,10 | 96,39 | 95,95 | 96,17 | 9,09 |
| `unseen_organizations` strict (2.886 ROR no vistos) | 6.812 | 95,79 | 97,84 | 95,95 | 96,89 | n/a |
| `benchmark_v2_16_aligned` ponderado por ocurrencia | 3.505 | 98,32 | 99,28 | 98,30 | 98,78 | 0,86 |
| `benchmark_v2_16_aligned` sin ponderar | 3.505 | 88,90 | 86,93 | 92,36 | 89,56 | 12,00 |

Comparado con `v1_supervised`, la versión v2.1 mejora el exact match en 0,57 puntos en `val`, 0,45 en `test` y 0,68 en `unseen_organizations`.

Resultados por modo (extracto):

| Split | Modo | Consultas | Exact match | F1 | NIL FPR |
|---|---|---:|---:|---:|---:|
| `val` | `funder_string` | 4.163 | 96,35 | 97,58 | 7,79 |
| `val` | `work_metadata` | 3.763 | 97,32 | 98,18 | 6,01 |
| `test` | `funder_string` | 4.180 | 96,84 | 98,01 | 9,00 |
| `test` | `statement_and_assertions` | 436 | 93,35 | 95,31 | 8,80 |
| `unseen_organizations` | `statement_and_assertions` | 381 | 83,46 | 83,33 | 13,40 |

Slices de estrés: en escritura no latina, `val` alcanza 93,28 de exact match (119 consultas) y `test` 91,73 (133 consultas).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 307M parámetros, en fp32 requiere aproximadamente 1,2 GB de pesos; en fp16 unos 0,6 GB; en int8 unos 0,3 GB. El empaquetado de hasta 3.840 tokens y el procesamiento por lotes de candidatos incrementan la memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; para lotes grandes o despliegue concurrente se recomiendan A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: `transformers` con el script `set_model.py` incluido en el repo; compatible con `text-embeddings-inference` y endpoints de Hugging Face. No se declara soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `funder-set-point-set-model-mmbert-base` | 306,9 M | 3.840 tokens (empaquetado) | Enlazado financiador-ROR (set) | MIT | Hugging Face |
| `jhu-clsp/mmBERT-base` | no disponible | no disponible | Encoder multilingüe base | no disponible | Hugging Face |
| `v1_supervised` (versión previa del mismo autor) | no disponible | no disponible | Enlazado financiador-ROR | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el vocabulario ROR v2.16; financiadores ausentes de esa versión no serán resueltos correctamente.
- El NIL FPR en `unseen_organizations` alcanza el 9,09%, lo que implica una tasa no despreciable de falsos positivos en organizaciones no vistas durante el entrenamiento.
- El rendimiento cae de forma notable en el modo `statement_and_assertions` sobre organizaciones no vistas (exact match 83,46%), por lo que el texto bruto de agradecimientos es el modo menos fiable en producción.
- La tasa de falsos positivos NIL en `benchmark_v2_16_aligned` sin ponderar es del 12,00%, lo que sugiere sensibilidad a la distribución de ocurrencias.
- El entrenamiento se apoya en datos sintéticos no latinos y en destilación de un profesor de 27B; no se documentan evaluaciones de sesgo lingüístico o geográfico más allá de los slices de estrés.
- No se declaran idiomas oficialmente soportados, lo que limita la confianza en su comportamiento fuera de los idiomas presentes en el preentrenamiento.
- La calibración de Platt está ajustada a la distribución de entrenamiento; cambios en el pool de candidatos del retriever pueden degradar la calibración.
- Licencia MIT: permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` puede tener condiciones propias que conviene verificar.
- Riesgo de alucinación de identificadores ROR: aunque el modelo puntúa candidatos de un pool cerrado, la selección de conjuntos con `p >= 0,5` puede incluir candidatos espurios en consultas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/funder-set-point-set-model-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Profesor de destilación: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
- ROR (Research Organization Registry): https://ror.org
- Repositorio de referencia ROR v2.16: no disponible en la información proporcionada.
