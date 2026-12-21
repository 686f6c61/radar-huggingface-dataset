# lovetech-ai/csv-header-detector-small

## Resumen

`lovetech-ai/csv-header-detector-small` es un modelo neuronal de clasificación tabular diseñado específicamente para detectar si un fichero CSV tiene fila de cabecera y para inferir, columna a columna, qué celdas de la primera fila actúan como encabezado. Lo desarrolla el usuario lovetech-ai y se distribuye bajo licencia Apache 2.0 en formato ONNX, con variantes en INT8 (17,84 MB) y FP32 (63,27 MB) dentro del mismo repositorio.

El modelo aborda un problema clásico de los pipelines de ingesta de datos: los sniffers heurísticos (como `csv.Sniffer` de Python o `sniff_csv` de DuckDB) se basan en contrastes de tipo entre la primera fila y el cuerpo, y colapsan cuando la tabla es totalmente textual, cuando los encabezados son numéricos (por ejemplo años) o cuando el formato es inconsistente. Este modelo razona sobre la rejilla 2D completa de la tabla, combinando señales estructurales por celda, semántica multilingüe compacta y estadísticas de columna con atención cruzada invariante a la permutación de columnas.

Su relevancia práctica radica en la relación entre precisión y coste: con 17,8 MB y unos 2,51 ms por tabla de 16×8 en un único hilo de CPU, supera a un DistilBERT de 67M parámetros en los benchmarks publicados por el autor y es aproximadamente 71 veces más rápido, sin dependencia de PyTorch (solo `onnxruntime`, `tokenizers` y `numpy`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre rejilla tabular 2D con atención cruzada invariante a la permutación de columnas (detalles internos de capas no disponibles) |
| Parametros totales | no disponible (el autor solo publica el tamano del bundle: 17,84 MB en INT8 y 63,27 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre tablas; el autor reporta tablas de 2–4 filas y de 64 a 600+ columnas) |
| Tipos de cuantizacion | INT8 (por defecto) y FP32; el autor reporta diferencia de precision de +0,00% entre FP32 e INT8+INT8 |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, sv, pl, tr, hu, ru, uk, bg, el, ar, he, hi, th, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con tokenizer y embeddings estaticos en el mismo repositorio) |

## Arquitectura y entrenamiento

El modelo procesa la tabla como una rejilla 2D en lugar de como texto plano. Según la model card, combina cuatro fuentes de señal: características estructurales a nivel de celda, semántica multilingüe global compacta, estadísticas del cuerpo de cada columna y atención cruzada entre columnas invariante a la permutación. Esta última es la que permite manejar esquemas anchos (el autor reporta 100,00% de precisión en tablas de 64 a 600+ columnas) sin truncar, algo que los transformers de texto 1D no pueden hacer.

La salida es doble: una probabilidad calibrada a nivel de tabla de que exista cabecera (ECE = 0,0026) y probabilidades de cabecera por columna, lo que aporta explicabilidad. El autor indica que el modelo se evaluó en un conjunto de estrés de 90.174 vistas, con slices específicos para tablas totalmente textuales, encabezados numéricos, tablas cortas, tablas anchas, idiomas no vistos y escrituras no latinas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifica la función de pérdida ni el esquema de calibración.

## Capacidades

- Detección binaria de cabecera a nivel de tabla, con probabilidad calibrada.
- Inferencia de cabecera por columna, útil para esquemas con cabeceras parciales.
- Manejo de tablas totalmente textuales sin pistas numéricas ni de fecha.
- Manejo de encabezados numéricos (por ejemplo series de años como 2020, 2021, 2022).
- Funcionamiento con fragmentos cortos de 2 a 4 filas.
- Funcionamiento con tablas estrechas de 1 a 2 columnas y anchas de 64 o más columnas.
- Detección de cabeceras repetidas en mitad de la tabla.
- Cobertura de 33 o más idiomas y escrituras no latinas (búlgaro, ucraniano, hebreo, coreano, tailandés, entre otras).
- Inferencia pura en CPU sin PyTorch, solo con `onnxruntime`, `tokenizers` y `numpy`.
- No dispone de tool calling, modo agente ni generación de texto: es un clasificador tabular, no un modelo generativo.

## Casos de uso

- Ingesta automática de ficheros CSV en pipelines ETL: el modelo decide en milisegundos si la primera fila es cabecera antes de aplicar el esquema, evitando que heurísticas de tipo mal clasifiquen tablas de solo texto.
- Detección de cabeceras parciales en exportaciones de bases de datos: las probabilidades por columna permiten marcar qué columnas tienen encabezado y cuáles no en esquemas mixtos.
- Limpieza de datos abiertos y científicos: el autor reporta 100,00% en el conjunto Rdatasets, con nombres de variable crípticos y esquemas anchos, lo que lo hace adecuado para normalizar ficheros de organismos públicos y repositorios académicos.
- Procesamiento de logs y exportaciones de sensores: en el conjunto Pollock Wild, que incluye ficheros sin cabecera genuinos y delimitadores mixtos, el modelo alcanza 100,00%, útil para no inventar cabeceras donde no las hay.
- Enriquecimiento de catálogos multilingües: al cubrir 33 o más idiomas y escrituras no latinas, sirve para plataformas que ingieren CSV de distintas regiones sin reglas por idioma.
- Ejecución en el borde o en funciones serverless: con 17,8 MB y 2,51 ms por tabla en un hilo de CPU, puede embeberse en contenedores ligeros o en servicios con presupuesto de latencia muy ajustado.
- Preprocesado en pipelines de machine learning: detectar cabeceras antes de cargar un DataFrame evita errores de tipo y columnas `Unnamed: 0` en entrenamientos reproducibles.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (todos los conjuntos son estrictamente held out):

| Modelo | Tamano | CPU 1 hilo (16×8) | WTQ All-String (2.442) | WTQ Full (4.216) | WTQ Short (4.216) | Pollock Wild (52) | Rdatasets Full (400) | Rdatasets All-Str (218) | Real Clean OOD (3.004) | Real Clean All-Str (1.370) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DuckDB `sniff_csv` | Heuristico | <1 ms | 50,16% | 81,57% | 84,72% | 100,00% | 98,50% | — | — | — |
| Python `csv.Sniffer` | Heuristico | <1 ms | 61,14% | 86,84% | 88,76% | 98,08% | 98,00% | — | — | — |
| LightGBM + Static Emb | ~4 MB | ~3 ms | 89,19% | 97,18% | 97,25% | 100,00% | 98,75% | — | — | — |
| 1D DistilBERT (67M) | ~68 MB | 178,7 ms | 96,60% | 98,34% | 97,75% | 92,31% | 97,25% | — | — | — |
| csv-header-detector-small | 17,85 MB | 2,51 ms | 98,61% | 98,77% | 98,72% | 100,00% | 100,00% | 99,08% | 98,47% | 98,98% |

Conjunto de estrés multilingüe (90.174 vistas):

| Slice | Vistas | 1D DistilBERT (67M) | csv-header-detector-small |
|---|---:|---:|---:|
| Precision global de test | 90.174 | 98,84% | 99,29% (pareada: 99,77%) |
| Error de calibracion (ECE) | 90.174 | 0,0071 | 0,0026 |
| Tablas totalmente textuales | 52.641 | 98,25% | 98,89% |
| Solo cabeceras no vistas | 31.003 | — | 98,21% |
| Cabeceras numericas | 7.570 | — | 98,48% |
| Tablas cortas (2–4 filas) | 32.438 | — | 98,64% |
| Tablas anchas (64+ columnas) | 2.984 | — | 100,00% |
| Idiomas no vistos (sv, hu, ko, th) | 3.736 | 88,57% | 96,41% (+7,84) |
| Escrituras no latinas (bg, uk, he, ko, th) | 4.686 | 88,05% | 97,65% (+9,60) |

## Requisitos de hardware

- Inferencia en CPU: el bundle INT8 ocupa 17,84 MB y el FP32 63,27 MB, por lo que cabe en cualquier máquina, incluidos contenedores pequeños y dispositivos de borde.
- GPU: no requiere GPU; la model card no reporta requisitos ni rendimiento en GPU.
- Latencia reportada: 2,51 ms por tabla de 16×8 y 10,69 ms por tabla de 16×64 en un único hilo de CPU.
- Aceleración: aproximadamente 71 veces más rápido que un DistilBERT de 67M en tablas de 16×8 y 3,2 veces más rápido en tablas anchas frente a modelos axiales completos, según el autor.
- Despliegue: `onnxruntime` con `tokenizers` y `numpy`; no necesita PyTorch. El autor indica que `from_pretrained()` descarga solo los ficheros de la precisión elegida.
- Throughput: no se publica una cifra agregada de tablas por segundo; puede derivarse de la latencia por tabla en un solo hilo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Precision (WTQ All-String) | Latencia CPU 1 hilo (16×8) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| csv-header-detector-small | Neuronal 2D ONNX | 17,85 MB | 98,61% | 2,51 ms | Apache 2.0 | Hugging Face |
| 1D DistilBERT (67M) | Transformer de texto | ~68 MB | 96,60% | 178,7 ms | no disponible | no disponible |
| LightGBM + Static Emb | Arboles + embeddings | ~4 MB | 89,19% | ~3 ms | no disponible | no disponible |
| DuckDB `sniff_csv` | Heuristico | n/a | 50,16% | <1 ms | integrado en DuckDB | DuckDB |
| Python `csv.Sniffer` | Heuristico | n/a | 61,14% | <1 ms | stdlib de Python | Python |

## Limitaciones y advertencias

- Es un clasificador tabular, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Solo se han publicado métricas agregadas; no hay desglose por idioma concreto ni por dominio más allá de los slices reportados.
- La calibración (ECE = 0,0026) se midió en el conjunto de estrés del autor; puede degradarse en distribuciones muy distintas a las de entrenamiento.
- El rendimiento en tablas con delimitadores corruptos, celdas con saltos de línea o codificaciones no UTF-8 no está documentado.
- No se especifica el número de parámetros ni la arquitectura capa a capa, lo que dificulta auditar el modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y de redistribución del fichero de licencia.
- El repositorio tiene muy pocas descargas y ningún like en el momento de la consulta, por lo que la validación comunitaria es escasa.
- El autor reporta un bundle por defecto de 17,84 MB y una tabla de precisión que menciona 17,85 MB; la diferencia es de redondeo, pero conviene verificar el tamano exacto al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-small
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
