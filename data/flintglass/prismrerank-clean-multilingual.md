# flintglass/PrismRerank-Clean-Multilingual

## Resumen

PrismRerank-Clean-Multilingual es un cross-encoder de reordenamiento (reranker) de 307 millones de parametros desarrollado por Flintglass Labs. Parte del encoder `jhu-clsp/mmBERT-base` y se ha afinado exclusivamente para la tarea de text-ranking: recibir una consulta y un pasaje y puntuar su relevancia. Su proposito es actuar como segunda etapa en pipelines de recuperacion de informacion (RAG, busqueda semantica), refinando el orden de los candidatos devueltos por un retriever vectorial.

El modelo se presenta como una alternativa con procedencia limpia: entrenado solo con corpus sinteticos de negativos duros bajo licencia Apache-2.0, sin datos de MS MARCO ni destilacion de otros rerankers. Esta construido sobre una arquitectura ModernBERT con ventana de contexto de 8K tokens, lo que permite puntuar documentos largos sin truncar. El checkpoint publicado corresponde al paso 411 (epoca 0.33) de un entrenamiento corto, seleccionado unicamente sobre validacion.

La relevancia actual del modelo es limitada: no registra descargas ni interacciones en Hugging Face y sus resultados en benchmarks externos zero-shot (BEIR) quedan por debajo de alternativas establecidas como `BAAI/bge-reranker-v2-m3`. Su interes reside en la transparencia del proceso de entrenamiento y en la disponibilidad de exportaciones ONNX cuantizadas para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, cross-encoder) |
| Parametros totales | 307.531.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8K tokens (evaluado a max_length=4096) |
| Tipos de cuantizacion | FP32 y QUInt8 per-channel (ONNX) |
| Idiomas soportados | en, multilingue (segun model card, mas de 1.800 idiomas declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT: un encoder transformer que procesa conjuntamente consulta y pasaje y produce una puntuacion de relevancia. Se inicializa desde `jhu-clsp/mmBERT-base`, un encoder multilingue preentrenado solo con objetivos de masked language modeling (MLM) y sin datos de MS MARCO. La ventana de contexto de 8K tokens permite puntuar documentos largos completos.

El ajuste fino se realizo sobre 39.494 grupos de recuperacion procedentes de tres corpus sinteticos del propio autor (`PrismRetrieve-General-Corpus`, `PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`), combinando negativos duros tematicos con negativos aleatorios del propio corpus y `label_smoothing=0.05`. La funcion de perdida combina Listwise Cross-Entropy y BCE calibrada, sin destilacion de profesor. El checkpoint se selecciono exclusivamente sobre 1.753 grupos de validacion (paso 411, epoca 0.33), sin consultar conjuntos de test. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a un modelo de ranking.

## Capacidades

- Puntuacion de relevancia consulta-pasaje mediante cross-encoding.
- Reordenamiento de listas de candidatos devueltas por un retriever (reranking de segunda etapa).
- Manejo de documentos largos gracias a su contexto de 8K tokens.
- Cobertura multilingue declarada (mas de 1.800 idiomas en la model card).
- Exportacion ONNX para inferencia en CPU, con version cuantizada INT8.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo discriminativo de ranking.

## Casos de uso

- RAG sobre documentacion tecnica: el reranker refina los Top-K candidatos de un indice vectorial antes de pasarlos al LLM generador, reduciendo contexto irrelevante gracias a su ventana de 8K tokens.
- Busqueda semantica en bases de conocimiento multilingues: al declarar cobertura de mas de 1.800 idiomas, puede reordenar resultados en entornos con consultas y documentos en idiomas distintos.
- Reordenamiento de fragmentos largos: su contexto de 8K permite puntuar pasajes extensos sin truncar, util en dominios como normativa o articulos cientificos.
- Despliegue en CPU sin GPU: las exportaciones ONNX FP32 (1.230,7 MB, latencia de 127,52 ms a 256 tokens) e INT8 (900,8 MB, 60,95 ms) permiten servir el modelo en infraestructura sin acelerador.
- Filtrado de resultados en motores de busqueda internos: como etapa final de un pipeline hibrido (BM25 + embeddings + reranker) para mejorar la precision del Top-1.
- Evaluacion de calidad de recuperacion en experimentos de investigacion: su procedencia sin MS MARCO lo hace util para estudiar el efecto de datos sinteticos en el rendimiento de rerankers.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion apples-to-apples):

| Modelo | Clean Top-1 | Clean Multi | Clean LongDoc | Hard Top-1 | Hard MRR | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-reranker-v2-m3` | 96,99% | 97,03% | 96,94% | 98,50% | 99,25% | 71,86 | 33,82 | 43,77 | 49,82 |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 53,51% | 62,38% | 39,80% | 70,38% | 84,64% | 69,10 | 34,16 | 39,66 | 47,64 |
| `flintglass/PrismRerank-Clean-Multilingual` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 56,23 | 26,35 | 25,94 | 36,17 |
| `flintglass/PrismRerank-Clean-Large` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 68,20 | 28,44 | 29,27 | 41,97 |

Los resultados del 100% en los conjuntos Clean y Hard proceden de corpus sinteticos del mismo autor, por lo que deben interpretarse con cautela. En los benchmarks humanos zero-shot (BEIR-3) el modelo obtiene 36,17 de media, por debajo de `bge-reranker-v2-m3` (49,82) y de `ms-marco-MiniLM-L-6-v2` (47,64).

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 1,3 GB de pesos mas memoria de activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en INT8: alrededor de 0,9 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, cualquier GPU moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales.
- Opciones de despliegue: ONNX Runtime (exportaciones incluidas), vLLM y TGI no estan orientados a cross-encoders de ranking; se recomienda ONNX Runtime o un servidor de inferencia propio con Transformers.
- Latencia publicada en CPU: 127,52 ms (FP32) y 60,95 ms (INT8) para secuencias de 256 tokens. No se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismRerank-Clean-Multilingual` | 307M | 8K | 36,17 | Apache-2.0 | Hugging Face, ONNX |
| `BAAI/bge-reranker-v2-m3` | no disponible en la informacion | no disponible en la informacion | 49,82 | no disponible en la informacion | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | no disponible en la informacion | no disponible en la informacion | 47,64 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Rendimiento zero-shot inferior a rerankers establecidos: 36,17 frente a 49,82 de `bge-reranker-v2-m3` en BEIR-3.
- Los resultados del 100% en los conjuntos Clean y Hard proceden de corpus sinteticos generados por el mismo autor, lo que limita su valor como evidencia de generalizacion.
- Entrenamiento muy corto (epoca 0.33, paso 411) sobre solo 39.494 grupos; posible infraajuste respecto a alternativas con volumenes mayores.
- Riesgo de sesgo por la naturaleza sintetica de los datos: la distribucion de negativos puede no reflejar consultas reales.
- La cobertura de mas de 1.800 idiomas es una declaracion del autor y no se respalda con evaluaciones multilingues publicadas.
- Sin descargas ni validacion por parte de la comunidad en Hugging Face; uso en produccion desaconsejado sin evaluacion propia.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los corpus sinteticos si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-Clean-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset `flintglass/PrismRetrieve-General-Corpus`: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Dataset `flintglass/PrismRetrieve-Clean-Corpus`: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Dataset `flintglass/PrismRetrieve-Hard-Corpus`: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
