# lovetech-ai/csv-header-detector-xl

## Resumen

`csv-header-detector-xl` es un modelo de clasificación tabular desarrollado por lovetech-ai que determina si la primera fila de un fichero CSV contiene cabeceras (nombres de columna) o datos, y realiza inferencia de esquema asociada. Es el miembro de mayor precisión de la familia `csv-header-detector-*`, pensado para pipelines de ingesta de datos en servidor o GPU donde priman la exactitud absoluta y la calibración.

Técnicamente combina representaciones contextuales de celda multilingües mediante `intfloat/multilingual-e5-large` (1024 dimensiones, proyectadas a 384 con una matriz PCA entrenada) con una cabeza ONNX 2D Axial-Relational calibrada (7,92 MB en INT8 por defecto, 29,63 MB en FP32). El resultado es un detector con 99,69 % de precisión en su suite de estrés de 33 idiomas, 99,40 % en escrituras no latinas y 99,02 % en tablas reales all-string de WikiTableQuestions en régimen zero-shot.

Su relevancia radica en cubrir un problema clásico y mal resuelto de la ingesta de datos (detección de cabeceras en CSV heterogéneos, multilingües y con esquemas no vistos) con una calibración muy ajustada (ECE de 0,0011) y cobertura de 23 idiomas, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza 2D Axial-Relational ONNX sobre representaciones contextuales de `intfloat/multilingual-e5-large` + proyección PCA 1024→384 |
| Parámetros totales | No disponible (el repo pesa 0,0 GB y la cabeza ONNX ocupa 7,92 MB INT8 / 29,63 MB FP32; el encoder E5-large se carga aparte) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 calibrado (por defecto) y FP32 |
| Idiomas soportados | Multilingüe: en, de, fr, es, pt, it, nl, sv, pl, tr, hu, ru, uk, bg, el, ar, he, hi, th, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`), matriz PCA en `pca_384.npz`, script `predictor.py` |

## Arquitectura y entrenamiento

El modelo no es un transformer monolítico: es un pipeline de dos etapas. Primero, cada celda del CSV se codifica con `intfloat/multilingual-e5-large` (encoder multilingüe de 1024 dimensiones) y se proyecta a 384 dimensiones mediante una matriz PCA entrenada, incluida en el repositorio como `pca_384.npz` (1,50 MB). Después, esas representaciones se organizan en una rejilla 2D (filas × columnas) y se procesan con una cabeza Axial-Relational en ONNX que aplica atención axial sobre filas y columnas para capturar dependencias tanto horizontales como verticales dentro de la tabla.

La cabeza se distribuye en dos precisiones: `model_int8.onnx` (7,92 MB, calibrado, 9,75 ms en CPU de 1 hilo para una tabla 16×8) y `model_fp32.onnx` (29,63 MB, 16,68 ms en las mismas condiciones). El encoder E5-large se carga automáticamente vía `transformers` en GPU BF16 o CPU FP32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; sí se menciona una fase de calibración para el INT8 y una suite de estrés de 33 idiomas con 90.174 vistas.

## Capacidades

- Detección binaria de cabecera en CSV: decide si la primera fila es cabecera o dato.
- Inferencia de esquema (schema inference) asociada a la detección.
- Clasificación tabular 2D con atención axial sobre filas y columnas, no solo por celda aislada.
- Multilingüe real: 23 idiomas declarados, con evaluación específica en lenguas no vistas (`sv`, `hu`, `ko`, `th`) y escrituras no latinas (`bg`, `uk`, `he`, `ko`, `th`).
- Manejo de tablas cortas (2–4 filas), anchas (64+ columnas), cabeceras numéricas (años, bins) y tablas all-string.
- Calibración de probabilidades (ECE de 0,0011 en la suite principal), útil para umbrales y bandas de confianza.
- Ejecución vía ONNX Runtime, con opción INT8 o FP32.
- No se documentan tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Ingesta automatizada de datos en servidor: el modelo decide si la primera fila de cada CSV es cabecera antes de cargarlo en un data lake o warehouse, con 99,69 % de precisión en la suite de estrés de 33 idiomas y ECE de 0,0011 para fijar umbrales de confianza.
- Pipelines ETL multilingües: al cubrir 23 idiomas y obtener 98,93 % en lenguas no vistas, es adecuado para ingesta de ficheros procedentes de mercados europeos, árabes y asiáticos sin reglas por idioma.
- Validación de esquemas en sistemas de integración: con 99,33 % en cabeceras nunca vistas y 98,74 % en esquemas OOD reales, sirve para comprobar si un CSV entrante respeta el esquema esperado antes de procesarlo.
- Limpieza de datos científicos y open data: con 100 % en Rdatasets (400/400) y 100 % en Pollock Wild (52/52), es apto para ingesta de repositorios académicos y portales de datos abiertos con ficheros heterogéneos y sin cabecera.
- Procesamiento batch en GPU: al combinar E5-large en BF16 con una cabeza ONNX de 7,92 MB, encaja en procesos de servidor que ingieren miles de tablas por lote y priorizan exactitud sobre latencia.
- Detección en tablas anchas y cortas: 100 % en tablas de 64+ columnas y 99,42 % en tablas de 2–4 filas, útil en exportaciones de sistemas empresariales con esquemas muy anchos o extractos mínimos.
- Normalización previa a motores de consulta: al inferir cabeceras en tablas all-string (99,53 % en el slice All-String), permite generar nombres de columna antes de cargar en motores SQL o motores de búsqueda.

## Benchmarks y rendimiento

Todos los benchmarks son zero-shot estricto según la model card.

| Benchmark | Vistas | Accuracy | Pairwise Acc | ECE |
|---|---:|---:|---:|---:|
| Phase 2 Stress Suite (33 idiomas) | 90.174 | 99,69 % | 99,93 % | 0,0011 |
| All-String Test Slice | 52.641 | 99,53 % | — | — |
| Unseen Headers Only | 31.003 | 99,33 % | — | — |
| Numeric Headers | 7.570 | 99,10 % | — | — |
| Short Tables (2–4 filas) | 32.438 | 99,42 % | — | — |
| Wide Tables (64+ columnas) | 2.984 | 100,00 % | — | — |
| Unseen Languages (`sv`, `hu`, `ko`, `th`) | 3.736 | 98,93 % | — | — |
| Non-Latin Scripts (`bg`, `uk`, `he`, `ko`, `th`) | 4.686 | 99,40 % | — | — |
| WTQ All-String (zero-shot real) | 2.442 | 99,02 % | 99,47 % | 0,0088 |
| WTQ Full / Short (2–4 filas) | 4.216 | 98,39 % | 99,15 % / 98,67 % | 0,0148 |
| Pollock Wild | 52 | 100,00 % | 100,00 % | 0,0026 |
| Rdatasets Full | 400 | 100,00 % | 100,00 % | 0,0018 |
| Rdatasets All-String | 218 | 99,08 % | 100,00 % | 0,0099 |
| Real Clean OOD (esquemas no vistos) | 3.004 | 98,74 % | 99,40 % | 0,0070 |
| Real Clean All-String (esquemas no vistos) | 1.370 | 98,98 % | 99,85 % | 0,0067 |

La model card reporta además mejoras de +10,36 % en lenguas no vistas y +11,35 % en escrituras no latinas frente a un baseline 1D DistilBERT (88,57 % y 88,05 % respectivamente).

## Requisitos de hardware

- VRAM estimada: no se publica cifra exacta. El encoder `intfloat/multilingual-e5-large` se carga en GPU BF16 (o CPU FP32), y la cabeza ONNX ocupa 7,92 MB (INT8) o 29,63 MB (FP32). Como referencia, un encoder E5-large en BF16 suele requerir del orden de 1–2 GB de VRAM, aunque este dato no está confirmado en la información disponible.
- GPU recomendadas: la model card indica "GPU / Server" y "GPU + ONNX" como entorno objetivo; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Consumer GPU: no se indica compatibilidad explícita; al ser un pipeline con encoder de ~560 M de parámetros más una cabeza pequeña, es plausible en GPUs de consumo con suficiente VRAM, pero no está confirmado.
- Despliegue: ONNX Runtime para la cabeza, `transformers` para el encoder, y `predictor.py` como script autónomo de extremo a extremo (codificación de celdas + extracción de características 2D v3.0 + inferencia ONNX).
- Latencia: 9,75 ms en CPU de 1 hilo para tabla 16×8 con INT8; 16,68 ms con FP32. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tamaño INT8 por defecto | CPU 1 hilo (16×8 / 16×64) | Runtime | Test Acc (Pairwise) | WTQ All-Str | Non-Latin | Enfoque |
|---|---:|---:|---|---:|---:|---:|---|
| `csv-header-detector-tiny` | 6,80 MB | 3,98 / 27,2 ms | CPU puro | 99,22 % (99,68 %) | 98,61 % | 95,86 % | Huella mínima, CLI, WASM, inglés/occidental |
| `csv-header-detector-small` | 17,85 MB | 2,51 / 10,7 ms | CPU puro | 99,29 % (99,77 %) | 98,61 % | 97,65 % | Opción por defecto, más rápida y fuerte en tablas anchas |
| `csv-header-detector-large` | 148,73 MB | 9,10 / 65,4 ms | CPU puro | 99,55 % (99,90 %) | 98,98 % | 99,00 % | Máxima precisión en CPU pura y cargas no latinas |
| `csv-header-detector-xl` (este) | ~570 MB (repo) | GPU / servidor | GPU + ONNX | 99,69 % (99,93 %) | 99,02 % | 99,40 % | Techo de precisión para ingesta batch/servidor |

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos ni composición del dataset de entrenamiento, por lo que no se puede evaluar el sesgo por dominio o idioma más allá de las métricas publicadas.
- El riesgo de alucinación no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en tablas con esquemas muy atípicos; la propia model card reporta un 98,74 % en OOD real y 98,39 % en WTQ Full/Short, es decir, hay errores residuales.
- La cobertura de idiomas es amplia (23) pero no universal; lenguas fuera de esa lista no están evaluadas.
- Requiere cargar `intfloat/multilingual-e5-large` vía `transformers`, lo que implica dependencia de PyTorch/Transformers además de ONNX Runtime; no es un despliegue puro de ONNX como las variantes `tiny`, `small` y `large`.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones de la licencia del encoder base `intfloat/multilingual-e5-large` (no detalladas en la información disponible).
- El repositorio figura con 0 descargas y 0 likes y tamaño 0,0 GB, lo que sugiere un modelo muy reciente o poco validado por la comunidad; conviene verificar la reproducibilidad de los benchmarks antes de adoptarlo en producción.
- No se publican detalles sobre latencia en GPU ni sobre requisitos de memoria exactos, lo que dificulta dimensionar despliegues de servidor.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-xl
- `csv-header-detector-tiny`: https://huggingface.co/lovetech-ai/csv-header-detector-tiny
- `csv-header-detector-small`: https://huggingface.co/lovetech-ai/csv-header-detector-small
- `csv-header-detector-large`: https://huggingface.co/lovetech-ai/csv-header-detector-large
- Encoder base: `intfloat/multilingual-e5-large` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
