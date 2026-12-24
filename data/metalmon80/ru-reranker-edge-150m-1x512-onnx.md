# metalmon80/ru-reranker-edge-150m-1x512-onnx

## Resumen

`ru-reranker-edge-150m-1x512-onnx` es una reexportacion del modelo cross-encoder `sshalimov04/ru-reranker-edge-150m`, de arquitectura ModernBERT y orientado al reranking de pasajes en ruso. El autor, `metalmon80`, no modifica los pesos: solo fija las dimensiones dinamicas del grafo ONNX a una forma estatica `1x512`, de modo que el modelo pueda ejecutarse realmente en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante el proveedor VitisAI de ONNX Runtime.

El problema que resuelve es concreto y bien documentado: con ejes dinamicos (`[-1, -1]`), el proveedor VitisAI no puede inferir las formas, se registra como activo pero omite el subgrafo, y la inferencia acaba ejecutandose en silencio sobre la CPU. Con las formas fijadas, el autor mide en un Strix Halo que el uso de CPU pasa del 100 % de un nucleo al 0,00 %, con 60 envios a la NPU y un tiempo total de 4,6 s frente a 10,9 s en el modelo original, para una solicitud de 60 pasajes de 512 tokens.

Es relevante porque muestra un patron de despliegue en edge para reranking en produccion: modelos pequenos de ~150 M de parametros, en fp16 (285,8 MiB), con entrada `input_ids` + `attention_mask` (int64) y salida `logits [1,1]` (float32), que liberan CPU en equipos con NPU integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking) |
| Parametros totales | ~150 M (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (forma de entrada fijada a `1x512`) |
| Tipos de cuantizacion | fp16 (archivo publicado); el modelo base incluye una variante `model_quantized.onnx` no usable en NPU |
| Idiomas soportados | ruso (segun tags y nombre del modelo; lista oficial de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16, formas estaticas `1x512`); tamano 285,8 MiB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT que puntua pares consulta-pasaje y devuelve un unico logit por par (`logits [1,1]`). La exportacion a ONNX conserva los pesos del modelo base `sshalimov04/ru-reranker-edge-150m` sin cambios; la unica diferencia respecto al archivo `onnx/model_fp16.onnx` original son las declaraciones de dimension en el grafo, fijadas con `onnxruntime.tools.make_dynamic_shape_fixed` sobre los ejes `b` (batch = 1) y `s` (secuencia = 512).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO u otras. La innovacion tecnica destacable de esta ficha es de despliegue, no de entrenamiento: la fijacion de formas para habilitar la ejecucion en la NPU XDNA2 via VitisAI, con compilacion previa del grafo (pico de ~5,7 GiB de RAM, unos seis minutos) y cache reutilizable entre maquinas porque se indexa por contenido del modelo.

## Capacidades

- Reranking de pasajes en ruso: puntua pares consulta-documento con un cross-encoder y devuelve un logit de relevancia.
- Integracion en pipelines de recuperacion (RAG): reordenacion de candidatos devueltos por un retriever de primera etapa.
- Ejecucion en ONNX Runtime con el proveedor VitisAI sobre NPU AMD XDNA2 (Ryzen AI), con formas estaticas `1x512`.
- Ejecucion en CPU como alternativa cuando no hay NPU disponible.
- Inferencia en fp16 con entrada `input_ids` y `attention_mask` en int64.
- Soporte de lotes de tamano 1 (forma de batch fijada a 1); el procesamiento de varios pasajes requiere invocaciones sucesivas.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo discriminativo de ranking.

## Casos de uso

- Reranking en pipelines RAG en ruso: tras recuperar, por ejemplo, 60 candidatos con un retriever vectorial o BM25, el modelo puntua cada par consulta-pasaje y reordena los resultados antes de pasarlos al generador. La ventana de 512 tokens encaja con fragmentos de documento tipicos.
- Busqueda documental en equipos de escritorio con Ryzen AI: el despliegue en NPU libera la CPU (0,00 % de uso de un nucleo frente al 100 % en el modelo dinamico), lo que permite mantener el reranking activo en segundo plano sin penalizar la aplicacion principal.
- Asistentes locales sobre corpus privados: al ejecutarse en el propio equipo con un modelo de 285,8 MiB en fp16, los documentos no salen de la maquina, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Ordenacion de resultados en motores de busqueda internos: el cross-encoder refina el orden de la primera etapa con una puntuacion supervisada por par, mejorando la precision en la cabeza del ranking.
- Filtrado de contexto para LLM: dado un prompt y una lista de fragmentos recuperados, el modelo descarta los pasajes con logit bajo antes de construir el contexto final, reduciendo tokens de entrada.
- Evaluacion offline de sistemas de recuperacion: el modelo puede usarse para puntuar conjuntos de pares consulta-documento y comparar configuraciones de retriever con una metrica de relevancia consistente.
- Clasificacion de pares consulta-respuesta en soporte tecnico: puntuar candidatos de una base de conocimiento en ruso para sugerir el articulo mas relevante antes de mostrarlo al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (tipo MMLU, HumanEval o metricas de ranking como nDCG/MRR) en la informacion disponible.

El autor si publica una medicion de rendimiento de ejecucion en un AMD Strix Halo (XRT 2.26.89, firmware NPU 1.1.2.65, Ryzen AI 1.9.0), con una solicitud de 60 pasajes de 512 tokens:

| Modelo | Formas de entrada | CPU | Envios a NPU | Tiempo total |
|---|---|---|---|---|
| `onnx/model_fp16.onnx` original | `[-1, -1]` | 100 % de un nucleo | 0 | 10,9 s |
| Este archivo | `[1, 512]` | 0,00 % | 60 | 4,6 s |

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo pesa 285,8 MiB en fp16; en CPU o GPU el consumo de memoria es del orden de unos cientos de MiB, aunque no se publica una cifra exacta de VRAM.
- Compilacion para NPU: pico de ~5,7 GiB de RAM durante la primera compilacion del grafo (unos seis minutos); el resultado se cachea y la sesion arranca en segundos en ejecuciones posteriores. La cache se indexa por contenido del modelo, por lo que puede copiarse entre maquinas.
- GPU recomendadas: no disponible; el modelo esta pensado para NPU AMD XDNA2 (Ryzen AI) y CPU, no se documenta uso en GPU NVIDIA.
- Cabe en GPU consumer: no hay datos especificos; por tamano (285,8 MiB) cabria en cualquier GPU consumer, pero no se ha validado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime con proveedor VitisAI (NPU Ryzen AI) o proveedor CPU; el modelo base incluye variantes ONNX adicionales.
- Latencia y throughput: 4,6 s para 60 pasajes de 512 tokens en NPU (unos 77 ms por pasaje) y 10,9 s en CPU en el mismo equipo, segun la medicion del autor.
- Advertencia de cuantizacion: no cuantizar a int8 para esta NPU; el compilador de AMD solo acepta int8 como QDQ alrededor de operadores que ejecuta en CPU (203 de 1498 operadores en NPU frente a 993 de 1009 en float). La variante `onnx/model_quantized.onnx` publicada no es usable en la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `metalmon80/ru-reranker-edge-150m-1x512-onnx` | ~150 M | 512 | ONNX fp16, formas estaticas | Apache 2.0 | Ejecucion real en NPU XDNA2; 4,6 s / 60 pasajes |
| `sshalimov04/ru-reranker-edge-150m` (base) | ~150 M | 512 | ONNX con ejes dinamicos | Apache 2.0 | Mismo modelo sin fijar formas; en NPU cae a CPU (10,9 s / 60 pasajes) |
| Rerankers multilingues tipo BGE-reranker-base | no disponible | no disponible | no disponible | no disponible | Alternativa de la misma categoria; datos no verificados en la informacion disponible |

No se dispone de datos de benchmarks que permitan comparar la calidad de ranking frente a otras alternativas.

## Limitaciones y advertencias

- El modelo esta orientado al ruso; no se documenta soporte para otros idiomas.
- La forma de entrada esta fijada a batch 1 y secuencia 512: no admite lotes mayores ni secuencias mas largas sin reexportar el grafo.
- En NPU, un proveedor VitisAI registrado no garantiza ejecucion en NPU; hay que verificar la forma estatica en la sesion, el uso de CPU del proceso y la columna Submissions de `xrt-smi examine -r aie-partitions`. La columna GOPS no es fiable (marco 2 tanto en NPU como en CPU en XRT 2.26.89).
- No cuantizar a int8 para NPU: la mayoria de operadores acabarian en CPU.
- La primera ejecucion exige compilar el grafo (~5,7 GiB de RAM, ~6 minutos); sin cache, la latencia inicial es alta.
- Al ser un cross-encoder, el coste escala linealmente con el numero de pasajes a puntuar; no sustituye a un retriever de primera etapa.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la puntuacion de relevancia puede ser poco fiable en dominios muy alejados de los datos de entrenamiento del modelo base, cuyo dataset no se documenta.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/metalmon80/ru-reranker-edge-150m-1x512-onnx
- Modelo base: https://huggingface.co/sshalimov04/ru-reranker-edge-150m
- Herramienta de fijacion de formas: `python -m onnxruntime.tools.make_dynamic_shape_fixed` (documentacion de ONNX Runtime)
