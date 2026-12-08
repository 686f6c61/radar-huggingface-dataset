# adambuttrick/funder-set-point-set-model-mmbert-base

## Resumen

`funder-set-point-set-model-mmbert-base` es un cross-encoder de tipo set-point desarrollado por el usuario adambuttrick para la tarea de enlazado de entidades (entity linking) entre financiadores de investigación y su identificador canónico en el ROR (Research Organization Registry). El modelo recibe una consulta serializada sobre un financiador (nombre, IDs de proyecto, afirmaciones hermanas, metadatos de la obra y texto de agradecimiento) junto con un conjunto de tarjetas candidatas del ROR v2.16, y emite una probabilidad calibrada por candidato, formando el conjunto predicho mediante un umbral de 0,5.

Se construye sobre `jhu-clsp/mmBERT-base`, un encoder multilingüe moderno, y se afina en dos etapas (2A y 2B) con datos sintéticos, minados y destilados de un profesor de 27B. La innovación principal es el empaquetado de múltiples candidatos en una sola secuencia de hasta 4.992 tokens y una cabeza lineal fp32 que puntúa la media de los estados ocultos de cada candidato, con calibración Platt condicionada por modo.

Con 306.939.648 parámetros y licencia MIT, el modelo es relevante para pipelines de normalización de metadatos bibliográficos y financieros, donde la desambiguación de financiadores (homónimos, traducciones, acrónimos) es un cuello de botella clásico. Su evaluación sobre el benchmark post-cutoff `wild_400` reporta un 96,75 % de exact match, lo que lo sitúa como una pieza especializada y desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) con cabeza lineal fp32 sobre media de estados ocultos por candidato |
| Parametros totales | 306.939.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.992 tokens por secuencia empaquetada (hasta 384 para la consulta, hasta 96 por tarjeta ROR) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base mmBERT es multilingüe; la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de conjuntos que empaqueta en una única secuencia `[CLS] query [SEP] card_1 [SEP] card_2 [SEP] ...` hasta 4.992 tokens, con hasta 4 tarjetas candidatas del ROR v2.16 front-loaded a 96 tokens cada una. La consulta se serializa en un formato unificado con secciones `[TARGET]`, `[SIBLINGS]`, `[WORK]` y `[STATEMENT]`, y admite cinco modos: desde el nombre desnudo del financiador (modo 1) hasta la combinación de nombre, esquema de financiación, IDs de proyecto, título del proyecto, afirmaciones hermanas, metadatos de la obra (países, afiliaciones, idioma, tipo, venue, título) y el texto crudo de agradecimiento (modo 5). Una cabeza lineal fp32 puntúa la media de los estados ocultos de los tokens de cada candidato y se aplica calibración Platt condicionada por modo (`mode1` con a = 0,707231, b = -0,05199; `contextual` con a = 0,65002, b = -0,191547; global con a = 0,664967, b = -0,143727).

El entrenamiento se divide en dos etapas. La etapa 2A preentrena durante una época sobre 335.020 filas que combinan 150.000 cadenas de financiador sintéticas "sucias", 113.246 consultas sintéticas en escrituras no latinas, 34.908 filas filtradas por reglas 2 y 4 procedentes del profesor `StartLux-Decision-v1.1-27B-Instant`, 23.440 pares mínimos sintéticos y 13.426 positivos reales minados, con un 75 % de dropout de ID de tarjeta y enmascaramiento de menciones. La etapa 2B (v3.1) ejecuta validación cruzada de 5 folds agrupada por clústeres de obra sobre 274.085 filas explotadas por modo procedentes de 91.258 afirmaciones focales, cuarentena 294 afirmaciones ruidosas mediante auditoría de desacuerdo out-of-fold de capa 3 (quedando 90.964 limpias) y ajusta la calibración Platt ponderada por muestra sobre 249.525 filas out-of-fold no sintéticas. El entrenamiento final aplica supervisión de modo 1 en cada época, pesos de clase positiva de 1,0 en modo 1 y 2,0 en modos 2 a 5, dropout de ID de tarjeta del 75 %, enmascaramiento de menciones y un 12 % de paquetes sintéticos de colisión de tarjetas gemelas para que los homónimos desnudos se abstengan de forma nativa en los pesos neuronales, sin tabla de búsqueda.

## Capacidades

- Enlazado de entidades financiador-ROR: dado un nombre de financiador y, opcionalmente, contexto adicional, devuelve un conjunto de identificadores ROR con probabilidad calibrada por candidato.
- Desambiguación de homónimos: los paquetes de colisión de tarjetas gemelas permiten que consultas ambiguas se abstengan (conjunto vacío) en lugar de forzar una asignación.
- Serialización multinivel: cinco modos de consulta que incorporan progresivamente esquema de financiación, IDs de proyecto, título, afirmaciones hermanas, metadatos de obra y texto de agradecimiento.
- Manejo de escrituras no latinas: entrenado con 113.246 consultas sintéticas no latinas.
- Calibración de probabilidades por modo, con umbral global de 0,5 y selección automática de calibración por consulta en `SetMatcher.probabilities`.
- Extracción de características (`feature-extraction`) y compatibilidad con `text-embeddings-inference` y endpoints.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito: es un modelo discriminativo de scoring, no generativo.

## Casos de uso

- Normalización de metadatos en repositorios institucionales: dado el campo de financiador de un registro Crossref o DataCite, el modelo devuelve el ROR canónico con probabilidad calibrada, lo que permite enriquecer catálogos con identificadores persistentes y detectar registros con financiadores homónimos.
- Desambiguación en pipelines de agregación de financiación: cuando un mismo acrónimo (por ejemplo, "NSFC") aparece en obras de distintos países, el modo 4 con países y afiliaciones de la obra reduce falsos positivos; el modelo puede integrarse como etapa de scoring tras un retriever de candidatos.
- Auditoría de agradecimientos en texto completo: el modo 5 incorpora la declaración cruda de agradecimiento, lo que permite resolver financiadores mencionados solo en el texto de funding acknowledgement, un caso frecuente en humanidades y ciencias sociales.
- Enriquecimiento de grafos de financiación: los conjuntos predichos (`p >= 0,5`) alimentan aristas financiador-obra en bases de datos de investigación, con abstención explícita cuando el conjunto es vacío.
- Control de calidad de datos de encuestas y repositorios: el modelo puede puntuar pares (financiador declarado, ROR candidato) y marcar discrepancias para revisión humana, usando la probabilidad calibrada como señal de confianza.
- Deduplicación de registros de financiadores: agrupando obras por el ROR predicho se consolidan financiadores que aparecen con variantes ortográficas, traducciones o acrónimos, sin necesidad de tablas de sinónimos mantenidas a mano.
- Servicio de resolución en una API interna: al ser un encoder de 307M parámetros, puede desplegarse con `text-embeddings-inference` o `transformers` en una GPU consumer y servir resolución de financiadores con latencia baja para volúmenes moderados.

## Benchmarks y rendimiento

Resultados del benchmark post-cutoff `wild_400` (400 obras Crossref y DataCite sin solapamiento de DOI con entrenamiento), en porcentajes, umbral p >= 0,5:

| Slice | Consultas | v2.1 EM | v3.1 EM | Precision | Recall | F1 | NIL FPR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `overall_400` | 400 | 92,75 | 96,75 | 98,61 | 97,26 | 97,93 | 2,90 |
| `natural_random_250` | 250 | 97,60 | 98,80 | 99,15 | 99,57 | 99,36 | 4,55 |
| `unseen_surface_150` | 150 | 84,67 | 93,33 | 97,62 | 93,18 | 95,35 | 2,13 |
| `crossref_200` | 200 | 91,00 | 96,50 | 98,09 | 96,86 | 97,47 | 1,92 |
| `datacite_200` | 200 | 94,50 | 97,00 | 99,01 | 97,57 | 98,29 | 5,88 |
| `positive_multi` | 26 | 50,00 | 76,92 | 100,00 | 90,00 | 94,74 | n/a |
| Modo 1 `funder_string` | 400 | 93,25 | 97,25 | 98,83 | 97,97 | 98,40 | 3,49 |

Resultados en los splits principales:

| Split | Consultas | Exact match | Precision | Recall | F1 | NIL FPR |
|---|---:|---:|---:|---:|---:|---:|
| `val` | 4.209 | 96,67 | 97,10 | 98,59 | 97,84 | 5,63 |
| `test` | 4.222 | 96,76 | 97,39 | 98,63 | 98,01 | 6,42 |
| `unseen_organizations` global | 7.934 | 95,41 | 96,36 | 97,03 | 96,69 | 7,04 |
| `unseen_organizations` estricto (2.886 ROR no vistos) | 6.812 | 95,82 | 97,46 | 97,03 | 97,24 | n/a |
| `benchmark_v2_16_aligned` ponderado por ocurrencia | 3.505 | 97,96 | 98,70 | 97,84 | 98,27 | 0,87 |
| `benchmark_v2_16_aligned` sin ponderar | 3.505 | 90,19 | 87,46 | 94,44 | 90,81 | 10,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,3 GB de pesos más activaciones; en fp16/bf16, alrededor de 0,7 GB de pesos. El empaquetado de hasta 4.992 tokens con 4 tarjetas eleva el consumo de activaciones, por lo que conviene reservar entre 2 y 4 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para lotes pequeños; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 son adecuadas. Para throughput alto, A100/H100 con lotes mayores.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y GPUs integradas con 8 GB o más, en fp16 o fp32.
- Opciones de despliegue: `transformers` con el script `set_model.py` incluido; `text-embeddings-inference` (el tag lo indica); endpoints compatibles de Hugging Face. No se documenta soporte para vLLM, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `adambuttrick/funder-set-point-set-model-mmbert-base` | 306,9 M | 4.992 tokens empaquetados | Cross-encoder set-point financiador-ROR | MIT | Hugging Face |
| `v2_1_generalized` (mismo autor, versión previa) | no disponible | no disponible | Misma tarea, versión anterior | no disponible | Referenciado en la model card |
| `jhu-clsp/mmBERT-base` | no disponible | no disponible | Encoder multilingüe base | no disponible | Hugging Face |

No se dispone de datos de benchmarks de alternativas externas en la información proporcionada; la comparación cuantitativa solo es posible frente a la versión previa `v2_1_generalized` del mismo autor, que obtiene 92,75 % de EM frente al 96,75 % de v3.1 en `wild_400`.

## Limitaciones y advertencias

- El modelo es un scoring discriminativo, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Depende del conjunto de tarjetas ROR v2.16 empaquetado (`ror_cards.jsonl.gz`); cambios en el registro ROR o en la versión de las tarjetas pueden degradar el rendimiento.
- La abstención (conjunto vacío) es un comportamiento previsto, pero el NIL FPR reportado varía entre el 0,87 % y el 10,33 % según el split, lo que exige umbrales de revisión humana en producción.
- El benchmark `benchmark_v2_16_aligned` sin ponderar cae al 90,19 % de EM y 87,46 % de precisión, lo que indica sensibilidad a la distribución de ocurrencias.
- El entrenamiento usa datos sintéticos y destilados de un profesor de 27B; pueden heredarse sesgos de ese profesor y de las distribuciones sintéticas.
- La model card no declara lista de idiomas soportados ni evaluación por idioma, pese a que el modelo base es multilingüe.
- No se documentan tipos de cuantización ni latencias, lo que limita la planificación de despliegues de alto throughput.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias del modelo base `jhu-clsp/mmBERT-base` y de las tarjetas ROR utilizadas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos en la asignación de ROR cuando los homónimos no se detectan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/funder-set-point-set-model-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Profesor citado en la model card: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
- ROR (Research Organization Registry): https://ror.org
- Repositorio de referencia ROR: https://github.com/ror-community
