# flintglass/PrismEmbed-Clean-Small

## Resumen

PrismEmbed-Clean-Small es un modelo de embeddings de frases (feature-extraction) desarrollado por Flintglass Labs, afinado a partir del encoder `jhu-clsp/mmBERT-small` (MIT), un transformer tipo encoder con preentrenamiento exclusivamente MLM. Con 140,49 millones de parámetros y una dimensionalidad de salida de 384, está diseñado para recuperación densa (dense retrieval) en inglés y multilingüe, con una ventana de contexto de 8.000 tokens y soporte de truncamiento Matryoshka (MRL) a 128, 256 y 384 dimensiones.

Su propuesta diferencial es la trazabilidad de licencia: se entrena únicamente sobre corpus sintéticos con negativos duros generados por el propio autor (`PrismRetrieve-General-Corpus`, `PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`), sin MS MARCO, sin GooAQ, sin RepliQA y sin destilación de profesores entrenados con MS MARCO. Esto lo hace atractivo para entornos donde la procedencia de los datos de entrenamiento debe ser auditable.

El modelo se publica bajo Apache-2.0 con pesos en safetensors y exportaciones ONNX (FP32 e INT8), lo que facilita su despliegue en CPU y en stacks de sentence-transformers o text-embeddings-inference. Es relevante ahora porque ofrece una alternativa compacta y de licencia limpia para pipelines de RAG y búsqueda semántica, a costa de un rendimiento zero-shot en BEIR claramente inferior al de modelos masivos entrenados con MS MARCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (QUInt8 per-channel); safetensors en precisión completa |
| Idiomas soportados | Inglés y multilingüe (la model card declara más de 1.800 idiomas en el encoder base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |
| Dimensionalidad de salida | 384 (Matryoshka: 128 / 256 / 384) |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT preentrenado solo con objetivos MLM (sin datos de recuperación ni MS MARCO), y se afina como modelo de embeddings de frases con sentence-transformers. La salida es un vector de 384 dimensiones con propiedades Matryoshka, de modo que puede truncarse a 128 o 256 dimensiones con pérdida mínima de calidad según los datos reportados.

El entrenamiento usa 39.494 grupos de negativos duros (aproximadamente 136.000 pares consulta-pasaje) procedentes de tres corpus: `PrismRetrieve-General-Corpus/train` (31.604 grupos reales en 11 idiomas), `PrismRetrieve-Clean-Corpus/train` (4.000 grupos multilingües y de documentos largos) y `PrismRetrieve-Hard-Corpus/train` (3.890 grupos adversarios de tipo empresarial). No se emplea MS MARCO, GooAQ, RepliQA ni destilación de profesores entrenados con MS MARCO. La selección del checkpoint se hizo exclusivamente sobre validación (paso 1236, época 2.0, `val sel_score=0.9774`), sin mirar BEIR ni test. La exportación ONNX verificada incluye FP32 (562,5 MB, paridad coseno 1.0 con PyTorch) e INT8 (533,7 MB, paridad 0,99744).

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación densa.
- Truncamiento Matryoshka a 128, 256 y 384 dimensiones sin reentrenar.
- Manejo de documentos largos gracias a la ventana de 8.000 tokens.
- Recuperación multilingüe (encoder base con cobertura declarada de más de 1.800 idiomas).
- Negativos duros sintéticos orientados a escenarios empresariales y adversarios.
- Exportación ONNX para inferencia en CPU, con variante INT8.
- Compatible con sentence-transformers y text-embeddings-inference.
- No soporta tool calling, agentes, visión ni audio: es un modelo puramente de extracción de características.

## Casos de uso

- Búsqueda semántica en documentación interna: indexar manuales y artículos con vectores de 384 dimensiones y consultar por similitud coseno; el contexto de 8.000 tokens permite indexar secciones completas sin trocear en exceso.
- RAG sobre corpus propios: usar el modelo como retriever en un pipeline de recuperación aumentada, con la ventaja de que la procedencia de los datos de entrenamiento es auditable (sin MS MARCO), lo que simplifica la revisión legal.
- Deduplicación y clustering de tickets de soporte: agrupar incidencias por similitud de embeddings truncados a 128 dimensiones para reducir coste de almacenamiento y latencia.
- Búsqueda multilingüe: consultas en un idioma contra pasajes en otro, aprovechando la cobertura multilingüe del encoder base.
- Despliegue en CPU y edge: la exportación ONNX INT8 (533,7 MB, 65,81 ms a 256 tokens) permite servir búsqueda en entornos sin GPU.
- Filtrado de candidatos en motores de recomendación: precalcular embeddings de ítems y recuperar vecinos aproximados con FAISS o similar.
- Evaluación de procedencia de datos: servir como referencia en estudios sobre el impacto de eliminar MS MARCO del entrenamiento de retrievers.

## Benchmarks y rendimiento

Resultados reportados en la model card (mismo script de evaluación, `eval_suite_results.json`):

| Modelo | Dim | Clean Top-1 | Clean NDCG@10 | Hard NDCG@10 | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-m3` | 1024 | 80,36% | 91,27% | 93,96% | 64,05 | 31,78 | 41,09 | 45,64 |
| `intfloat/multilingual-e5-base` | 768 | 67,33% | 85,06% | 87,03% | 69,01 | 31,66 | 33,42 | 44,70 |
| `sentence-transformers/all-MiniLM-L6-v2` | 384 | 36,47% | 54,33% | 72,85% | 65,37 | 31,15 | 36,03 | 44,18 |
| `flintglass/PrismEmbed-Clean-Small` | 384 | 100,00% | 98,12% | 99,95% | 41,89 | 17,89 | 16,07 | 25,28 |
| `flintglass/PrismEmbed-Clean-Multilingual` | 768 | 100,00% | 98,62% | 99,94% | 49,37 | 22,46 | 20,85 | 30,89 |
| `flintglass/PrismEmbed-Clean-Large` | 1024 | 99,00% | 96,80% | 100,00% | 51,60 | 19,69 | 25,51 | 32,27 |

Truncamiento Matryoshka (NDCG@10): 128 dimensiones → Clean 97,66% / Hard 99,86%; 256 dimensiones → Clean 97,83% / Hard 100,00%.

Advertencia: los resultados Clean y Hard proceden de suites sintéticas del mismo generador que los datos de entrenamiento y no son comparables con BEIR. En BEIR-3 zero-shot (humano) el modelo queda muy por debajo de `bge-m3` (25,28 frente a 45,64 de media), como el propio autor reconoce.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 para los 140 M de parámetros; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100; para este tamaño cualquier GPU moderna es suficiente y el cuello de botella será el throughput de indexación, no la memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM.
- Despliegue: sentence-transformers, text-embeddings-inference, ONNX Runtime (CPU), vLLM no aplica (no es generativo); llama.cpp/Ollama no son el canal habitual para embeddings.
- Latencia reportada en CPU: 73,41 ms (ONNX FP32) y 65,81 ms (ONNX INT8) a 256 tokens.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/PrismEmbed-Clean-Small` | 140 M | 384 (MRL) | 8.000 | 25,28 | Apache-2.0 | Hugging Face, ONNX |
| `BAAI/bge-m3` | no disponible | 1024 | no disponible | 45,64 | MIT | Hugging Face |
| `intfloat/multilingual-e5-base` | no disponible | 768 | no disponible | 44,70 | MIT | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` | 22 M | 384 | 256 | 44,18 | Apache-2.0 | Hugging Face |

La comparativa muestra el compromiso: PrismEmbed-Clean-Small es más pequeño que bge-m3 y e5-base, tiene mayor contexto que MiniLM y una licencia limpia, pero pierde entre 19 y 20 puntos de media en BEIR-3 frente a los retrievers entrenados con MS MARCO.

## Limitaciones y advertencias

- Rendimiento zero-shot en BEIR muy inferior al de modelos entrenados con MS MARCO (25,28 frente a 44-46 de media); no es adecuado como retriever generalista sin evaluación previa en el dominio objetivo.
- Los resultados Clean y Hard están inflados por proceder de suites sintéticas del mismo generador que los datos de entrenamiento; no deben interpretarse como calidad en datos reales.
- Riesgo de sobreajuste a los corpus `PrismRetrieve`; conviene validar en el dominio de despliegue antes de producción.
- Sesgos: no documentados en la información disponible; al derivar de un encoder MLM multilingüe puede heredar sesgos del corpus de preentrenamiento.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero los embeddings pueden producir falsos positivos en recuperación.
- Idiomas: aunque se declara multilingüe, los datos de entrenamiento se describen como 11 idiomas en el corpus general; el rendimiento en idiomas no cubiertos no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero la model card no incluye garantías ni cláusulas de responsabilidad adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Clean-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset general: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Dataset clean: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Dataset hard: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Paper, blog o demo: no disponible en la información proporcionada.
