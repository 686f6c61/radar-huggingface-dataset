# elavarasant/porul-chunker-v0.1

## Resumen

PorulChunker v0.1 (`porul-chunker`) es un detector de fronteras semanticas en formato ONNX desarrollado por elavarasant. Su funcion es predecir cambios de tema entre unidades de documento ya parseadas (parrafos, bloques de codigo, tablas) para que los pipelines de RAG dividan el texto en fragmentos coherentes, incluso cuando el documento carece de encabezados Markdown. Se presenta como un token classifier binario de 2 etiquetas: `0` (continuar) y `1` (nuevo chunk semantico).

El modelo parte del backbone `BAAI/bge-small-en-v1.5`, afinado para clasificacion de tokens con una ventana deslizante de 512 tokens y contexto izquierdo y derecho de 2 unidades, con truncado cabeza-cola a 96 tokens por unidad para no penalizar bloques de codigo o tablas. Se distribuye cuantizado en INT8 dinamico (32,3 MB) y en FP32 (126,9 MB), con umbrales calibrados de 0,55 (INT8) y 0,65 (FP32), e integra una capa hibrida que respeta encabezados estructurales y preserva bloques de codigo y tablas de forma atomica.

Su relevancia actual reside en un problema practico de RAG: el chunking fijo de 512 tokens obtiene un F1 de frontera de 0,2101 en el conjunto de evaluacion, frente a 0,6944 del modelo hibrido FP32 y 0,6647 en INT8, manteniendo ademas un 100 % de integridad en bloques de codigo y tablas. Con licencia Apache 2.0 y solo 32 MB en INT8, es una pieza ligera y desplegable en CPU para etapas de preprocesado documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (WordPiece), derivado de BAAI/bge-small-en-v1.5, adaptado como token classifier binario para deteccion de fronteras semanticas; exportado a ONNX (opset 17) |
| Parametros totales | No disponible (el repo ocupa 0,2 GB; pesos FP32 ONNX de 126,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana deslizante, con `left_context_units=2`, `right_context_units=2` y `max_unit_tokens=96` por unidad (truncado cabeza-cola) |
| Tipos de cuantizacion | INT8 dinamico (QInt8) y FP32; no se indican otras opciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Ingles (entrenado y evaluado en documentacion tecnica en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model.onnx`), tokenizer Fast WordPiece (`tokenizer.json`, `vocab.txt` de 30.522 tokens) |

## Arquitectura y entrenamiento

El modelo es un backbone `BAAI/bge-small-en-v1.5` reentrenado como clasificador de tokens con `num_labels=2`, donde la etiqueta 1 marca el primer token de cada unidad candidata a iniciar un nuevo chunk semantico. El procesamiento usa empaquetado con ventana deslizante y contexto a izquierda y derecha de dos unidades, y las etiquetas se aplican exclusivamente al primer token de cada unidad objetivo (`unit_index >= 1`); se enmascara con `-100` a `[CLS]`, `[SEP]`, continuaciones de subword, la unidad 0 y las unidades de contexto solapadas. Las unidades superiores a 96 tokens se truncan combinando inicio y final para que codigo y tablas extensos no consuman el presupuesto de contexto.

La inferencia es hibrida: `OnnxBoundaryDetector` combina las senales estructurales del `DocumentIR` (cualquier `BlockType.HEADING` con indice mayor que 0 se asigna con probabilidad 1,0) con las probabilidades neuronales para los bloques sin encabezado. Los umbrales calibrados incluidos en `porul_config.json` son 0,55 con cuantizacion INT8 y 0,65 en FP32. La evaluacion se realizo sobre 126 archivos de documentacion tecnica no vistos (3.758 unidades, 535 fronteras con encabezados eliminados y 547 bloques de codigo o tabla) en CPU Windows con dos hilos y `max_batch_size=4`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de tokens para deteccion de fronteras semanticas entre unidades de documento (etiquetas 0 y 1).
- Segmentacion semantica de documentacion tecnica sin depender de encabezados Markdown.
- Integracion en pipelines de chunking para RAG mediante la libreria `porul-chunker`.
- Preservacion atomica de bloques de codigo cercados (fenced code blocks) y tablas Markdown.
- Combinacion de senales estructurales y neuronales en un detector hibrido.
- Inferencia ONNX multibatch y longitud de secuencia dinamicas.
- Tokenizador WordPiece con `vocab.txt` de 30.522 tokens para paridad en .NET (`Microsoft.ML.Tokenizers.BertTokenizer`).
- Soporte de cuantizacion INT8 para despliegue ligero en CPU.
- No se declaran capacidades adicionales: ni generacion de texto, ni razonamiento, ni tool calling, ni agentes, ni vision o audio, ni multilingueismo mas alla del ingles.

## Casos de uso

- Chunking de documentacion tecnica para RAG: el modelo detecta transiciones topicas entre parrafos y bloques, de modo que cada fragmento indexado corresponde a un tema coherente y mejora la precision del recuperado frente al corte por tamano fijo.
- Ingesta de documentacion sin encabezados: en documentacion exportada como texto plano o HTML cuyas etiquetas `h1`-`h6` se han perdido, el detector recupera fronteras con un recall del 36,6-38,1 % sobre las fronteras eliminadas, frente al 3,7 % de un heuristico basado solo en encabezados.
- Preservacion de bloques de codigo y tablas: el pipeline mantiene intactos los bloques cercados y tablas, con un 100 % de integridad en la evaluacion, evitando fragmentos partidos a mitad de un ejemplo de codigo o de una tabla de referencia de API.
- Generacion de bases vectoriales en entorno de CPU: con 32,3 MB en INT8 y un pico de 626,4 MB de RAM, el modelo puede ejecutarse en servidores sin GPU como paso previo a un pipeline de embeddings.
- Pipelines .NET y entornos heterogeneos: la inclusion de `vocab.txt` con 30.522 tokens y el formato ONNX permiten reproducir el mismo tokenizado en aplicaciones .NET y Python sin divergencias entre ecosistemas.
- Documentacion de frameworks y librerias (FastAPI, Pydantic, .NET C#): el modelo fue entrenado y evaluado sobre este tipo de documentos tecnicos, por lo que es adecuado para herramientas que indexan manuales de API o guias de referencia en ingles.
- Segmentacion previa a resumen o traduccion por secciones: al agrupar el documento en unidades tematicas, se puede procesar cada chunk por separado con un modelo generativo y reducir los cortes arbitrarios.

## Benchmarks y rendimiento

Evaluacion sobre `test.jsonl`: 126 archivos de documentacion tecnica no vistos, 3.758 unidades, 535 fronteras con encabezados eliminados y 547 bloques de codigo o tabla, en CPU Windows con `threads=2` y `max_batch_size=4`.

| Estrategia | F1 de frontera | Precision | Recall | Recall con encabezados eliminados | Integridad de codigo y tablas | Latencia CPU (ms/doc) | Throughput (tok/s) | Tamano del modelo (MB) | RAM pico (MB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FixedSize (512 tokens) | 0,2101 | 0,4757 | 0,1348 | 0,1290 | 87,2 % | 1,07 | 1.429.955,9 | 0,00 | 74,9 |
| Heuristic (solo encabezados) | 0,6605 | 1,0000 | 0,4931 | 0,0374 | 100,0 % | 2,49 | 610.878,0 | 0,00 | 73,4 |
| Porul Hybrid INT8 | 0,6647 | 0,6555 | 0,6742 | 0,3813 | 100,0 % | 1.309,05 | 1.161,3 | 32,27 | 626,4 |
| Porul Hybrid FP32 | 0,6944 | 0,7248 | 0,6663 | 0,3664 | 100,0 % | 3.297,25 | 461,0 | 126,94 | 654,2 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas generales tipo MMLU, HumanEval o GSM8K, ya que el modelo es un clasificador de tokens y no un modelo generativo.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado y evaluado para ejecucion en CPU; el benchmark reporta 1309,05 ms por documento en INT8 y 3297,25 ms por documento en FP32 con dos hilos.
- VRAM estimada: no aplica para el despliegue de referencia en CPU; al ser un modelo ONNX de 32,3 MB (INT8) o 126,9 MB (FP32), cabe con holgura en cualquier GPU consumer con soporte ONNX Runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; no se especifican modelos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, dado el tamano de pesos (32 MB INT8 / 127 MB FP32), aunque no hay mediciones de latencia en GPU publicadas.
- Memoria operativa: pico de RAM de 626,4 MB en INT8 y 654,2 MB en FP32 bajo la configuracion de benchmark (`max_batch_size=4`, dos hilos).
- Opciones de despliegue: ONNX Runtime (libreria `porul-chunker` en Python) y, segun la model card, paridad de tokenizacion en .NET mediante `Microsoft.ML.Tokenizers.BertTokenizer`. No se indican soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,07 ms/doc y 1.429.955,9 tok/s con corte fijo de 512 tokens; 2,49 ms/doc y 610.878,0 tok/s con heuristico de encabezados; 1309,05 ms/doc y 1161,3 tok/s con Porul Hybrid INT8; 3297,25 ms/doc y 461,0 tok/s con Porul Hybrid FP32.

## Comparativa con modelos similares

| Estrategia | F1 de frontera | Precision | Recall | Recall con encabezados eliminados | Integridad de codigo y tablas | Latencia CPU (ms/doc) | Tamano (MB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FixedSize (512 tokens) | 0,2101 | 0,4757 | 0,1348 | 0,1290 | 87,2 % | 1,07 | 0,00 |
| Heuristic (solo encabezados) | 0,6605 | 1,0000 | 0,4931 | 0,0374 | 100,0 % | 2,49 | 0,00 |
| Porul Hybrid INT8 | 0,6647 | 0,6555 | 0,6742 | 0,3813 | 100,0 % | 1309,05 | 32,27 |
| Porul Hybrid FP32 | 0,6944 | 0,7248 | 0,6663 | 0,3664 | 100,0 % | 3297,25 | 126,94 |

Las unicas alternativas comparadas en la informacion disponible son las estrategias de chunking fijo y por heuristico de encabezados. No se proporcionan datos de otros detectores de fronteras semanticas ni de modelos de chunking comparables; en consecuencia, no hay comparativa con modelos de terceros disponible.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente sobre documentacion tecnica en ingles (FastAPI, Pydantic y .NET C#); el rendimiento en otros dominios o idiomas no esta medido y es previsiblemente peor.
- Solo cubre el idioma ingles segun la model card; no hay soporte multilingue declarado.
- El modelo no genera texto ni resume: es un clasificador de tokens y debe combinarse con separadores de unidades previos (parsing de Markdown a `DocumentIR`) para operar.
- El recall sobre fronteras sin encabezados es del 36,6-38,1 %, por lo que una parte importante de las transiciones topicas no marcadas estructuralmente sigue sin detectarse.
- El F1 de frontera (0,66-0,69) implica precision y recall en torno al 65-72 %; en pipelines sensibles a cortes erroneos conviene revisar el umbral calibrado.
- El throughput del modo hibrido es muy inferior al de los metodos heuristicos (1161,3 tok/s frente a 610.878,0 tok/s del heuristico), con un coste de 1,3 a 3,3 segundos por documento en CPU.
- La cuantizacion INT8 reduce el F1 en 0,03 puntos respecto a FP32 y aumenta la precision de 0,7248 a 0,6555; para aplicaciones de alta exigencia puede preferirse FP32.
- Los umbrales (`0.55` en INT8 y `0.65` en FP32) estan calibrados para el dominio evaluado y pueden requerir reajuste en otros corpora.
- Funcionalidades de multimodalidad (resumen de imagenes mediante `ImageSummarizerPort`) y OCR de PDF escaneados solo estan planificadas para `v0.2.0`; no existen en v0.1.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se declaran restricciones adicionales en la informacion disponible.
- Es un modelo con 0 descargas y 1 like en el momento de la consulta y creado el 2026-12-25, por lo que carece de validacion comunitaria y de un historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/elavarasant/porul-chunker-v0.1
- Repositorio del autor (porul-chunker): https://github.com/elavarasan-2003/porul-chunker
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
