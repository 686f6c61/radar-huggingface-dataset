# kmgk/bge-reranker-v2-m3-Q8_0-GGUF

## Resumen

`kmgk/bge-reranker-v2-m3-Q8_0-GGUF` es una conversion no oficial a formato GGUF, cuantizada a Q8_0, del modelo de reranking `BAAI/bge-reranker-v2-m3` desarrollado por el Beijing Academy of Artificial Intelligence (BAAI). El modelo recibe una consulta y un documento, y devuelve una puntuacion numerica de relevancia que permite reordenar pasajes candidatos en pipelines de recuperacion de informacion (RAG, busqueda semantica, sistemas de preguntas y respuestas).

La relevancia de esta version radica en que permite ejecutar el reranker con `llama.cpp` (a traves de `llama-server` con el flag `--reranking`), sin necesidad de dependencias de PyTorch ni de stack de Hugging Face, y con un unico archivo de 636 MB, adecuado para despliegues locales o en contenedores ligeros. El modelo original tiene 567.753.729 parametros y es multilingue.

Se trata de una cuantizacion sin entrenamiento adicional: los pesos originales se convirtieron primero a F16 con `convert_hf_to_gguf.py` (llama.cpp v1.2.0) y despues se cuantizaron a Q8_0 con `llama-quantize`, dejando algunos tensores en F32 o F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder, cabecera de clasificacion para ranking (segun el modelo base BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.753.729 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de trabajo documentada de 1024 tokens en la configuracion de ejemplo (`-c 1024 -b 1024 -ub 1024`), para consulta y documento combinados |
| Tipos de cuantizacion | Q8_0 (algunos tensores permanecen en F32 o F16) |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`bge-reranker-v2-m3-q8_0.gguf`, 636 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del reranker `BAAI/bge-reranker-v2-m3`, un modelo de tipo cross-encoder que evalua conjuntamente la consulta y el documento para producir una puntuacion de relevancia. La arquitectura subyacente corresponde al modelo base de BAAI (transformer tipo encoder con 567.753.729 parametros y pipeline `text-ranking`), aunque la model card de esta conversion no detalla la configuracion interna de capas ni dimensiones de atencion.

No se ha realizado entrenamiento adicional durante la conversion. El proceso documentado es: conversion de los pesos originales a GGUF en F16 a partir de la revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e` con `convert_hf_to_gguf.py` de llama.cpp v1.2.0, y posterior cuantizacion a Q8_0 con `llama-quantize`. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, tecnicas de atencion) no estan disponibles en la informacion proporcionada; la model card remite a la ficha del modelo original de BAAI.

Una peculiaridad relevante: el campo interno `general.name` del GGUF es "Bge M3", pero el archivo contiene el reranker y no el modelo de embeddings `bge-m3`.

## Capacidades

- Reranking de documentos: dada una consulta y una lista de documentos, devuelve una puntuacion de relevancia (`relevance_score`) por documento, mediante el endpoint `/v1/rerank` de `llama-server`.
- Puntuacion de pares consulta-documento individuales.
- Funcionamiento multilingue, heredado del modelo base.
- Compatibilidad con servidores compatibles con endpoints (tag `endpoints_compatible`).
- Servido via `llama.cpp` con el flag `--reranking`, sin dependencias de PyTorch.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes y modo thinking: no disponible (es un reranker, no un modelo generativo).

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un modelo de embeddings, el reranker reordena los fragmentos candidatos por relevancia real consulta-documento antes de pasarlos al LLM generador; mejora la precision del contexto y reduce alucinaciones.
- Busqueda semantica en corpus multilingues: por ejemplo, una base de documentacion tecnica en varios idiomas donde la consulta puede estar en un idioma y los documentos en otro.
- Atencion al cliente automatizada: reordenar articulos de base de conocimiento y respuestas frecuentes para la consulta del usuario antes de componer la respuesta final.
- Sistemas de preguntas y respuestas sobre documentacion interna: seleccionar los pasajes mas relevantes de manuales, politicas o contratos antes de la fase de respuesta.
- Filtrado de resultados en busqueda legal o regulatoria: priorizar fragmentos relevantes de expedientes o normativa en un entorno local sin salida a servicios externos, gracias al despliegue con `llama.cpp`.
- Evaluacion offline de sistemas de recuperacion: dado un conjunto de consultas y documentos anotados, producir puntuaciones de relevancia para medir la calidad del reordenado o para comparar configuraciones.
- Despliegue en entornos con recursos limitados o sin GPU: al ser un unico GGUF de 636 MB servido por `llama-server`, puede integrarse en contenedores ligeros o en maquinas CPU para reranking de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas (MMLU, HumanEval, GSMM8K, nDCG, MRR, etc.) y remite a la ficha del modelo original `BAAI/bge-reranker-v2-m3` para datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 636 MB en Q8_0, por lo que la huella de pesos ronda los 0,6 GB, mas el overhead de contexto y de `llama-server`. Con una ventana de 1024 tokens y `-b 1024 -ub 1024` el consumo adicional es bajo.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060 8 GB o superiores, RTX 4060/4070/4090) y en GPUs de datacenter (A100, H100, L4, T4). No requiere GPU de gran memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien cabe en CPU.
- Opciones de despliegue: `llama.cpp` mediante `llama-server --reranking` (documentado en la model card), con el binario `llama-server` de `ggml-org/llama.cpp`; `llama-cpp-python`. No hay informacion sobre compatibilidad con vLLM, TGI, Ollama u otros frameworks.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, del numero de documentos y de la longitud combinada consulta+documento, que debe caber en 1024 tokens en la configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `kmgk/bge-reranker-v2-m3-Q8_0-GGUF` | 567.753.729 | 1024 tokens (config. de ejemplo) | GGUF Q8_0 | Apache 2.0 | Conversion no oficial, sin entrenamiento adicional |
| `BAAI/bge-reranker-v2-m3` (original) | 567.753.729 | no disponible en la info | safetensors (pesos HF) | Apache 2.0 | Modelo base oficial de BAAI; requiere stack PyTorch/transformers |
| Otros rerankers multilingues (p. ej. variantes cross-encoder) | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada para una comparativa numerica |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada que permitan contrastar rendimiento con alternativas.

## Limitaciones y advertencias

- Es una conversion no oficial: no esta afiliada ni respaldada por BAAI; para cualquier duda sobre calidad de pesos conviene verificar el SHA-256 documentado (`874f864cc08b5d472728e0fce3ba1064262fd6cd18482daac200a09e82604046`).
- Ventana de 1024 tokens en la configuracion documentada: la consulta y el documento juntos deben caber en ese limite; documentos mas largos deben trocearse.
- `relevance_score` es un numero crudo, no una probabilidad; para obtener un valor en el rango 0-1 hay que aplicar `1 / (1 + exp(-score))`.
- Confusion potencial con el modelo de embeddings `bge-m3`: el `general.name` interno del GGUF es "Bge M3", pero el archivo contiene el reranker.
- Riesgo de sesgos y alucinacion: no hay informacion especifica en la model card de esta conversion; debe consultarse la ficha del modelo original.
- El re-ranking no genera texto: no debe usarse como LLM ni como modelo de embeddings.
- Licencia Apache 2.0: permite uso comercial con cumplimiento de las obligaciones de atribucion y aviso de licencia del modelo original de BAAI.
- No se documentan comprobaciones de calidad de la cuantizacion Q8_0 frente al modelo en F16 o al original, ni metricas de regresion de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kmgk/bge-reranker-v2-m3-Q8_0-GGUF
- Modelo base original: https://huggingface.co/BAAI/bge-reranker-v2-m3
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Revision de origen documentada: `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e` (repositorio de BAAI/bge-reranker-v2-m3)
- Paper, blog o demo: no disponibles en la informacion proporcionada
