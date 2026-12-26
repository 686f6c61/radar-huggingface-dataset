# lovetech-ai/csv-header-detector-tiny

## Resumen

`lovetech-ai/csv-header-detector-tiny` es un modelo compacto de clasificación tabular especializado en detectar si la primera fila de un fichero CSV contiene cabeceras y en inferir el esquema de columnas. Lo desarrolla el usuario lovetech-ai y se publica en Hugging Face bajo licencia Apache 2.0, con runtime ONNX Runtime y sin dependencia de PyTorch. El problema que resuelve es el de la ingesta de datos masiva: decidir automáticamente si una tabla tiene cabecera, algo que los sniffers heurísticos clásicos fallan con frecuencia en tablas anchas, todo en texto o con cabeceras numéricas.

La relevancia del modelo está en su relación entre tamaño, latencia y precisión. El bundle INT8 completo ocupa 6,80 MB y el FP32 23,52 MB, con una latencia declarada de 0,40 ms por tabla en lotes sobre una RTX 3090 y 3,98 ms con un solo núcleo de CPU. En la suite de estrés de fase 2 reporta un 99,22 % de precisión de test y un 98,61 % en el conjunto zero-shot WTQ All-String, por encima de un DistilBERT 1D de 68 MB y 178,7 ms.

Se distribuye como familia de cuatro variantes (tiny, small, large y xl) y está pensado tanto para pipelines GPU de alto rendimiento como para entornos embebidos, serverless, CLI de escritorio o WASM en navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación tabular 2D exportado a ONNX; el autor no detalla la topología interna) |
| Parámetros totales | No disponible (el tamaño se reporta por peso: 8,45 MB el grafo FP32 y 2,49 MB el grafo INT8) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada tabular 2D; el autor indica solo configuraciones de lote de 16 filas por 8 o 64 columnas) |
| Tipos de cuantización | INT8 dinámico (bundle de 6,80 MB) y FP32 (bundle de 23,52 MB) |
| Idiomas soportados | Inglés y multilingüe (soporte no latino reportado en un 95,86 % en la variante tiny) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_int8.onnx`), embeddings estáticos en `embeddings_fp32.safetensors` y `embeddings_int8.npz`; tokenizador en `tokenizer.json` |
| Tamaño del bundle | 23,52 MB en FP32 (8,45 + 14,42 + 0,65 MB) y 6,80 MB en INT8 (2,49 + 3,66 + 0,65 MB) |
| Librería / runtime | `onnxruntime` (soporte de `onnxruntime-gpu`, CUDA, ROCm, DirectML, CoreML y CPU) |
| Pipeline declarado | `tabular-classification` |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El autor describe el modelo como un detector de cabeceras CSV «neural-grade» para tablas 2D, con dos grafos ONNX (FP32 e INT8) y embeddings estáticos empaquetados por separado en un fichero safetensors o npz. El runtime selecciona automáticamente FP32 en GPU (CUDA, ROCm, DirectML, CoreML) e INT8 en CPU. No se publican datos sobre el número de capas, la dimensión del modelo, el mecanismo de atención o si el encoder es un transformer o una alternativa ligera, por lo que la topología interna debe considerarse no disponible.

Tampoco se detalla el corpus de entrenamiento: no se indica el número de tablas, el número de tokens ni si hubo ajuste fino con RLHF o DPO (en una tarea de clasificación supervisada, esos pasos no serían de aplicación habitual). Lo que sí se documenta es la evaluación: la suite de estrés de fase 2 cubre 90.174 vistas, y los benchmarks reales se presentan como estrictamente zero-shot. La cuantización a INT8 dinámico no degrada la precisión: +0,00 % en WTQ All-String, Pollock Wild, Rdatasets Full y Real Clean All-String, y +0,03 % en Real Clean OOD. Existe un modo de embeddings INT8 estáticos que se combina con el grafo FP32 en la tabla de fidelidad de cuantización.

## Capacidades

- Detección binaria de cabecera en CSV: decide si la primera fila es cabecera o datos.
- Clasificación tabular con pipeline `tabular-classification` para inferencia de esquema.
- Funcionamiento en tablas anchas: 100,00 % de precisión reportada en tablas de 64 o más columnas.
- Cabeceras numéricas: 98,49 % de precisión en cabeceras como `2020, 2021, …`.
- Tablas con todas las celdas en texto (All-String): 98,76 % en el slice de test de 52.641 vistas y 98,61 % zero-shot en WTQ All-String.
- Tablas cortas de 2 a 4 filas: 98,20 % en WTQ Short.
- Multilingüe, con 95,86 % de precisión en escrituras no latinas; el autor recomienda las variantes small, large o xl para cirílico, árabe, hebreo, tailandés, hangul o CJK.
- Inferencia por lotes con batching 16×8 y 16×64 en GPU y CPU.
- Ejecución sin PyTorch: solo ONNX Runtime y tokenizador JSON.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni modo de razonamiento; es un clasificador, no un modelo generativo.

## Casos de uso

- Ingesta de datos en pipelines ETL: clasificar automáticamente cada tabla que llega para decidir si hay que activar la interpretación de la primera fila como cabecera, algo crítico cuando el esquema es desconocido. La ventana de latencia de 0,40 ms por tabla en lotes GPU permite procesar miles de ficheros por segundo.
- Funciones serverless y AWS Lambda: el bundle INT8 de 6,80 MB cabe sin problemas en los límites de despliegue de Lambda y similares, y evita la dependencia de PyTorch, reduciendo el tamaño del paquete y el tiempo de arranque en frío.
- Herramientas de escritorio de análisis de datos: con 3,98 ms para lote 16×8 en un único hilo de CPU, la detección puede ejecutarse de forma interactiva al abrir un CSV sin bloquear la interfaz.
- Navegador y WASM: el tamaño de 6,80 MB permite cargar el detector en un cliente web para previsualizar y validar CSVs antes de subirlos al servidor, sin enviar datos a terceros.
- Catálogos científicos y tablas limpias: con 100,00 % en Rdatasets Full (400 tablas) y 100,00 % en Pollock Wild (52/52), es adecuado para procesos de curación de datos que priorizan pocos falsos positivos.
- Detección de esquema en feeds de datos abiertos: 98,50 % en Real Clean OOD y 98,83 % en Real Clean All-String sobre esquemas no vistos sugieren buena generalización a catálogos nuevos sin reentrenamiento.
- Clasificación previa en entornos de GPU de alto rendimiento: con unos 2.500 tablas/s en modo batch sobre RTX 3090, sirve como filtro de primera fase antes de procesadores de tabla más pesados.
- Detección en tablas anchas de telemetría o logs exportados: el 100,00 % en tablas de 64 o más columnas cubre el caso frecuente de exports con decenas de campos por fila.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluación zero-shot estrictamente retenida):

| Benchmark | Vistas | `csv-header-detector-tiny` (6,80 MB, 3,98 ms) | 1D DistilBERT (68 MB, 178,7 ms) | Python `csv.Sniffer` | DuckDB `sniff_csv` |
|---|---:|---:|---:|---:|---:|
| Suite de estrés fase 2 | 90.174 | 99,22 % (pairwise 99,68 %, ECE 0,0025) | 98,84 % | — | — |
| All-String test slice | 52.641 | 98,76 % | 98,25 % | — | — |
| Cabeceras numéricas | 7.570 | 98,49 % | — | — | — |
| Tablas anchas (64+ columnas) | 2.984 | 100,00 % | — | — | — |
| WTQ All-String (zero-shot real) | 2.442 | 98,61 % (pairwise 99,34 %) | 96,60 % | 61,14 % | 50,16 % |
| WTQ Full (zero-shot real) | 4.216 | 98,46 % | 98,34 % | 86,84 % | 81,57 % |
| WTQ Short (2-4 filas) | 4.216 | 98,20 % | 97,75 % | 88,76 % | 84,72 % |
| Pollock Wild (CSV desordenados) | 52 | 100,00 % (52/52) | 92,31 % | 98,08 % | 100,00 % |
| Rdatasets Full (científico) | 400 | 100,00 % (400/400) | 97,25 % | 98,00 % | 98,50 % |
| Real Clean OOD (esquemas no vistos) | 3.004 | 98,50 % (INT8; pairwise 99,60 %) | — | — | — |
| Real Clean All-String (esquemas no vistos) | 1.370 | 98,83 % (INT8) | — | — | — |

Fidelidad de cuantización:

| Benchmark | FP32 ONNX | INT8 + INT8 | Delta de precisión |
|---|---:|---:|---:|
| WTQ All-String (2.442) | 98,61 % | 98,61 % | +0,00 % |
| Real Clean OOD (3.004) | 98,47 % | 98,50 % | +0,03 % |
| Real Clean All-String (1.370) | 98,83 % | 98,83 % | +0,00 % |
| Pollock Wild (52) | 100,00 % | 100,00 % | +0,00 % |
| Rdatasets Full (400) | 100,00 % | 100,00 % | +0,00 % |

Nota: las cifras son las publicadas en la model card por el autor; no se han verificado de forma independiente.

## Requisitos de hardware

- Bundle INT8: 6,80 MB de descarga; cabe en cualquier entorno con CPU y unos pocos MB de RAM adicionales para el runtime ONNX.
- Bundle FP32: 23,52 MB de descarga; recomendado en GPU con CUDA, ROCm, DirectML o CoreML.
- GPU: el autor reporta 0,40 ms por tabla (lote 16×8) y 2,86 ms (lote 16×64) en una RTX 3090, es decir, del orden de 2.500 tablas/s en modo batch; también se enumera compatibilidad con CUDA y ROCm en general.
- CPU: 3,98 ms (16×8) y 27,18 ms (16×64) con un solo hilo; 5,90 ms y 41,18 ms en FP32.
- GPU de consumo: el entrecomillado de 6,80 MB en INT8 hace que quepa en cualquier GPU de consumo; el modelo es lo bastante pequeño para no depender de VRAM dedicada significativa.
- Despliegue: `onnxruntime` y `onnxruntime-gpu`; exportado para DirectML y CoreML; viable en serverless, CLI de escritorio y navegador vía WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: ver la tabla de la sección de benchmarks y las cifras por configuración anteriores.

## Comparativa con modelos similares

| Modelo | Tamaño INT8 / FP32 | GPU batch (16×8 / 16×64) | CPU 1 hilo (16×8 / 16×64) | Precisión test (pairwise) | WTQ All-String | No latino | Licencia / disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|
| `csv-header-detector-tiny` | 6,80 MB / 23,5 MB | 0,40 / 2,86 ms | 3,98 / 27,2 ms | 99,22 % (99,68 %) | 98,61 % | 95,86 % | Apache 2.0, Hugging Face |
| `csv-header-detector-small` | 17,85 MB / 63,3 MB | 0,24 / 0,99 ms | 2,51 / 10,7 ms | 99,29 % (99,77 %) | 98,61 % | 97,65 % | Apache 2.0, Hugging Face |
| `csv-header-detector-large` | 148,7 MB / 291,4 MB | 0,78 / 6,21 ms | 9,10 / 65,4 ms | 99,55 % (99,90 %) | 98,98 % | 99,00 % | Apache 2.0, Hugging Face |
| `csv-header-detector-xl` | ~570 MB | 0,74 / 6,20 ms (head) | No disponible | 99,69 % (99,93 %) | 99,02 % | 99,40 % | Apache 2.0, Hugging Face |
| 1D DistilBERT (referencia del autor) | 68 MB | No disponible | 178,7 ms | 98,84 % | 96,60 % | No disponible | No disponible en el documento |

Alternativas heurísticas citadas por el autor, sin licencia ni tamaño aplicable: Python `csv.Sniffer` (WTQ All-String 61,14 %, Pollock Wild 98,08 %) y DuckDB `sniff_csv` (WTQ All-String 50,16 %, Pollock Wild 100,00 %).

## Limitaciones y advertencias

- El autor no detalla la arquitectura interna, el número de parámetros ni la composición del conjunto de entrenamiento; no es posible auditar la procedencia de los datos ni el riesgo de contaminación con los benchmarks.
- Soporte multilingüe limitado en la variante tiny: 95,86 % en escrituras no latinas; el propio autor recomienda las variantes small, large o xl para cirílico, árabe, hebreo, tailandés, hangul y CJK.
- Latencia mayor en tablas anchas: 10,7 ms en 64 columnas frente a las variantes superiores, según la nota del autor.
- Todas las métricas provienen de la model card y no han sido replicadas de forma independiente; el repositorio tiene 11 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.
- Repositorio con tamaño reportado de 0,0 GB en los metadatos, dato que conviene contrastar antes de usarlo en automatizaciones que dependan del tamaño.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin marca registrada; no se indican restricciones adicionales en la model card.
- El modelo solo resuelve clasificación de cabecera y esquema; no debe emplearse como generador de texto ni como agente.
- No se documentan sesgos demográficos ni sociales para esta tarea; el riesgo principal en producción es de falsos positivos en tablas mixtas o muy cortas, aunque WTQ Short queda en 98,20 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/csv-header-detector-tiny
- Variante small: https://huggingface.co/lovetech-ai/csv-header-detector-small
- Variante large: https://huggingface.co/lovetech-ai/csv-header-detector-large
- Repositorio de la familia: https://huggingface.co/lovetech-ai/csv-header-detector-xl
- Recursos gráficos mencionados en la model card: `assets/benchmark_real_world.png`, `assets/pareto_size_latency_accuracy.png` y `assets/architecture_overview.png` (rutas relativas dentro del repositorio del modelo en Hugging Face).
