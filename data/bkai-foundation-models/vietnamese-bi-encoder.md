# bkai-foundation-models/vietnamese-bi-encoder

## Resumen
El vietnamese-bi-encoder es un modelo de codificación de frases (bi-encoder) desarrollado por BKAI Foundation Models que proyecta oraciones y párrafos en vietnamita a un espacio vectorial denso de 768 dimensiones. Se construye sobre el backbone preentrenado PhoBERT-base-v2 (arquitectura RoBERTa) y se entrena con el framework Sentence-Transformers para tareas de búsqueda semántica, clustering y similitud de frases. Con 134.998.272 parámetros y una ventana de secuencia máxima de 256 tokens, el modelo aborda el problema de la recuperación de información semántica en vietnamita, un idioma con menos recursos que el inglés. Su relevancia actual radica en su rendimiento en el benchmark de recuperación de textos legales de la competición Zalo 2021 (73,28 de Acc@1 frente a 32,34 del Vietnamese-SBERT público) y en su amplio uso en la comunidad (más de 248.000 descargas). Los pesos se distribuyen en formatos PyTorch, ONNX y safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (PhoBERT-base-v2) encapsulado en SentenceTransformer con pooling de media |
| Parametros totales | 134.998.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_length de la configuración SentenceTransformer) |
| Tipos de cuantizacion | no disponible (la model card no publica versiones cuantizadas; los pesos se distribuyen en fp32 en pytorch/onnx/safetensors) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, ONNX y safetensors |

## Arquitectura y entrenamiento
El modelo es un bi-encoder basado en Sentence-Transformers. Se compone de un Transformer RobertaModel (PhoBERT-base-v2) con max_seq_length de 256 y un do_lower_case a False, seguido de una capa de Pooling con pooling_mode_mean_tokens activado y dimension de embedding de 768. El pooling por media toma en cuenta la attention_mask para promediar las representaciones contextuales de los tokens. Los textos de entrada deben estar previamente segmentados en palabras (por ejemplo, con pyvi, underthesea o RDRSegment); el widget de Hugging Face añade un segmentador automático antes del PhobertTokenizer.

El entrenamiento combinó tres fuentes de datos: MS Macro traducido al vietnamita, SQuAD v2 traducido al vietnamita y el 80% del conjunto de entrenamiento de la competición Legal Text Retrieval Zalo 2021 (el 20% restante se reservó para evaluación). Se usó MultipleNegativesRankingLoss con scale 20.0 y similitud coseno, DataLoader de longitud 17.584 con batch_size 32, 15 épocas, optimizador AdamW con learning rate 2e-05, scheduler WarmupLinear con 1000 warmup steps, weight decay 0.01 y max_grad_norm 1. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de embeddings densos de 768 dimensiones para oraciones y párrafos en vietnamita.
- Búsqueda semántica y similitud de frases mediante similitud coseno.
- Clustering de textos en vietnamita a partir de la representación vectorial.
- Recuperación de pasajes (passage retrieval) y reordenación (reranking) en corpus vietnamitas.
- Funcionamiento en modo bi-encoder, lo que permite precalcular embeddings de un corpus y consultar con coste baja en inferencia.
- Integración con sentence-transformers, transformers y el pipeline sentence-similarity de Hugging Face.
- No soporta tool calling, function calling, capacidades de agente, visión, audio ni razonamiento multi-paso: es un modelo exclusivamente de extracción de características.

## Casos de uso
- Búsqueda semántica en corpus legales vietnamitas: el modelo fue entrenado con el 80% del conjunto Legal Text Retrieval Zalo 2021 y obtiene 73,28 de Acc@1 en el 20% restante, lo que lo hace adecuado para indexar normativa y recuperar artículos relevantes por consulta.
- Sistemas de preguntas y respuestas sobre documentos (QA extractivo): los embeddings permiten seleccionar el pasaje más similar a la pregunta antes de pasar el contexto a un modelo generador; los datos de SQuAD v2 en vietnamita incluidos en el entrenamiento favorecen esta tarea.
- Clustering de noticias y redes sociales en vietnamita: la representación de 768 dimensiones permite agrupar documentos por temática con técnicas como k-means o HDBSCAN.
- Deduplicación y detección de contenido casi idéntico: el bi-encoder permite calcular similitud entre pares de textos a escala mediante precomputación de embeddings.
- Recomendación de contenido y mecanismos de búsqueda en sitios vietnamitas: el modelo puede alimentar índices vectoriales (FAISS, Qdrant, Milvus) para sugerir artículos o productos relacionados a partir de descripciones textuales.
- Filtrado de comentarios tóxicos por similitud a plantillas: comparar la consulta contra un conjunto de ejemplos etiquetados y usar el vector más cercano para clasificar.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el 20% restante del conjunto de entrenamiento de Legal Text Retrieval Zalo 2021:

| Modelo preentrenado | Datasets de entrenamiento | Acc@1 | Acc@10 | Acc@100 | Pre@10 | MRR@10 |
|---|---|---|---|---|---|---|
| Vietnamese-SBERT | no Indicado | 32,34 | 52,97 | 89,84 | 7,05 | 45,30 |
| PhoBERT-base-v2 | MSMACRO | 47,81 | 77,19 | 92,34 | 7,72 | 58,37 |
| PhoBERT-base-v2 | MSMACRO + SQuADv2.0 + 80% Zalo | 73,28 | 93,59 | 98,85 | 9,36 | 80,73 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB de pesos (135 millones de parámetros) más activaciones; con batch pequeño cabe en GPUs consumer con 2-4 GB de VRAM.
- En fp16/bf16 el uso de memoria de los pesos baja a unos 0,27 GB, por lo que cabe en cualquier GPU consumer reciente (RTX 3060, RTX 4090) e incluso en CPU con tiempos de inferencia mayores.
- GPUs recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos 2 GB de VRAM dedicada es suficiente. Para inferencia en lote a gran escala se recomiendan A100 o H100.
- Opciones de despliegue: sentence-transformers, transformers, ONNX Runtime (hay pesos ONNX publicados) y FastEmbed/TEI; no se documentan configuraciones específicas para vLLM, llama.cpp ni Ollama porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fortaleza principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bkai-foundation-models/vietnamese-bi-encoder | ~135 M | 256 tokens | Acc@1 73,28 en Zalo legal retrieval | Apache 2.0 | Hugging Face, formatos pytorch/onnx/safetensors |
| keepitreal/vietnamese-sbert | no disponible | no disponible | Basado en PhoBERT; Acc@1 32,34 en Zalo legal retrieval | Apache 2.0 (según fuente pública) | Hugging Face |
| PhoBERT-base-v2 (como modelo base) | ~135 M | no disponible | Embeddings contextuales vietnamitas; Acc@1 47,81 con entrenamiento MSMACRO | MIT (según el repositorio original de VinAI) | GitHub VinAI, Hugging Face |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos, pero al entrenarse parcialmente con datos traducidos automáticamente (MS MACRO y SQuAD v2 al vietnamita) puede heredar artefactos de traducción.
- Riesgo de alucinación: al ser un bi-encoder no genera texto, por lo que no alucina contenido; sin embargo, su salida (similitudes) puede ser errónea si los textos no están bien segmentados.
- Limitación de contexto: la longitud máxima es de 256 tokens, lo que restringe el uso en documentos largos que deban codificarse de una sola vez; requiere troceado previo.
- Idioma: sólo vietnamita; su rendimiento en otros idiomas no está evaluado y probablemente sea degradado.
- Requisito de segmentación: en el uso con sentence-transformers o transformers, la entrada debe estar segmentada en palabras por el usuario; el widget de HF hace la segmentación automática, pero otros entornos no.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las condiciones habituales (conservar aviso de licencia y NOTICE).
- Caveat en producción: al ser un modelo pequeño (135 M), el rendimiento en dominios muy especializados dependerá del ajuste fino con datos del dominio; conviene evaluar con un conjunto propio antes de desplegarlo.

## Enlaces
- Hugging Face: https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder
- Repositorio PhoBERT (VinAI): https://github.com/VinAIResearch/PhoBERT
- Sentence-Transformers: https://www.SBERT.net
- Artículo asociado (referencia arxiv en los metadatos): https://arxiv.org/abs/2403.01616
- Modelo comparable Vietnamese-SBERT: https://huggingface.co/keepitreal/vietnamese-sbert
