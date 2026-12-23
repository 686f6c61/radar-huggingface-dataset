# IA0x00/codesage-reranker-modernbert-l22-header

## Resumen

`IA0x00/codesage-reranker-modernbert-l22-header` es un cross-encoder de 22 capas y 149,6 millones de parametros, afinado por el usuario IA0x00 a partir de `Alibaba-NLP/gte-reranker-modernbert-base` para reordenar resultados de busqueda de codigo dentro del proyecto CodeSage. Su tarea no es generar texto, sino puntuar pares (consulta, fragmento de codigo) y devolver un `logit` escalar donde un valor mayor indica mayor relevancia.

El modelo resuelve un problema concreto de los pipelines de recuperacion de codigo en dos fases (embedding + reranking): tras recuperar los 50 candidatos mas cercanos con un modelo de embeddings, este cross-encoder reordena esa lista para que el fichero correcto aparezca antes. Se entreno con destilacion de `Qwen/Qwen3-Reranker-4B` sobre 9.826 consultas de 24 repositorios publicos en ocho lenguajes (C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript), y se distribuye tambien como grafo ONNX de 302 MB en fp16 para el proveedor CUDA de ONNX Runtime.

Su relevancia practica es acotada pero clara: es un componente ligero, con licencia Apache-2.0, que mejora el recall@10 de 0,869 a 0,887 y el MRR de 0,734 a 0,769 frente al reranker MinLM de 6 capas del mismo autor, sobre 752 consultas de evaluacion en 16 repositorios no vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (22 capas de atencion con RotaryEmbedding), cabeza `ModernBertForSequenceClassification` |
| Parametros totales | 149.605.633 (149,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximo por par (en CodeSage se recorta a 384) |
| Tipos de cuantizacion | fp16 (pesos safetensors y grafo ONNX); backbone fp16 con mean pooling, clasificador y salida `logits` en fp32 |
| Idiomas soportados | no disponible (el entrenamiento cubre fragmentos de codigo en C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16) y ONNX (`onnx/model_cuda_fp16.onnx`, 302 MB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 22 capas derivado de `Alibaba-NLP/gte-reranker-modernbert-base`, con nombres de tensor de `ModernBertForSequenceClassification`. Cada una de las 22 capas de atencion se exporta en el grafo ONNX como un `MultiHeadAttention` con `RotaryEmbedding`. La entrada es un par (consulta, pasaje) tokenizado conjuntamente mediante `input_ids` y `attention_mask` en int64; la salida es un tensor `logits` de forma `[batch, 1]`.

El entrenamiento se hizo por destilacion desde `Qwen/Qwen3-Reranker-4B`, usando sus puntuaciones como objetivo. El conjunto consta de 9.826 consultas sobre 24 repositorios publicos en los ocho lenguajes citados: 8.778 consultas generadas por `Qwen/Qwen2.5-Coder-14B-Instruct` a partir de fragmentos de codigo y 1.048 extraidas de mensajes de commit. Cada consulta tiene una mediana de 21 fragmentos puntuados. La funcion de perdida combina la divergencia KL respecto a la distribucion de puntuaciones del profesor con las diferencias entre pares de puntuaciones. Se entrenaron dos epocas y el checkpoint se selecciono con consultas de otros ocho repositorios publicos (apache/brpc, cakephp/cakephp, nats-io/nats-server, nginx/nginx, prettier/prettier, prisma/prisma, qdrant/qdrant, scrapy/scrapy) y un conjunto de ajuste de 160 consultas.

La innovacion principal es el uso de cabeceras de contexto: a cada pasaje se le antepone la ruta del fichero y el simbolo (por ejemplo, `# src/http/pool.rs` y `# acquire_conn (function)`) tal como se vio en entrenamiento, lo que da al cross-encoder informacion estructural que un modelo de embeddings sobre texto plano no captura.

## Capacidades

- Reordenacion (reranking) de pares consulta-pasaje mediante puntuacion escalar; no genera texto.
- Busqueda de codigo en ocho lenguajes: C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript.
- Manejo de consultas en lenguaje natural y de consultas de un solo nombre de simbolo (en estas ultimas el modelo no muestra mejora medible frente al reranker MinLM).
- Aprovechamiento de cabeceras de ruta de fichero y nombre de simbolo para desambiguar fragmentos similares.
- Inferencia por lotes (`[batch, 1]`) en ONNX Runtime con proveedor CUDA.
- No dispone de tool calling, modo de razonamiento, vision, audio ni generacion de texto.

## Casos de uso

- Busqueda de codigo en un IDE o asistente interno: tras recuperar 50 candidatos con un modelo de embeddings como `IA0x00/codesage-embed-jina-v2-12l`, el cross-encoder reordena la lista; en la evaluacion publicada el fichero correcto queda primero en el 68,6% de las consultas frente al 64,9% del reranker MinLM.
- Indexacion y busqueda sobre repositorios propios: el modelo acepta pares de hasta 512 tokens, suficiente para fragmentos de funciones o clases con su cabecera de ruta, y se puede servir con ONNX Runtime CUDA en una GPU de gama media.
- Localizacion de simbolos en bases de codigo grandes: para consultas de un nombre de funcion o clase, el modelo mantiene un MRR de 0,841, aunque en ese regimen no supera al reranker de 6 capas.
- Filtrado de resultados en pipelines de revision de codigo: puntuar fragmentos candidatos devueltos por un buscador para priorizar los que contienen la logica relevante antes de pasarlos a un LLM.
- Construccion de un motor de busqueda de codigo autoalojado: al ser Apache-2.0 y exportarse a ONNX, se integra en servicios propios sin dependencias de APIs externas.
- Evaluacion comparativa de rerankers: el propio autor publica el protocolo (752 consultas, 16 repositorios, dos por lenguaje) y los resultados, lo que permite reproducir la comparacion con otros cross-encoders.
- Recuperacion aumentada para agentes de codigo: reducir el numero de fragmentos que se envian al LLM mejorando la precision en el top 10 (el porcentaje de consultas donde el fichero correcto no aparece en el top 10 baja del 10,1% al 8,5%).

## Benchmarks y rendimiento

Evaluacion en CodeSage sobre 752 consultas en 16 repositorios publicos no vistos en entrenamiento (dos por cada uno de los ocho lenguajes). Ambos sistemas recuperan 50 candidatos con `IA0x00/codesage-embed-jina-v2-12l` y solo difieren en el reranker:

| Reranker | recall@10 | MRR | Fichero correcto primero | Fichero correcto fuera del top 10 |
|---|---:|---:|---:|---:|
| `codesage-reranker-minilm-l6-header` | 0.869 | 0.734 | 64.9% | 10.1% |
| Este modelo, 384 tokens | 0.887 | 0.769 | 68.6% | 8.5% |
| Diferencia (intervalo 95% sobre repositorios) | +0.019 [+0.005, +0.032] | +0.034 [+0.018, +0.049] | +3.7 [+1.6, +5.7] | no disponible |

Con 512 tokens en las mismas consultas se obtuvieron recall@10 de 0,887 y MRR de 0,774; el limite de 384 tokens se eligio por velocidad. En 448 consultas adicionales de un solo nombre de simbolo, los dos rerankers no difieren de forma medible (MRR 0,839 y 0,841).

## Requisitos de hardware

- VRAM estimada: el grafo ONNX fp16 ocupa 302 MB en disco; en inferencia cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM libre, dependiendo del tamano de lote y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU NVIDIA compatible con el proveedor CUDA de ONNX Runtime; el autor no publica pruebas en modelos concretos.
- No cabe en CPU: el autor indica explicitamente que no existe grafo CPU y que el grafo ONNX requiere el proveedor CUDA.
- Despliegue: ONNX Runtime con CUDA; el script `derive-modernbert-reranker-onnx.py` permite reconstruir el grafo desde los pesos safetensors (requiere `numpy==1.26.4`, `onnx==1.21.0`, `safetensors` y `huggingface_hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo senala que, con 22 capas, es mas lento que el reranker MinLM de 6 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `IA0x00/codesage-reranker-modernbert-l22-header` | 149,6 M | 512 tokens (384 en CodeSage) | recall@10 0.887, MRR 0.769 | Apache-2.0 | Hugging Face (safetensors + ONNX CUDA) |
| `IA0x00/codesage-reranker-minilm-l6-header` | no disponible | no disponible | recall@10 0.869, MRR 0.734 | no disponible | Hugging Face; funciona tambien en CPU |
| `Qwen/Qwen3-Reranker-4B` | 4 B (segun nombre) | no disponible | no disponible (usado como profesor) | Apache-2.0 | Hugging Face |
| `Alibaba-NLP/gte-reranker-modernbert-base` | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El grafo ONNX necesita el proveedor CUDA de ONNX Runtime; no hay grafo para CPU.
- El grafo acepta como maximo 512 tokens por par y CodeSage recorta a 384, por lo que fragmentos de codigo mas largos se truncan.
- Con 22 capas es mas lento que el reranker MinLM de 6 capas del mismo autor, que ademas puede ejecutarse en CPU.
- En consultas que consisten en un unico nombre de simbolo no muestra mejora medible frente al reranker MinLM (MRR 0,841 frente a 0,839).
- El entrenamiento se limita a ocho lenguajes y a 24 repositorios publicos; el comportamiento en otros lenguajes o en codigo propietario con convenciones distintas no esta evaluado.
- El modelo depende de que se antepongan las cabeceras de ruta y simbolo tal como se vieron en entrenamiento; omitirlas degrada la puntuacion de forma no cuantificada en la informacion disponible.
- No se publican datos sobre sesgos, tasas de alucinacion (no aplica a un modelo que no genera texto) ni sobre el rendimiento en dominios ajenos a la busqueda de codigo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el profesor citados tambien son Apache-2.0; conviene conservar el aviso de licencia del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IA0x00/codesage-reranker-modernbert-l22-header
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Reranker MinLM comparado: https://huggingface.co/IA0x00/codesage-reranker-minilm-l6-header
- Modelo de embeddings usado en la evaluacion: https://huggingface.co/IA0x00/codesage-embed-jina-v2-12l
- Repositorio CodeSage: https://github.com/iliaal/codesage
