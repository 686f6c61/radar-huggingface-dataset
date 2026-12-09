# kurolace/kurolace-embed-base-zh-v1

## Resumen

Kurolace Embed Base ZH v1 es un modelo de embeddings de frases en chino, derivado por ajuste fino de BAAI/bge-base-zh-v1.5 (arquitectura BERT base, 102,3 millones de parametros). Lo desarrolla el autor independiente kurolace y esta orientado especificamente a memoria a largo plazo y asociacion de turnos en asistentes conversacionales de acompanamiento (companion AI), asi como a recuperacion aumentada (RAG) en chino.

Su propuesta central es sustituir el almacenamiento vectorial en la nube por inferencia local en CPU, incluso en dispositivos moviles. Para ello distribuye tres formatos de pesos: PyTorch FP32 (390 MB), ONNX FP16 (194,3 MB) y ONNX QAT-INT8 (98,0 MB). El modelo produce vectores de 768 dimensiones.

La relevancia actual radica en su estrategia de cuantizacion con entrenamiento consciente de cuantizacion (QAT) y en una evaluacion declarada sobre mas de 20.000 casos con fuga cero respecto al conjunto de entrenamiento, comparandose con Qwen3-Embedding-0.6B, un modelo aproximadamente seis veces mayor. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), base BAAI/bge-base-zh-v1.5 |
| Parametros totales | 102.267.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (safetensors), ONNX FP16, ONNX QAT-INT8 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension del embedding | 768 |
| Pooling | CLS (`last_hidden_state[:, 0, :]`) con normalizacion L2 |
| Tamano del repo | 0,7 GB |
| Descargas | 34 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-base-zh-v1.5, un encoder BERT base de 12 capas y 768 dimensiones. Sobre esa base se realiza un ajuste fino orientado a similitud de frases en el dominio de conversacion de acompanamiento. La model card indica que se emplearon profesores de destilacion: Qwen/Qwen3-Reranker-4B y BAAI/bge-reranker-v2-m3, ambos con licencia Apache-2.0.

El conjunto de entrenamiento declarado asciende a 324.000 pares y se complementa con un 12% de ejemplos adversarios de desensibilizacion de emojis y muletillas (por ejemplo, caritas y expresiones como "哈哈哈"), junto con la preservacion de signos de puntuacion y pares sustitutos de emoji en la tokenizacion, para evitar que dos turnos de chat se consideren similares solo por compartir un emoji final. La evaluacion se realizo sobre mas de 20.000 casos con cero solapamiento con el conjunto de entrenamiento. Se incluye una variante INT8 obtenida mediante QAT, con una similitud coseno de 0,999999 frente a PyTorch segun el autor.

## Capacidades

- Generacion de embeddings de frases en chino para similitud semantica y recuperacion.
- Extraccion de caracteristicas (`feature-extraction`) y uso con `sentence-transformers`.
- Recuperacion de memoria a largo plazo en asistentes conversacionales.
- Asociacion de turnos de dialogo multirretorno.
- Recuperacion aumentada (RAG) sobre corpus en chino.
- Discriminacion de pares adversarios (desensibilizacion de emojis y muletillas).
- Inferencia sin PyTorch mediante ONNX Runtime (FP16 e INT8).
- Despliegue en CPU y en dispositivos moviles Android (variante INT8).
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Memoria a largo plazo en asistentes de acompanamiento: el modelo indexa recuerdos del usuario y recupera los mas relevantes por similitud coseno, con la ventaja de ejecutarse en CPU local sin depender de un servicio vectorial en la nube.
- RAG sobre documentacion en chino: genera embeddings de fragmentos y consultas para un pipeline de recuperacion; su tamano (98-194 MB en ONNX) permite desplegarlo junto al servicio de generacion en la misma maquina.
- Busqueda semantica en aplicaciones moviles: la variante QAT-INT8 (98 MB, 13,77 ms p50 en CPU de 4 hilos) permite busqueda offline en Android sin conexion.
- Deduplicacion y agrupacion de conversaciones: calcula similitudes entre turnos para detectar mensajes repetidos o agrupar hilos por tema.
- Filtrado de ruido conversacional (anti-crosstalk): el modelo esta entrenado para no confundir turnos que solo comparten emojis o muletillas, util para separar contextos en sistemas de memoria multi-sesion.
- Reordenacion en pipelines de recuperacion de dos etapas: como modelo de primera etapa (recuperacion gruesa) combinado con el reranker tiny del mismo autor (`kurolace/kurolace-reranker-tiny-zh-v1`, 23,2 MB) para afinar resultados.
- Clasificacion y clustering de intenciones: los embeddings sirven para agrupar consultas de usuarios por tematica en sistemas de atencion al cliente en chino.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de mas de 20.000 casos con fuga cero (D1 PsyQA T→Doc/Adv, D2 SoulChat, D3 NaturalConv/LCCC, D5 TPR@FPR5%/AUC, D6 R@1/R@5, D7 N=480/N=1500, latencia p50 en CPU de 4 hilos):

| Modelo (tamano) | D1 PsyQA | D2 SoulChat | D3 NaturalConv/LCCC | D5 TPR@FPR5% / AUC | D6 R@1 / R@5 | D7 N=480 / N=1500 | CPU p50 |
|---|---|---|---|---|---|---|---|
| BAAI/bge-base-zh-v1.5 (98,1M) | 56,5% / 54,6% | 2,05% | 19,5% / 16,8% | 14,83% / 0,6625 | 72,7% / 91,4% | 61,9% / 59,7% | 9,65 ms |
| Qwen3-Embedding-0.6B INT8 (585,1M) | 56,8% | 4,40% | 20,8% / 22,4% | 15,33% / 0,6877 | 65,6% / 85,2% | 57,8% / — | 66,23 ms |
| Qwen3-Embedding-0.6B FP16 (~1,14G) | 58,2% / 61,9% | 2,40% | 21,8% / 18,0% | 12,67% / 0,6841 | 78,9% / 93,8% | 61,4% / 56,9% | GPU |
| kurolace-embed-base-zh-v1 QAT-INT8 (98M) | 70,1% / 69,7% | 3,75% | 30,0% / 26,2% | 25,50% / 0,7360 | 68,8% / 94,5% | 72,5% / 71,7% | 13,77 ms |
| kurolace-embed-base-zh-v1 FP16 (194M) | 71,3% / 72,4% | 3,80% | 31,3% / 26,4% | 24,17% / 0,7415 | 75,0% / 92,2% | 74,2% / 72,8% | 31,93 ms |
| + 3B-Sent / User-Iso / TinyRR | 74,4% (R@5 85,6%) | 5,45% (R@5 11,2%) | 30,9% (R@5 60,7%) | +TinyRR 0,7006 | — | 88,9% / 86,1% | +34,9 ms |

Los datos proceden exclusivamente de la model card y del repositorio del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM para FP32 en GPU: aproximadamente 0,4-0,6 GB incluyendo overhead de activaciones.
- VRAM para ONNX FP16 en GPU: aproximadamente 0,2-0,4 GB.
- ONNX QAT-INT8: disenado para CPU; no requiere GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para lotes grandes; el modelo cabe holgadamente en cualquier GPU consumer.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Despliegue: `sentence-transformers` (PyTorch), ONNX Runtime (FP16 o INT8), Text Embeddings Inference (tag `text-embeddings-inference`), llama.cpp y Ollama no aplican por ser un encoder de embeddings.
- Latencia declarada: 13,77 ms p50 (INT8, CPU de 4 hilos) y 31,93 ms p50 (FP16, CPU). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| kurolace-embed-base-zh-v1 | 102,3M | no disponible | Apache-2.0 | Embeddings chino, companion AI, ONNX INT8/FP16 | Hugging Face |
| BAAI/bge-base-zh-v1.5 | 98,1M | no disponible | MIT | Embeddings chino generalista | Hugging Face |
| Qwen3-Embedding-0.6B | 585,1M | no disponible | Apache-2.0 | Embeddings multilingue de proposito general | Hugging Face |
| kurolace-embed-small-zh-v1 | 22,9 MB (repo) | no disponible | Apache-2.0 | Version ligera del mismo autor | Hugging Face |

## Limitaciones y advertencias

- Solo soporta chino; no se declaran capacidades multilingues.
- Es un modelo de embeddings: no genera texto, no razona ni soporta tool calling.
- La longitud maxima de contexto no se especifica en la informacion disponible.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las cifras de Qwen3-Embedding-0.6B en algunas columnas se calcularon sobre subconjuntos de 500 elementos.
- El modelo tiene 34 descargas y 0 likes: madurez y adopcion muy limitadas, con riesgo de mantenimiento.
- Riesgo de sesgo heredado de los corpus de entrenamiento (PsyQA, SoulChat, NaturalConv, LCQMC, LCCC) y del modelo base.
- Aunque la licencia es Apache-2.0, el modelo base es MIT y los profesores de destilacion Apache-2.0; conviene revisar las condiciones de cada corpus de entrenamiento antes de un uso comercial.
- En produccion, validar la calidad de recuperacion sobre el dominio propio: el ajuste esta sesgado hacia conversacion de acompanamiento y puede degradarse en otros dominios tecnicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurolace/kurolace-embed-base-zh-v1
- Repositorio de benchmarks y guia movil: https://github.com/bxybfy-hash/kurolace-memory-models
- Reranker complementario: https://huggingface.co/kurolace/kurolace-reranker-tiny-zh-v1
- Version ligera: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1
- Version ligera v1.1: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1.1
- Modelo base: https://huggingface.co/BAAI/bge-base-zh-v1.5
- Profesor de destilacion (reranker): https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Profesor de destilacion (reranker): https://huggingface.co/BAAI/bge-reranker-v2-m3
