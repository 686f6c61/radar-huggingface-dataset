# ahrazzle/aletheia-vacuity-radar

## Resumen

`aletheia-vacuity-radar` es un micro-modelo especializado de 667.215 parámetros desarrollado por Moissanite Labs / Foundation-0 dentro de la colección Aletheia de especialistas verificados. Su función es detectar "vacuidad" en código de verificación: casos en los que un test, una aserción o una prueba en Lean 4 pasa sin demostrar realmente nada, ya sea por tautologías, aserciones vacías, saltos silenciosos, escapes de axiomas o gaming de métricas. Clasifica fragmentos de hasta 48 líneas en una categoría `CLEAN` más 12 clases de fallo de vacuidad, y además localiza las líneas sospechosas dentro del fragmento.

El modelo es deliberadamente diminuto: 0,6592 MiB de pesos INT8, inferencia íntegramente en CPU y sin dependencia de GPU. Emplea una arquitectura híbrida de convoluciones 1D dilatadas sobre características estructurales por línea, un bag hasheado de n-gramas de caracteres y tokens, y atención aditiva sobre líneas. Se distribuye con pesos empaquetados en JSON base64 sin pickle, con verificación de integridad SHA-256, lo que reduce la superficie de ataque en pipelines de análisis estático.

Su relevancia actual radica en el nicho: la verificación automática de pruebas es un problema creciente en entornos de CI/CD y en asistentes de código que generan tests. Un detector ligero, determinista y de bajísima latencia (p50 de 3,06 ms en un Intel Core i9-11900H) permite integrarlo como filtro previo en pipelines sin coste apreciable de infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conv1D dilatada híbrida (d=1, 2; d_model=224) + bag hasheado (768) + atención sobre líneas |
| Parámetros totales | 667.215 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | fragmentos de hasta 48 líneas de código |
| Tipos de cuantización | INT8 simétrico por canal (solo pesos); sesgos y LayerNorm en FP32 |
| Idiomas soportados | inglés (metadatos); el contenido analizado es código Python y Lean 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON base64 sin pickle (`m2_radar_int8.json`), payload INT8 de 691.245 B |

## Arquitectura y entrenamiento

El modelo combina tres vías de representación. Por un lado, 40 características estructurales y de palabras clave por línea procesadas mediante convoluciones 1D dilatadas con `dilation=1` y `dilation=2` sobre una dimensión de modelo de 224. Por otro, un bag hasheado de 768 dimensiones construido a partir de n-gramas de caracteres (3 a 5) y tokens. Finalmente, una capa de atención aditiva sobre líneas (semilla 42) que permite localizar los tramos sospechosos y producir la predicción de span por línea.

El conjunto de evaluación consta de 1.915 fragmentos divididos en 637/639/639 para train/val/test, con 143 grupos de origen, nombres de fichero y hashes de contenido disjuntos entre particiones. La evaluación se realiza sobre 639 fragmentos de test, de los cuales 182 son ofuscados, 64 son capturas reales de auditoría y 211 son fragmentos limpios reales; 428 tienen anotación de span. No se documenta en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO; el entrenamiento multi-semilla y la calibración completos se ejecutaron en 35,95 s en CPU.

La cuantización es de solo pesos en INT8 simétrico por canal, con paridad verificada frente a FP32: acuerdo de etiquetas de 1,0000 y error absoluto máximo de probabilidad de 0,006188. La carga es fail-closed, sin `torch.load` ni pickle, con `O_NOFOLLOW` y doble verificación mediante `SHA256SUMS` y metadatos de `config.json`.

## Capacidades

- Clasificación multi-clase de vacuidad en fragmentos de código Python y Lean 4 en 13 categorías: `CLEAN` más 12 clases de fallo (`V01_TAUTOLOGY`, `V02_SELF_THROW_R5`, `V03_HARDCODED_PASS`, `V04_SILENT_SKIP`, `V05_FLOAT_IN_EXACT_Q`, `V06_BARE_ASSERT_R4`, `V07_EVAL_REFLECTION_BYPASS`, `V08_NONSTRICT_JSON_BOOL`, `V09_UNBOUNDED_IO_OR_MOCK_LEAK`, `V10_LEAN_AXIOM_ESCAPE`, `V11_METRIC_GAMING_OR_LEAK`, `V12_DEAD_MUTANT_ORACLE`).
- Localización de spans sospechosos por línea con precisión Top-3 del 99,07% sobre 428 fragmentos anotados.
- Abstención explícita con etiquetas `CLEAN`, `SUSPECT` y `UNCERTAIN`.
- Detección robusta frente a ofuscación: recall de 0,9451 en fragmentos ofuscados.
- Inferencia en CPU con latencia p50 de 3,0611 ms y p99 de 7,2306 ms.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre; es un clasificador especializado, no un modelo generativo de propósito general.
- Capacidad multilingüe limitada a código en Python y Lean 4; los metadatos declaran únicamente inglés.

## Casos de uso

- Filtro previo en pipelines de CI/CD: antes de ejecutar la suite de tests, el modelo marca fragmentos de test sospechosos de ser vacuos, permitiendo revisión humana o bloqueo de merge con una latencia inferior a 10 ms por fragmento.
- Auditoría de tests generados por LLM: cuando un asistente de código produce tests automáticamente, el modelo detecta casos como `V03_HARDCODED_PASS` o `V06_BARE_ASSERT_R4` que pasan sin validar el comportamiento real.
- Revisión de pruebas en Lean 4: la clase `V10_LEAN_AXIOM_ESCAPE` identifica teoremas que escapan del sistema de axiomas permitido, un fallo crítico en verificación formal.
- Detección de gaming de métricas en investigación: `V11_METRIC_GAMING_OR_LEAK` señala código que infla métricas de evaluación o filtra información del conjunto de test, útil en revisiones de reproducibility.
- Análisis estático en entornos sin GPU: al ejecutarse íntegramente en CPU con 0,66 MiB de pesos, puede desplegarse en runners de CI modestos, contenedores ligeros o portátiles de desarrollo sin infraestructura adicional.
- Pre-filtro en herramientas de revisión de código: integrado como paso previo a revisores humanos, reduce el volumen de fragmentos que requieren inspección manual gracias a su abstención `UNCERTAIN` y a la localización de líneas sospechosas.
- Detección de mutantes muertos: `V12_DEAD_MUTANT_ORACLE` identifica oráculos de test que no discriminan mutaciones, apoyando estrategias de mutation testing.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test disjunto (n=639; ofuscados n=182; capturas reales n=64; limpios reales n=211; con span n=428):

| Modelo | Params | Macro-F1 | Macro-AUROC | Recall ofuscado | F1 ofuscado | Recall capturas reales (n=64) | FPR limpios (n=211) | Top-3 línea (n=428) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline regex congelado | 0 | 0,4610 | 0,6981 | 0,1154 | 0,1538 | 0,6875 | 0,3318 | 0,8528 |
| Baseline lineal TF-IDF | — | 0,5130 | 0,9703 | 0,5824 | 0,7186 | 0,9844 | 0,0332 | n/a |
| Baseline MLP estructural | 141.133 | 0,4096 | 0,8442 | 0,2692 | 0,3131 | 1,0000 | 0,3886 | n/a |
| `aletheia-vacuity-radar` (promovido) | 667.215 | 0,9109 | 0,9928 | 0,9451 | 0,8709 | 0,9688 | 0,1943 | 0,9907 |
| Control nulo con etiquetas permutadas | 667.215 | 0,0418 | — | — | — | — | — | — |

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo no requiere GPU y fuerza `CUDA_VISIBLE_DEVICES=""`.
- GPU recomendadas: ninguna; el diseño es CPU-only.
- Cabe en cualquier CPU consumer; la latencia medida corresponde a un Intel Core i9-11900H (p50 3,0611 ms, p99 7,2306 ms).
- Huella de pesos: 691.245 B (0,6592 MiB) en payload INT8 binario; 909.537 B (0,8674 MiB) en JSON base64 sin pickle.
- Opciones de despliegue: runtime Python 3 con `torch` (CPU) y `numpy`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Dependencias mínimas y superficie de carga endurecida: sin pickle ni `torch.load`, con verificación SHA-256 y `O_NOFOLLOW`.

## Comparativa con modelos similares

| Modelo | Params | Macro-F1 | Recall ofuscado | FPR limpios | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `aletheia-vacuity-radar` | 667.215 | 0,9109 | 0,9451 | 0,1943 | Apache 2.0 | Hugging Face |
| Baseline lineal TF-IDF | — | 0,5130 | 0,5824 | 0,0332 | no disponible | baseline interno |
| Baseline MLP estructural | 141.133 | 0,4096 | 0,2692 | 0,3886 | no disponible | baseline interno |
| Baseline regex congelado | 0 | 0,4610 | 0,1154 | 0,3318 | no disponible | baseline interno |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada; las alternativas listadas son baselines internos del propio autor.

## Limitaciones y advertencias

- El modelo solo procesa fragmentos de hasta 48 líneas; fragmentos más largos deben dividirse, lo que puede romper el contexto estructural de la prueba.
- Está especializado en Python y Lean 4; no se documenta soporte para otros lenguajes.
- La tasa de falsos positivos en fragmentos limpios reales es del 19,43%, notablemente superior al 3,32% del baseline TF-IDF; en producción conviene usar la abstención `UNCERTAIN` para derivar casos dudosos a revisión humana.
- La precisión en fragmentos ofuscados es de 0,8075, inferior al recall de 0,9451; existe riesgo de sobre-marcado en código legítimamente ofuscado o generado.
- El conjunto de evaluación es pequeño (n=639) y proviene de un único autor; no hay validación externa independiente documentada.
- Los datos de eficiencia energética son telemetría provisional no controlada en portátil, sin medición de potencia ni temperatura; no deben citarse como afirmación de eficiencia.
- No es un modelo generativo: no produce explicaciones, solo etiquetas y spans; cualquier justificación textual debe generarla un sistema externo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea en patrones de vacuidad no representados en el conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-vacuity-radar
- Colección Aletheia: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-vacuity-radar/blob/main/LICENSE
