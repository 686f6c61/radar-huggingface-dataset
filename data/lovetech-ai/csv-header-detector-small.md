# lovetech-ai/csv-header-detector-small

## Resumen

`lovetech-ai/csv-header-detector-small` es un modelo neuronal compacto de deteccion de cabeceras en ficheros CSV, desarrollado por lovetech-ai y publicado el 18 de diciembre de 2026 bajo licencia Apache 2.0. Resuelve un problema acotado pero critico en pipelines de ingesta de datos: determinar si la primera fila de una tabla contiene nombres de columna o ya es un registro de datos, incluso cuando no hay pistas numericas o de tipo.

A diferencia de los sniffers heuristicos clasicos (`csv.Sniffer`, `DuckDB sniff_csv`), que dependen del contraste entre fila de texto y cuerpo numerico, este modelo razona sobre la rejilla 2D completa de la tabla combinando senales estructurales, semantica multilingue compacta y estadisticas de columna. El resultado es un ONNX de 17,84 MB en INT8 (63,27 MB en FP32) que segun la model card alcanza 98,61% de precision en tablas WTQ totalmente compuestas por cadenas de texto, frente al 50,16% de DuckDB y el 61,14% de Python `csv.Sniffer`.

Su relevancia practica esta en la relacion rendimiento/coste: 0,24 ms por tabla en lotes sobre RTX 3090 (unas 4.100 tablas por segundo) y 2,51 ms en un unico nucleo de CPU, lo que equivale a 71 veces mas rapido que un DistilBERT de 67M de parametros. Se distribuye como libreria `onnxruntime`, sin dependencia de PyTorch, y cubre 33+ idiomas y escrituras no latinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 2D sobre rejilla tabular con cross-attention invariante a permutacion de columnas (detalle de capas y dimensiones: no disponible) |
| Parametros totales | no disponible (tamano de pesos: 17,85 MB en INT8, 63,27 MB en FP32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre la rejilla completa de la tabla, incluidas tablas de 64 a 600+ columnas) |
| Tipos de cuantizacion | INT8 y FP32 |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, sv, pl, tr, hu, ru, uk, bg, el, ar, he, hi, th, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (bundle INT8 de 17,84 MB y bundle FP32 de 63,27 MB) |

## Arquitectura y entrenamiento

La model card describe un detector neuronal 2D que procesa la tabla como rejilla en lugar de serie de texto, combinando cuatro fuentes de senal: caracteristicas estructurales a nivel de celda, representaciones semanticas multilingues compactas, estadisticas del cuerpo de cada columna y cross-attention invariante a la permutacion de columnas. Esta agregacion a nivel de columna explica que el modelo pueda emitir simultaneamente una probabilidad calibrada por tabla y probabilidades de cabecera por columna.

Los datos concretos de entrenamiento no se publican: no hay numero de tokens ni de tablas de entrenamiento, composicion del dataset, ni detalle sobre uso de RLHF o DPO (no disponibles). Lo que si se documenta es una calibracion verificada con un ECE de 0,0026 sobre 90.174 vistas de evaluacion. Segun el autor, existe una diferencia del +0,00% de precision entre FP32 y la cuantizacion INT8+INT8, con una tasa de cambio de prediccion del 0,00% en todos los benchmarks proporcionados.

## Capacidades

- Clasificacion binaria por tabla: determina si la primera fila es cabecera o dato, devolviendo una probabilidad calibrada (ECE = 0,0026).
- Clasificacion por columna: devuelve probabilidades de cabecera para cada columna individual.
- Inferencia sobre tablas 2D completas, sin truncado en tablas anchas: 100% de precision declarada en tablas de 64 o mas columnas (2.984 vistas).
- Deteccion de cabeceras repetidas en mitad de la tabla.
- Funcionamiento en tablas completamente de texto, sin ningun indicio numerico ni de fecha.
- Manejo de cabeceras numericas o de tipo ano (`2020, 2021, 2022`), unidades entre corchetes y formatos inconsistentes.
- Tolerancia a fragmentos cortos de 2 a 4 filas y a ficheros estrechos de 1-2 columnas.
- Soporte multilingue y de escrituras no latinas (bg, uk, he, ko, th, ar, hi, zh, ja, el).
- Ejecucion en GPU via `onnxruntime-gpu` (CUDA, ROCm, DirectML, CoreML) y en CPU con `onnxruntime`, `tokenizers` y `numpy` unicamente.
- Inferencia por lotes mediante `predict_rows_batch()`.
- No es un modelo generativo: no hay tool calling, agentes ni razonamiento multi-paso (fuera de su proposito).

## Casos de uso

- Ingesta automatizada de datos en pipelines ETL: insertar el detector como etapa previa al parseo para decidir si hay que aplicar `header=0` o `header=None` a `pandas.read_csv`. Con 2,51 ms por tabla en un nucleo de CPU, el coste de esta validacion es despreciable frente al tiempo de lectura del fichero.
- Plataformas de data catalog y descubrimiento de esquemas: inferir automaticamente el esquema de miles de CSV en repositorios de datos abiertos, donde el 52,8% de las tablas WTQ estan compuestas solo por cadenas y rompen los sniffers basados en tipos.
- Limpieza de exportaciones anchas (64 a 600+ columnas): el modelo alcanza 100% de precision en el tramo de tablas anchas, donde los transformers 1D truncan la entrada y degradan la decision.
- Ingesta de datos cientificos y clinicos con nombres de variable cripticos (benchmark Rdatasets: 100% de acierto en 400 vistas, incluido el subconjunto totalmente textual de 218 vistas).
- Procesamiento de datos multilingues y de escrituras no latinas: con 97,65% en el tramo no latino y 96,41% en idiomas no vistos (sv, hu, ko, th), permite unificar la ingesta de corpus en arabe, hebreo, tailandes, coreano y similares sin reglas por idioma.
- Monitorizacion de calidad de feeds de terceros: detectar tablas sin cabecera nativa (logs de sensores, ficheros cientificos) para enrutarlas a un flujo de correccion manual en lugar de emitir esquemas erroneos.
- Normalizacion de CSV procedentes del "mundo real" con delimitadores mixtos: 100,00% en el benchmark Pollock Wild (52 ficheros, incluidos logs nativos sin cabecera) frente a 92,31% de DistilBERT.

## Benchmarks y rendimiento

Resultados zero-shot en datos estrictamente reservados, tal como los publica el autor (porcentaje de acierto):

| Modelo | Tamano | CPU 1 hilo (16x8) | WTQ All-String (2.442) | WTQ Full (4.216) | WTQ Short 2-4 filas (4.216) | Pollock Wild (52) | Rdatasets Full (400) | Rdatasets All-Str (218) | Real Clean OOD (3.004) | Real Clean All-Str (1.370) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DuckDB `sniff_csv` | Heuristico | <1 ms | 50,16% | 81,57% | 84,72% | 100,00% | 98,50% | — | — | — |
| Python `csv.Sniffer` | Heuristico | <1 ms | 61,14% | 86,84% | 88,76% | 98,08% | 98,00% | — | — | — |
| LightGBM + embeddings estaticos | ~4 MB | ~3 ms | 89,19% | 97,18% | 97,25% | 100,00% | 98,75% | — | — | — |
| 1D DistilBERT (67M) | ~68 MB | 178,7 ms | 96,60% | 98,34% | 97,75% | 92,31% | 97,25% | — | — | — |
| `csv-header-detector-small` | 17,85 MB | 2,51 ms | 98,61% | 98,77% | 98,72% | 100,00% | 100,00% | 99,08% | 98,47% | 98,98% |

Tramos duros de la suite de estres de 90.174 vistas:

| Tramo | Vistas | DistilBERT 1D (67M) | `csv-header-detector-small` |
|---|---:|---:|---:|
| Precision global de test | 90.174 | 98,84% | 99,29% (por pares: 99,77%) |
| Error de calibracion (ECE) | 90.174 | 0,0071 | 0,0026 |
| Tablas solo de texto | 52.641 | 98,25% | 98,89% |
| Solo cabeceras no vistas | 31.003 | — | 98,21% |
| Cabeceras numericas (`2020, 2021...`) | 7.570 | — | 98,48% |
| Tablas cortas (2-4 filas) | 32.438 | — | 98,64% |
| Tablas anchas (64+ columnas) | 2.984 | — | 100,00% |
| Idiomas no vistos (sv, hu, ko, th) | 3.736 | 88,57% | 96,41% (+7,84 puntos) |
| Escrituras no latinas (bg, uk, he, ko, th) | 4.686 | 88,05% | 97,65% (+9,60 puntos) |

## Requisitos de hardware

- Inferencia en CPU: bundle INT8 de 17,84 MB; 2,51 ms por tabla (16x8) y 10,69 ms (16x64) en un unico hilo.
- Inferencia en GPU: bundle FP32 de 63,27 MB; 0,24 ms por tabla (16x8, ~4.100 tablas/s) y 0,99 ms (16x64) en lotes sobre RTX 3090.
- Cabe en cualquier GPU consumer con CUDA, ROCm, DirectML o CoreML, dado el tamano reducido de los pesos; no se especifican minimos de VRAM mas alla del propio peso del modelo (no disponible).
- Despliegue mediante `onnxruntime-gpu` (GPU) u `onnxruntime` + `tokenizers` + `numpy` (CPU); sin dependencia de PyTorch. No se documenta integracion nativa con vLLM, Ollama ni TGI (modelo no generativo, por lo que no aplican).
- Latencia y throughput documentados: 0,24 ms/tabla en lotes de 16x8 sobre RTX 3090 y 2,51 ms/tabla monohilo en CPU; 71 veces mas rapido que un DistilBERT 1D de 67M en el mismo escenario.

## Comparativa con modelos similares

| Criterio | `csv-header-detector-small` | 1D DistilBERT (67M) | LightGBM + embeddings estaticos | Sniffers heuristicos (DuckDB, `csv.Sniffer`) |
|---|---|---|---|---|
| Tipo | Red neuronal 2D sobre rejilla | Transformer de texto 1D | Modelo de clasificacion tabular | Reglas sobre contraste de tipos |
| Tamano | 17,85 MB INT8 / 63,27 MB FP32 | ~68 MB | ~4 MB | n/a |
| Latencia CPU | 2,51 ms | 178,7 ms | ~3 ms | <1 ms |
| WTQ All-String | 98,61% | 96,60% | 89,19% | 50,16%-61,14% |
| Tablas anchas (64+) | 100,00% | no disponible | no disponible | no disponible |
| Escrituras no latinas | 97,65% | 88,05% | no disponible | no disponible |
| Calibracion (ECE) | 0,0026 | 0,0071 | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible en esta ficha | no disponible | de las herramientas originales |
| Formato | ONNX | PyTorch | no disponible | n/a |

## Limitaciones y advertencias

- La model card no documenta sesgos de genero, raza o idioma; los datos de sesgo son no disponibles.
- Riesgo de alucinacion entendido en su acepcion de clasificacion: la salida incluye probabilidades calibradas (ECE = 0,0026) y, con 98,61% en el tramo all-string, existe un ~1,4% de error residual que en produccion conviene tratar con un umbral de confianza y revision humana.
- Los tramos de error mas alto se dan en tablas solo de texto y en cabeceras numericas (98,48%), por lo que ficheros de ese tipo merecen validacion adicional.
- No se especifica longitud de contexto; el modelo trabaja por tabla completa, pero no se documenta el limite superior de filas o columnas procesables.
- El soporte multilingue se declara e infiere a partir de la evaluacion de escrituras no latinas (97,65%) y de idiomas no vistos (96,41%), pero no hay datos por idioma individual.
- Uso comercial permitido bajo Apache 2.0, sin restricciones de licencia adicionales documentadas.
- El modelo solo responde a la pregunta de si existe cabecera; no infiere tipos de columna completos ni limpia el contenido, por lo que debe combinarse con otras etapas del pipeline.
- El repositorio tiene 14 descargas y 0 likes en el momento de consulta, y un historial de publicacion de apenas una semana; conviene someterlo a una validacion propia antes de desplegarlo en produccion.
- Los benchmarks publicados son del propio autor, sin replicaciones independientes documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-small
- Model card y resultados extensos: https://huggingface.co/lovetech-ai/csv-header-detector-small (seccion README)
- Paper: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
