# amitrajula/ragskew-demo-embedder

## Resumen

`amitrajula/ragskew-demo-embedder` es un modelo de embeddings de frases y párrafos cortos publicado por el usuario amitrajula en Hugging Face. Se trata de un fine-tuning de `nreimers/MiniLM-L6-H384-uncased` orientado a similitud semántica y extracción de características, empaquetado con la librería `sentence-transformers`. El modelo proyecta texto de entrada a un espacio vectorial denso de 384 dimensiones, utilizable para búsqueda semántica, clustering o recuperación de información.

Su relevancia radica en su huella reducida: con unos 22,7 millones de parámetros y un repositorio de 0,4 GB, es un encoder ligero que puede ejecutarse en CPU o en GPUs de consumo con latencia baja, lo que lo hace apto para pipelines de RAG (retrieval-augmented generation) y demostraciones de sesgo en recuperación, como sugiere el nombre del repositorio. La model card reproduce el contenido de `sentence-transformers/all-MiniLM-L6-v2`, lo que indica que el autor partió de esa receta y de sus datasets de entrenamiento.

El modelo está etiquetado únicamente para inglés, con licencia Apache 2.0, y no dispone de métricas de benchmarks publicadas en la información disponible. Su uso previsto es la codificación de frases y párrafos cortos, con truncado por defecto a 256 word pieces.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L6-H384, transformer encoder de 6 capas) |
| Parametros totales | 22.713.728 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 word pieces (truncado por defecto en la model card); entrenamiento con secuencia limitada a 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`, también compatible con `transformers`) |
| Dimension de embedding | 384 |
| Modelo base | nreimers/MiniLM-L6-H384-uncased |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 63 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniLM-L6-H384: un encoder transformer BERT de 6 capas con dimensión oculta de 384, destilado y preentrenado por Nils Reimers. Sobre esa base, el autor aplica un fine-tuning con objetivo contrastivo de similitud de frases, siguiendo la receta de `all-MiniLM-L6-v2`: se calcula la similitud coseno entre pares de frases del batch y se aplica entropía cruzada frente a los pares verdaderos. La model card indica que el entrenamiento original se realizó en TPU v3-8 durante 100.000 pasos, con batch size de 1024 (128 por núcleo), warmup de 500 pasos, learning rate de 2e-5 con AdamW y longitud de secuencia limitada a 128 tokens.

Los datos de entrenamiento citados en la model card son una concatenación de más de 1.000 millones de pares de frases procedentes de múltiples fuentes: Reddit comments, S2ORC, StackExchange, MS MARCO, GooAQ, Yahoo Answers, CodeSearchNet, SearchQA, ELI5, SNLI, MultiNLI, WikiHow, Natural Questions, TriviaQA, sentence-compression, Flickr30k-captions, altlex, simple-wiki, QQP, SPECTER, PAQ_pairs y WikiAnswers. El muestreo se realiza con probabilidades ponderadas por dataset según `data_config.json`. No se documenta en la información disponible si este fine-tuning concreto de amitrajula modificó hiperparámetros o datos respecto a la receta original.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para frases y párrafos cortos.
- Similitud semántica entre textos (pipeline `sentence-similarity`).
- Búsqueda semántica y recuperación de información (information retrieval).
- Clustering de documentos o frases por similitud coseno.
- Extracción de características (`feature-extraction`) mediante `AutoModel` y pooling de media con máscara de atención.
- Compatibilidad con `sentence-transformers`, `transformers` y `text-embeddings-inference`.
- Endpoints compatibles según los tags del Hub (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un encoder, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento.
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para inglés.

## Casos de uso

- Búsqueda semántica en bases documentales: indexar documentos como vectores de 384 dimensiones y recuperar los más similares a una consulta mediante similitud coseno; el tamaño reducido permite indexar grandes volúmenes en memoria.
- Pipeline de RAG en producción: usar el modelo como encoder de recuperación en un sistema de generación aumentada, aprovechando su baja latencia y su compatibilidad con `text-embeddings-inference` para servir peticiones concurrentes.
- Deduplicación de contenidos: detectar artículos, tickets o publicaciones casi idénticas comparando embeddings por encima de un umbral de similitud coseno.
- Clustering de feedback de usuario: agrupar reseñas, encuestas o tickets de soporte en temas recurrentes sin etiquetado previo, usando el vector de 384 dimensiones como entrada a un algoritmo de clustering.
- Demostraciones de sesgo en recuperación (ragskew): el nombre del repositorio sugiere su uso en experimentos que miden cómo la recuperación semántica amplifica o mitiga sesgos; el modelo sirve como encoder de referencia ligero en dichos estudios.
- Clasificación de texto por similitud a prototipos: asignar categorías comparando el embedding de cada documento con embeddings de frases prototipo de cada clase, sin entrenar un clasificador adicional.
- Filtrado de pares pregunta-respuesta en FAQs: emparejar preguntas de usuarios con respuestas candidatas de una base de conocimiento y ordenar por relevancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 M de parámetros, unos 91 MB de pesos) y del orden de 200-300 MB en FP16; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090 y GPUs integradas con soporte CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, `transformers` (con pooling manual), `text-embeddings-inference` (tag `text-embeddings-inference`), y servidores compatibles con endpoints del Hub. No se documenta soporte de GGUF ni de llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (6 capas, 384 de dimensión) se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amitrajula/ragskew-demo-embedder | 22,7 M | 256 word pieces | 384 | Apache 2.0 | Hugging Face (63 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 word pieces | 384 | Apache 2.0 | Hugging Face (modelo de referencia ampliamente descargado) |
| nreimers/MiniLM-L6-H384-uncased | 22,7 M | 512 tokens (BERT estándar) | 384 (sin pooling de frases) | Apache 2.0 | Hugging Face (modelo base, no ajustado para similitud de frases) |

La comparativa se limita a los modelos citados en la información disponible: el modelo base y el modelo de referencia del que reproduce la model card. No hay datos de rendimiento comparativo publicados para este fine-tuning concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos web (Reddit, StackExchange, Yahoo Answers, etc.) es previsible que herede sesgos de esas fuentes, pero el autor no publica análisis al respecto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir similitudes engañosas en dominios fuera de su distribución de entrenamiento.
- Limitación de contexto: el truncado por defecto es a 256 word pieces, y el entrenamiento usó secuencias de 128 tokens; textos más largos pierden información.
- Limitación de idioma: etiquetado solo para inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Caveat de producción: el repositorio tiene 0 likes y 63 descargas, y la model card reproduce literalmente la de `all-MiniLM-L6-v2` sin documentar el fine-tuning específico de amitrajula; para producción se recomienda validar el modelo frente al original `all-MiniLM-L6-v2` en el dominio objetivo.
- No se documentan tipos de cuantización soportados ni soporte de formatos GGUF/ONNX en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amitrajula/ragskew-demo-embedder
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Modelo de referencia (receta reproducida): https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentación de Sentence-Transformers: https://www.SBERT.net
- Paper MiniLM (arXiv:2002.10957, citado en la model card como referencia de la arquitectura base): https://arxiv.org/abs/2002.10957
- Papers citados en los tags del Hub: https://arxiv.org/abs/1904.06472, https://arxiv.org/abs/2102.07033, https://arxiv.org/abs/2104.08727, https://arxiv.org/abs/1704.05179, https://arxiv.org/abs/1810.09305
- Hilo de la comunidad sobre el proyecto de 1B de pares de frases: https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354
