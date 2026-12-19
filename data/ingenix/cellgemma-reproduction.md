# ingenix/cellgemma-reproduction

## Resumen

CellGemma 32-Setting Perturbation Benchmark — Split & Evaluation Reproduction es un repositorio de código y metadatos de evaluación publicado por el usuario `ingenix` en Hugging Face, distribuido bajo licencia Apache 2.0. No contiene pesos de modelo: su propósito es reproducir de forma independiente los 32 ajustes de partición (split) y el pipeline de evaluación del modelo `google/cellgemma-e4b` sobre 10 conjuntos de datos públicos de transcriptómica de célula única (Genetic, Cytokine, Chemical y Clinical).

El repositorio incluye un manifiesto congelado de particiones (`splits/cellgemma_splits.json`) alineado con la Tabla A.9 del informe técnico de CellGemma, herramientas de auditoría y verificación de inversión lineal (NNLS), constructores de datasets públicos (Tahoe-100M, LINCS), un runner de inferencia con vLLM más `ExpressionDecoder` y un scorer agnóstico al modelo con métricas de la sección M.3 del paper (`Pop Δ`, `Pair Δ`, `CoD@20`, `r²@20`).

Su relevancia radica en que `google/cellgemma-e4b` no publica un JSON oficial de particiones, por lo que este repositorio permite evaluar el checkpoint de Google de forma reproducible y reporta los resultados de los 32 ajustes agrupados por modalidad y por nivel de procedencia de la recuperación del split (`exact`, `eqm6_locked`, `eqm6_partial`, `proxy`). El repositorio no redistribuye matrices de expresión ni pesos; los datos se reconstruyen localmente desde archivos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de benchmark y evaluación, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (solo código, metadatos de split y documentación) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia: es una suite de benchmark y reproducción. Su componente técnico principal es el manifiesto congelado de particiones `splits/cellgemma_splits.json`, que define splits de entrenamiento y evaluación para 10 datasets y 32 ajustes, con metadatos autocontenidos de compuestos SciPlex 3 y niveles de procedencia de recuperación del split (7 `exact`, 9 `eqm6_locked`, 9 `eqm6_partial`, 7 `proxy`). Incluye un verificador de disjointness de entidades (`audit_splits.py`) y un solver de inversión lineal NNLS (`verify_inversion.py`) para alinear los bundles preparados con `mean_delta_global.json` de `google/cellgemma-e4b`.

El pipeline de datos (`cellgemma_benchmark/data/`) descarga datasets públicos con un límite de auto-descarga de 100 GB, streaming por shards de Tahoe-100M, conversión directa de ficheros HDF5 LINCS `.gctx` y constructores de micro-pseudobulks según la Tabla M.4. La reproducción end-to-end (`recipes/reproduce_cellgemma.py`) ejecuta inferencia por lotes con vLLM (`T=0.7`, `top_k=64`, `top_p=0.95`, `max_tokens=8192`, `M=16`), aplica un parche de carga de `k_norm.weight` para el KV compartido de Gemma-4, emplea `ExpressionDecoder` con auditoría de signo y deduplicación en cuatro modos (`official`, `dedup`, `signclamp`, `halfrank`), un modo de compatibilidad de índice de decoder `+1` para SciPlex y sharding multi-GPU con fusión de shards. El scorer (`recipes/score_predictions.py`) es agnóstico al modelo e incluye líneas base de referencia (`Prior m16`, `Prior Δ`, `UB_sh`, `UB_hvf`) y una plantilla de modelo en NumPy/Pandas.

## Capacidades

- Reproducción determinista de 32 ajustes de partición de perturbación sobre 10 datasets públicos en cuatro modalidades: Genetic, Cytokine, Chemical y Clinical.
- Auditoría automática de estructura y disjointness de entidades de los splits.
- Verificación de inversión lineal NNLS frente a `mean_delta_global.json` de `google/cellgemma-e4b`.
- Inferencia por lotes con vLLM sobre el checkpoint `google/cellgemma-e4b` con parámetros de muestreo fijos y `M=16` micro-pseudobulks.
- Decodificación con `ExpressionDecoder` en cuatro modos de auditoría de signo y deduplicación.
- Evaluación con métricas de la sección M.3 del paper: `Pop Δ`, `Pair Δ`, `CoD@20` y `r²@20`.
- Líneas base de referencia independientes de la submission (`Prior m16`, `Prior Δ`, `UB_sh`, `UB_hvf`).
- Exportación opcional a `.h5ad` de los bundles preparados.
- Plantilla de modelo drop-in en NumPy/Pandas para integrar modelos alternativos en el scorer.
- No se documentan capacidades de generación de texto, visión, tool calling ni agentes.

## Casos de uso

- Evaluación reproducible de `google/cellgemma-e4b`: ejecutar `recipes/reproduce_cellgemma.py` sobre los 32 splits congelados para obtener métricas comparables con la Tabla A.9 del informe técnico, sin depender de un split oficial inexistente.
- Comparación de modelos de predicción de perturbación: usar el scorer agnóstico y la plantilla `models/template_model.py` para evaluar checkpoints propios bajo las mismas particiones y métricas (`Pop Δ`, `Pair Δ`, `CoD@20`, `r²@20`).
- Auditoría de integridad de splits en investigación: aplicar `audit_splits.py` para verificar disjointness de entidades antes de publicar resultados, evitando fugas de datos entre entrenamiento y evaluación.
- Reconstrucción local de datasets transcriptómicos: emplear los builders de Tahoe-100M y LINCS para regenerar los micro-pseudobulks (`M=16`) desde archivos upstream bajo sus términos originales.
- Análisis de fiabilidad del decoder: medir la tasa de signo incorrecto (`WS %`, 35,2 % macro en los 32 ajustes) y comparar los modos `official`, `dedup`, `signclamp` y `halfrank` para decidir la configuración de decodificación en producción.
- Despliegue de inferencia a escala con vLLM: usar el runner con sharding multi-GPU y `merge_shards.py` para evaluar el checkpoint en clústeres con varias GPU.
- Verificación de alineación de bundles: ejecutar `verify_inversion.py` para comprobar que los datos preparados localmente coinciden con la referencia de `mean_delta_global.json` antes de lanzar evaluaciones costosas.

## Benchmarks y rendimiento

Resultados reportados por el autor para `google/cellgemma-e4b` sobre los 32 ajustes congelados (`M=16` micro-pseudobulks), agrupados por modalidad:

| Modalidad | Splits | CG Pop Δ (§M.3) | Prior m16 Pop Δ | CG `dedup` Pop Δ | CG Pair Δ | Prior m16 Pair Δ | Prior Δ | Paper MS | Paper CG | WS % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Genetic | 8 | 0.429 | 0.357 | 0.455 | 0.530 | 0.529 | 0.531 | 0.413 | 0.502 | 34.7% |
| Cytokine | 8 | 0.272 | 0.231 | 0.292 | 0.372 | 0.383 | 0.370 | 0.292 | 0.386 | 37.0% |
| Chemical | 14 | 0.229 | 0.229 | 0.231 | 0.258 | 0.278 | 0.275 | 0.229 | 0.408 | 36.8% |
| Clinical | 2 | 0.153 | 0.104 | 0.161 | 0.201 | 0.161 | 0.152 | 0.137 | 0.406 | 19.6% |
| All 32 Macro | 32 | 0.285 | 0.254 | 0.298 | 0.351 | 0.360 | 0.355 | 0.285 | 0.426 | 35.2% |

Resultados agrupados por nivel de procedencia de la recuperación del split:

| Nivel de procedencia | Splits | CG Pop Δ (§M.3) | Prior m16 Pop Δ | CG Pair Δ | Prior m16 Pair Δ | Paper MS | Paper CG |
|---|---:|---:|---:|---:|---:|---:|---:|
| `exact` | 7 | 0.235 | 0.225 | 0.321 | 0.352 | 0.268 | 0.375 |
| `eqm6_locked` | 9 | 0.332 | 0.279 | 0.396 | 0.408 | 0.319 | 0.459 |
| `eqm6_partial` | 9 | 0.331 | 0.286 | 0.386 | 0.369 | 0.288 | 0.428 |
| `proxy` | 7 | 0.215 | 0.208 | 0.277 | 0.295 | 0.255 | 0.430 |
| All 32 Macro | 32 | 0.285 | 0.254 | 0.351 | 0.360 | 0.285 | 0.426 |

Hallazgos clave reportados: bajo `Pop Δ`, `google/cellgemma-e4b` supera a su propio prompt prior en 25 de 32 ajustes (0,285 frente a 0,254 macro; 0,298 con decodificación `dedup`). Bajo `Pair Δ`, la decodificación `official` queda por detrás de su prompt prior (0,351 frente a 0,360, ganando 15 de 32 ajustes), atribuido a un 35,2 % de salidas del decoder con signo incorrecto. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el runner emplea vLLM con sharding multi-GPU y fusión de shards (`recipes/merge_shards.py`), lo que indica despliegue en clústeres con varias GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (runner incluido en `recipes/reproduce_cellgemma.py`); no se documentan llama.cpp, Ollama ni TGI.
- Almacenamiento: el downloader incluye un límite de auto-descarga de 100 GB, lo que sugiere requisitos de disco del orden de decenas o cientos de GB para los datasets preparados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de predicción de perturbación de célula única; los únicos datos comparativos son frente a las líneas base internas (`Prior m16`, `Prior Δ`, `UB_sh`, `UB_hvf`) y las referencias del informe técnico de CellGemma (columnas Paper MS y Paper CG).

## Limitaciones y advertencias

- El repositorio no distribuye pesos ni matrices de expresión: solo código, metadatos de split y documentación. No es un modelo desplegable por sí mismo.
- Los splits no son oficiales: `google/cellgemma-e4b` no publica un JSON de particiones, por lo que 25 de los 32 ajustes se recuperan mediante inversión lineal o heurísticas (`eqm6_locked`, `eqm6_partial`, `proxy`) y solo 7 son `exact` (holdouts literales del paper).
- Los resultados `proxy` (7 splits) muestran métricas inferiores (Pop Δ 0,215) y menor fiabilidad de alineación con el paper.
- Tasa de signo incorrecto del decoder del 35,2 % en macro, que degrada `Pair Δ` por debajo del prompt prior; conviene usar el modo `dedup` o auditar el signo en producción.
- Los datos deben reconstruirse localmente desde archivos upstream bajo sus propios términos, que pueden restringir el uso comercial aunque el código sea Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No se documentan sesgos, idiomas ni riesgos de alucinación porque el artefacto no es un modelo generativo de texto.
- Las métricas reportadas son del autor del repositorio y no han sido verificadas de forma independiente en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ingenix/cellgemma-reproduction
- Checkpoint evaluado: `google/cellgemma-e4b` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Ficheros citados en el repositorio: `splits/cellgemma_splits.json`, `splits/audit_splits.py`, `splits/verify_inversion.py`, `splits/SPLITS.md`, `recipes/reproduce_cellgemma.py`, `recipes/merge_shards.py`, `recipes/score_predictions.py`, `models/template_model.py`, `cellgemma_benchmark/data/prepare_tahoe.py`, `prepare_lincs.py`, `prepare_all.py`, `export_test_h5ad.py`, `LICENSE`, `NOTICE`
