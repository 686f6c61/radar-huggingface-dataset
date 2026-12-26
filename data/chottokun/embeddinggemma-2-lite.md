# Chottokun/embeddinggemma-2-lite

## Resumen

embeddinggemma-2-lite es una distribucion ligera del modelo de embeddings `google/embeddinggemma-2` orientada a ejecucion sin PyTorch ni Transformers (Zero-Torch). El autor, Chottokun, ha convertido los pesos originales en safetensors a formato ONNX (FP32, FP16 e INT8 sin FP32) y ha sustituido el tokenizador oficial SentencePiece por una serializacion FlatBuffers (`.spm.fb`) procesada con `sentencepiece_lite`, un wheel precompilado en C++20 para Linux x86_64. La inferencia se realiza con ONNX Runtime, de modo que el sistema solo necesita `onnxruntime`, `numpy` y `huggingface_hub`.

El modelo resuelve un problema de despliegue: usar los embeddings de EmbeddingGemma 2 en entornos donde no se puede instalar el stack de PyTorch/Transformers (contenedores minimos, CI, servidores sin GPU o con restricciones de dependencias). Solo se exporta la torre de texto (`language_model`); sus salidas sobre texto son identicas a las del modelo multimodal completo, segun la model card. El repositorio ocupa 3,7 GB e incluye las tres variantes de cuantizacion ONNX, el tokenizador FlatBuffers, configuracion (`lite_config.json`) y el codigo de inferencia (`lite_embed.py`).

Su relevancia actual radica en el despliegue de busqueda semantica y RAG con un modelo de embeddings bajo licencia Apache 2.0, sin dependencia de Torch y con una variante INT8 para CPU de unos 378,8 MiB (coseno medio 0,99472 y minimo 0,99156 frente a FP32, segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de EmbeddingGemma 2 (torre de texto `language_model`); inferida via ONNX Runtime |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP32, FP16 e INT8 sin FP32 (denominada `int8_wo_fp32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base: google/embeddinggemma-2; tokenizador SentencePiece Lite: Apache 2.0) |
| Formato de pesos | ONNX de archivo unico (sin pesos externos), tokenizador SentencePiece en FlatBuffers (`.spm.fb`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que `embeddinggemma-2-lite` reutiliza los pesos de `google/embeddinggemma-2` (trabajo "EmbeddingGemma 2: Unified and Efficient Multimodal Representations", arXiv:2610.37364, 2026) exportando unicamente la torre de texto, y que las salidas sobre entradas de texto son identicas a las del modelo multimodal completo. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Las modificaciones tecnicas documentadas por el autor son: conversion de los safetensors originales a ONNX en FP32, FP16 e INT8 sin FP32; conversion del modelo SentencePiece oficial a FlatBuffers; implementacion de inferencia independiente (`lite_embed.py`) desacoplada de PyTorch y Transformers; y Extraccion en tiempo de construccion de los IDs de tokens especiales (BOS=2, EOS=1, PAD=0) y del comportamiento BOS/EOS, registrados en `lite_config.json` en lugar de estar codificados a mano. El encoding usa prefijos de tarea: `task: search result | query: ` para consultas y `title: none | text: ` para documentos. La politica de precision por defecto es `fp32` en GPU (`allow_fp16=False`) e `int8_wo_fp32` en CPU.

## Capacidades

- Generacion de embeddings de texto para similitud de frases y recuperacion (pipeline `feature-extraction`, tarea `sentence-similarity`).
- Separacion en dos modos de encoding: `encode_query` y `encode_passages`, con prefijos de tarea que adaptan la representacion a busqueda asimetrica.
- Compatibilidad con similitud coseno estandar sobre vectores numpy (`np.dot`).
- Ejecucion sin PyTorch ni Transformers mediante ONNX Runtime y `sentencepiece_lite`.
- Soporte de tres precisiones de inferencia (FP32, FP16, INT8) con seleccion automatica segun dispositivo (GPU/CPU).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision en esta distribucion.

## Casos de uso

- Busqueda semantica sobre documentos: se indexan pasajes con `encode_passages` (prefijo `title: none | text: `) y las consultas de usuario se codifican con `encode_query` (prefijo `task: search result | query: `); la similitud coseno ordena los resultados sin instalar PyTorch.
- RAG en contenedores minimos: integrar el modelo en servicios sin `torch` ni `transformers`; el wheel de `sentencepiece_lite` y ONNX Runtime reduce el tamano de imagen y las dependencias exportadas.
- Despliegue en CPU sin GPU: la variante `int8_wo_fp32` (378,8 MiB, coseno medio 0,99472 frente a FP32) permite servir embeddings en servidores solo CPU con garantias de fidelidad documentadas.
- Clasificacion y agrupacion de documentos: generar embeddings de correos, tickets o articulos y aplicar clustering o clasificacion por similitud con librerias de ML ligeras.
- Deteccion de duplicados y near-duplicates en pipelines de datos: codificar lotes de textos con ONNX y comparar matrices de similitud para depurar datasets.
- Servicios de recomendacion basada en contenido: codificar catalogos y perfiles de usuario como vectores y recuperar por similitud coseno sin infraestructura de entrenamiento.
- Entornos CI con dependencias restringidas: usar el modelo en pruebas de regresion de calidad de recuperacion donde instalar el stack completo de PyTorch resulta inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion INT8 frente a FP32: coseno medio de 0,99472 y coseno minimo de 0,99156 con `int8_wo_fp32` (378,8 MiB).

## Requisitos de hardware

- VRAM estimada para inferencia: no cuantizada (FP32/FP16) el repositorio completo ocupa 3,7 GB, por lo que la huella por variante es inferior; no se publican cifras exactas de VRAM por precision.
- Variante CPU: `int8_wo_fp32` con 378,8 MiB segun la model card, apta para maquinas sin GPU.
- GPU recomendadas: no disponible. La model card solo indica que en GPU la precision por defecto es FP32.
- Cabe en GPU de consumo: no disponible de forma explicita; al ser una exportacion ONNX con variante INT8, el despliegue en CPU es el escenario documentado.
- Opciones de despliegue: ONNX Runtime (inferencia principal), con `sentencepiece_lite` (wheel Linux x86_64, cp311-abi3) y `numpy`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| embeddinggemma-2-lite | No disponible | No disponible | ONNX + FlatBuffers | Apache 2.0 | Torre de texto de EmbeddingGemma 2, sin Torch |
| google/embeddinggemma-2 | No disponible | No disponible | Safetensors (PyTorch) | Apache 2.0 | Modelo base multimodal completo |
| Otras alternativas de embeddings | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Solo se exporta la torre de texto; las capacidades multimodales del modelo base no estan disponibles en esta distribucion.
- No se documentan idiomas soportados ni longitud de contexto; no se pueden asumir coberturas multilingues sin verificar con el modelo base.
- El wheel de `sentencepiece_lite` es `linux_x86_64` con ABI cp311; no se documentan builds para macOS, Windows ni arquitecturas ARM.
- En GPU la precision por defecto es FP32 (`allow_fp16=False`); usar FP16 requeriria cambiarlo de forma explicita y no se reportan metricas de fidelidad para ese caso.
- En CPU la precision por defecto es INT8, con perdida no nula (coseno minimo 0,99156); si se necesita exactitud FP32 debe indicarse `precision="fp32"`.
- La cuantizacion INT8 se evalua con cosenos medios y minimos, no con benchmarks de recuperacion (BEIR, MTEB u otros), que no estan disponibles.
- Repositorio sin descargas ni likes en el momento de la consulta; la mantenibilidad depende de un unico autor, con modificaciones respecto al modelo oficial de Google.
- La licencia Apache 2.0 del base permite uso comercial, pero la redistribucion debe incluir los avisos de modificacion y la licencia completos, tal como indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chottokun/embeddinggemma-2-lite
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Paper EmbeddingGemma 2: https://arxiv.org/abs/2610.37364
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Paper SentencePiece: https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
