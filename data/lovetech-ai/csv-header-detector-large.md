# lovetech-ai/csv-header-detector-large

## Resumen

`lovetech-ai/csv-header-detector-large` es un modelo de clasificación tabular especializado en una tarea muy concreta: decidir si la primera fila de un CSV es una cabecera o un registro de datos, además de inferir el esquema subyacente. Lo publica el usuario `lovetech-ai` en Hugging Face y se distribuye exclusivamente en ONNX, con ejecución tanto en CPU como en GPU mediante `onnxruntime`, sin dependencia de PyTorch en tiempo de inferencia.

El modelo emplea un vocabulario estático multilingüe de 500K tokens e embeddings estáticos de dimensión 256, lo que le permite cubrir 22 idiomas y escrituras no latinas (ucraniano, búlgaro, hebreo, coreano, tailandés) con alta precisión. Frente a aproximaciones heurísticas como DuckDB `sniff_csv` (50,16% en WTQ All-String) o `csv.Sniffer` de Python (61,14%), el modelo reporta 98,98% en ese mismo conjunto, y 99,55% en un conjunto de estrés de 90.174 tablas en 33 idiomas.

Es relevante ahora para pipelines de ingesta de datos porque resuelve un cuello de botella clásico —detectar cabeceras en CSVs heterogéneos, mal formados o de dominios desconocidos— con latencias de 0,78 ms por tabla en GPU (batch 16x8 en RTX 3090) y 9,10 ms en una sola hebra de CPU, ocupando 148,73 MB en INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal con embeddings estáticos multilingües de 500.353 tokens × 256 dimensiones y capa de clasificación; no indicada la arquitectura interna exacta del clasificador |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; procesa tablas de hasta 64+ columnas y ventanas de 8 y 64 filas |
| Tipos de cuantización | FP32 y INT8 dinámico (ONNX); embeddings en FP16 (safetensors) o INT8 (npz) |
| Idiomas soportados | Multilingüe: 22 idiomas declarados (en, de, fr, es, pt, it, nl, sv, pl, tr, hu, ru, uk, bg, el, ar, he, hi, th, zh, ja, ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx` de 29,38 MB y `model_int8.onnx` de 7,86 MB) más embeddings estáticos en safetensors (244,31 MB) o npz INT8 (123,11 MB) y tokenizer.json (17,75 MB) |

Otros datos: pipeline `tabular-classification`, librería `onnxruntime`, tamaño del repositorio 0,4 GB, 11 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo combina un tokenizador estático multilingüe de 500.353 entradas con una tabla de embeddings de 256 dimensiones, almacenada en FP16 (coincidiendo con la precisión de entrenamiento y convirtiéndose a FP32 al cargar) o en INT8 para CPU. Sobre esa representación actúa un clasificador exportado a ONNX: `model_fp32.onnx` (29,38 MB) para GPU y `model_int8.onnx` (7,86 MB) para CPU. La carga mediante `from_pretrained()` selecciona automáticamente FP32 en GPU e INT8 en CPU, descargando solo los artefactos de la precisión elegida (291,44 MB en FP32 y 148,73 MB en INT8).

No se detalla el número de tokens de entrenamiento ni la composición del dataset, aunque sí se describe una "Phase 2 Stress Suite" con 90.174 vistas de tablas en 33 idiomas, lo que indica un entrenamiento y evaluación orientados a cobertura lingüística y a casos límite (tablas cortas de 2–4 filas, tablas anchas de 64+ columnas, cabeceras numéricas y cabeceras nunca vistas). Tampoco se menciona el uso de RLHF ni de DPO, algo coherente con una tarea de clasificación supervisada. La cuantización INT8 no degrada la precisión: en WTQ All-String mejora +0,04 puntos (98,94% FP32 frente a 98,98% INT8) y en Real Clean OOD el delta es 0,00.

## Capacidades

- Detección de cabecera en CSVs: clasifica si la primera fila contiene nombres de columna o datos.
- Inferencia de esquema: etiquetado tabular para determinar la estructura del fichero.
- Cobertura de cabeceras numéricas (por ejemplo `2020, 2021...`) con 99,14% de precisión.
- Robustez ante tablas cortas (2–4 filas, 99,14%) y tablas anchas (64+ columnas, 100,00%).
- Soporte de 22 idiomas y escrituras no latinas (99,00% en búlgaro, ucraniano, hebreo, coreano y tailandés).
- Generalización a idiomas completamente no vistos: 97,67% en sueco, húngaro, coreano y tailandés.
- Ejecución alternativa en GPU (CUDA) o CPU mediante `onnxruntime` / `onnxruntime-gpu`.
- No dispone de generación de texto, tool calling, modo think, visión ni audio: es un clasificador discriminativo.

## Casos de uso

- Ingesta automática de datos abiertos: al cargar CSVs de portales públicos sin metadatos, el modelo decide en milisegundos si la primera fila es cabecera; su 100% en `Pollock Wild` (CSVs sucios) y en `Rdatasets Full` lo hace apto para pipelines sin curación manual.
- Normalización de tablas científicas: conjuntos de datos estadísticos exportados desde R o DuckDB suelen mezclar cabeceras y registros; el modelo acierta 400/400 en `Rdatasets Full`.
- Pipelines ETL en producción a bajo coste: 9,10 ms por tabla (16x8) en una sola hebra de CPU con 148,73 MB de modelo permite procesar catálogos completos sin levantar servicios GPU.
- Integración en APIs o microservicios: al ser ONNX puro sin PyTorch, se puede embeber en un contenedor ligero, en un CLI o en un entorno WASM (la variante `tiny` hasta 6,80 MB) para validar ficheros subidos por usuarios.
- Procesamiento de datos multilingües no latinos: cobertura del 99,00% en búlgaro, ucraniano, hebreo, coreano y tailandés permite ingestar archivos de administraciones públicas o investigación internacional sin reglas por idioma.
- Detección de cabeceras en tablas de Wikipedia y QA tabular: el 98,98% en `WTQ All-String` (2.442 vistas) lo hace útil para pipelines de extracción y anotación de tablas en bruto.
- Clasificación de esquemas en herramientas de BI y catálogos de datos: combinando detección de cabecera e inferencia de esquema, se puede alimentar un catálogo automático con columnas y tipos antes de la carga en un almacén.

## Benchmarks y rendimiento

Los datos siguientes son los reportados en la model card, sobre conjuntos retenidos por completo (zero-shot):

| Benchmark | Vistas | DuckDB `sniff_csv` | `csv.Sniffer` (Python) | DistilBERT 67M (179 ms) | `csv-header-detector-large` |
|---|---:|---:|---:|---:|---:|
| Phase 2 Stress Suite (33 idiomas) | 90.174 | — | — | 98,84% | 99,55% (pairwise 99,90%, ECE 0,0025) |
| All-String Test Slice | 52.641 | — | — | 98,25% | 99,31% |
| Unseen Headers Only | 31.003 | — | — | — | 98,91% |
| Numeric Headers (`2020, 2021...`) | 7.570 | — | — | — | 99,14% |
| Short Tables (2–4 filas) | 32.438 | — | — | — | 99,14% |
| Wide Tables (64+ columnas) | 2.984 | — | — | — | 100,00% |
| Unseen Languages (`sv, hu, ko, th`) | 3.736 | — | — | 88,57% | 97,67% |
| Non-Latin Scripts (`bg, uk, he, ko, th`) | 4.686 | — | — | 88,05% | 99,00% |
| WTQ All-String | 2.442 | 50,16% | 61,14% | 96,60% | 98,98% (INT8; pairwise 99,43%) |
| Pollock Wild | 52 | 100,00% | 98,08% | 92,31% | 100,00% (52/52) |
| Rdatasets Full | 400 | 98,50% | 98,00% | 97,25% | 100,00% (400/400) |
| Real Clean OOD / All-String | 3.004 / 1.370 | — | — | — | 98,47% / 98,54% (INT8; pairwise 99,85%) |

Fidelidad de la cuantización:

| Benchmark | FP32 ONNX | INT8 + INT8 | Delta |
|---|---:|---:|---:|
| WTQ All-String (2.442) | 98,94% | 98,98% | +0,04% |
| Real Clean OOD (3.004) | 98,47% | 98,47% | +0,00% |
| Real Clean All-String (1.370) | 98,47% | 98,54% | +0,07% |
| Pollock Wild (52) | 100,00% | 100,00% | +0,00% |
| Rdatasets Full (400) | 100,00% | 100,00% | +0,00% |

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explícita de VRAM; el artefacto FP32 que se carga en GPU ocupa 291,44 MB en disco (modelo 29,38 MB + embeddings 244,31 MB + tokenizer 17,75 MB). Con overhead de `onnxruntime-gpu` y buffers de activación, cabe en cualquier GPU con 1–2 GB de memoria libre.
- GPU recomendadas: el benchmark está medido en RTX 3090 con batch `16×8` (0,78 ms) y `16×64` (6,21 ms). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí. Con el bundle FP32 de 291,44 MB es viable en RTX 3060, 3080, 3090, 4060, 4090 y similares con memoria libre superior a los cientos de MB. En CPU no requiere GPU.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (CUDA), sin runtime de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de este tipo.
- Latencia y throughput: en RTX 3090, 0,78 ms por tabla `16×8` y 6,21 ms `16×64`. En 1 hebra de CPU: 9,10 ms `16×8` y 65,38 ms `16×64` con INT8. En su modelo hermano `small`, el autor reporta unos 4.100 tablas/s en GPU. No se da el throughput de la variante `large` expresado directamente, aunque se deduce de 0,78 ms por tabla.

## Comparativa con modelos similares

| Modelo | Tamaño INT8 / FP32 | GPU `16×8` / `16×64` | CPU 1 hebra `16×8` / `16×64` | Precisión (pairwise) | WTQ All-Str | No latino | Mejor uso |
|---|---:|---:|---:|---:|---:|---:|---|
| `csv-header-detector-tiny` | 6,80 MB / 23,5 MB | 0,40 / 2,86 ms | 3,98 / 27,2 ms | 99,22% (99,68%) | 98,61% | 95,86% | Huella mínima, CLIs, edge/WASM |
| `csv-header-detector-small` | 17,85 MB / 63,3 MB | 0,24 / 0,99 ms | 2,51 / 10,7 ms | 99,29% (99,77%) | 98,61% | 97,65% | Opción por defecto: el más rápido en GPU y CPU |
| `csv-header-detector-large` | 148,7 MB / 291,4 MB | 0,78 / 6,21 ms | 9,10 / 65,4 ms | 99,55% (99,90%) | 98,98% | 99,00% | Máxima precisión sin PyTorch en GPU o CPU y carga no latina |
| DistilBERT 1D (67M) | — | — | 179 ms | — | 96,60% | 88,05% | Referencia habitual basada en Transformer |
| `csv.Sniffer` (Python) | — | — | — | — | 61,14% | — | Heurística integrada en la librería estándar |
| DuckDB `sniff_csv` | — | — | — | — | 50,16% | — | Heurística del motor DuckDB |

La familia `lovetech-ai/csv-header-detector-*` agrupa tres variantes; `large` es la de mayor precisión y la única con 99,00% en escrituras no latinas, mientras que `small` es la más rápida (0,24 ms) con solo 63,3 MB en FP32. Frente a DistilBERT (67M parámetros, 179 ms) el modelo reduce el tiempo por tabla en más de 19 veces en CPU y recorta los errores un 60–70%, según la model card.

## Limitaciones y advertencias

- No se publican sesgos conocidos ni evaluaciones de sesgo.
- El modelo es un clasificador binario de cabecera sobre una tabla: no genera texto ni justifica sus decisiones, por lo que no hay explicabilidad más allá de la probabilidad devuelta.
- Riesgo de alucinación no aplicable como tal, pero sí riesgo de mala clasificación en formatos muy alejados del entrenamiento; en idiomas completamente no vistos la precisión baja al 97,67% y no hay datos sobre idiomas sin representación en el vocabulario.
- La ventana de contexto no está especificada; el rendimiento se ha medido en ventanas de 8 y 64 filas y tablas de hasta 64+ columnas.
- No se documenta el número de parámetros ni los datos exactos de entrenamiento, lo que dificulta auditar su comportamiento.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El autor no publica cifras de VRAM ni pruebas en GPU distintas de la RTX 3090.
- Los benchmarks son autoinformados y las gráficas asociadas referencian rutas `assets/*.png` del propio repositorio; no hay evaluación independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-large
- Variante `tiny`: https://huggingface.co/lovetech-ai/csv-header-detector-tiny
- Variante `small`: https://huggingface.co/lovetech-ai/csv-header-detector-small
