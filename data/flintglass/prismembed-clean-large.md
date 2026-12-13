# flintglass/PrismEmbed-Clean-Large

## Resumen

PrismEmbed-Clean-Large es un modelo de embeddings de frases (sentence-transformers) desarrollado por Flintglass Labs, afinado a partir del encoder `answerdotai/ModernBERT-large`. Con 394,78 millones de parametros y una dimension de salida de 1024, su proposito es la recuperacion densa de documentos (dense retrieval) en ingles, generando representaciones vectoriales para busqueda semantica y sistemas RAG. Su rasgo diferencial es la procedencia de los datos: se ha entrenado exclusivamente sobre corpus sinteticos con licencia Apache-2.0, sin usar MS MARCO ni destilacion de profesores entrenados con MS MARCO.

El modelo emplea Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a 512 o 256 dimensiones con una perdida de calidad minima, y soporta una longitud de contexto de 8192 tokens gracias a la arquitectura ModernBERT. Se distribuye en formatos safetensors, ONNX y ONNX cuantizado en int8, con paridad verificada frente a PyTorch.

Es relevante para equipos que necesitan un modelo de retrieval con trazabilidad de licencia limpia (100% Apache-2.0) y sin dependencia de datasets con restricciones de uso, en un contexto donde la procedencia de los datos de entrenamiento es cada vez mas determinante para el despliegue comercial. Su rendimiento en benchmarks sinteticos propios es alto, aunque en benchmarks humanos zero-shot (BEIR) queda por detras de modelos entrenados con volumenes masivos de pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, base `answerdotai/ModernBERT-large`) |
| Parametros totales | 394.781.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | FP32, ONNX QUInt8 (per-channel) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, ONNX cuantizado int8 |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atencion de tipo linear/rotary y soporte nativo de secuencias largas (hasta 8192 tokens), preentrenado solo con MLM. Sobre esa base, Flintglass aplico un afinado para retrieval denso sobre 39.494 grupos con negativos duros (aproximadamente 136.000 pares query-passage) procedentes de tres corpus sinteticos: `PrismRetrieve-General-Corpus` (31.604 grupos reales en 11 idiomas), `PrismRetrieve-Clean-Corpus` (4.000 grupos multilingues y de documentos largos) y `PrismRetrieve-Hard-Corpus` (3.890 grupos adversariales empresariales). No se uso MS MARCO, GooAQ ni RepliQA, ni destilacion de modelos entrenados con MS MARCO.

El checkpoint final (paso 927, epoca 1.5) se selecciono unicamente sobre 1753 grupos de validacion, sin acceso a BEIR ni a los conjuntos de test durante la seleccion. La dimension de salida es 1024 con MRL, lo que permite truncar a 512 y 256 dimensiones. Se incluye una exportacion ONNX verificada con paridad coseno de 1.0 (FP32) y 0.99561 (int8) frente a PyTorch.

## Capacidades

- Generacion de embeddings de frases y pasajes para recuperacion densa (dense retrieval).
- Soporte de Matryoshka Representation Learning: truncado a 512d y 256d con perdida minima de NDCG.
- Manejo de documentos largos gracias a la ventana de 8192 tokens.
- Entrenado con negativos duros, lo que mejora la discriminacion en escenarios adversariales.
- Capacidad multilingue limitada (el modelo declara ingles como idioma principal, aunque parte del corpus de entrenamiento era multilingue).
- Exportacion ONNX lista para inferencia en CPU, incluida version cuantizada int8.
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un modelo de representacion (feature-extraction).

## Casos de uso

- Busqueda semantica en corpus documentales: el modelo indexa pasajes de hasta 8192 tokens y permite recuperar documentos relevantes mediante similitud coseno, adecuado para bases de conocimiento internas en ingles.
- Sistemas RAG (retrieval-augmented generation): actua como retriever en pipelines que alimentan a un LLM generativo, con embeddings truncables a 256d para reducir coste de almacenamiento en indices vectoriales grandes.
- Deduplicacion y clustering de documentos: los embeddings permiten agrupar textos semanticamente similares; el truncado MRL facilita el uso de indices aproximados (HNSW, IVF) con menor huella de memoria.
- Busqueda en atencion al cliente: recuperacion de articulos de ayuda y FAQs en ingles, con negativos duros entrenados para distinguir consultas similares pero no equivalentes.
- Filtrado adversarial en entornos empresariales: el entrenamiento con `PrismRetrieve-Hard-Corpus` lo hace util para distinguir documentos casi identicos en dominios corporativos (politicas, contratos, manuales).
- Despliegue en CPU sin GPU: la version ONNX int8 (1316,5 MB) permite servir embeddings en infraestructura sin acelerador, con latencia de 406 ms para 256 tokens.
- Evaluacion de procedencia limpia: organizaciones que exigen licencias Apache-2.0 sin contaminacion de MS MARCO pueden usar este modelo como componente auditables en su cadena de retrieval.

## Benchmarks y rendimiento

Resultados reportados por el autor en su model card (mismo script de evaluacion para todos los modelos):

| Modelo | Dim | Clean Top-1 | Clean NDCG@10 | Hard NDCG@10 | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-m3` | 1024 | 80,36% | 91,27% | 93,96% | 64,05 | 31,78 | 41,09 | 45,64 |
| `intfloat/multilingual-e5-base` | 768 | 67,33% | 85,06% | 87,03% | 69,01 | 31,66 | 33,42 | 44,70 |
| `sentence-transformers/all-MiniLM-L6-v2` | 384 | 36,47% | 54,33% | 72,85% | 65,37 | 31,15 | 36,03 | 44,18 |
| `flintglass/PrismEmbed-Clean-Small` | 384 | 100,00% | 98,12% | 99,95% | 41,89 | 17,89 | 16,07 | 25,28 |
| `flintglass/PrismEmbed-Clean-Multilingual` | 768 | 100,00% | 98,62% | 99,94% | 49,37 | 22,46 | 20,85 | 30,89 |
| `flintglass/PrismEmbed-Clean-Large` | 1024 | 99,00% | 96,80% | 100,00% | 51,60 | 19,69 | 25,51 | 32,27 |

Truncado Matryoshka (NDCG@10): 256d produce Clean 96,45% / Hard 99,91%; 512d produce Clean 96,63% / Hard 99,95%.

Rendimiento ONNX en CPU (256 tokens): FP32 491,53 ms, int8 406,01 ms. Paridad coseno frente a PyTorch: 1,0 (FP32) y 0,99561 (int8).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB de pesos mas overhead de activaciones; con contexto de 8192 tokens el consumo puede elevarse a varios GB.
- VRAM estimada en int8: aproximadamente 1,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP32 en contextos cortos; A100, H100 o RTX 4090 para lotes grandes y secuencias largas.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; tambien en GPUs con 8 GB para lotes moderados.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference (TEI), vLLM con soporte de embeddings, llama.cpp no aplica (no es modelo generativo).
- Latencia estimada en CPU: 406-491 ms por pasada de 256 tokens segun cuantizacion; el throughput en GPU no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PrismEmbed-Clean-Large | 395M | 1024 (MRL) | 8192 | 32,27 | Apache-2.0 | Hugging Face |
| BAAI/bge-m3 | no disponible | 1024 | 8192 | 45,64 | MIT | Hugging Face |
| intfloat/multilingual-e5-base | 278M | 768 | 512 | 44,70 | MIT | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22M | 384 | 256 | 44,18 | Apache-2.0 | Hugging Face |

PrismEmbed-Clean-Large ofrece contexto largo y procedencia limpia, pero queda por detras en BEIR zero-shot frente a bge-m3 y e5-base, que se entrenaron con volumenes masivos de pares (incluido MS MARCO). En los benchmarks sinteticos propios del autor, en cambio, supera ampliamente a esos modelos, lo que refleja el sesgo de evaluar sobre datos del mismo generador.

## Limitaciones y advertencias

- El modelo declara unicamente ingles; su rendimiento en otros idiomas no esta validado aunque parte del corpus fuera multilingue.
- Rendimiento en BEIR zero-shot claramente inferior a bge-m3 y e5-base (32,27 frente a 45,64 y 44,70), lo que limita su uso en retrieval general sin dominio especifico.
- Los benchmarks "Clean" y "Hard" proceden del mismo generador sintetico que los datos de entrenamiento, por lo que no son comparables con evaluaciones humanas independientes.
- Riesgo de sobreajuste a los corpus `PrismRetrieve`: el 100% en Hard NDCG@10 sugiere una distribucion de test muy alineada con el entrenamiento.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- El contexto de 8192 tokens incrementa el coste computacional en atencion; para pasajes cortos conviene truncar.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que la fortaleza en benchmarks sinteticos no se traslada necesariamente a dominios reales.
- Sin descargas ni likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Clean-Large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset General: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Dataset Clean: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Dataset Hard: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
