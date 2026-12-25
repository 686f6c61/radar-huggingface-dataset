# mmeehan/Qwen3-Embedding-0.6B-ONNX-q8

## Resumen

`mmeehan/Qwen3-Embedding-0.6B-ONNX-q8` es una exportación no oficial a ONNX en precisión de 8 bits del modelo de embeddings `Qwen/Qwen3-Embedding-0.6B`, desarrollado por el equipo Qwen de Alibaba Cloud. La conversión la firma el usuario `mmeehan` y está pensada para su uso con ONNX Runtime en tareas de extracción de características (generación de embeddings de texto).

El modelo base es un transformer de 0,6 mil millones de parámetros orientado a text-embeddings. Esta versión cuantizada reduce los pesos de las operaciones MatMul a int8 (bloques de 32, simétrico, con cómputo int8 y accuracy_level 4), manteniendo el resto en fp32, y añade al grafo el pooling por último token real y la normalización L2, de modo que la salida es directamente un vector de 1024 dimensiones de longitud unitaria.

Su relevancia radica en que permite desplegar un modelo de embeddings de calidad en entornos donde no se dispone de PyTorch o donde se busca un runtime ligero y portable (ONNX Runtime), con un único fichero `model.onnx` de aproximadamente 1,1 GB. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-0.6B) |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en pesos MatMul (bloques de 32, simétrico, MatMulNBits bits=8, accuracy_level 4); resto fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx) + tokenizer.json |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base más allá de identificarlo como `Qwen/Qwen3-Embedding-0.6B`. La conversión se realizó con `torch.onnx.export(dynamo=True)` con atención eager, opset 18, y posteriormente `.optimize()`. Los pesos de las operaciones MatMul se cuantizaron a int8 en bloques de 32 de forma simétrica (MatMulNBits bits=8) con cómputo int8 (accuracy_level 4); el resto de operaciones permanece en fp32.

El grafo exportado incorpora el pooling por último token real (calculado como `attention_mask.sum - 1` con padding a la derecha) y la normalización L2, de modo que la salida `embedding` es float32 de forma `[batch, 1024]` a longitud unitaria. El `tokenizer.json` es el del modelo base, sin cambios, y añade el token `<|endoftext|>` cuyo estado oculto se usa como embedding. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de embeddings de texto para extracción de características (pipeline `feature-extraction`).
- Salida de vectores de 1024 dimensiones normalizados L2, aptos para similitud coseno mediante producto escalar.
- Soporte de procesamiento por lotes (entrada `[batch, sequence]`) con padding a la derecha.
- Uso con instrucciones en consultas para recuperación (según recomienda la ficha del modelo base).
- Ejecución en ONNX Runtime sin dependencia de PyTorch.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica y recuperación de información: el modelo genera embeddings normalizados que permiten calcular similitud coseno directamente con un producto escalar, integrándose en índices vectoriales para motores de búsqueda documental.
- Sistemas de preguntas y respuestas sobre documentación (RAG): se usa para codificar fragmentos y consultas, aplicando el prefijo de instrucción recomendado por el modelo base en las consultas para mejorar la recuperación.
- Clasificación y agrupamiento de textos: los embeddings de 1024 dimensiones sirven como entrada a clasificadores o algoritmos de clustering (k-means) para categorizar tickets, correos o reseñas.
- Detección de duplicados y similitud entre documentos: la normalización L2 incluida en el grafo simplifica el cálculo de umbrales de similitud para deduplicación de contenido.
- Despliegue en entornos sin PyTorch: al ser un único fichero ONNX con ONNX Runtime, es adecuado para servicios en producción con requisitos de portabilidad o contenedores ligeros.
- Filtrado y recomendación de contenido: comparar la similitud entre la representación de un usuario o consulta y un catálogo de ítems previamente embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del fichero `model.onnx`: 1.118.910.590 bytes (aproximadamente 1,1 GB), lo que determina el espacio en disco y la memoria mínima para cargar los pesos.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del fichero, se requiere al menos del orden de 1,1 GB para los pesos, más memoria adicional para activaciones y el lote.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de los pesos permite en principio cargarlo en GPUs de consumo con suficiente memoria, pero no se confirma en la ficha.
- Opciones de despliegue: ONNX Runtime (dependencia indicada: `onnxruntime`), con `numpy`, `huggingface_hub` y `tokenizers>=0.20,<1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mmeehan/Qwen3-Embedding-0.6B-ONNX-q8 | 0,6 mil millones (base) | no disponible | ONNX int8 | Apache 2.0 | Exportación no oficial cuantizada |
| Qwen/Qwen3-Embedding-0.6B | 0,6 mil millones | no disponible | no disponible | Apache 2.0 | Modelo base original |
| Otras alternativas de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión no oficial, no realizada ni respaldada por Qwen; los embeddings difieren ligeramente de los del modelo base debido a la cuantización int8.
- La cuantización de los pesos MatMul a int8 puede introducir pequeñas pérdidas de precisión en la similitud entre embeddings.
- El modelo está pensado exclusivamente para extracción de características; no es un modelo generativo.
- La longitud de contexto no está documentada en la ficha; debe consultarse la ficha del modelo base.
- Los idiomas soportados no están documentados en la ficha.
- Requiere padding a la derecha y añadir el token `<|endoftext|>` para obtener el embedding correcto; un uso incorrecto del tokenizador produce embeddings inválidos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmeehan/Qwen3-Embedding-0.6B-ONNX-q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
