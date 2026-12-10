# karimepachecog/simcse-sup-snli100k

## Resumen

simcse-sup-snli100k es un modelo de embeddings de frases (sentence embeddings) desarrollado por karimepachecog, entrenado mediante SimCSE supervisado a partir de `bert-base-uncased`. Su proposito es convertir oraciones en vectores densos de 768 dimensiones utiles para tareas de similitud semantica, recuperacion de informacion y clustering de texto. El modelo se publica como ejercicio academico (etiquetado como "U2T02") y no pretende sustituir a los checkpoints oficiales de SimCSE.

Arquitectonicamente es un transformer encoder BERT-base con 109.482.240 parametros (aproximadamente 110 M), sin parametros activos por ser un modelo denso. El entrenamiento emplea un subconjunto de 100.000 registros de SNLI, con 33.351 pares de entailment y negativos duros de contradiccion en el 28,4% de los casos. La longitud maxima de secuencia durante el entrenamiento es de solo 32 tokens, lo que condiciona su uso a frases cortas.

Es relevante como referencia practica de como entrenar un modelo SimCSE supervisado con recursos modestos (una unica Tesla T4 de 14,6 GB) y como ejemplo de las diferencias entre replicar el paper y obtener resultados equivalentes: alcanza un Spearman de 74,73 en el test de STS-B, por debajo de los checkpoints publicados por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (limite de BERT-base); entrenado con max_length de 32 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de sentence-transformers/transformers) |
| Idiomas soportados | ingles (encoder uncased) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Pooling en test | CLS token |
| Funcion de similitud | similitud coseno |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de entrenamiento | stanfordnlp/snli (subconjunto de 100k registros) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la receta de SimCSE supervisado (Gao, Yao y Chen, 2021) sobre un encoder BERT-base estandar. En entrenamiento se usa pooling CLS mas la MLP del pooler de BERT; en inferencia se usa unicamente el token CLS. La funcion de perdida es la de SimCSE supervisado con temperatura 0,05, batch size 128, learning rate 5e-5, 3 epocas, dropout 0,1 y semilla 42, optimizada con AdamW (weight decay 0,0, warmup ratio 0,0, decaimiento lineal). Se emplearon negativos duros de contradiccion en 9.488 de los 33.351 pares supervisados (28,4%); en el resto se enmascaran.

Los datos proceden de un subconjunto compartido de 100.000 registros de SNLI, no del conjunto Wikipedia ni del SNLI+MNLI del paper original. El conjunto no supervisado contiene 165.529 oraciones unicas de SNLI y el supervisado 33.351 pares de entailment. El learning rate se reajusto sobre el split de desarrollo de STS-B para el batch de 128 (1e-5 obtuvo 74,28; 3e-5 obtuvo 76,67; 5e-5 obtuvo 78,04). El entrenamiento se ejecuto en una Tesla T4 de 14,6 GB.

## Capacidades

- Generacion de embeddings de frases en ingles para similitud semantica y recuperacion densa.
- Extraccion de caracteristicas (feature extraction) a nivel de oracion mediante el token CLS.
- Calculo de similitud coseno entre pares de oraciones, con soporte nativo en `sentence-transformers`.
- Deteccion de relaciones de entailment y contradiccion derivada del entrenamiento con SNLI (uso indirecto, no como clasificador NLI).
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica en ingles: indexar fragmentos cortos (titulos, bullets, parrafos de menos de 32 tokens) y recuperar por similitud coseno. Adecuado por su naturaleza densa y su bajo coste de inferencia (110 M de parametros).
- Deduplicacion de registros en pipelines de datos: comparar embeddings de campos cortos (nombres de producto, titulos de articulos) para detectar duplicados con un umbral de similitud coseno.
- Clustering de tickets de soporte: agrupar incidencias por similitud semantica de la primera frase del ticket, aprovechando que el modelo esta entrenado con frases cortas y concretas.
- Filtrado de pares en anotacion de datos: usar el modelo como pre-filtro para priorizar pares de oraciones candidatos a entailment antes de la revision humana, dado su entrenamiento con SNLI.
- Clasificacion zero-shot ligera mediante prototipos: calcular el embedding de cada clase y asignar la etiqueta de mayor similitud coseno al embedding de la consulta, en escenarios con pocas clases y frases cortas.
- Evaluacion comparativa de recetas de embeddings: servir como baseline reproducible (semilla 42, hiperparametros documentados) para experimentos academicos sobre SimCSE con recursos limitados.
- Recuperacion aumentada (RAG) en dominios con consultas cortas: como retriever de primera etapa en ingles, siempre que los fragmentos indexados no superen la longitud de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Split | Metrica | Resultado |
|---|---|---|---|
| STS-B | dev | Spearman x100 (coseno, sin regresor) | 78,04 |
| STS-B | test | Spearman x100 (coseno, sin regresor) | 74,73 |
| STS-B (alignment) | test (gold >= 4) | Alignment | 0,1358 |
| STS-B (uniformity) | test (t=2) | Uniformity | -2,4729 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion en la informacion disponible; el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp16: aproximadamente 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para lotes grandes; el entrenamiento se realizo en una Tesla T4 de 14,6 GB.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 2060, RTX 3050 en adelante).
- Opciones de despliegue: `sentence-transformers`, `transformers`, Text Embeddings Inference (TEI), vLLM (soporte de embedding), Ollama mediante conversion a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano (110 M de parametros) se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | STS-B test (Spearman) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karimepachecog/simcse-sup-snli100k | 109,5 M | 512 (entrenado a 32) | 74,73 | Apache 2.0 | Hugging Face |
| princeton-nlp/sup-simcse-bert-base-uncased | 109,5 M | 512 | no disponible en la informacion proporcionada (el autor del modelo evaluado indica que su checkpoint no sustituye a los oficiales) | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased (base sin fine-tuning) | 109,5 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

Los datos de los modelos alternativos no se han verificado en la informacion proporcionada; se incluyen solo como referencia de categoria y tamano.

## Limitaciones y advertencias

- Solo ingles y encoder uncased: no distingue mayusculas y no cubre otros idiomas.
- Entrenado con frases de SNLI, mas cortas y concretas que las oraciones de Wikipedia usadas en el SimCSE no supervisado del paper; el rendimiento puede degradarse en textos largos o abstractos.
- Longitud maxima de entrenamiento de 32 tokens: las oraciones mas largas quedan truncadas o fuera de distribucion.
- Conjunto supervisado aproximadamente un orden de magnitud menor que SNLI+MNLI; el 71,6% de los pares carece de negativo duro de contradiccion.
- Batch size supervisado de 128 frente al 512 del paper, lo que afecta a la calidad de los negativos en batch.
- No es sustituto de los checkpoints oficiales de SimCSE si se necesitan las cifras de STS-B del paper.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero los embeddings pueden producir falsos positivos en similitud coseno con textos fuera de dominio.
- Sesgos: no documentados en la model card; al derivar de BERT-base uncased y SNLI, hereda los sesgos de esos datos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de rendimiento en produccion.
- Uso academico declarado (U2T02); no hay evidencia de validacion en dominios reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karimepachecog/simcse-sup-snli100k
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Paper SimCSE (Gao, Yao y Chen, 2021): https://arxiv.org/abs/2104.08821
- Libreria sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
