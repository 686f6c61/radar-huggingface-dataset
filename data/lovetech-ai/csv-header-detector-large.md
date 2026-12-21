# lovetech-ai/csv-header-detector-large

## Resumen

`lovetech-ai/csv-header-detector-large` es un modelo especializado en la deteccion de cabeceras y la inferencia de esquema en archivos CSV, desarrollado por lovetech-ai. A diferencia de los enfoques basados en transformers, utiliza una tabla estatica de embeddings multilingues de 500.353 entradas por 256 dimensiones combinada con una cabeza de clasificacion 2D exportada a ONNX, lo que permite ejecutar inferencia completamente en CPU sin runtime de Transformer.

El modelo resuelve un problema concreto de los pipelines de ingesta de datos: determinar si la primera fila de una tabla es una cabecera o un registro de datos, una tarea en la que los heuristicos clasicos como `csv.Sniffer` de Python o `sniff_csv` de DuckDB fallan con frecuencia. Segun la model card, alcanza un 99,55 % de exactitud global (99,90 % en ranking por pares) sobre 90.174 vistas de test multidominio, con 9,1 ms por tabla de 16x8 en un solo hilo de CPU.

Su relevancia actual radica en la combinacion de precision, latencia y despliegue: el paquete INT8 ocupa 148,73 MB, funciona en CPU pura con `onnxruntime` + `tokenizers` + `numpy`, y cubre 33 idiomas y multiples sistemas de escritura no latinos, lo que lo hace adecuado para ingestion de datos a gran escala en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla estatica de embeddings multilingues (500.353 x 256) + cabeza de clasificacion 2D en ONNX; sin runtime de Transformer |
| Parametros totales | No disponible (el repo ocupa 0,4 GB; el modelo ONNX INT8 pesa 7,86 MB y el FP32 29,38 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada tabular de hasta 64+ columnas evaluada; ventana de tokens no especificada) |
| Tipos de cuantizacion | INT8 (por defecto) y FP32; embeddings en FP16 (`embeddings_fp16.safetensors`) o INT8 (`embeddings_int8.npz`) |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, sv, pl, tr, hu, ru, uk, bg, el, ar, he, hi, th, zh, ja, ko (33 idiomas en el suite de evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`), `.npz` (embeddings INT8), `.safetensors` (embeddings FP16), `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es una combinacion de una tabla estatica de embeddings multilingues de 500.353 tokens por 256 dimensiones y una cabeza de clasificacion 2D en ONNX que opera sobre la representacion de la tabla. No emplea un transformer en tiempo de inferencia: el vocabulario estatico se consulta directamente y la cabeza clasifica la estructura de la tabla. El modelo se distribuye en dos precisiones, INT8 (7,86 MB el ONNX + 123,11 MB de embeddings) y FP32 (29,38 MB el ONNX + 244,31 MB de embeddings en FP16), con el objetivo de que `from_pretrained()` descargue solo los artefactos de la precision seleccionada.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta que el vocabulario estatico de 500K tokens proporciona cobertura de 33 idiomas y que el modelo se evalua en regimen zero-shot sobre conjuntos estrictamente retenidos (WTQ All-String, Pollock Wild, Rdatasets Full), lo que sugiere un entrenamiento orientado a generalizacion entre dominios. La cuantizacion INT8 apenas degrada la precision frente a FP32 (diferencias de +0,04 % a +0,07 % en los benchmarks reportados), lo que indica que la cabeza y los embeddings son robustos a la cuantizacion.

## Capacidades

- Deteccion de cabecera en CSV: clasifica si la primera fila es cabecera o dato, con 99,55 % de exactitud global y 99,90 % en ranking por pares.
- Inferencia de esquema: etiqueta columnas y estructura tabular como parte del pipeline `tabular-classification`.
- Manejo de tablas anchas: 100 % de exactitud reportada en tablas de 64+ columnas (2.984 vistas).
- Tablas cortas: 99,14 % en tablas de 2 a 4 filas (32.438 vistas).
- Cabeceras numericas: 99,14 % en cabeceras del tipo `2020, 2021...` (7.570 vistas).
- Cobertura multilingue: 99,00 % en escrituras no latinas (ucraniano 100 %, coreano 99,4 %, bulgaro 98,8 %, hebreo 98,5 %, tailandes 98,3 %) y 97,67 % en idiomas no vistos durante el entrenamiento.
- Ejecucion en CPU pura: 9,10 ms por tabla 16x8 y 65,38 ms por tabla 16x64 en un solo hilo, con `onnxruntime` + `tokenizers` + `numpy`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento; el modelo es un clasificador tabular especializado.

## Casos de uso

- Ingesta de datos en pipelines ETL: el modelo decide automaticamente si la primera fila de cada CSV es cabecera antes de cargar en un data warehouse, evitando corrupcion de esquemas en lotes de miles de archivos gracias a sus 9,1 ms por tabla en CPU.
- Limpieza de datos abiertos y cientificos: con 100 % en `Pollock Wild` (52/52) y `Rdatasets Full` (400/400), es adecuado para normalizar CSV heterogeneos de portales open-data y repositorios cientificos sin revision manual.
- Procesamiento de datos multilingues: su 99,00 % en escrituras no latinas y 97,67 % en idiomas no vistos lo hace util en entornos con CSV en arabe, hebreo, coreano, tailandes o cirilico, donde los heuristicos clasicos fallan.
- Servicio de validacion en API sin GPU: al ejecutarse en CPU con 148,73 MB en INT8, puede desplegarse en contenedores ligeros o funciones serverless para validar cabeceras en tiempo real antes de aceptar una subida.
- Integracion en herramientas CLI y WASM: el tamano reducido de la variante INT8 y la ausencia de runtime de Transformer permiten empaquetarlo en herramientas de linea de comandos o modulos WebAssembly para previsualizacion de CSV en el navegador.
- Deteccion de cabeceras en tablas anchas de telemetria o encuestas: el 100 % en tablas de 64+ columnas lo hace adecuado para exportaciones de sistemas de monitorizacion o cuestionarios con decenas de campos.
- Preprocesado para modelos tabulares aguas abajo: actua como paso previo a clasificadores o modelos de lenguaje tabular, garantizando que el esquema se interprete correctamente antes de la inferencia.

## Benchmarks y rendimiento

| Benchmark | Vistas | DuckDB `sniff_csv` | Python `csv.Sniffer` | DistilBERT 1D (67M, 179 ms) | `csv-header-detector-large` (148,7 MB, 9,1 ms CPU) |
|---|---:|---:|---:|---:|---:|
| Phase 2 Stress Suite (33 idiomas) | 90.174 | — | — | 98,84 % | 99,55 % (pares: 99,90 %, ECE: 0,0025) |
| All-String Test Slice | 52.641 | — | — | 98,25 % | 99,31 % |
| Unseen Headers Only | 31.003 | — | — | — | 98,91 % |
| Numeric Headers | 7.570 | — | — | — | 99,14 % |
| Short Tables (2-4 filas) | 32.438 | — | — | — | 99,14 % |
| Wide Tables (64+ columnas) | 2.984 | — | — | — | 100,00 % |
| Unseen Languages (sv, hu, ko, th) | 3.736 | — | — | 88,57 % | 97,67 % (+9,10 %) |
| Non-Latin Scripts (bg, uk, he, ko, th) | 4.686 | — | — | 88,05 % | 99,00 % (+10,95 %) |
| WTQ All-String (zero-shot real) | 2.442 | 50,16 % | 61,14 % | 96,60 % | 98,98 % (INT8, 99,43 % pares) |
| Pollock Wild (CSV desordenados) | 52 | 100,00 % | 98,08 % | 92,31 % | 100,00 % (52/52) |
| Rdatasets Full (cientificos) | 400 | 98,50 % | 98,00 % | 97,25 % | 100,00 % (400/400) |
| Real Clean OOD / All-String | 3.004 / 1.370 | — | — | — | 98,47 % / 98,54 % (INT8; 99,85 % pares All-String) |

Fidelidad de cuantizacion (INT8 frente a FP32):

| Benchmark | FP32 ONNX | INT8+INT8 | Delta |
|---|---:|---:|---:|
| WTQ All-String (2.442) | 98,94 % | 98,98 % | +0,04 % |
| Real Clean OOD (3.004) | 98,47 % | 98,47 % | +0,00 % |
| Real Clean All-String (1.370) | 98,47 % | 98,54 % | +0,07 % |
| Pollock Wild (52) | 100,00 % | 100,00 % | +0,00 % |
| Rdatasets Full (400) | 100,00 % | 100,00 % | +0,00 % |

## Requisitos de hardware

- VRAM: 0 GB; el modelo esta disenado para CPU pura. El paquete INT8 ocupa 148,73 MB y el FP32 291,44 MB en disco.
- GPU recomendadas: no requiere GPU. La variante `xl` de la familia si esta pensada para GPU/servidor.
- Cabe en GPU consumer: si, aunque no es necesario; puede ejecutarse en cualquier maquina con CPU moderna.
- Opciones de despliegue: `onnxruntime` + `tokenizers` + `numpy` (runtime oficial); al exportarse a ONNX, es compatible con servidores de inferencia ONNX Runtime y con integraciones en contenedores ligeros o serverless.
- Latencia y throughput: 9,10 ms por tabla 16x8 y 65,38 ms por tabla 16x64 en un solo hilo de CPU en INT8; 16,52 ms y 128,22 ms respectivamente en FP32. La model card reporta ser 20 veces mas rapido que un DistilBERT de 67M (179 ms) y reducir errores entre un 60 % y un 70 %.

## Comparativa con modelos similares

| Modelo | Tamano INT8 | Latencia 1 hilo CPU (16x8 / 16x64) | Runtime | Exactitud (pares) | WTQ All-Str | No latinos | Uso recomendado |
|---|---:|---:|---|---:|---:|---:|---|
| `csv-header-detector-tiny` | 6,80 MB | 3,98 / 27,2 ms | CPU pura | 99,22 % (99,68 %) | 98,61 % | 95,86 % | Huella minima, CLI, WASM, ingles/occidental |
| `csv-header-detector-small` | 17,85 MB | 2,51 / 10,7 ms | CPU pura | 99,29 % (99,77 %) | 98,61 % | 97,65 % | Opcion por defecto recomendada; tablas anchas |
| `csv-header-detector-large` (este) | 148,73 MB | 9,10 / 65,4 ms | CPU pura | 99,55 % (99,90 %) | 98,98 % | 99,00 % | Maxima exactitud en CPU pura y cargas no latinas |
| `csv-header-detector-xl` | ~570 MB | GPU / servidor | GPU + ONNX | 99,69 % (99,93 %) | 99,02 % | 99,40 % | Techo de exactitud para ingesta por lotes |

Frente a heuristicos clasicos, `csv-header-detector-large` supera a DuckDB `sniff_csv` (50,16 % en WTQ All-String) y a Python `csv.Sniffer` (61,14 %) por un margen amplio en datos reales zero-shot, y frente a un DistilBERT 1D de 67M mejora la exactitud en todos los benchmarks reportados con una latencia 20 veces menor.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo por idioma o dominio; la cobertura multilingue es amplia pero los resultados en idiomas no vistos (97,67 %) son inferiores a los de idiomas presentes en el entrenamiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en tablas ambiguas: la model card reporta 25 errores de 2.442 vistas en WTQ All-String en INT8.
- La longitud de contexto y el numero maximo de columnas o filas soportadas no estan especificados; las evaluaciones cubren hasta 64+ columnas y tablas de 2 a 4 filas, pero no se documenta un limite duro.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se documentan restricciones adicionales.
- El modelo es un clasificador tabular especializado: no genera texto, no soporta tool calling ni agentes, y no debe usarse para tareas fuera de la deteccion de cabeceras e inferencia de esquema.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-18; la adopcion y el mantenimiento comunitario no estan contrastados.
- Los benchmarks son autoinformados en la model card; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-large
- Modelo tiny: https://huggingface.co/lovetech-ai/csv-header-detector-tiny
- Modelo small: https://huggingface.co/lovetech-ai/csv-header-detector-small
- Modelo xl: https://huggingface.co/lovetech-ai/csv-header-detector-xl
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
