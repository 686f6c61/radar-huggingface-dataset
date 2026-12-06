# EIDORA/Multilingual_E5_Base

## Resumen

Multilingual E5 Base es un modelo de embeddings de texto multilingüe empaquetado en formato ONNX por EIDORA para su uso dentro de su plataforma de inferencia local. Se trata de una adaptación del checkpoint `intfloat/multilingual-e5-base`, un encoder basado en XLM-RoBERTa que proyecta pasajes de más de un centenar de idiomas en un espacio vectorial común de 768 dimensiones. El modelo no genera texto: su función es producir representaciones densas para búsqueda semántica, similitud entre pasajes y recuperación de información cross-lingüe.

La relevancia de esta ficha radica en que el paquete ONNX permite ejecutar el modelo con ONNX Runtime en CPU, CUDA o CoreML sin necesidad de PyTorch, lo que simplifica el despliegue en entornos de producción ligeros. El modelo base E5 fue desarrollado por Microsoft Research y entrenado con preentrenamiento contrastivo débilmente supervisado seguido de ajuste fino supervisado en conjuntos de recuperación multilingües como Mr. TyDi y MIRACL.

La adaptación de EIDORA no declara entrenamiento adicional: es una conversión de formato con tokenizer empaquetado, pooling mean con máscara de atención y normalización L2. El límite de entrada es de 512 tokens por elemento, y el uso correcto exige prefijos `query: ` y `passage: ` según el tipo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en XLM-RoBERTa |
| Parámetros totales | no disponible (el modelo base XLM-RoBERTa Base tiene aproximadamente 278 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens, incluidos tokens especiales |
| Tipos de cuantización | no disponible (el paquete se distribuye en ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | multilingüe (no se detalla la lista completa; el modelo base cubre más de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (con tokenizer empaquetado en `tokenizer/`) |
| Dimensión del embedding | 768 |
| Pooling | mean pooling con máscara de atención |
| Normalización | L2, comparación por similitud coseno |
| Tensores de entrada | `input_ids` (int64, `[batch, 512]`), `attention_mask` (int64, `[batch, 512]`) |
| Tensor de salida | `embedding` (float32, `[batch, 768]`) |
| Execution providers | CUDA, CPU, CoreML |
| Versión del paquete | 1.1.0 |
| Versión mínima de EIDORA | 0.2.6 |
| Revisión fijada del upstream | `d128750597153bb5987e10b1c3493a34e5a4502a` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa Base. La inicialización proviene de XLM-RoBERTa Base, cuyo preentrenamiento con masked language modeling utilizó 2,5 TB de texto filtrado de CommonCrawl en 100 idiomas. Sobre esa base, E5 aplicó un preentrenamiento contrastivo débilmente supervisado con datos de mC4 filtrado, CC News, pares de traducción de NLLB, Wikipedia, Reddit filtrado, S2ORC, Stack Exchange, xP3 y datos no supervisados de Sentence-BERT. El ajuste fino supervisado empleó los splits de entrenamiento de MS MARCO, Natural Questions, TriviaQA, NLI de SimCSE, ELI5, DuReader Retrieval, KILT FEVER, KILT HotpotQA, SQuAD, Quora, Mr. TyDi y MIRACL, con datos de recuperación en 11 idiomas de Mr. TyDi y 16 de MIRACL.

La adaptación de EIDORA no añade entrenamiento: convierte el checkpoint a ONNX, empaqueta el tokenizer y fija la preparación de entrada (padding y truncamiento a la derecha hasta 512 tokens, tokens especiales añadidos, sin prefijo ni sufijo automáticos). El pooling es mean pooling que respeta la máscara de atención y la salida se normaliza con L2. Una particularidad importante es que los prefijos E5 (`query: ` y `passage: `) no se insertan automáticamente: el usuario debe incluirlos en el texto o activar el control de preparación de prefijos, pero no ambos a la vez.

## Capacidades

- Generación de embeddings de texto: una única representación de 768 dimensiones por elemento de entrada.
- Similitud semántica cross-lingüe: comparación de pasajes en distintos idiomas dentro de un espacio vectorial compartido.
- Recuperación de información: adecuado para búsqueda densa query-to-passage con similitud coseno.
- Clustering y deduplicación semántica de pasajes multilingües.
- Clasificación basada en embeddings (entrenando un clasificador ligero sobre las representaciones).
- Procesamiento por lotes con tensores de forma `[batch, 512]`.
- Ejecución en CPU, CUDA y CoreML mediante ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representación, no generativo.
- No soporta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica multilingüe: indexar pasajes en varios idiomas y recuperar los más relevantes para una consulta en otro idioma, usando el prefijo `query: ` en la consulta y `passage: ` en los documentos. El espacio vectorial compartido permite comparar directamente entre idiomas.
- Atención al cliente con base de conocimiento: generar embeddings de artículos de ayuda y de las consultas de los usuarios para enrutar tickets al artículo correcto, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Deduplicación de catálogos: comparar descripciones de productos traducidas o ligeramente reformuladas mediante similitud coseno para detectar duplicados entre mercados lingüísticos.
- Clustering de transcripciones y reseñas: agrupar pasajes de entrevistas, encuestas o reseñas por temática sin depender de coincidencia léxica, útil en investigación de mercado multilingüe.
- Filtrado previo en pipelines RAG: usar el modelo como retriever denso de primera etapa antes de un reranker más costoso, aprovechando su bajo coste de inferencia en ONNX.
- Moderación y triaje de contenido: comparar mensajes entrantes contra un conjunto de referencia de casos etiquetados para priorizar revisiones humanas.
- Análisis de literatura científica: representar resúmenes de artículos en distintos idiomas y agruparlos por similitud temática, dado que el entrenamiento incluyó S2ORC y Stack Exchange.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación (nDCG, Recall@k) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene del orden de 278 M de parámetros; en fp32 ocupa aproximadamente 1,1 GB de pesos, y en fp16 alrededor de 0,55 GB. El repositorio ONNX ocupa 1,1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente; A100, H100, RTX 4090 o RTX 3060 no aportan ventaja significativa frente a una GPU de gama media por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con más de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML) es la vía nativa del paquete; el checkpoint original `intfloat/multilingual-e5-base` puede ejecutarse con sentence-transformers, Hugging Face TEI, vLLM (soporte de embeddings) o convertirse a GGUF para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 278 M con secuencias de 512 tokens, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EIDORA/Multilingual_E5_Base (esta ficha) | ~278 M (base) | 512 tokens | Multilingüe | MIT | ONNX |
| intfloat/multilingual-e5-base | ~278 M | 512 tokens | Multilingüe | MIT | safetensors (PyTorch) |
| intfloat/multilingual-e5-large | ~560 M | 512 tokens | Multilingüe | MIT | safetensors (PyTorch) |
| BAAI/bge-m3 | ~568 M | 8192 tokens | Multilingüe | MIT | safetensors (PyTorch) |

La comparativa se limita a parámetros, contexto, licencia y formato, ya que no se dispone de métricas de rendimiento en la información proporcionada. Frente al checkpoint original, esta adaptación solo cambia el formato de despliegue (ONNX con tokenizer empaquetado) y no altera los pesos. Frente a `bge-m3`, este modelo tiene una ventana de contexto mucho menor (512 frente a 8192 tokens) y no soporta recuperación multi-vector.

## Limitaciones y advertencias

- Los resultados varían según idioma, dominio y calidad del texto; la similitud cross-lingüe no es uniforme entre pares de idiomas.
- Los prefijos `query: ` y `passage: ` son obligatorios para el uso previsto; si se omiten o se duplican (en el texto y en el control de prefijos a la vez), la calidad de la recuperación se degrada sin aviso.
- El truncamiento a 512 tokens descarta el final de los pasajes largos por defecto; los documentos largos deben dividirse manualmente y conservar identificadores y orden.
- El modelo no realiza OCR, extracción de layout ni transcripción de audio; los PDFs y documentos ofimáticos deben convertirse a texto antes de la ingesta.
- Riesgo de similitudes espurias: agrupaciones en una proyección no implican tema, significado o autoría compartidos; conviene inspeccionar los pasajes originales.
- Sesgos heredados de los datos de entrenamiento (CommonCrawl, mC4, Reddit, CC News), que pueden reflejar desequilibrios lingüísticos y culturales.
- El modelo no genera texto, por lo que no puede usarse para tareas generativas ni de razonamiento; tampoco soporta tool calling.
- La licencia MIT permite uso comercial, pero el autor de la adaptación no ofrece garantías sobre los execution providers declarados: su disponibilidad depende del runtime, el sistema operativo y el hardware instalados.
- El paquete exige EIDORA 0.2.6 o superior; fuera de esa plataforma hay que usar el checkpoint original o exportar el ONNX a otro runtime.

## Enlaces

- [Hugging Face: EIDORA/Multilingual_E5_Base](https://huggingface.co/EIDORA/Multilingual_E5_Base)
- [Checkpoint original: intfloat/multilingual-e5-base](https://huggingface.co/intfloat/multilingual-e5-base)
- [Revisión fijada del upstream](https://huggingface.co/intfloat/multilingual-e5-base/blob/d128750597153bb5987e10b1c3493a34e5a4502a/README.md)
- [XLM-RoBERTa Base (datos de entrenamiento)](https://huggingface.co/FacebookAI/xlm-roberta-base#training-data)
- [Paper de referencia: arXiv:2402.05672](https://arxiv.org/abs/2402.05672)
