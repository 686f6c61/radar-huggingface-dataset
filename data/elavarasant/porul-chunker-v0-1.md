# elavarasant/porul-chunker-v0.1

## Resumen

PorulChunker v0.1 (`porul-chunker`) es un detector semantico de fronteras de tema basado en un clasificador de tokens ONNX, desarrollado por el usuario de Hugging Face `elavarasant` para integrarse en la libreria homonima `porul-chunker`. Su funcion es predecir cambios de tema entre unidades de un documento ya parseado, de forma que los pipelines de RAG puedan trocear el texto en transiciones semanticas reales incluso cuando faltan encabezados Markdown, manteniendo intactos los bloques de codigo cercados y las tablas.

El modelo parte del backbone `BAAI/bge-small-en-v1.5`, afinado como clasificador binario de tokens (`0` = continuar, `1` = nuevo chunk semantico) y exportado a ONNX en dos variantes: FP32 (126,9 MB) e INT8 dinamico (32,3 MB). Emplea un esquema de ventana deslizante con `max_seq_len = 512`, dos unidades de contexto a izquierda y derecha y truncado head+tail a 96 tokens por unidad, lo que evita que bloques largos de codigo o tablas consuman todo el contexto.

Su relevancia actual radica en que aborda un cuello de botella habitual en RAG: el troceado ciego por tamano fijo produce chunks que rompen fronteras logicas. Segun la evaluacion publicada por el autor sobre 126 documentos tecnicos, la variante hibrida FP32 alcanza un F1 de frontera de 0,6944 frente a 0,2101 del troceado fijo de 512 tokens y 0,6605 de una heuristica basada solo en encabezados, con un 100 % de integridad en bloques de codigo y tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (backbone `BAAI/bge-small-en-v1.5`) afinado como clasificador binario de tokens (token classification, `num_labels=2`) |
| Parametros totales | No disponible de forma explicita; el backbone BGE-small tiene del orden de 33 millones de parametros, y los pesos FP32 del export ocupan 126,94 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len = 512`), con ventana deslizante de 2 unidades de contexto a izquierda y 2 a derecha y truncado head+tail a 96 tokens por unidad |
| Tipos de cuantizacion | INT8 dinamico (QInt8, `model_int8.onnx`, 32,3 MB) y FP32 (`model.onnx`, 126,9 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, ejes dinamicos de batch y longitud de secuencia), con tokenizer WordPiece rapido (`tokenizer.json`, `tokenizer_config.json`, `vocab.txt` de 30.522 tokens) |

## Arquitectura y entrenamiento

El modelo es un BERT de la familia BGE-small, derivado de `BAAI/bge-small-en-v1.5`, reconvertido en clasificador binario de tokens cuyo objetivo es marcar el primer token de cada unidad objetivo como inicio de nuevo chunk semantico (`1`) o continuacion (`0`). La inferencia se organiza mediante empaquetado en ventana deslizante: cada ejemplo cubre hasta 512 tokens e incluye dos unidades de contexto previas y dos posteriores, con truncado head+tail a 96 tokens para unidades sobredimensionadas. Las etiquetas de frontera se asignan exclusivamente al primer token de cada unidad objetivo con `unit_index >= 1`, aplicando mascara `-100` a `[CLS]`, `[SEP]`, continuaciones de subpalabra, la unidad 0 y las unidades de contexto solapadas.

La inferencia final es hibrida (estructural + neuronal): el componente `OnnxBoundaryDetector` asigna probabilidad 1,0 a los encabezados detectados en el `DocumentIR` con indice mayor que 0, y recurre a las probabilidades neuronales para el resto de bloques. Las probabilidades se comparan con umbrales calibrados recogidos en `porul_config.json`: 0,55 para la variante INT8 (`quantized=True`) y 0,65 para FP32 (`quantized=False`).

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; el unico dato de evaluacion es el conjunto `test.jsonl` con 126 archivos de documentacion tecnica no vistos, 3.758 unidades, 535 fronteras sin encabezado y 547 bloques de codigo o tabla. El repositorio incluye `training_metrics.json` y `onnx_export_report.json` con las metricas de entrenamiento, validacion y test y el informe de paridad del export ONNX.

## Capacidades

- Deteccion de fronteras semanticas de tema entre unidades de documento para troceado orientado a RAG.
- Clasificacion binaria a nivel de token (`0` = continuar, `1` = nuevo chunk semantico) sobre el primer token de cada unidad objetivo.
- Troceado de documentos Markdown que preserva de forma atomica los bloques de codigo cercados y las tablas (100 % de integridad en la evaluacion publicada).
- Funcionamiento sin encabezados: detecta transiciones de tema aunque el documento no tenga jerarquia de titulos, con una recall de 0,3813 en fronteras sin encabezado en la variante INT8 y 0,3664 en FP32.
- Inferencia hibrida que combina reglas estructurales sobre encabezados (`BlockType.HEADING`) con probabilidades neuronales.
- Procesamiento de documentos largos mediante ventana deslizante con contexto a ambos lados.
- Tokenizer WordPiece rapido y fichero `vocab.txt` compatible con ecosistemas .NET (`Microsoft.ML.Tokenizers.BertTokenizer`) para paridad entre plataformas.
- Soporte de ejecucion en CPU (la evaluacion publicada se realizo en Windows CPU con 2 hilos y `max_batch_size=4`).
- No dispone de tool calling, function calling, capacidades de agente, modo thinking, vision ni audio.

## Casos de uso

- Construccion de pipelines RAG sobre documentacion tecnica: el modelo segmenta manuales de API y guias en chunks que respetan las transiciones de tema, lo que mejora la precision de recuperacion frente al troceado por tamano fijo (F1 de frontera 0,6944 frente a 0,2101 en la evaluacion del autor).
- Indexacion de documentacion sin encabezados: en documentos donde se ha perdido la jerarquia Markdown, el detector recupera fronteras con una recall de 0,3813 en la variante INT8, donde la heuristica basada en encabezados solo llega a 0,0374.
- Preparacion de corpus para sistemas de preguntas y respuestas sobre codigo: al garantizar un 100 % de integridad de bloques de codigo cercados, los ejemplos de codigo llegan completos al indice y no se parten por la mitad.
- Ingesta de documentacion de API de frameworks como FastAPI, Pydantic o .NET C#: es el dominio declarado de entrenamiento y evaluacion, por lo que es el escenario con mejor ajuste esperado.
- Despliegue en entornos con recursos limitados: la variante INT8 de 32,3 MB y 626,4 MB de RAM pico permite ejecutar el troceado en CPU junto a otros servicios sin GPU dedicada.
- Integracion en herramientas .NET: el `vocab.txt` y los ficheros de tokenizer permiten reproducir la tokenizacion con `Microsoft.ML.Tokenizers.BertTokenizer` y mantener paridad con la implementacion Python.
- Evaluacion comparativa de estrategias de chunking: el modelo sirve como linea base neuronal frente a heuristicas o troceado fijo en estudios internos de calidad de recuperacion.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre `test.jsonl`: 126 archivos de documentacion tecnica no vistos, 3.758 unidades, 535 fronteras sin encabezado y 547 bloques de codigo o tabla, ejecutada en CPU de Windows con `threads=2` y `max_batch_size=4`.

| Estrategia | F1 de frontera | Precision | Recall | Recall sin encabezado | Integridad de codigo y tablas | Latencia CPU (ms/doc) | Throughput (tok/s) | Tamano del modelo (MB) | RAM pico (MB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FixedSize (512 tokens) | 0,2101 | 0,4757 | 0,1348 | 0,1290 | 87,2 % | 1,07 | 1.429.955,9 | 0,00 | 74,9 |
| Heuristica (solo encabezados) | 0,6605 | 1,0000 | 0,4931 | 0,0374 | 100,0 % | 2,49 | 610.878,0 | 0,00 | 73,4 |
| Porul Hibrido INT8 | 0,6647 | 0,6555 | 0,6742 | 0,3813 | 100,0 % | 1.309,05 | 1.161,3 | 32,27 | 626,4 |
| Porul Hibrido FP32 | 0,6944 | 0,7248 | 0,6663 | 0,3664 | 100,0 % | 3.297,25 | 461,0 | 126,94 | 654,2 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; el modelo no es un generador de texto y su evaluacion se limita a la tarea de deteccion de fronteras de chunking descrita.

## Requisitos de hardware

- VRAM: no requiere GPU; la evaluacion publicada se ejecuto en CPU.
- Memoria RAM pico: 626,4 MB con la variante INT8 y 654,2 MB con la variante FP32, segun la medicion del autor.
- Tamano en disco: 32,27 MB (`model_int8.onnx`) y 126,94 MB (`model.onnx`); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: ninguna en particular; por el tamano del modelo (del orden de decenas de millones de parametros) cabe en cualquier GPU consumer moderna (RTX 4090, RTX 3090, RTX 3060 o incluso GPUs de gama de entrada) y tambien en Apple Silicon, aunque el autor no publica datos de inferencia en GPU.
- Cabe en GPU consumer: si, con una huella de pesos inferior a 130 MB en FP32.
- Opciones de despliegue: ONNX Runtime (formato publicado, opset 17, ejes dinamicos de batch y secuencia), libreria `porul-chunker` para Python (`PorulChunker(repo_id=...)` o `model_path` local con `quantized=True/False`) y tokenizacion WordPiece en .NET mediante `Microsoft.ML.Tokenizers.BertTokenizer`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput en CPU (Windows, 2 hilos, `max_batch_size=4`): 1.309,05 ms por documento y 1.161,3 tok/s en INT8; 3.297,25 ms por documento y 461,0 tok/s en FP32. El modo FP32 es aproximadamente 2,5 veces mas lento que INT8 en esos mismos ajustes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en chunking | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| PorulChunker v0.1 (este modelo) | Clasificador de tokens BERT (ONNX, INT8/FP32) | Del orden de 33 M (backbone BGE-small); 32,3 MB en INT8 | 512 tokens por ventana deslizante | F1 de frontera 0,6944 (FP32) y 0,6647 (INT8) en el test del autor | Apache 2.0 | Hugging Face, 67 descargas, 2 likes |
| Heuristica de encabezados (linea base del autor) | Reglas sobre estructura Markdown | 0 | No aplica | F1 de frontera 0,6605; recall sin encabezado 0,0374 | No aplica | Incluida en `porul-chunker` |
| Troceado fijo de 512 tokens (linea base del autor) | Reglas por longitud | 0 | No aplica | F1 de frontera 0,2101; integridad de codigo y tablas 87,2 % | No aplica | Estandar en frameworks RAG |
| `BAAI/bge-small-en-v1.5` (modelo base) | Modelo de embeddings BERT | Del orden de 33 M | 512 tokens | No disponible para la tarea de chunking; es un modelo de representacion, no de deteccion de fronteras | MIT (segun el modelo base) | Hugging Face |

No se dispone de datos de otros detectores semanticos de fronteras comparables en la informacion proporcionada, por lo que la comparativa se limita a las lineas base evaluadas por el propio autor y al modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles y sobre documentacion tecnica (FastAPI, Pydantic, .NET C#); el rendimiento fuera de ese dominio o en otros idiomas no esta medido.
- La recall en fronteras sin encabezado es baja en terminos absolutos (0,3813 en INT8 y 0,3664 en FP32): el modelo detecta menos de la mitad de las transiciones de tema cuando no hay encabezados, por lo que conviene combinarlo con otras senales.
- La precision de la variante INT8 es de 0,6555 frente a 0,7248 en FP32; si la precision importa mas que el coste, la version FP32 es preferible a costa de un throughput unas 2,5 veces menor.
- El coste por documento es alto frente a heuristicas: 1.309 ms frente a 2,49 ms por documento en la evaluacion, lo que puede penalizar el procesamiento de corpus muy grandes.
- La salida del modelo son probabilidades por token y umbrales calibrados; no es un generador y no debe usarse para tareas de generacion, razonamiento ni tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `BAAI/bge-small-en-v1.5` tiene su propia licencia que conviene verificar antes de redistribuir pesos derivados.
- Estado v0.1: el propio autor senala que la sumarizacion multimodal de imagenes (`ImageSummarizerPort`) y los pipelines de OCR sobre PDF escaneado estan planificados para la version 0.2.0.
- Modelo con muy poca traccion (67 descargas, 2 likes) en el momento de la consulta; el soporte de la comunidad y el mantenimiento a largo plazo no estan garantizados.
- Las metricas publicadas provienen exclusivamente del autor y de un unico conjunto de test; no hay evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elavarasant/porul-chunker-v0.1
- Repositorio de la libreria `porul-chunker`: https://github.com/elavarasan-2003/porul-chunker
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Ficheros incluidos en el repositorio: `model_int8.onnx`, `model.onnx`, `porul_config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.txt`, `training_metrics.json` y `onnx_export_report.json` (disponibles en la URL del modelo)
