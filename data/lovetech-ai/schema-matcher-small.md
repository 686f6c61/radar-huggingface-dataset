# lovetech-ai/schema-matcher-small

## Resumen
`lovetech-ai/schema-matcher-small` es un modelo neuronal de emparejamiento de esquemas (schema matching) orientado a columnas de datos tabulares, desarrollado por lovetech-ai. Resuelve el problema de mapear automaticamente las columnas de un CSV o tabla de origen a un esquema destino arbitrario, una tarea clasica de integracion de datos que tradicionalmente requiere heuristicas lexicas o matchers como COMA. El modelo esta afinado a partir de `intfloat/multilingual-e5-small` y se distribuye como un punto de la frontera de Pareto centrado en velocidad en CPU.

Con 119,4 millones de parametros totales, el modelo separa un vocabulario multilingue de 96 millones (tabla O(1)) de un cuerpo transformer de 22 millones y una cabeza 2D Axial de 1,70 millones que se ejecutan por columna. En 4 hilos de CPU en FP32 eager procesa un esquema de 10x10 en 167,5 ms, lo que lo hace 4,6 veces mas rapido que su hermano `schema-matcher-base`. Es relevante ahora porque combina coincidencia bilingue zero-shot en idiomas no vistos durante el entrenamiento, calibracion por transporte optimo log-Sinkhorn y una precision de auto-aplicacion del 99,25 % a un umbral de 0,90, lo que permite automatizar pipelines de integracion de datos reales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de atencion axial 2D y capa de emparejamiento log-Sinkhorn; afinado sobre intfloat/multilingual-e5-small |
| Parametros totales | 119.351.265 (96M vocabulario, 22M cuerpo transformer, 1,70M cabeza Axial) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados; pesos en safetensors FP32 (456 MB). Eager FP32 en el benchmark de latencia |
| Idiomas soportados | en, de, fr, es, pt, it, nl, sv, da, nb, pl, tr, ru, ar, zh, ja, ko, mas multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch, tamano de repo 0,5 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer encoder derivado de `intfloat/multilingual-e5-small` al que se anade una cabeza 2D Axial y una capa de emparejamiento por transporte optimo con log-Sinkhorn. La cabeza Axial modela conjuntamente filas y columnas de la tabla para inferir la correspondencia optima uno-a-uno entre columnas origen y destino, en lugar de resolver cada par de columnas de forma aislada. El modelo produce probabilidades calibradas de emparejamiento; un parametro `tau` permite desplazar el comportamiento desde el umbral equilibrado en F1 (`tau=0.01`) hasta la auto-aplicacion con precision del 99,25 % (`tau=0.90`).

El entrenamiento se realizo exclusivamente sobre corpus tabulares de licencias permisivas (MIT, Apache-2.0, BSD, CC0, CC-BY y datos de OpenGov) junto con pares sinteticos, con un muro estricto de contaminacion cero contra Valentine, Magneto GDC y Magellan. Los benchmarks reportados usan conjuntos cuarentenados sin solapamiento de entrenamiento (Valentine, Magneto GDC, PxWeb sv-en y un holdout OOD de 792 pares reales). La model card no detalla numero de tokens, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades
- Emparejamiento de esquemas tabulares (column matching) entre tablas origen y esquemas destino arbitrarios, en una sola pasada.
- Emparejamiento uno-a-uno forzado (Hard 1:1) y recuperacion de columnas (Recall@GT, Recall@1, Recall@5, MRR).
- Emparejamiento multilingue, incluido zero-shot en pares de idiomas no vistos durante el entrenamiento (por ejemplo, sueco e ingles sobre PxWeb).
- Capacidad de operar cuando faltan cabeceras de columna o son basura, mediante senales derivadas de valores (modo Values-Only).
- Razonamiento de especializacion de rol de columna (role reasoning) medido sobre sondas `role_changes`.
- Probabilidades calibradas de transporte optimo con umbral ajustable para auto-aplicacion.
- Inferencia en CPU y GPU; el diseno prioriza latencia baja en CPU.

## Casos de uso
- Integracion de datos en pipelines ETL: el modelo mapea automaticamente las columnas de un CSV de origen a un esquema canonico destino, sustituyendo reglas de renombrado manuales por una prediccion de probabilidades calibradas que se aplica automaticamente por encima de `tau=0.90`.
- Alineacion de esquemas clinicos y biomedicos: la evaluacion en Magneto GDC (10 estudios de cancer, 736 objetivos NCI) muestra 0,6722 MRR y 58,2 % Recall@1, adecuado para armonizar columnas heterogeneas entre estudios con esquemas controlados.
- Normalizacion de catalogos estadisticos oficiales: en tablas PxWeb sv-en obtiene 92,63 % F1 zero-shot, lo que permite cruzar conjuntos publicados por organismos estadisticos en distintos idiomas sin entrenamiento especifico.
- Deteccion y reconciliacion de cabeceras ausentes o corruptas: con 84,50 % F1 en modo Values-Only, puede recuperar correspondencias cuando un dataset llega sin nombres de columna fiables o con etiquetas genericas.
- Enriquecimiento de datos empresariales con esquemas externos: util en procesos de migracion de bases de datos o unificacion de fuentes CRM/ERP donde se exige alta precision antes de fusionar tablas.
- Investigacion en integracion de datos: punto de referencia reproducible en CPU para comparar contra COMA, Similarity Flooding y embeddings densos congelados, con 4,6x menos latencia que la variante base.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index, `verified: false`):

| Benchmark / tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Valentine Schema Matching (551 tareas) | Valentine (ChEMBL, TPC-DI, OpenData, Wikidata, Magellan; 0 solapamiento) | Hard 1:1 F1 (tau=0.01) | 0,8172 |
| Valentine Schema Matching (551 tareas) | Valentine | Recall@GT (Sinkhorn P) | 0,7636 |
| Valentine Schema Matching (551 tareas) | Valentine | Auto-Apply Precision (tau=0.90) | 0,9925 |
| Magneto GDC Biomedical Harmonization (10 estudios, 165 columnas) | Magneto GDC (736 objetivos) | MRR | 0,6722 |
| Magneto GDC Biomedical Harmonization | Magneto GDC | Recall@1 | 0,5818 |
| Magneto GDC Biomedical Harmonization | Magneto GDC | Recall@5 | 0,7758 |
| Zero-Shot Unseen Language sv<->en | PxWeb CC-BY-4.0 (508 pares) | Hard 1:1 F1 (tau=0.01) | 0,9263 |
| Real OOD Enterprise/Civic/Scientific Holdout | 792 pares reales no-WDC | Hard 1:1 F1 (tau=0.50) | 0,9430 |
| Synthetic Holdout — In-Distribution | 13.244 pares | F1 | 0,9998 |
| Synthetic Holdout — OOD Unseen Domains | 20.000 pares | F1 | 0,9876 |
| Synthetic Holdout — OOD Unseen Personas & Languages | 20.000 pares | F1 | 0,9364 |
| Synthetic Holdout — Values-Only (sin cabeceras origen) | 61.468 pares | F1 | 0,8450 |
| Role reasoning (`role_changes`) | 3.120 sondas | Accuracy | 0,7330 |

Comparaciones declaradas por el autor en la model card: supera a COMA (Schema+Instances) en +8,6 puntos de Recall@GT y +24,3 puntos de F1 sobre Valentine; a COMA (Schema-Only) en +10,9 puntos de Recall@GT; y a su base encoder congelado `multilingual-e5-small` en +31,8 puntos de Recall@GT. En Magneto GDC mejora en +7,9 MRR y +10,9 Recall@1 sobre `multilingual-e5-small` zero-shot. En sv<->en mejora en +12,9 puntos sobre `mE5-small` y +14,5 puntos sobre heuristicas lexicas. En Values-Only supera en +40,2 puntos a `mE5-small` y +65,2 puntos a heuristicas lexicas.

## Requisitos de hardware
- VRAM estimada: los pesos son 456 MB en safetensors FP32; en eager FP32 cabe comodamente en cualquier GPU consumer (4-8 GB son suficientes) y se puede ejecutar en CPU.
- Latencia declarada: 167,5 ms por esquema de 10x10 en 4 hilos de CPU en eager FP32, 4,6x mas rapido que `lovetech-ai/schema-matcher-base`.
- GPUs recomendadas: no disponibles en la informacion; el modelo esta disenado para ser CPU-friendly y no requiere GPU dedicada. Cualquier GPU con al menos 2 GB libres puede alojar los pesos.
- Opciones de despliegue: libreria PyTorch con pesos safetensors; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo especifico de tabular-classification y no un LLM generativo.
- Throughput adicional: no disponible en la informacion.

## Comparativa con modelos similares
| Modelo | Parametros | Enfoque | Contexto | Licencia | Resultado Valentine / relevante |
|---|---|---|---|---|---|
| `lovetech-ai/schema-matcher-small` | 119,4M (96M vocab, 22M body, 1,70M head) | Transformer + cabeza Axial 2D + log-Sinkhorn, afinado sobre mE5-small | no disponible | Apache-2.0 | 0,8172 Hard 1:1 F1, 0,7636 Recall@GT, 167,5 ms/esquema en CPU |
| `lovetech-ai/schema-matcher-base` | no disponible | Variante flagship de la familia | no disponible | no disponible en esta ficha | 4,6x mas lento que small en CPU (referencia de la card) |
| `intfloat/multilingual-e5-small` (base congelado) | 119M aprox. (no confirmado en esta ficha) | Encoder de embeddings multilingues, zero-shot | no disponible | Apache-2.0 (no confirmado) | ~-31,8 puntos Recall@GT frente a schema-matcher-small en Valentine |
| COMA (Schema+Instances, TU Delft) | no publicado | Matcher heuristico clasico de Valentine | no aplica | no disponible | ~-8,6 puntos Recall@GT / -24,3 puntos F1 frente a schema-matcher-small |
| Similarity Flooding / Jaccard-Levenshtein / Distribution-Based | no publicado | Matchers clasicos de Valentine | no aplica | no disponible | Inferiores segun la model card (sin cifras detalladas) |

## Limitaciones y advertencias
- Todos los resultados de benchmarks estan marcados como `verified: false` en el model-index; el autor no ha verificado externamente las cifras.
- La precision de auto-aplicacion de 0,9925 se mide con `tau=0.90`, pero reducir `tau` hacia 0,01 baja la precision sensiblemente; en produccion conviene calibrar el umbral dentro de cada dominio.
- Rendimiento en razonamiento de rol (role reasoning) limitado a 0,7330 de accuracy: la precision cae notablemente cuando el modelo debe inferir la especializacion semantica de una columna a partir de definiciones intercambiadas.
- El modo Values-Only alcanza 0,8450 F1, sustancialmente menor que los 0,9998 en distribucion: no debe asumirse el mismo rendimiento cuando faltan cabeceras.
- Desplazamiento OOD en dominios o idiomas no cubiertos: 0,9364 F1 en idiomas/personas OOD frente a 0,9998 in-distribution; conviene validar antes de uso general.
- No se documenta longitud de contexto, idiomas mas alla de los listados ni cobertura en dominios muy especializados fuera de las tareas evaluadas.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumpliendo las clausulas de la licencia.
- Modelo de clasificacion tabular: no debe presentarse ni usarse como modelo generativo; no se ha confirmado su soporte en servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama, por lo que el despliegue debe tratarse como un componente PyTorch especifico.
- No se han publicado datos de latencia o throughput en GPU; las afirmaciones de rendimiento se refieren a CPU en eager FP32.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/schema-matcher-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Variante base de la familia: https://huggingface.co/lovetech-ai/schema-matcher-base
- Valentine Benchmark: no disponible como enlace directo en la informacion
- Magneto GDC: no disponible como enlace directo en la informacion
- PxWeb CC-BY-4.0: no disponible como enlace directo en la informacion
- Imagen de benchmark: https://huggingface.co/lovetech-ai/schema-matcher-small/blob/main/assets/benchmark_valentine.png
