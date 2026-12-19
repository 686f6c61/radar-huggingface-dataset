# ar10067/graph-ann-learned-stopping

## Resumen

`ar10067/graph-ann-learned-stopping` es un conjunto de modelos ligeros (MLP y LightGBM, con un transformer profesor) que predicen cuándo detener una búsqueda aproximada de vecinos más cercanos (ANN) sobre grafos, como HNSW, Vamana o NSG. En cada punto de control (cada 128 evaluaciones de distancia en la capa base) leen 24 características del estado de búsqueda y estiman cuántos vecinos verdaderos del top-k se encontrarán en las siguientes 128 y 512 evaluaciones. La búsqueda se detiene cuando la ganancia predicha cae por debajo de un umbral τ calibrado para alcanzar un recall objetivo.

Es un proyecto de curso de NYU CS-GY 6913 que replica y amplía Li et al. (SIGMOD 2020, *Improving Approximate Nearest Neighbor Search through Learned Adaptive Early Termination*), añadiendo destilación de transformer a MLP, transferencia entre tipos de grafo y tres conjuntos de datos adicionales (GIST1M, DBpedia-OpenAI-1M y Yandex Text-to-Image). Su relevancia radica en que el modelo recomendado (`mlp_distilled`) tiene solo 1.362 parámetros y ocupa unos 6 KB, con una implementación en C++ de ~1,2 µs por llamada, lo que permite integrar terminación temprana aprendida en un motor de búsqueda sin coste apreciable.

No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural. Es un componente de decisión para sistemas de recuperación vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (24 → 32 → 16 → 2) destilado de un transformer; también LightGBM y baselines |
| Parametros totales | 1.362 (MLP destilado); 534.658 (transformer profesor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 8 puntos de control en el transformer profesor |
| Tipos de cuantizacion | No disponible (pesos en float32; `mlp.bin` empaqueta pesos y normalización) |
| Idiomas soportados | No aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `mlp.pt`, `teacher.pt` (PyTorch), `mlp.bin` (binario para C++), `model*.txt` (LightGBM), `config.json`, `calib.json` |

## Arquitectura y entrenamiento

El modelo recomendado, `mlp_distilled`, es un perceptrón multicapa de tres capas (24 → 32 → 16 → 2) con 1.362 parámetros, destilado a partir de un transformer profesor de 4 capas, `d_model` 128, 4 cabezas y FF 256 (534.658 parámetros) que opera sobre los últimos 8 puntos de control de la consulta. La entrada son 24 características crudas del estado de búsqueda: trabajo transcurrido (`ndis`, expansiones, tamaño de frontera, evaluaciones desde el último cambio del top-k, k), ratios de distancia al k-ésimo resultado actual, escalas absolutas, conteos de inserción y cambios del k-ésimo distancia, rotación de resultados y flags de historial ausente en los retardos 1, 2 y 4. El propio modelo aplica transformaciones `log1p`/`log` y z-normalización.

Se incluyen variantes de ablación: `mlp_sup` (entrenado directamente con etiquetas), `lgbm_gain` (LightGBM por horizonte), `darth_recall` (baseline estilo DARTH que predice el recall actual), `li_budget` y `lgbm_retarget` (baselines de Li et al.) y dos baselines no aprendidos (`baseline_fixed_budget`, `baseline_patience`). El entrenamiento usa trazas instrumentadas de SIFT1M (1M vectores de 128 dimensiones, L2, k = 100) generadas con HNSW, Vamana y NSG, con conjuntos de transferencia entre grafos. Para GIST1M (960-d), DBpedia-OpenAI-1M (1536-d, normalizado a unidad) y Yandex T2I (200-d, consultas de texto reducidas a 201-d vía MIPS→L2) solo hay conjunto `pooled`. Existe una variante `k100_nobeam` de GIST1M entrenada sin las dos características dependientes del haz (`frontier_size`, `r_frontier_min` anuladas) para comportarse igual con cualquier ancho de haz.

## Capacidades

- Predicción de ganancia futura de recall en dos horizontes (128 y 512 evaluaciones) a partir de 24 características del estado de búsqueda.
- Decisión de parada temprana mediante umbral τ calibrado por conjunto de datos, k, grafo y recall objetivo (0,95 o 0,99).
- Transferencia entre tipos de grafo (HNSW, Vamana, NSG) y entre conjuntos de datos (SIFT1M → GIST1M con recalibración de τ).
- Inferencia en C++ sin dependencias (`cpp/mlp_student.hpp`), ~1,2 µs por llamada en un Xeon a 2,2 GHz, con coincidencia de 5e-7 frente a PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de decisión.

## Casos de uso

- Motor de búsqueda vectorial en producción: integrar `mlp_distilled` en el bucle de búsqueda HNSW para detener la expansión cuando la ganancia esperada de recall cae por debajo de τ, reduciendo evaluaciones de distancia manteniendo el recall objetivo (0,95 o 0,99).
- Recuperación aumentada (RAG) sobre bases de embeddings: usar la parada aprendida para acelerar la recuperación de pasajes en DBpedia-OpenAI-1M (1536-d, normalizado) sin degradar la calidad del top-k.
- Búsqueda de imágenes por similitud: aplicar el modelo calibrado sobre GIST1M (960-d) o Yandex T2I (consultas de texto contra embeddings de imagen) para reducir latencia en servicios de búsqueda visual.
- Sistemas con presupuesto de latencia estricto: sustituir el presupuesto fijo (`baseline_fixed_budget`) por la parada aprendida, que adapta el número de evaluaciones por consulta según la dificultad observada.
- Evaluación y benchmarking de índices ANN: usar las trazas y los modelos como referencia para comparar políticas de terminación (fija, paciencia, DARTH, Li et al.) en términos de recall frente a evaluaciones.
- Despliegue embebido o en el borde: el binario `mlp.bin` de ~6 KB y la cabecera C++ sin dependencias permiten incorporar la política de parada en motores nativos o dispositivos con recursos limitados.
- Transferencia entre grafos: reutilizar los pesos entrenados en SIFT1M sobre un grafo distinto (Vamana, NSG) recalibrando solo τ con 5.000 consultas de calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de recall y archivos de resultados (`results/week5_gist_xsift*/operating_points.csv`, `calib_*.json` con `cal_recall`, `cal_ndis`, `met_on_cal`), pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: despreciable. El MLP destilado ocupa ~6 KB y el transformer profesor ~2 MB; la memoria dominada por el índice ANN (no por el modelo).
- GPU recomendadas: no se requiere GPU; la inferencia en CPU es suficiente (~1,2 µs por llamada en un Xeon a 2,2 GHz).
- Cabe en cualquier GPU de consumo e incluso en CPU embebida; no hay requisitos de VRAM relevantes.
- Opciones de despliegue: PyTorch (`modeling.py`, `load_mlp`, `stop_score`), C++ sin dependencias (`cpp/mlp_student.hpp` con `mlp.bin`), LightGBM para las variantes `lgbm_*`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~1,2 µs por llamada en C++ en un Xeon a 2,2 GHz; el coste total de la búsqueda depende del índice y del número de puntos de control evaluados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlp_distilled` (este repo) | MLP destilado | 1.362 | No aplica | MIT | Hugging Face + C++ |
| `teacher` (este repo) | Transformer | 534.658 | 8 checkpoints | MIT | Hugging Face |
| `lgbm_gain` (este repo) | LightGBM | No disponible | No aplica | MIT | Hugging Face |
| Li et al. (SIGMOD 2020) | LightGBM sobre características + vector de consulta | No disponible | No aplica | No disponible | Paper y código original |
| DARTH-style (`darth_recall`) | LightGBM que predice recall actual | No disponible | No aplica | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Los umbrales τ son específicos del conjunto de datos, k y grafo; reutilizar un modelo en otro contexto exige recalibrar τ.
- El modelo no es un LLM: no genera texto, no procesa lenguaje natural y no tiene capacidades de razonamiento simbólico.
- Las características dependientes del haz (`frontier_size`, `r_frontier_min`) limitan la variante estándar a un ancho de haz concreto; para otros anchos debe usarse `k100_nobeam`.
- El transformer profesor y el MLP se entrenaron con trazas de SIFT1M (k = 100); el rendimiento en otros conjuntos depende de la transferencia y de la recalibración.
- Riesgo de degradación del recall si τ se calibra mal o si la distribución de consultas difiere de la de calibración.
- Licencia MIT: permite uso comercial, pero no hay garantías ni soporte del autor.
- Proyecto de curso académico con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no garantizados.
- No se han publicado benchmarks en la información disponible, por lo que no se pueden verificar afirmaciones de rendimiento frente a baselines.

## Enlaces

- Hugging Face: https://huggingface.co/ar10067/graph-ann-learned-stopping
- Repositorio de código, notebooks y resultados: https://github.com/arrxy/graph-ann
- Paper de referencia: Li et al., SIGMOD 2020, *Improving Approximate Nearest Neighbor Search through Learned Adaptive Early Termination*
- Conjuntos de datos citados: SIFT1M, GIST1M, `KShivendu/dbpedia-entities-openai-1M`, Yandex Text-to-Image
