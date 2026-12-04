# frankmorales2020/gov-mask-cellgemma-e4b-adamson-stream

## Resumen

`gov-mask-cellgemma-e4b-adamson-stream` es un conjunto de checkpoints de investigación publicados por frankmorales2020 para estudiar aprendizaje continuo y olvido catastrófico en el dominio de biología de célula única. No es un modelo generativo en sentido estricto: son los "deltas" de unidades propiedad (owned units), cabezas de clasificación, máscaras y estadísticas de enrutamiento entrenados sobre las características congeladas de `google/cellgemma-e4b`, que actúa como backbone y debe cargarse por separado para extraer features.

El escenario de evaluación es un flujo de seis tareas de clasificación con cuatro clases cada una (24 knockdowns génicos del dataset Adamson Perturb-seq), con conjuntos de perturbación disjuntos entre tareas. Cada muestra es un pool de 10 células serializado en formato de texto estilo CellGemma con los 100 genes con mayor cambio respecto a la media de control. El objetivo es medir cuánto retiene el modelo de tareas anteriores tras entrenar secuencialmente, y si un router sin identidad de tarea puede sustituir a la etiqueta explícita.

La relevancia es metodológica: el autor compara dos variantes (`gov_mask` y `full`) frente a baselines de replay, publica cinco semillas (123-127) y ofrece métricas de exactitud media (ACC), olvido (FGT) y exactitud en la última tarea. Los checkpoints pesan 3,3 GB en total y no incluyen el backbone, por lo que su uso requiere descargar `google/cellgemma-e4b` y respetar su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `google/cellgemma-e4b` congelado (extracción de features) + bloques tipo MLP gated con deltas y máscaras por tarea, cabezas lineales por tarea y router estadístico |
| Parametros totales | No disponible (los checkpoints contienen deltas, cabezas y máscaras, no el backbone completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone CellGemma; las muestras son pools de 10 células con top-100 genes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada es texto con formato +GENE / -GENE) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch, `weights_only=True`), más JSON de resultados y script Python |

## Arquitectura y entrenamiento

El sistema congela el backbone `google/cellgemma-e4b` y extrae la vista `final_mean` con layer-norm sobre pools de 10 células. Sobre esas features se entrenan bloques residuales con activación SiLU y compuertas gated (`Wg`, `Wu`, `Wd`), donde cada tarea posee una máscara binaria que selecciona qué unidades (filas/columnas) puede modificar. La variante `full` añade liberación de unidades no necesarias; `gov_mask` mantiene la máscara estricta. Las cabezas de clasificación son lineales por tarea y el router (versiones v1 y v2) decide la tarea en inferencia sin identificador explícito, usando reglas como Euclídea, Mahalanobis con covarianza de control, Mahalanobis cruda, coseno o estandarización por control.

El entrenamiento se realizó sobre seis tareas secuenciales con 152 muestras de train, 48 de validación y 48 de test por tarea, con cinco semillas. El techo de una sonda lineal sobre las mismas features (todos los datos a la vez) es 91,7 % intra-tarea y 76,7 % sobre las 24 clases, lo que acota el rendimiento alcanzable. No se documenta en la información disponible el número de tokens, la composición exacta del dataset más allá de Adamson Perturb-seq, ni si hubo RLHF/DPO (no aplica a una tarea de clasificación).

## Capacidades

- Clasificación de 24 knockdowns génicos (6 tareas x 4 clases) a partir de texto de cambios de expresión génica.
- Aprendizaje continuo con retención medida: FGT exactamente 0,00 con identidad de tarea en las cinco semillas.
- Enrutamiento sin identidad de tarea mediante router estadístico (v1 y v2) con FGT bajo 10 en 5/5 y 4/5 semillas respectivamente.
- Extracción de features reproducible: los checkpoints reconstruyen bloques aleatorios congelados a partir de la semilla y un checksum.
- Evaluación certificada según criterio ACC >= 85 y FGT <= 10 (3/5 semillas con `gov_mask` con task id).
- No soporta tool calling, function calling, agentes ni multi-step reasoning: es un artefacto de investigación para clasificación.
- Capacidades multilingües: no disponibles; la entrada es texto estructurado de genes.

## Casos de uso

- Investigación en olvido catastrófico: usar los checkpoints como referencia reproducible para comparar nuevos métodos de aprendizaje continuo contra `gov_mask` y `full` en el flujo Adamson.
- Validación de routers task-free: evaluar si un router estadístico (Euclídeo, Mahalanobis, coseno) sustituye a la etiqueta de tarea en pipelines de clasificación biológica secuencial.
- Reproducción de experimentos: el script `Study9-cellgemma-adamson-stream.py` y `results_adamson_stream.json` permiten recomponer exactamente las diez ejecuciones registradas.
- Benchmark de retención en biología computacional: medir FGT y ACC sobre las 24 clases con el techo de sonda lineal como referencia (91,7 % intra-tarea).
- Estudio de selección de unidades: analizar qué unidades modifica cada tarea y cómo la máscara `gov_mask` limita la interferencia entre perturbaciones disjuntas.
- Docencia y revisión metodológica: material para ilustrar el compromiso entre plasticidad y estabilidad en flujos de tareas con clases solapadas en el espacio de features.

## Benchmarks y rendimiento

Resultados publicados en la model card (cinco semillas, media ± desviación muestral, test):

| Setting | Method | ACC | FGT | last | certified |
|---|---|---|---|---|---|
| with task id | gov_mask | 80,35 ± 3,32 | 0,00 | 80,00 ± 11,56 | 3/5 |
| with task id | full | 76,88 ± 2,72 | 0,00 | 79,58 ± 7,42 | 2/5 |
| no task id | gov_mask + router v1 | 66,88 ± 3,75 | 7,92 ± 1,18 | 62,50 ± 10,72 | 0/5 |
| no task id | gov_mask + router v2 | 73,82 ± 7,56 | 7,58 ± 2,38 | 69,17 ± 14,24 | 1/5 |
| no task id | best baseline (replay) | 36,94 ± 8,07 | 45,67 ± 7,43 | 72,50 ± 11,54 | 0/5 |

Techo de sonda lineal sobre las mismas features: 91,7 % intra-tarea y 76,7 % sobre las 24 clases.

## Requisitos de hardware

- VRAM estimada: no disponible para los checkpoints (3,3 GB en disco); el consumo real depende de cargar `google/cellgemma-e4b` para extraer features.
- GPU recomendadas: no disponibles en la información proporcionada; el script de inferencia admite `cuda` o `cpu`.
- Compatibilidad con GPU de consumo: no confirmada; el backbone CellGemma determina el requisito.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; la inferencia se hace con PyTorch y `transformers` cargando el backbone y reconstruyendo los bloques desde el checkpoint.
- Latencia y throughput: no disponibles.
- Nota de reproducibilidad: el script verifica un checksum de los bloques aleatorios y falla si la versión de `torch` difiere.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-cellgemma-e4b-adamson-stream | No disponible (deltas sobre backbone) | No disponible | ACC 80,35 con task id; FGT 0,00 | No disponible | Hugging Face, 0 descargas |
| google/cellgemma-e4b (backbone) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Baselines de replay del mismo estudio | No disponible | No aplica | ACC 36,94; FGT 45,67 | No disponible | Incluidos en `results_adamson_stream.json` |

No se dispone de comparación con otros métodos de aprendizaje continuo fuera del propio estudio.

## Limitaciones y advertencias

- No es un modelo generativo utilizable de forma autónoma: requiere `google/cellgemma-e4b` para extraer features y respetar su licencia.
- La licencia del artefacto no está declarada; verificar términos antes de cualquier uso, incluido el comercial.
- El rendimiento depende fuertemente de la dificultad de la última tarea (semillas 124 y 127 fueron difíciles para todos los métodos).
- El enrutamiento sin identidad de tarea no alcanza el criterio de certificación en la mayoría de semillas (0/5 con v1, 1/5 con v2).
- El techo de sonda lineal (76,7 % sobre 24 clases) acota el rendimiento; no debe interpretarse como un modelo de propósito general.
- Riesgo de alucinación no aplica en sentido generativo, pero la clasificación puede ser errónea fuera de la distribución de Adamson Perturb-seq.
- Sesgos conocidos: no documentados en la información disponible.
- Los checkpoints no contienen el backbone; cargarlos sin el modelo base produce resultados inválidos.
- La reproducibilidad exige la misma versión de `torch`; el checksum falla en caso contrario.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-cellgemma-e4b-adamson-stream
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Código del estudio: https://github.com/frank-morales2020/AST/blob/main/cellgemma_topo_gov.ipynb
- Artículo: https://medium.com/ai-simplified-in-plain-english/one-backbone-three-frontiers-how-gemma-4-e4b-cellgemma-and-gemma-4-e4b-unesco-optimized-gguf-5d83a3f7cb20
