# failed09/bashkir-embed-v1

## Resumen

BashkirEmbed v1 es un modelo de embeddings bi-encoder compacto (43,4 MB en total) especializado en recuperación semántica monolingüe y cross-lingual entre bashkir (ba) y ruso (ru). Lo desarrolla el usuario failed09 y deriva de `intfloat/multilingual-e5-small`, un transformer tipo BERT de 12 capas y dimensión oculta 384, mediante fine-tuning sobre pares documento y cross-lingual, poda de vocabulario a 45.000 tokens BA/RU y cuantización dinámica selectiva a INT8 en formato ONNX (opset 17).

El modelo genera embeddings de 384 dimensiones normalizados en L2, con masked mean pooling integrado en el grafo ONNX, y está pensado para búsqueda semántica offline y pipelines RAG que se ejecutan únicamente en CPU sin dependencia de PyTorch. Su relevancia actual radica en cubrir un hueco poco atendido: recuperación de información de calidad en bashkir, una lengua de bajos recursos, con un paquete de menos de 50 MB que reduce los parámetros de 117,7 M del modelo base a 38,9 M.

La licencia es Apache-2.0 y el modelo se distribuye con el tokenizer podado de 45.000 tokens incluido, lo que permite un despliegue autocontenido con `onnxruntime`, `numpy` y `tokenizers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder transformer tipo XLM-R/BERT (base: intfloat/multilingual-e5-small, 12 capas, hidden 384) |
| Parametros totales | 38.919.552 (frente a 117,7 M del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada como ventana fija; la model card indica `max_length=96` para prefijo `"query: "` y `max_length=512` para `"passage: "` |
| Tipos de cuantizacion | INT8 dinamico selectivo (ONNX opset 17); se menciona tambien la version full PyTorch FP32 de referencia |
| Idiomas soportados | Bashkir (ba) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`bashkirembed-v1.int8.onnx`, 40,15 MB) + `tokenizer.json` (3,23 MB) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un transformer bi-encoder de 12 capas con dimensión oculta 384 y vocabulario original de unas 250.000 entradas. Sobre esa base se realizó un fine-tuning de las 12 capas sobre pares equilibrados BA-RU de documento y cross-lingual: 57.600 pares con negativos duros generados por BM25 y temperatura 0,02. Posteriormente se podó la tabla de embeddings al top de 45.000 tokens BA/RU (sin aplicar lowercasing) y se aplicó cuantización dinámica selectiva a INT8.

La innovación técnica principal es la integración en el propio grafo ONNX del masked mean pooling y de la normalización L2, de modo que la salida es directamente un vector unitario de 384 dimensiones `float32` listo para similitud por producto escalar (equivalente a coseno). El pipeline de inferencia prepende el prefijo de rol (`"query: "` o `"passage: "`), tokeniza con el tokenizer podado y ejecuta el bi-encoder. Al no tener cabeza generativa, el modelo solo produce vectores numéricos y no puede reproducir texto de entrenamiento.

## Capacidades

- Generación de embeddings de 384 dimensiones normalizados en L2 para búsqueda semántica.
- Recuperación monolingüe BA-BA y RU-RU.
- Recuperación cross-lingual en las cuatro direcciones: BA→BA, RU→BA, BA→RU y RU→RU.
- Soporte de búsqueda a nivel de chunk y a nivel de documento (agregación por máximo score entre chunks).
- Uso en pipelines RAG y clustering sobre texto en bashkir y ruso.
- Ejecución en CPU mediante ONNX Runtime sin PyTorch (`numpy`, `onnxruntime`, `tokenizers`).
- No dispone de tool calling, function calling, modo thinking, visión ni audio; es exclusivamente un modelo de feature-extraction.

## Casos de uso

- Búsqueda semántica offline en bashkir: el modelo indexa documentos y responde consultas en BA con latencia mediana de 3,63 ms por query en un Ryzen 5 5600 con 4 hilos, adecuado para aplicaciones de escritorio o entornos sin GPU.
- RAG local para corpus bilingües BA-RU: con 27,5 chunks/s de indexación en CPU y soporte de prefijos query/passage, permite montar un sistema de recuperación aumentada sobre artículos de Wikipedia, enciclopedias y noticias en bashkir y ruso.
- Recuperación cross-lingual RU→BA: una consulta en ruso recupera pasajes en bashkir con un R@1 de 70,00% a nivel de chunk y 80,00% a nivel de documento, útil para portales que atienden a hablantes de ambas lenguas.
- Clustering y deduplicación de documentos en bashkir: los embeddings L2-normalizados permiten agrupar noticias o entradas enciclopédicas por similitud coseno sin infraestructura GPU.
- Sistemas de recomendación de contenido o FAQ: al ser un paquete de 43,4 MB, puede embeberse en servicios ligeros o contenedores pequeños donde cargar un encoder multilingüe de varios GB no es viable.
- Filtrado y enrutado de consultas en atención al cliente bilingüe BA-RU: el modelo clasifica o recupera respuestas candidatas por similitud semántica antes de pasar a un generador, reduciendo el coste del pipeline.
- Evaluación y anotación de corpus: generación de representaciones para medir similitud entre frases o pasajes en tareas de anotación lingüística en bashkir.

## Benchmarks y rendimiento

Evaluación sobre un benchmark propio de recuperación BA-RU (`ba_val_general` + `ru_val`, chunks de hasta 215 palabras, ranking pesimista estricto donde el objetivo es el primer chunk del artículo).

Recuperación a nivel de chunk (test split):

| Modelo | Tamano (FP32/INT8) | Macro R@1 | Macro MRR@10 | BA→BA R@1 | RU→BA R@1 | BA→RU R@1 | RU→RU R@1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `slone/LaBSE-shallow-distilled-bak` | 169 MB | 12,15% | 0,1761 | 13,78% | 11,92% | 11,57% | 11,33% |
| `intfloat/multilingual-e5-small` (base) | 470 MB | 50,97% | 0,5781 | 27,17% | 60,38% | 43,66% | 72,66% |
| BashkirEmbed v1 (full PyTorch FP32) | 488 MB | 60,47% | 0,6811 | 44,49% | 70,77% | 57,46% | 69,14% |
| BashkirEmbed v1 (pruned ONNX INT8) | 43,4 MB | 59,50% | 0,6743 | 41,73% | 70,00% | 55,97% | 70,31% |

Recuperación a nivel de documento (test split, INT8, máximo score entre chunks):

| Direccion | Doc R@1 | Doc MRR@10 |
|---|---:|---:|
| Macro | 73,88% | 0,7765 |
| RU→RU | 93,36% | 0,9455 |
| RU→BA | 80,00% | 0,8447 |
| BA→RU | 76,49% | 0,7994 |
| BA→BA (wiki + encyc.) | 76,80% | 0,8050 |
| BA→BA (todos, incl. titulares de noticias) | 45,67% | 0,5165 |

Rendimiento en CPU (Ryzen 5 5600, 4 hilos): latencia mediana de 3,63 ms por query (P95 de 4,64 ms) y 27,5 chunks/s de indexación.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. En GPU el consumo sería mínimo dado el tamaño de 43,4 MB en INT8.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU. En caso de usarse GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) sería sobrada.
- Cabe en cualquier GPU consumer y también en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (vía `onnxruntime`, `numpy` y `tokenizers`), con scripts incluidos `runtime.py`, `example.py` y `test_runtime.py`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,63 ms mediana por query (P95 4,64 ms) y 27,5 chunks/s de indexación en Ryzen 5 5600 con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Macro R@1 chunk) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashkirEmbed v1 (INT8 ONNX) | 38,9 M | query 96 / passage 512 | 59,50% | Apache-2.0 | Hugging Face, 43,4 MB |
| `intfloat/multilingual-e5-small` | 117,7 M | 512 | 50,97% | MIT (modelo base) | Hugging Face, 470 MB |
| `slone/LaBSE-shallow-distilled-bak` | no disponible (169 MB en disco) | no disponible | 12,15% | no disponible | Hugging Face, 169 MB |

BashkirEmbed v1 supera al modelo base `multilingual-e5-small` en recuperación BA→BA (41,73% frente a 27,17% en INT8) y BA→RU (55,97% frente a 43,66%), a costa de una ligera caída en RU→RU a nivel de chunk (70,31% frente a 72,66%), compensada a nivel de documento (93,36%). Frente a `LaBSE-shallow-distilled-bak`, el modelo es claramente superior en recuperación de pasajes largos, aunque este último está destilado para similitud de frases cortas. No se han publicado comparaciones con `multilingual-e5-large`, `BGE-M3` ni `Qwen3-Embedding`.

## Limitaciones y advertencias

- Optimizado como modelo compacto para CPU (43,4 MB); no se ha evaluado frente a encoders multilingües grandes como `multilingual-e5-large`, `BGE-M3` o `Qwen3-Embedding`.
- La recuperación monolingüe BA→BA a nivel de chunk (41,73% R@1) es notablemente más difícil en titulares de prensa metafóricos que en texto enciclopédico (68,80% R@1 en wiki+encyc).
- La recuperación RU→RU a nivel de chunk es ligeramente inferior a la del modelo base (70,31% frente a 72,66%), aunque a nivel de documento alcanza el 93,36%.
- Solo cubre bashkir y ruso; no está entrenado para otras lenguas.
- Al ser un bi-encoder sin cabeza generativa, no puede generar texto ni razonar de forma explícita; solo produce vectores.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB pese a que la model card describe 43,4 MB de ficheros; conviene verificar la integridad de los ficheros antes de producción.
- La fecha de creación y actualización del repositorio (2026-12-22) es posterior a la fecha actual, lo que sugiere un posible artefacto o error de metadatos; revisar antes de confiar en el modelo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `intfloat/multilingual-e5-small` tiene su propia licencia que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-embed-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Licencia: https://huggingface.co/failed09/bashkir-embed-v1/blob/main/LICENSE
- Modelo comparable mencionado: https://huggingface.co/slone/LaBSE-shallow-distilled-bak
