# claudeisnotgod/chinese-macbert-base-cluener2020

## Resumen

`claudeisnotgod/chinese-macbert-base-cluener2020` es un modelo de reconocimiento de entidades nombradas (NER) en chino, obtenido mediante ajuste fino completo de `hfl/chinese-macbert-base` (101,69 M de parámetros) sobre el conjunto de datos CLUENER2020 (`nlhappy/CLUE-NER`). Lo publica el usuario `claudeisnotgod` bajo licencia Apache 2.0 y está pensado para extraer 10 tipos de entidades finas en texto chino: nombre, organización, posición, empresa, escenario, gobierno, libro, dirección, película y juego.

El modelo conserva la arquitectura BERT estándar de MacBERT con una cabeza de clasificación de tokens de 21 etiquetas en formato BIO, por lo que es compatible de forma nativa con `pipeline("token-classification")` de Transformers. Su relevancia práctica está en que ofrece un NER chino de grano fino listo para usar con un coste de inferencia muy bajo (modelo base de ~400 MB), lo que lo hace adecuado para tareas de extracción de información en producción sin necesidad de GPU de gran tamaño.

Los resultados declarados por el autor en el conjunto de validación de CLUENER2020 (1.343 muestras) son un F1 de entidad de 0,7679, con precisión de 0,7373 y recall de 0,8011, medidos con `seqeval` en coincidencia estricta. Estas cifras no están verificadas de forma independiente según el propio model-index.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (MacBERT) con cabeza de clasificación de tokens, 21 etiquetas BIO |
| Parámetros totales | 101.693.205 (~101,69 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el tokenizador de MacBERT, típicamente 512 tokens; no se especifica en la ficha) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-base`, un transformer tipo BERT de 101,69 M de parámetros desarrollado por el Joint Laboratory of HIT and iFLYTEK (HFL). Sobre ese backbone se añade una cabeza de clasificación de tokens con 21 etiquetas BIO que cubren las 10 categorías de entidad de CLUENER2020. El ajuste fino es completo (todos los parámetros), no con adaptadores ni LoRA.

El entrenamiento se realizó sobre el conjunto de entrenamiento de CLUENER2020 con 22.969 entidades y una alineación del 100,0 % de los spans de caracteres a tokens WordPiece mediante `offset_mapping` del fast tokenizer. Se empleó una estrategia de learning rate diferencial: 3e-5 para el encoder y 3e-4 (10x) para la cabeza de clasificación inicializada aleatoriamente, con `weight_decay=0.01`, scheduler coseno y un 10 % de warmup lineal (168 pasos). Se entrenaron 5 épocas en una Google Colab Tesla T4 con precisión mixta, con un tiempo total de 750,76 segundos (unos 12,5 minutos). No se documenta uso de RLHF, DPO ni datos adicionales fuera de CLUENER2020.

## Capacidades

- Extracción de entidades nombradas en chino con 10 clases finas: nombre (`name`), organización (`organization`), posición (`position`), empresa (`company`), escenario (`scene`), gobierno (`government`), libro (`book`), dirección (`address`), película (`movie`) y juego (`game`).
- Salida en formato BIO con 21 etiquetas, compatible con `aggregation_strategy="simple"` de la pipeline de Transformers para devolver spans completos con puntuación de confianza.
- Reconocimiento de entidades en texto periodístico, institucional, académico y de ocio en chino simplificado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un modelo de clasificación de tokens.
- Capacidad multilingüe limitada al chino; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Extracción de entidades en noticias chinas: el modelo identifica nombres de personas, empresas, gobiernos y películas en titulares y cuerpos de noticia, lo que permite alimentar índices de búsqueda o sistemas de recomendación con metadatos estructurados.
- Anonimización y enriquecimiento de documentos: al detectar nombres, direcciones y organizaciones en textos administrativos o contratos, se puede usar como paso previo para enmascarar datos personales o para poblar bases de datos relacionales.
- Análisis de opiniones y reseñas: la detección de juegos, películas, libros y empresas permite agrupar menciones por entidad en reseñas de productos o críticas culturales.
- Construcción de grafos de conocimiento: los spans extraídos (persona, organización, posición) se pueden insertar como nodos y aristas en un grafo para análisis de relaciones institucionales o empresariales.
- Procesamiento de currículums y perfiles profesionales: la extracción de nombres, empresas, posiciones y organizaciones facilita la normalización de candidatos en sistemas de RR. HH.
- Enriquecimiento de consultas en buscadores internos: al etiquetar entidades en documentos indexados, se pueden construir filtros facetados por empresa, gobierno, libro o película sin intervención manual.
- Preprocesado para pipelines de RAG en chino: el NER permite identificar entidades clave en fragmentos recuperados y mejorar la reordenación o el filtrado de contexto antes de pasarlo a un LLM generativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validación de CLUENER2020 (1.343 muestras), evaluados con `seqeval` en coincidencia estricta de entidad:

| Métrica | Valor |
|---|---|
| Entity-level F1 | 0,7679 (76,79 %) |
| Entity-level Precision | 0,7373 (73,73 %) |
| Entity-level Recall | 0,8011 (80,11 %) |

Desglose por tipo de entidad (F1 tras el ajuste fino):

| Entidad | F1 |
|---|---|
| `name` (nombre) | 86,73 % |
| `game` (juego) | 82,83 % |
| `book` (libro) | 79,61 % |
| `company` (empresa) | 78,83 % |
| `government` (gobierno) | 77,80 % |
| `position` (posición) | 77,33 % |
| `movie` (película) | 75,75 % |
| `organization` (organización) | 75,36 % |
| `scene` (escenario) | 69,89 % |
| `address` (dirección) | 61,09 % |

Evolución por época en validación (según la model card):

| Época | Eval Loss | Precision | Recall | Entity F1 |
|---|---|---|---|---|
| 0 (sin ajuste) | — | 0,05 % | 0,46 % | 0,08 % |
| 1 | 0,1983 | 68,38 % | 79,07 % | 73,34 % |
| 2 | 0,1835 | 70,63 % | 77,73 % | 74,01 % |
| 3 | 0,2012 | 71,63 % | 79,49 % | 75,36 % |
| 4 | 0,2064 | 73,17 % | 80,34 % | 76,59 % |
| 5 (mejor) | 0,2106 | 73,72 % | 80,08 % | 76,77 % |

Nota del autor: en inferencia local en FP32 el F1 global fue de 76,79 %, y en evaluación con precisión mixta en Colab Tesla T4 fue de 76,77 %. Estos resultados no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,4-0,5 GB para los pesos (101,69 M de parámetros) más el overhead de activaciones, lo que permite ejecutarlo en cualquier GPU consumer con 2 GB o más.
- En FP16/BF16: aproximadamente 0,2-0,3 GB de pesos; cabe holgadamente en GPUs integradas o en CPU con suficiente RAM.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU para cargas de baja latencia o por lotes.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia compatibles con modelos BERT (TorchServe, Triton, TGI en modo encoder), y exportación a ONNX para optimización en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo documenta 750,76 segundos para 5 épocas de entrenamiento en Tesla T4, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 CLUENER2020 (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `claudeisnotgod/chinese-macbert-base-cluener2020` | 101,69 M | No disponible | 76,79 (validación, no verificado) | Apache 2.0 | Hugging Face |
| `hfl/chinese-macbert-base` (base sin ajuste NER) | 101,69 M | 512 tokens (típico de MacBERT) | No aplica (sin cabeza NER) | Apache 2.0 | Hugging Face |
| `uer/chinese_roberta_L-12_H-768` | ~102 M | 512 tokens (típico de RoBERTa china) | No disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de otros modelos NER chinos comparables en CLUENER2020, por lo que la comparativa de rendimiento se limita al modelo base sin ajuste y a la arquitectura de referencia. El modelo base `hfl/chinese-macbert-base` sin cabeza NER no produce etiquetas de entidad, por lo que la comparación directa de F1 no es aplicable.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento es notablemente inferior en las clases `address` (F1 61,09 %) y `scene` (F1 69,89 %), por lo que la extracción de direcciones y lugares concretos es menos fiable que la de nombres o juegos.
- El modelo está entrenado exclusivamente en chino simplificado y sobre el dominio de CLUENER2020 (noticias y textos generales); su rendimiento fuera de ese dominio o en chino clásico, dialectos o texto coloquial no está documentado.
- Riesgo de alucinación de entidades: como cualquier modelo NER, puede etiquetar fragmentos sin entidad real o dividir entidades compuestas; la model card muestra ejemplos de esto en el modelo sin ajuste, pero no cuantifica la tasa de falsos positivos en producción.
- No se documenta la longitud máxima de contexto efectiva; debe asumirse la del tokenizador de MacBERT (típicamente 512 tokens) y no se garantiza el comportamiento en secuencias más largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 46 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos específicos del modelo; al estar ajustado sobre un corpus chino de noticias, puede heredar los sesgos de representación de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claudeisnotgod/chinese-macbert-base-cluener2020
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Conjunto de datos CLUENER2020: https://huggingface.co/datasets/nlhappy/CLUE-NER
