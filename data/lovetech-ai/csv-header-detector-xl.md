# lovetech-ai/csv-header-detector-xl

## Resumen

`lovetech-ai/csv-header-detector-xl` es un modelo de clasificación tabular especializado en detectar si la primera fila de un CSV es una cabecera y en inferir el esquema de tablas. Lo desarrolla el usuario lovetech-ai y se publica bajo licencia Apache 2.0 con pesos en formato ONNX (FP32 e INT8) más un artefacto auxiliar de proyección PCA.

El modelo combina representaciones contextuales de celdas obtenidas con `intfloat/multilingual-e5-large` (proyectadas de 1024 a 384 dimensiones mediante `pca_384.npz`) con una cabeza ONNX 2D denominada Axial-Relational, calibrada para clasificación tabular. La propuesta resuelve un problema clásico de ingesta de datos: decidir automáticamente si un fichero delimitado tiene cabecera y qué estructura tiene, en tablas multilingües y con esquemas no vistos durante el entrenamiento.

Es relevante porque declara métricas altas en condiciones estrictamente zero-shot: 99,69 % de exactitud en su suite de estrés de 33 idiomas (99,93 % pairwise, ECE 0,0011) y 99,02 % en el subconjunto All-String de WikiTableQuestions. El repositorio ocupa 0,0 GB según Hugging Face y la model card indica un tamaño conjunto de aproximadamente 570 MB contando el encoder contextual. El modelo tiene 12 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder contextual multilingüe (`intfloat/multilingual-e5-large`) con proyección PCA 1024→384 + cabeza ONNX 2D Axial-Relational |
| Parametros totales | No disponible (la model card no declara recuento de parámetros; indica ~570 MB de artefactos conjuntos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (`model_fp32.onnx`, 29,63 MB) e INT8 (`model_int8.onnx`, 7,92 MB) de la cabeza; el encoder se ejecuta en BF16 en CUDA, MPS o CPU |
| Idiomas soportados | Multilingüe: en, de, fr, es, pt, it, nl, sv, pl, tr, hu, ru, uk, bg, el, ar, he, hi, th, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_int8.onnx`) + `pca_384.npz` + `predictor.py` |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en dos etapas. Primero, cada celda de la tabla se codifica con el encoder multilingüe `intfloat/multilingual-e5-large`, que se ejecuta automáticamente en CUDA BF16, MPS o CPU. Después, las representaciones de 1024 dimensiones se reducen a 384 mediante la matriz PCA entrenada `pca_384.npz` (1,50 MB). Sobre esas representaciones actúa una cabeza de clasificación ONNX 2D Axial-Relational calibrada, con dos variantes: FP32 (29,63 MB, selección automática en GPU vía `CUDAExecutionProvider`, ROCm, DirectML o CoreML) e INT8 (7,92 MB, selección automática en CPU). La extracción de características 2D se implementa en `predictor.py` (v3.0), con funciones `predict_rows` y `predict_rows_batch`.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Sí menciona que la cabeza está calibrada (ECE de 0,0011 en la suite de estrés) y que los benchmarks presentados son estrictamente held-out, sin contacto con entrenamiento, validación ni calibración. El autor también indica que el modelo pertenece a una familia de cuatro variantes (tiny, small, large y xl) que comparten el mismo esquema de despliegue ONNX en GPU y CPU.

## Capacidades

- Detección de cabecera en CSV: decide si la primera fila es cabecera o dato, incluyendo ficheros nativos sin cabecera.
- Inferencia de esquema tabular: clasificación pairwise entre filas para determinar la estructura de la tabla.
- Procesamiento multilingüe en 22 idiomas declarados, con soporte explícito de escrituras no latinas (búlgaro, ucraniano, hebreo, coreano, tailandés) y de idiomas no vistos durante el entrenamiento (sueco, húngaro, coreano, tailandés).
- Manejo de tablas cortas (2–4 filas) y tablas anchas (64 o más columnas), con 100 % de exactitud declarada en el régimen ancho.
- Cabeceras numéricas (años, bins, ejes numéricos) con 99,10 % de exactitud en el benchmark correspondiente.
- Inferencia por lotes en GPU y CPU mediante ONNX Runtime, con selección automática de proveedor de ejecución.
- Salida calibrada: la model card reporta ECE de 0,0011 en la suite de estrés y umbrales de cobertura (99,77 % de exactitud al 99,85 % de cobertura en la banda [0,35, 0,65]).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso. Es un clasificador tabular.

## Casos de uso

- Ingesta automatizada de ficheros CSV en pipelines ETL: el modelo decide si la primera fila es cabecera antes de cargar los datos en un data warehouse, evitando que nombres de columna se traten como registros y que registros se traten como columnas.
- Limpieza de datos abiertos multilingües: con 99,40 % de exactitud en escrituras no latinas y 98,93 % en idiomas no vistos, es adecuado para catalogar ficheros de portales open data de distintos países sin reglas específicas por idioma.
- Detección de cabeceras numéricas en series temporales: para ficheros donde la cabecera son años o bins (99,10 % de exactitud declarada), un caso frecuente en datasets estadísticos y financieros.
- Procesamiento de tablas científicas de Rdatasets: con 100 % de exactitud declarada en 400 vistas de 200 CSV científicos, sirve para normalizar repositorios de datos académicos antes de su análisis.
- Enriquecimiento de catálogos de datos empresariales: con 98,74 % en dominios empresariales/SQL/open data con esquemas no vistos, permite inferir la estructura de tablas internas desconocidas antes de asignar metadatos.
- Despliegue en servidores con GPU para ingesta por lotes: la cabeza FP32 procesa 0,74 ms por tabla en lotes sobre RTX 3090 y 6,20 ms para lotes 16×64, lo que permite procesar miles de tablas por segundo en pipelines de gran volumen.
- Ejecución en CPU sin GPU: la variante INT8 tarda 9,75 ms por tabla 16×8 en un solo hilo de CPU, adecuada para servicios ligeros o entornos sin acelerador.
- Clasificación de ficheros delimitados en herramientas de BI y notebooks: el artefacto `predictor.py` expone `predict_rows` y `predict_rows_batch` para integrarse en código Python sin dependencias de PyTorch en la cabeza.

## Benchmarks y rendimiento

Todos los resultados son zero-shot estrictamente held-out según la model card.

| Benchmark | Vistas | Exactitud | Pairwise | ECE |
|---|---:|---:|---:|---:|
| Suite de estrés Phase 2 (33 idiomas) | 90.174 | 99,69 % | 99,93 % | 0,0011 |
| All-String Test Slice | 52.641 | 99,53 % | — | — |
| Cabeceras no vistas | 31.003 | 99,33 % | — | — |
| Cabeceras numéricas | 7.570 | 99,10 % | — | — |
| Tablas cortas (2–4 filas) | 32.438 | 99,42 % | — | — |
| Tablas anchas (64+ columnas) | 2.984 | 100,00 % | — | — |
| Idiomas no vistos (sv, hu, ko, th) | 3.736 | 98,93 % | — | — |
| Escrituras no latinas (bg, uk, he, ko, th) | 4.686 | 99,40 % | — | — |
| WTQ All-String | 2.442 | 99,02 % | 99,47 % | 0,0088 |
| WTQ Full / Short | 4.216 | 98,39 % | 99,15 % / 98,67 % | 0,0148 |
| Pollock Wild | 52 | 100,00 % | 100,00 % | 0,0026 |
| Rdatasets Full | 400 | 100,00 % | 100,00 % | 0,0018 |
| Rdatasets All-String | 218 | 99,08 % | 100,00 % | 0,0099 |
| Real Clean OOD (esquemas no vistos) | 3.004 | 98,74 % | 99,40 % | 0,0070 |
| Real Clean All-String (esquemas no vistos) | 1.370 | 98,98 % | 99,85 % | 0,0067 |

Comparación declarada en la model card: +10,36 % sobre un 1D DistilBERT (88,57 %) en idiomas no vistos y +11,35 % sobre el mismo baseline (88,05 %) en escrituras no latinas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. La model card indica ~570 MB de artefactos conjuntos; la cabeza ONNX ocupa 29,63 MB en FP32 y 7,92 MB en INT8, y el encoder `intfloat/multilingual-e5-large` añade la mayor parte del consumo.
- GPU recomendadas: la model card reporta latencias sobre RTX 3090 (0,74 ms/tabla en lotes 16×8 y 6,20 ms para 16×64). No especifica H100, A100 ni otras.
- Cabe en GPU de consumo: sí, RTX 3090 está documentada; no se indican otras tarjetas de consumo.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider`, ROCm, DirectML o CoreML en GPU, y `CoreMLExecutionProvider`/CPU con la variante INT8; el encoder puede ejecutarse en CUDA BF16, MPS o CPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: cabeza FP32 en RTX 3090 a 0,74 ms/tabla (lote 16×8); cabeza INT8 en CPU de un hilo a 9,75 ms/tabla (16×8); 16,68 ms en CPU de un hilo para FP32 en 16×8. La familia small alcanza ~4.100 tablas/s en GPU según la tabla comparativa del autor.

## Comparativa con modelos similares

| Modelo | Tamano INT8 / FP32 | Exactitud test (pairwise) | WTQ All-Str | No latino | Despliegue |
|---|---:|---:|---:|---:|---|
| `csv-header-detector-tiny` | 6,80 MB / 23,5 MB | 99,22 % (99,68 %) | 98,61 % | 95,86 % | GPU + CPU ONNX |
| `csv-header-detector-small` | 17,85 MB / 63,3 MB | 99,29 % (99,77 %) | 98,61 % | 97,65 % | GPU + CPU ONNX |
| `csv-header-detector-large` | 148,7 MB / 291,4 MB | 99,55 % (99,90 %) | 98,98 % | 99,00 % | GPU + CPU ONNX |
| `csv-header-detector-xl` (este) | ~570 MB | 99,69 % (99,93 %) | 99,02 % | 99,40 % | GPU + CPU (PyTorch + ONNX) |
| 1D DistilBERT (baseline del autor) | No disponible | 88,05 % (no latino) / 88,57 % (idiomas no vistos) | No disponible | 88,05 % | No disponible |

Las tres variantes pequeñas de la familia están disponibles en Hugging Face y comparten licencia Apache 2.0. Todas ejecutan en GPU y CPU con pesos FP32 e INT8.

## Limitaciones y advertencias

- La model card no documenta sesgos por idioma, dominio o tipo de tabla más allá de las métricas agregadas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la decisión de cabecera; las métricas declaradas no son del 100 % en tablas cortas, idiomas no vistos ni esquemas desconocidos (98,39 %–99,10 % en esos regímenes).
- Longitud de contexto no declarada; el número máximo de filas o columnas procesables no está especificado en la información disponible.
- El modelo depende de `intfloat/multilingual-e5-large`, cuyos términos y licencia deben verificarse por separado; el repo de `xl` declara Apache 2.0 pero la licencia del encoder aguas arriba no se detalla en la model card.
- El repositorio de Hugging Face ocupa 0,0 GB, mientras la model card menciona ~570 MB de artefactos; conviene verificar los ficheros realmente publicados antes de asumir el tamaño.
- Solo 12 descargas y 0 likes: no hay evidencia comunitaria de validación independiente de las métricas declaradas.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso; cualquier uso que requiera esas capacidades debe combinarse con otro modelo.
- La model card está parcialmente truncada en la información proporcionada (la línea final sobre latencias de la cabeza ONNX queda cortada), por lo que algunos datos de rendimiento de la tabla de familia pueden estar incompletos.
- Las métricas proceden únicamente del autor; no se han reproducido de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-xl
- Variante tiny: https://huggingface.co/lovetech-ai/csv-header-detector-tiny
- Variante small: https://huggingface.co/lovetech-ai/csv-header-detector-small
- Variante large: https://huggingface.co/lovetech-ai/csv-header-detector-large
- Encoder base: `intfloat/multilingual-e5-large` (referenciado en la model card, sin URL explícita en la información disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
