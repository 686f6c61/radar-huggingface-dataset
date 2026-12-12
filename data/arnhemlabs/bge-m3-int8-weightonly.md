# arnhemlabs/bge-m3-int8-weightonly

## Resumen

`arnhemlabs/bge-m3-int8-weightonly` es una cuantización int8 weight-only del modelo de embeddings `BAAI/bge-m3` de BAAI, exportada a formato ONNX por Arnhem Labs. El modelo produce embeddings densos de 1024 dimensiones y está pensado para tareas de recuperación y similitud semántica (feature-extraction). La cuantización se aplica únicamente a los pesos de las operaciones MatMul, mientras que las activaciones y el cómputo se mantienen en FP32, lo que preserva la fidelidad numérica respecto al original.

La relevancia de esta ficha es acotada: no es un modelo generativo ni un LLM, sino un encoder de embeddings cuantizado para reducir el tamaño en disco (1,37 GB de pesos) manteniendo una paridad casi exacta con el modelo FP32 (similitud coseno media de 0,9998 sobre 50 cadenas de prueba). Está publicado como dependencia del motor de memoria Remanence de Arnhem Labs, que lo carga en proceso.

El modelo hereda las capacidades multilingües y multi-granularidad del BGE-M3 original, pero esta variante concreta no documenta idiomas soportados de forma explícita ni publica benchmarks propios más allá del test de paridad. La licencia es MIT, con la salvedad de que el modelo base se entrenó con MS MARCO, cuyos términos restringen el uso a investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BGE-M3), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; Remanence limita la entrada a 512 tokens por defecto |
| Tipos de cuantización | int8 weight-only (MatMulNBits, `bits=8`, `block_size=128`, `is_symmetric=True`); activaciones y cómputo en FP32 |
| Idiomas soportados | no disponible (el modelo base BGE-M3 es multilingüe, pero esta variante no lo declara) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data` externo) + `tokenizer.json` |
| Dimensión de embedding | 1024 |
| Tamaño del repo | 1,4 GB |
| Modelo base | `BAAI/bge-m3` @ `5617a9f61b028005a4858fdac845db406aefb181` |

## Arquitectura y entrenamiento

El modelo es una cuantización del encoder BGE-M3 original, que se describe en el paper *M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation* (Chen et al., 2024). Esta variante no entrena ningún parámetro: parte de la exportación ONNX FP32 publicada por BAAI (`onnx/model.onnx` + `onnx/model.onnx_data`) y aplica `MatMulNBitsQuantizer` de onnxruntime con 8 bits, bloque de 128 y cuantización simétrica. Solo los pesos de las MatMul se convierten a `MatMulNBits` de 8 bits; las activaciones y el cómputo permanecen en FP32. Se eligió cuantización estática (weight-only) en lugar de dinámica porque la salida de esta última depende del resto del batch, mientras que la weight-only garantiza que la salida para un texto no dependa de qué otros textos haya en el lote.

El proceso de construcción está completamente fijado (imagen base, versiones de `onnx`, `onnxruntime`, `numpy`, `onnx-ir` y `tokenizers`, y hashes SHA-256 de cada fichero de origen y de salida), lo que hace la build reproducible. El tokenizador se copia byte a byte del original. Los datos de entrenamiento son los del modelo base, que según el paper incluye MS MARCO (inglés) y mMARCO-ZH (chino), entre otros. No se documenta en esta ficha el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para textos, aptos para búsqueda semántica y recuperación.
- Extracción de características (`feature-extraction`) sobre pares `input_ids` + `attention_mask` (int64, `[batch, sequence]`).
- Salida compatible con el pipeline estándar de BGE-M3: CLS-pooling del primer output y normalización L2, tal como lo sirve Text Embeddings Inference.
- Capacidades multilingües heredadas del modelo base (no declaradas explícitamente en esta variante).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No soporta visión ni audio.
- Determinismo de salida por texto independiente del batch (gracias a la cuantización weight-only).

## Casos de uso

- Búsqueda semántica en producción: indexar documentos con embeddings de 1024 dimensiones y recuperar por similitud coseno; el formato ONNX permite servir con onnxruntime en lugar de depender de un stack PyTorch.
- Motor de memoria para agentes: es el uso declarado por el autor, que lo integra en Remanence para almacenar y recuperar recuerdos con contexto de hasta 512 tokens por entrada.
- Deduplicación y clustering de textos: agrupar documentos o tickets por cercanía en el espacio de embeddings, con un coste de almacenamiento reducido respecto al FP32.
- RAG sobre corpus multilingües: al heredar el multilingüismo de BGE-M3, sirve para recuperar fragmentos en varios idiomas y alimentar un LLM generativo aparte.
- Filtrado y moderación de contenido: comparar la similitud de un texto entrante contra un conjunto de referencia de ejemplos etiquetados.
- Despliegue en entornos con recursos limitados: el peso de 1,37 GB y la ejecución en onnxruntime permiten correr el encoder en CPU o en GPUs modestas sin cargar el modelo FP32 completo.
- Reproducibilidad en pipelines regulados: los hashes SHA-256 publicados permiten verificar la integridad de cada fichero antes de cargarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. El único dato de rendimiento publicado es el test de paridad frente al modelo FP32:

| Métrica | Valor |
|---|---|
| Similitud coseno media vs. FP32 (50 cadenas) | 0,9998 |
| Similitud coseno mínima vs. FP32 (50 cadenas) | 0,9997 |
| Referencia FP32 | Text Embeddings Inference 1.9.3 en float32 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan 1,37 GB en disco y las activaciones se calculan en FP32, por lo que el consumo real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser un encoder de tamaño moderado, es plausible ejecutarlo en GPUs de consumo, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos (1,37 GB) es compatible con GPUs de 8 GB o más, pero no hay validación publicada.
- Opciones de despliegue: onnxruntime (entorno de construcción fijado a `onnxruntime==1.31.1`), y Text Embeddings Inference 1.9.3 como referencia FP32. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `arnhemlabs/bge-m3-int8-weightonly` | Encoder de embeddings, int8 weight-only | 1024 | no disponible (512 en Remanence) | MIT | ONNX |
| `BAAI/bge-m3` (FP32) | Encoder de embeddings | 1024 | no disponible | MIT | safetensors / ONNX |
| Otras variantes cuantizadas de BGE-M3 | Encoder de embeddings | 1024 | no disponible | MIT | variable |

No se dispone de datos de benchmarks comparativos ni de otras alternativas evaluadas en la información proporcionada; la comparativa se limita al modelo base y a variantes del mismo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo embeddings. No debe evaluarse con benchmarks de LLM.
- La model card no declara los idiomas soportados de forma explícita; el multilingüismo se hereda del base pero no está verificado en esta variante.
- La longitud de contexto no está documentada; Remanence limita la entrada a 512 tokens por defecto, y textos más largos requerirán truncado o troceado.
- Riesgo de sesgo y alucinación: al ser un encoder, no "alucina" texto, pero puede heredar sesgos del corpus de entrenamiento del base (MS MARCO y otros), no auditados en esta variante.
- Restricción de licencia: aunque el modelo se distribuye bajo MIT, el modelo base se entrenó con MS MARCO, cuyos términos de Microsoft limitan el uso a investigación no comercial. Esto puede afectar a un despliegue comercial, pese a la licencia MIT del artefacto.
- El repositorio no incluye un fichero LICENSE del origen; el autor añade el texto MIT estándar con una nota que nombra la fuente y la revisión.
- `model.onnx` referencia sus pesos como `model.onnx.data`, por lo que ambos ficheros deben mantenerse en el mismo directorio.
- La cuantización es weight-only: no reduce el coste de las activaciones, que siguen en FP32, por lo que el ahorro de memoria es parcial.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que indica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arnhemlabs/bge-m3-int8-weightonly
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Paper de referencia: https://arxiv.org/abs/2402.03216
- Motor Remanence (autor): https://arnhemlabs.com/remanence
- Términos de MS MARCO: https://microsoft.github.io/msmarco/
