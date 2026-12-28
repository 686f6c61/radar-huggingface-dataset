# litert-community/Qwen3-Reranker-0.6B-LiteRT

## Resumen

Qwen3-Reranker-0.6B-LiteRT es la reautoría en formato LiteRT/TFLite del cross-encoder Qwen3-Reranker-0.6B de Qwen, publicada por la comunidad litert-community para ejecutar el reordenamiento (reranking) de documentos íntegramente en dispositivo (on-device). El modelo recibe una consulta y documentos candidatos, y devuelve una puntuación de relevancia por documento —P("yes")— que permite reordenar resultados en la segunda etapa de un pipeline RAG.

Se trata de un decodificador Qwen3 de 28 capas con cabeza de 2 logits horneada, exportado como un único fichero `qwen3rerank_gpu_fp16.tflite`, junto con la tabla de embeddings en fp16 y el tokenizador BPE a nivel de byte. A diferencia de los modelos generativos LiteRT, funciona en un solo paso hacia delante: no genera texto ni usa caché KV.

Su relevancia actual radica en que reduce el umbral de hardware para RAG de alta precisión: convierte el reranking de una llamada a servidor en un componente embebido que corre en GPU o NPU de smartphones (Pixel 8a, Galaxy S26), con latencias medidas de 47,5 ms en NPU y 78,5 ms en GPU. Es la pieza de reordenamiento del par LiteRT de Qwen3-Embedding-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen3, 28 capas, cross-encoder con cabeza de 2 logits (`[no, yes]`) horneada |
| Parametros totales | 0.6B (modelo base Qwen3-Reranker-0.6B); tabla de embeddings `[151669, 1024]` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (tamaño de `inputs_embeds[1, 256, 1024]` del grafo exportado) |
| Tipos de cuantizacion | fp16 (grafo TFLite y tabla de embeddings); no se reportan otras variantes |
| Idiomas soportados | no disponible (hereda del base Qwen3-Reranker-0.6B; la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`qwen3rerank_gpu_fp16.tflite`), más `embeddings_fp16.bin`, `vocab.json` y `merges.txt` en host |

## Arquitectura y entrenamiento

La exportación mantiene el grafo del decoder Qwen3 (28 capas, atención con GQA) pero con varias adaptaciones específicas para el delegate GPU de LiteRT: la tabla de embeddings se resuelve en host mediante un GATHER porque el delegate GPU prohibe esa operación, lo que alimenta al grafo con `inputs_embeds[1,256,1024]`. La repetición GQA se implementa con `cat` para evitar `BROADCAST_TO`; se aplica una RMSNorm con normalización por máximo para contener el desbordamiento en fp16 en pilas profundas; y tanto RoPE como la máscara causal están horneadas en el grafo. La cabeza de 2 logits fija las filas de embedding de los tokens `"no"` (id 2152) y `"yes"` (id 9693), de modo que el grafo emite directamente `logits[1,256,2]`.

El preprocesado se compone en host con la plantilla de Qwen3-Reranker (`PREFIX + "<Instruct>:… <Query>:… <Document>:…" + SUFFIX`), relleno a la derecha y pooling del último token real; el padding causal nunca afecta al cómputo, lo que equivale al left-pad con máscara de atención del modelo oficial. En cuanto al entrenamiento, la model card no documenta datos, tokens ni procedimientos de RLHF/DPO propios de esta exportación; el comportamiento de puntuación proviene del Qwen3-Reranker-0.6B original, cuyo entrenamiento detalla el repositorio de Qwen.

## Capacidades

- Puntuación de relevancia consulta-documento mediante P("yes") sobre una cabeza de 2 logits, apta para reordenar resultados de búsqueda o de un retriever.
- Reranking puro: ejecuta un único paso hacia delante, sin generación de texto ni caché KV.
- Integrándolo con un modelo de embeddings, permite pipelines on-device completos: embed → retrieve top-k → rerank.
- Funciona en GPU (ML Drift, OpenCL) y NPU (Hexagon v81) de dispositivos Android, con splotting CPU/GPU cuando el grafo no entra íntegro.
- Tokenizador BPE a nivel de byte (vocab.json + merges.txt) ejecutado en host.
- Ventana fija de 256 tokens por par consulta-documento, suficiente para fragmentos cortos típicos en RAG.
- Paridad numérica frente a la referencia HF fp32: P(yes) 0.9995 (referencia) / 0.9994 (dispositivo) según la tarjeta.

## Casos de uso

- RAG on-device en aplicaciones Android: integrar el reranker en una app que primero hace retrieval con Qwen3-Embedding-0.6B-LiteRT y después reordena los top-k candidatos con este cross-encoder, sin enviar documentos a un servidor.
- Reordenamiento en buscadores internos de dispositivos: para asistentes o notas locales que necesitan ordenar por relevancia decenas de fragmentos con 256 tokens cada uno, sin coste de red.
- Filtrado de resultados en aplicaciones de documentación offline: reordenar por relevancia las coincidencias de un índice local (por ejemplo, un manual técnico) antes de mostrarlas al usuario.
- Perfilado de calidad de un retriever: usar la puntuación P(yes) como métrica de relevancia para calibrar el top-k y el chunking de un pipeline embebido.
- Evaluación offline de flujos RAG en móvil: medir latencia y precisión extremo a extremo con los 47,5 ms (NPU) o 78,5 ms (GPU) reportados en Galaxy S26.
- Prototipos de búsqueda multimodal de texto en navegador: si el binding LiteRT.js soporta la exportación (la tarjeta indica que con WebGPU en Chromium 151 sobre M4 Max no llegó a ejecutarse), el modelo es candidato para reranking en web local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, BEIR, etc.) en la información disponible. La model card solo reporta medidas de rendimiento de ejecución y paridad numérica:

| Medida | Plataforma | Resultado |
|---|---|---|
| Paridad P(yes) frente a referencia HF fp32 | Pixel 8a / Tensor G3 | ref 0.9995 / dev 0.9994 |
| Nodos del grafo en delegate GPU (OpenCL) | Pixel 8a, TFLite benchmark_model | 108 / 3266 en GPU; resto en CPU |
| Inferencia p50, NPU (Hexagon v81, AOT SM8850) | Galaxy S26, LiteRT 2.2.0 | 47.51 ms (min 45.89 ms); carga 320 ms |
| Inferencia p50, GPU (Adreno) | Galaxy S26, LiteRT 2.2.0 | 78.49 ms (min 77.55 ms); carga 4265 ms |
| NPU frente a GPU | Galaxy S26 | 1,65x más rápido en inferencia; 13,35x más rápido en carga |
| WebGPU (LiteRT.js 2.5.3) | Chromium 151 en M4 Max | no ejecutó (did not run) |

Condiciones de medida: LiteRT `CompiledModel` 2.2.0, un acelerador por proceso, 5 ejecuciones de calentamiento y N=50 medidas, mediana reportada, estado térmico `NONE` en todas las ejecuciones (headroom 0,77–0,78). La fila NPU usa un artefacto compilado AOT para SM8850 no distribuido en el repo.

## Requisitos de hardware

- Tamaño del repositorio: 1,2 GB; grafo TFLite fp16 de 28 capas más tabla de embeddings de 151.669 × 1024 en fp16 (~310 MB en disco).
- Dispositivos validados: Pixel 8a (Tensor G3) en GPU y CPU (XNNPACK, 4 hilos), y Galaxy S26 (Snapdragon 8 Elite Gen 5 / SM8850, Hexagon v81) en GPU y NPU.
- En Pixel 8a, el delegate GPU clásico de TFLite solo cubre 108 de 3266 nodos y el coste de troceado entre particiones hace que la CPU sea más rápida; conviene probar antes de asumir GPU.
- En Galaxy S26 la NPU es la opción clara: 47,51 ms frente a 78,49 ms en GPU, con carga 13,35x más rápida.
- Despliegue: LiteRT `CompiledModel` (API GPU y NPU), TFLite `benchmark_model` con `TfLiteGpuDelegateV2`, XNNPACK en CPU; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este formato.
- Throughput: no disponible (solo latencias p50 y mínimas por puntuación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-LiteRT (este) | 0,6B | 256 tokens | 47,5 ms p50 en NPU / 78,5 ms en GPU (Galaxy S26) | Apache-2.0 | Hugging Face, formato TFLite |
| Qwen3-Reranker-0.6B (base) | 0,6B | no disponible en la info | no disponible | Apache-2.0 | Hugging Face, formato HF |
| Qwen3-Embedding-0.6B-LiteRT | 0,6B | no disponible en la info | no disponible en la info | no especificado en la info | Hugging Face, formato TFLite |

La comparativa con otros rerankers de tamaño similar (como bge-reranker u otros cross-encoders) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de 256 tokens por par consulta-documento: los documentos o consultas más largos deben truncarse o trocearse antes del reranking.
- Solo ejecuta reranking; no genera respuestas ni puntúa listas sin un retriever previo.
- La opción GPU en Android no siempre es la más rápida: en Pixel 8a el delegate OpenCL solo procesa 108 de 3266 nodos y la CPU resulta más rápida.
- El artefacto AOT para SM8850 que consigue los 47,5 ms en NPU no se distribuye en el repositorio; la compilación AOT es un paso adicional.
- En navegador con WebGPU (Chromium 151, M4 Max) la ejecución no llegó a completarse, por lo que el soporte web no está validado.
- Idiomas soportados no especificados en la model card; conviene validar la calidad de puntuación en el idioma objetivo antes de producción.
- Licencia Apache-2.0: uso comercial permitido con atribución; sin restricciones adicionales conocidas.
- La model card incluye una sección "Known runtime issue" cuyo contenido no está disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-Reranker-0.6B-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Embedder complementario: https://huggingface.co/litert-community/Qwen3-Embedding-0.6B-LiteRT
- Registro edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-reranker-0.6b/CARD.md
- Guía NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Guía GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta benchmark_model: https://ai.google.dev/edge/litert/models/measurement
