# lovetech-ai/csv-header-detector-tiny

## Resumen

`lovetech-ai/csv-header-detector-tiny` es un modelo neuronal de clasificación tabular diseñado específicamente para detectar si la primera fila de un fichero CSV contiene cabeceras de columna o datos, y para inferir el esquema de las columnas. Lo desarrolla el usuario `lovetech-ai` y se distribuye bajo licencia Apache 2.0 con pesos en formato ONNX (INT8 y FP32), pensado para ejecutarse íntegramente en CPU sin dependencia de PyTorch ni de la librería Transformers.

El modelo resuelve un problema clásico y molesto en pipelines de ingesta de datos: determinar automáticamente si un CSV tiene cabecera y qué tipo de datos contiene cada columna, algo que heurísticas como `csv.Sniffer` de Python o `sniff_csv` de DuckDB resuelven con fiabilidad limitada (61,14 % y 50,16 % respectivamente en el benchmark WTQ All-String). Este modelo alcanza un 98,61 % en ese mismo benchmark con un paquete INT8 de solo 6,80 MB y una latencia de 3,98 ms por inferencia en un único hilo de CPU.

Su relevancia actual radica en el equilibrio entre tamaño, latencia y precisión: supera a un DistilBERT 1D de 68 MB en precisión (+2,01 % en WTQ All-String, +7,69 % en Pollock Wild) siendo diez veces más pequeño y unas 45 veces más rápido, lo que lo hace apto para funciones serverless, CLIs embebidas, herramientas de escritorio y pipelines WASM en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 2D con head neuronal y embeddings estáticos (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (por defecto) y FP32 |
| Idiomas soportados | Inglés y multilingüe (énfasis en escritura latina occidental; 95,86 % en pruebas no latinas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`), embeddings en `.npz` (INT8) y `.safetensors` (FP32), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La model card describe el modelo como un "2D neural head" combinado con embeddings estáticos y un tokenizador propio, empaquetado en un bundle ONNX que se ejecuta con `onnxruntime` sin necesidad de PyTorch ni de Transformers. El procesamiento es bidimensional, es decir, tiene en cuenta la estructura de filas y columnas del CSV, a diferencia de aproximaciones 1D como DistilBERT que tratan el texto de forma lineal. No se especifican en la información disponible el número de capas, dimensiones ocultas, número de parámetros ni la composición del dataset de entrenamiento.

La cuantización a INT8 no degrada la precisión de forma apreciable: según la tabla de fidelidad de cuantización, la diferencia entre FP32 e INT8 es de +0,00 % en WTQ All-String, Real Clean All-String, Pollock Wild y Rdatasets Full, y de +0,03 % en Real Clean OOD. El bundle completo en INT8 ocupa 6,80 MB (2,49 MB de modelo ONNX, 3,66 MB de embeddings y 0,65 MB de tokenizador), frente a los 23,52 MB del bundle FP32.

## Capacidades

- Detección de cabecera en CSV: clasifica si la primera fila contiene nombres de columna o datos.
- Inferencia de esquema: identifica tipos de columna y estructuras tabulares.
- Clasificación tabular 2D: procesa la tabla teniendo en cuenta filas y columnas, no solo texto plano.
- Manejo de tablas anchas: 100,00 % de precisión en tablas de 64 o más columnas.
- Manejo de cabeceras numéricas (por ejemplo, años `2020, 2021...`): 98,49 % de precisión.
- Soporte de CSV cortos (2 a 4 filas): 98,20 % en WTQ Short.
- Ejecución en CPU pura con `onnxruntime`, sin PyTorch ni Transformers.
- Soporte multilingüe con énfasis en escritura latina occidental; el rendimiento en escrituras no latinas (cirílico, árabe, hebreo, tailandés, hangul, CJK) es del 95,86 %, inferior al de los modelos `small` (97,65 %) y `large` (99,00 %).
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso, ya que no es un modelo generativo.

## Casos de uso

- Ingesta de datos en funciones serverless o AWS Lambda: con 6,80 MB de bundle y 3,98 ms por inferencia en un hilo de CPU, el modelo cabe en los límites de tamaño y tiempo de arranque en frío de funciones serverless y permite decidir automáticamente si un CSV subido por un usuario tiene cabecera antes de cargarlo en una base de datos.
- CLIs de procesamiento de datos: herramientas de línea de comandos escritas en Python o Rust pueden integrar el modelo ONNX para detectar cabeceras en ficheros CSV sin arrastrar dependencias pesadas como PyTorch, manteniendo el binario pequeño.
- Pipelines WASM en navegador: al ejecutarse con `onnxruntime` y un bundle de menos de 7 MB, puede cargarse en el navegador para previsualizar y validar CSV subidos por el usuario antes de enviarlos al servidor, mejorando la experiencia de herramientas de análisis de datos web.
- Herramientas de escritorio de análisis de datos: aplicaciones como visores de CSV o notebooks ligeros pueden usar el modelo para mostrar automáticamente la estructura detectada de un fichero, sin requerir GPU ni conexión a red.
- Enriquecimiento de pipelines ETL: en un pipeline de ingesta con cientos de ficheros CSV de proveedores distintos, el modelo puede clasificar cada fichero y decidir si aplicar una cabecera o no, sustituyendo heurísticas frágiles como `csv.Sniffer` (61,14 % en WTQ All-String frente al 98,61 % del modelo).
- Validación de esquemas en plataformas de datos: al inferir el esquema de columnas, el modelo puede alimentar un catálogo de datos o un sistema de validación que detecte cambios inesperados en la estructura de los ficheros recibidos.
- Procesamiento de tablas científicas: con un 100,00 % en Rdatasets Full (400 vistas), es adecuado para pipelines que ingieren conjuntos de datos estadísticos con estructuras heterogéneas.

## Benchmarks y rendimiento

| Benchmark | Vistas | csv-header-detector-tiny (6,80 MB, 3,98 ms) | DistilBERT 1D (68 MB, 178,7 ms) | csv.Sniffer (Python) | sniff_csv (DuckDB) |
|---|---:|---:|---:|---:|---:|
| Phase 2 Stress Suite | 90.174 | 99,22 % (pairwise 99,68 %, ECE 0,0025) | 98,84 % | — | — |
| All-String Test Slice | 52.641 | 98,76 % | 98,25 % | — | — |
| Numeric Headers (`2020, 2021...`) | 7.570 | 98,49 % | — | — | — |
| Wide Tables (64+ cols) | 2.984 | 100,00 % | — | — | — |
| WTQ All-String (zero-shot real) | 2.442 | 98,61 % (pairwise 99,34 %) | 96,60 % | 61,14 % | 50,16 % |
| WTQ Full (zero-shot real) | 4.216 | 98,46 % | 98,34 % | 86,84 % | 81,57 % |
| WTQ Short (2–4 rows) | 4.216 | 98,20 % | 97,75 % | 88,76 % | 84,72 % |
| Pollock Wild (CSV desordenados) | 52 | 100,00 % (52/52) | 92,31 % | 98,08 % | 100,00 % |
| Rdatasets Full (científicos) | 400 | 100,00 % (400/400) | 97,25 % | 98,00 % | 98,50 % |
| Real Clean OOD (esquemas no vistos) | 3.004 | 98,50 % (INT8; 99,60 % pairwise) | — | — | — |
| Real Clean All-String (esquemas no vistos) | 1.370 | 98,83 % (INT8) | — | — | — |

| Benchmark | FP32 ONNX | INT8 + INT8 | Delta de precisión |
|---|---:|---:|---:|
| WTQ All-String (2.442) | 98,61 % | 98,61 % | +0,00 % |
| Real Clean OOD (3.004) | 98,47 % | 98,50 % | +0,03 % |
| Real Clean All-String (1.370) | 98,83 % | 98,83 % | +0,00 % |
| Pollock Wild (52) | 100,00 % | 100,00 % | +0,00 % |
| Rdatasets Full (400) | 100,00 % | 100,00 % | +0,00 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU pura. La variante `xl` de la familia sí requiere GPU.
- Cabe en cualquier CPU consumer: el bundle INT8 ocupa 6,80 MB en disco y 3,98 ms de latencia en un hilo de CPU para una tabla de 16×8, y 27,18 ms para 16×64.
- Opciones de despliegue: `onnxruntime` (dependencia principal), `tokenizers` y `huggingface_hub`; opcionalmente `safetensors` para cargar embeddings FP32. No requiere PyTorch ni Transformers.
- Latencia y throughput: 3,98 ms por inferencia (16×8) y 27,18 ms (16×64) en un hilo de CPU con INT8; 5,90 ms y 41,18 ms respectivamente con FP32.
- No se dispone de datos de throughput en GPU ni en lotes grandes.

## Comparativa con modelos similares

| Modelo | Tamano INT8 | Latencia CPU 1 hilo (16×8 / 16×64) | Precision test (pairwise) | WTQ All-Str | No latino | Licencia |
|---|---:|---:|---:|---:|---:|---|
| csv-header-detector-tiny (este) | 6,80 MB | 3,98 / 27,2 ms | 99,22 % (99,68 %) | 98,61 % | 95,86 % | Apache 2.0 |
| csv-header-detector-small | 17,85 MB | 2,51 / 10,7 ms | 99,29 % (99,77 %) | 98,61 % | 97,65 % | Apache 2.0 |
| csv-header-detector-large | 148,73 MB | 9,10 / 65,4 ms | 99,55 % (99,90 %) | 98,98 % | 99,00 % | Apache 2.0 |
| csv-header-detector-xl | ~570 MB | GPU / servidor | 99,69 % (99,93 %) | 99,02 % | 99,40 % | Apache 2.0 |
| DistilBERT 1D (referencia) | 68 MB | 178,7 ms | 98,84 % | 96,60 % | no disponible | no disponible |

La familia `csv-header-detector` comparte licencia Apache 2.0 y arquitectura ONNX. La variante `tiny` es la de menor huella y la más lenta en tablas anchas (27,2 ms frente a 10,7 ms de la `small`); la `small` es la opción recomendada por el autor como predeterminada por equilibrio entre velocidad y precisión, mientras que la `large` y la `xl` están orientadas a máxima precisión y escrituras no latinas.

## Limitaciones y advertencias

- Soporte limitado de escrituras no latinas: 95,86 % en pruebas no latinas, por debajo de las variantes `small` (97,65 %) y `large` (99,00 %); para cirílico, árabe, hebreo, tailandés, hangul o CJK conviene usar un modelo superior de la familia.
- Velocidad en tablas anchas: 27,2 ms para 16×64 frente a 10,7 ms de la variante `small`; si el caso de uso implica tablas de 64 o más columnas con frecuencia, la `small` es más adecuada.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; su única tarea es clasificación tabular de cabeceras y esquemas.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni riesgos de alucinación (no aplica al no ser generativo).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías.
- No se especifican en la información disponible los parámetros totales, la longitud de contexto ni la arquitectura interna detallada, lo que limita la evaluación técnica en profundidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente con poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-tiny
- Variante small: https://huggingface.co/lovetech-ai/csv-header-detector-small
- Variante large: https://huggingface.co/lovetech-ai/csv-header-detector-large
- Variante xl: https://huggingface.co/lovetech-ai/csv-header-detector-xl
