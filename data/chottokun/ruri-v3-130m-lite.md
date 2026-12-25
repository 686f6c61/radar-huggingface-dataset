# Chottokun/ruri-v3-130m-lite

## Resumen

ruri-v3-130m-lite es una distribucion optimizada del modelo de embeddings japones cl-nagoya/ruri-v3-130m, desarrollado por Chottokun. El modelo original fue creado por Hayato Tsukagoshi y Ryohei Sasano (Nagoya University NLP Laboratory) y esta disenado para generar representaciones vectoriales de texto en japones, orientadas a tareas de similitud semantica y recuperacion de informacion.

La aportacion de esta variante lite es la eliminacion completa de la dependencia de PyTorch y Transformers (Zero-Torch), mediante la conversion de los pesos a formato ONNX (FP32, FP16 e INT8) y el uso de SentencePiece Lite compilado como wheel de C++20 para Linux x86_64. Esto permite ejecutar inferencia de embeddings sin instalar el stack de PyTorch, reduciendo el peso de las dependencias y facilitando el despliegue en entornos ligeros.

Con un tamano de repositorio de 2,7 GB y una variante cuantizada INT8 de 151,9 MiB, el modelo esta pensado para busqueda semantica y sistemas RAG en japones. Incluye ademas un wrapper opcional de busqueda hibrida que combina embeddings densos con BM25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base cl-nagoya/ruri-v3-130m, convertido a ONNX) |
| Parametros totales | 130M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, INT8_Wo_FP16 (Wo en FP16), INT8_full |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX; tokenizador SentencePiece en FlatBuffers (.spm.fb) |

## Arquitectura y entrenamiento

El modelo base es cl-nagoya/ruri-v3-130m, un encoder de 130 millones de parametros especializado en embeddings de texto en japones. Esta variante no modifica la arquitectura del modelo original: convierte los pesos Safetensors de PyTorch a ONNX en tres precisiones (FP32, FP16 e INT8_Wo_FP16) y sustituye el tokenizador oficial por una serializacion FlatBuffers de SentencePiece consumida por SentencePiece Lite, una biblioteca C++20 empaquetada como wheel precompilado para Linux x86_64.

La innovacion tecnica principal es el esquema de cuantizacion INT8_Wo_FP16: las capas de salida de atencion y MLP (`attn.Wo`, `mlp.Wo`) se excluyen de la cuantizacion INT8 y se almacenan en FP16, lo que evita la degradacion de precision. Segun la model card, esta variante de 151,9 MiB obtiene un `mean_cos` de 0,99623 respecto al modelo de referencia. La seleccion de precision es automatica: FP16 en GPU con CUDA Compute Capability >= 7,0 e INT8_Wo_FP16 en CPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de embeddings de texto en japones para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (pipeline `feature-extraction`) con salida de vectores normalizables para producto escalar.
- Busqueda semantica densa mediante similitud coseno.
- Busqueda hibrida opcional: el wrapper `RuriV3HybridLite` combina los embeddings con BM25 (requiere `bm25s`), con modos como `strict_w80`.
- Ejecucion sin PyTorch ni Transformers (Zero-Torch) mediante ONNX Runtime.
- Inferencia en CPU y GPU con seleccion automatica de precision.
- Tokenizacion con SentencePiece Lite y soporte de Safe Boundary Pre-tokenization (SBP).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo.

## Casos de uso

- Busqueda semantica en japones: indexar documentos japoneses como embeddings ONNX y recuperar los mas relevantes ante una consulta mediante similitud coseno, sin desplegar PyTorch en el servidor.
- Sistemas RAG ligeros: generar embeddings de chunks y consultas en un pipeline de recuperacion aumentada, usando la variante INT8_Wo_FP16 de 151,9 MiB para minimizar el consumo de memoria en CPU.
- Busqueda hibrida en corpus japoneses: combinar el ranking denso del modelo con BM25 mediante `RuriV3HybridLite` para mejorar la recuperacion de terminos exactos y nombres propios.
- Deduplicacion y agrupacion de documentos: calcular embeddings de un corpus japones y agrupar por similitud para eliminar duplicados o clasificar tematicamente.
- Despliegue en entornos sin PyTorch: integrar el modelo en contenedores o servicios donde instalar el stack de PyTorch no es viable, aprovechando el wheel precompilado de SentencePiece Lite y ONNX Runtime.
- Clasificacion y enrutamiento por similitud: comparar la consulta del usuario contra embeddings de intenciones precalculadas para dirigirla a un flujo o departamento concreto.
- Filtrado de contenido y moderacion semantica: detectar textos japoneses cercanos a patrones predefinidos mediante umbrales de similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica de fidelidad de la cuantizacion: `mean_cos = 0,99623` para la variante INT8_Wo_FP16 (151,9 MiB) frente al modelo de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 130M de parametros, por lo que en FP16 ocuparia aproximadamente 260 MB de pesos, y la variante INT8_Wo_FP16 ocupa 151,9 MiB en disco.
- GPU recomendadas: no disponible; la model card indica seleccion automatica de FP16 en GPU con CUDA Compute Capability >= 7,0 (Volta o superior, lo que incluye RTX 20xx/30xx/40xx, A100, H100).
- Cabe en GPU de consumo: si, cualquier GPU con CUDA CC >= 7,0 puede ejecutar la variante FP16; en CPU funciona la variante INT8_Wo_FP16.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con el wrapper `ruri_v3_lite` y el opcional `ruri_v3_hybrid_lite`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Chottokun/ruri-v3-130m-lite | 130M | no disponible | ja | Apache 2.0 | ONNX | Zero-Torch, cuantizacion INT8_Wo_FP16 |
| cl-nagoya/ruri-v3-130m | 130M | no disponible | ja | Apache 2.0 | Safetensors | Modelo base original, requiere PyTorch/Transformers |
| Otros modelos de embeddings japoneses | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo base, del que esta variante deriva. No hay datos de benchmarks ni de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta japones; su uso en otros idiomas no esta garantizado.
- Es un modelo de embeddings, no generativo: no produce texto, codigo ni respuestas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion; conviene calibrar umbrales.
- La cuantizacion INT8_Wo_FP16 introduce una pequena perdida de fidelidad (mean_cos 0,99623), aceptable para recuperacion pero a considerar en tareas sensibles.
- El wheel de SentencePiece Lite esta compilado para Linux x86_64 con CPython 3.11 (abi3); no hay soporte indicado para Windows, macOS ni ARM.
- No se dispone de datos sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener los avisos de modificacion de la seccion 4 respecto a los componentes upstream (modelo base y SentencePiece).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de chunks en pipelines de recuperacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chottokun/ruri-v3-130m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-130m
- Paper Ruri (arXiv:2409.07737): https://arxiv.org/abs/2409.07737
- SentencePiece Lite: https://google.github.io/sentencepiece/lite/
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Paper SentencePiece (EMNLP 2018): https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
