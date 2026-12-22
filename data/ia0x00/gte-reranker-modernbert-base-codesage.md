# IA0x00/gte-reranker-modernbert-base-codesage

## Resumen

`IA0x00/gte-reranker-modernbert-base-codesage` es un grafo ONNX en fp16 del cross-encoder de reranking `Alibaba-NLP/gte-reranker-modernbert-base`, convertido por el usuario IA0x00 para su uso dentro de CodeSage, un sistema de busqueda de codigo. No se ha reentrenado nada: los pesos son los del modelo original de Alibaba NLP, simplemente exportados a ONNX con una fusion especifica de atencion (cada una de las 22 capas de atencion es un unico operador `MultiHeadAttention` con `RotaryEmbedding`) para aprovechar el execution provider CUDA de ONNX Runtime.

El modelo resuelve la tarea de ranking de pares (query, pasaje) mediante una puntuacion de relevancia en `logits` de forma `[batch, 1]`. Su interes practico es que actua como segundo reranker dentro de CodeSage: el reranker por defecto filtra candidatos y este modelo reordena los restantes. En una evaluacion experimental sobre 752 consultas en 16 repositorios publicos, el uso de este modelo elevo recall@10 de 0,869 a 0,905 y MRR de 0,735 a 0,785.

Su relevancia ahora es limitada pero concreta: es un artefacto de infraestructura para pipelines de busqueda de codigo en GPU con ONNX Runtime, con una limitacion importante (512 tokens de entrada frente a los 8192 del modelo original) y sin version publicada de CodeSage que lo integre todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (ModernBERT) con RotaryEmbedding; 22 capas de atencion fusionadas como `MultiHeadAttention` en ONNX |
| Parametros totales | no disponible (el archivo ONNX en fp16 pesa 302 MB; el modelo base es de tipo base, tamano exacto no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en este grafo ONNX (el modelo upstream acepta 8192) |
| Tipos de cuantizacion | fp16 para el backbone; mean pooling, clasificador y salida `logits` en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | ONNX (`onnx/model_cuda_fp16.onnx`, 302 MB) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT, la arquitectura de encoder de Alibaba-NLP para tareas de ranking. Cada una de las 22 capas de atencion se exporta como un unico operador `MultiHeadAttention` con `RotaryEmbedding`, lo que permite que ONNX Runtime aplique fusiones que no estan disponibles para el grafo ONNX publicado por el repositorio upstream (que calcula la atencion con operadores separados). El backbone se convierte a fp16, mientras que el mean pooling, el clasificador y la salida `logits` se mantienen en fp32.

No hubo entrenamiento ni ajuste por parte del autor de este repositorio: los pesos son los del modelo `Alibaba-NLP/gte-reranker-modernbert-base` en la revision `f7481e6055501a30fb19d090657df9ec1f79ab2c`, verificados por sha256. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si se uso RLHF o DPO. La innovacion tecnica de este artefacto es exclusivamente de despliegue: la fusion de atencion y el formato ONNX fp16 para CUDA.

## Capacidades

- Ranking de relevancia de pares (query, pasaje) mediante cross-encoder: recibe `input_ids` y `attention_mask` (int64) y devuelve `logits` de forma `[batch, 1]`, donde un valor mayor indica mayor relevancia.
- Busqueda de codigo: disenado como segundo reranker en pipelines de recuperacion sobre repositorios (lenguajes C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript en la evaluacion).
- Reordenacion de candidatos: pensado para operar sobre un conjunto ya filtrado por un primer reranker (hasta 94 candidatos de 100 recuperados en la configuracion medida).
- Ejecucion en GPU via ONNX Runtime con execution provider CUDA.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo de ranking, no un modelo generativo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Busqueda de codigo en repositorios: integrar el grafo ONNX como segunda etapa de reranking tras un recuperador inicial; en la evaluacion del autor mejora recall@10 de 0,869 a 0,905 y MRR de 0,735 a 0,785 sobre 752 consultas en 16 repositorios.
- Asistentes de desarrollo en IDE: puntuar fragmentos de codigo candidatos para ordenar sugerencias de archivos o funciones relevantes a una consulta en lenguaje natural, con la ventaja de que el modelo cabe en 302 MB y se ejecuta en GPU con ONNX Runtime.
- Sistemas de documentacion tecnica: reordenar resultados de busqueda sobre documentacion de API o guias, aprovechando que el cross-encoder evalua conjuntamente query y pasaje en lugar de comparar embeddings por separado.
- Pipelines de CI/CD de calidad de busqueda: ejecutar evaluaciones offline de recall@10 y MRR sobre conjuntos de consultas etiquetadas para detectar regresiones en el sistema de recuperacion.
- Filtrado de resultados en herramientas de exploracion de codigo: descartar candidatos poco relevantes antes de presentarlos al usuario, reduciendo el porcentaje de consultas donde el archivo correcto queda fuera del top 10 (de 10,1% a 6,8% en la evaluacion).
- Investigacion en recuperacion de informacion: usar el grafo como baseline reproducible de cross-encoder en fp16 sobre ONNX Runtime CUDA para comparar estrategias de reranking en dominios de codigo.

## Benchmarks y rendimiento

El autor publica una evaluacion experimental en CodeSage sobre 752 consultas y 16 repositorios publicos (dos por cada uno de C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript), con consultas y pasajes recortados a 384 tokens y omitiendo el modelo cuando la consulta es un unico nombre de simbolo:

| Configuracion | recall@10 | MRR | Archivo correcto primero | Archivo correcto fuera del top 10 |
|---|---:|---:|---:|---:|
| Sin este modelo (50 candidatos, solo reranker por defecto) | 0,869 | 0,735 | 65,0% | 10,1% |
| Con este modelo (100 candidatos, reordena hasta 94) | 0,905 | 0,785 | 71,1% | 6,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo pesa 302 MB en fp16; con activaciones y batches pequenos el consumo deberia situarse en torno a 1-2 GB de VRAM, aunque no se proporciona una cifra medida.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo es lo bastante pequeno para tarjetas consumer como RTX 4090, RTX 3090 o inferiores.
- Cabe en GPU consumer: si, dado el tamano del grafo (302 MB).
- Opciones de despliegue: ONNX Runtime con execution provider CUDA (requisito obligatorio; ONNX Runtime 1.24.4 falla al cargarlo en el provider CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un cross-encoder ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IA0x00/gte-reranker-modernbert-base-codesage` | no disponible (ONNX fp16 de 302 MB) | 512 tokens | recall@10 0,905 / MRR 0,785 en la evaluacion de CodeSage | Apache-2.0 | ONNX en HF, 0 descargas |
| `Alibaba-NLP/gte-reranker-modernbert-base` (upstream) | no disponible | 8192 tokens | no disponible en la informacion | Apache-2.0 | HF, incluye ONNX fp16 sin fusion de atencion |
| Rerankers alternativos de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave frente al upstream es el contexto (512 frente a 8192 tokens) y la fusion de atencion para CUDA; el upstream conserva la ventana completa pero su grafo ONNX no se beneficia de las fusiones del transformer optimizer de ONNX Runtime.

## Limitaciones y advertencias

- Requiere el execution provider CUDA de ONNX Runtime; con ONNX Runtime 1.24.4 falla al cargarse en CPU.
- La entrada esta limitada a 512 tokens, frente a los 8192 del modelo upstream, lo que restringe pasajes de codigo largos.
- Ninguna version publicada de CodeSage usa todavia este archivo; es un artefacto experimental.
- La evaluacion se hizo en una build experimental de CodeSage y con una regla anadida tras una primera ejecucion sobre los mismos repositorios (omitir consultas de un solo simbolo), lo que introduce riesgo de sobreajuste de la configuracion al conjunto evaluado.
- Al ser un cross-encoder, la latencia escala con el numero de pares (query, pasaje) a puntuar; no es adecuado como recuperador de primera etapa sobre corpus grandes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la puntuacion de relevancia puede ser erronea en consultas ambiguas o en lenguajes poco representados.
- Sesgos conocidos y cobertura de idiomas: no disponible.
- Licencia Apache-2.0, permisiva para uso comercial, con atribucion al modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IA0x00/gte-reranker-modernbert-base-codesage
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Proyecto CodeSage: https://github.com/iliaal/codesage
