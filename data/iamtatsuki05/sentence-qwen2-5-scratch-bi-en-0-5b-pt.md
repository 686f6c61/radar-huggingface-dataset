# iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT

## Resumen

Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT es un modelo de embeddings de frases en ingles construido sobre una arquitectura Qwen2.5 de 494 millones de parametros, desarrollado por iamtatsuki05 dentro del proyecto MIREI. Su funcion no es generar texto, sino transformar frases y parrafos en vectores densos de 896 dimensiones (mean pooling) utiles para similitud semantica, recuperacion de informacion y busqueda semantica. Se distribuye a traves de la libreria sentence-transformers con pipeline `sentence-similarity`.

El modelo parte de iamtatsuki05/Qwen2.5-Scratch-Bi-EN-0.5B-PT-stage2 y aplica un entrenamiento contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, con aproximadamente 16,1 millones de pares de entrenamiento. Forma parte de una serie de encoders de 0,5B que comparten la misma receta y que cubren arquitecturas ModernBERT, Llama, Mistral y Qwen2.5, lo que permite comparar el comportamiento de distintas familias de transformers bajo condiciones identicas de entrenamiento.

Su relevancia actual reside en que ofrece una ventana de contexto de 32.768 tokens (frente a los 512 tipicos de los encoders BERT clasicos) manteniendo un tamano reducido de 494 millones de parametros, lo que lo hace adecuado para despliegues con requisitos moderados de memoria. La investigacion asociada (arXiv 2611.41554) analiza por que los embeddings de frases basados en decodificadores funcionan bien, comparando arquitecturas encoder y decoder bajo el mismo regimen de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors en bfloat16 es convertible a GGUF/ONNX mediante herramientas externas) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 896 (mean pooling) |
| Tokenizer | Qwen2.5 byte-level BPE, vocabulario de 151.936 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 357M |
| Tamano del repo | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de la familia Qwen2.5 con 494 millones de parametros totales (357 millones descontando la matriz de embeddings), tokenizer byte-level BPE de 151.936 entradas y codificacion posicional rotatoria (RoPE), lo que le permite sostener secuencias de hasta 32.768 tokens. Sobre esta base se aplica un pooling de media para obtener un unico vector de 896 dimensiones por secuencia, normalizado para que la similitud coseno sea directamente utilizable.

El entrenamiento consiste en un ajuste contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados de sentence-transformers/embedding-training-data, alrededor de 16,1 millones de pares. La model card no detalla hiperparametros, numero exacto de pasos, funcion de perdida concreta ni si hubo etapas adicionales de refinamiento; esos datos no estan disponibles. La innovacion principal del trabajo (paper arXiv 2611.41554) es metodologica: comparar arquitecturas encoder y decoder bajo condiciones identicas para aislar que factores hacen fuertes a los embeddings basados en decodificadores.

## Capacidades

- Generacion de embeddings de frases y parrafos en ingles con 896 dimensiones y pooling de media.
- Similitud semantica entre textos mediante distancia coseno.
- Recuperacion de informacion y busqueda semantica (retrieval) sobre corpus documentales.
- Soporte de secuencias largas de hasta 32.768 tokens, util para documentos extensos en una sola pasada.
- Extraccion de caracteristicas (feature-extraction) compatible con la API de transformers.
- Integracion con sentence-transformers y con text-embeddings-inference para servir endpoints.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales o articulos largos en fragmentos de hasta 32.768 tokens y recuperar los mas relevantes para una consulta en lenguaje natural, aprovechando la ventana extendida frente a encoders de 512 tokens.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de los fragmentos de una base de conocimiento y de las preguntas del usuario para alimentar un LLM generativo con el contexto recuperado.
- Deduplicacion y agrupamiento de contenido: calcular similitud coseno entre articulos, incidencias o tickets de soporte para detectar duplicados y agrupar por tematica.
- Clasificacion de texto por similitud: comparar embeddings de documentos con prototipos de cada categoria, util cuando no se dispone de un clasificador entrenado especificamente.
- Moderacion y filtrado de contenido: medir la cercania semantica de mensajes a patrones conocidos de abuso o spam.
- Recomendacion de contenidos: emparejar descripciones de productos, articulos o recursos con los intereses expresados por el usuario en texto libre.
- Deteccion de parafrasis y evaluacion de respuestas: comparar la similitud entre una respuesta generada y una referencia para metricas automaticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MTEB, BEIR ni otras evaluaciones numericas para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (494M parametros x 2 bytes) mas overhead de activaciones; en fp32 alrededor de 2 GB. Con lotes grandes y secuencias de 32.768 tokens las activaciones pueden elevar el consumo varios GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para uso en lotes pequenos; A100, H100 o L40S para indexacion masiva con lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, incluso con secuencias largas.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference para endpoints compatibles, transformers con extraccion de caracteristicas, y conversion a ONNX o GGUF mediante herramientas externas para despliegue en CPU.
- Latencia y throughput: no disponible; el autor no publica mediciones. El uso de flash-attention 2 (requerido segun la model card) reduce el consumo de memoria en secuencias largas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT (este) | Qwen2.5 | 494M | 32.768 | MIT | Entrenamiento desde cero en la etapa previa |
| Sentence-Qwen2.5-Bi-EN-0.5B-PT | Qwen2.5 | 494M | 32.768 | MIT | Misma receta, base Qwen2.5 preentrenado |
| Sentence-ModernBERT-EN-0.5B-PT | ModernBERT | 677M | no disponible | MIT | Encoder puro, 546M sin embeddings |
| Sentence-Mistral-Bi-EN-0.5B-PT | Mistral | 518M | no disponible | MIT | 469M sin embeddings |

Los cuatro modelos comparten la misma receta de entrenamiento contrastivo sobre aproximadamente 16,1 millones de pares, por lo que la comparativa es directamente valida en terminos de condiciones de entrenamiento. No hay datos de rendimiento publicados que permitan ordenar la calidad de los embeddings entre estas variantes.

## Limitaciones y advertencias

- Solo soporta ingles; su uso en otros idiomas producira embeddings de baja calidad.
- No es un modelo generativo: no puede responder preguntas ni mantener conversaciones por si mismo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos largos o dominios muy especializados.
- No se han publicado evaluaciones en MTEB ni BEIR, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas establecidas.
- El entrenamiento con supervision debil puede heredar sesgos presentes en sentence-transformers/embedding-training-data.
- Requiere `trust_remote_code=True` y versiones minimas de sentence-transformers (4.1.0), transformers (4.51.0), accelerate (1.6.0) y flash-attn (2.7.3), lo que puede complicar el despliegue en entornos restringidos.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene pocas descargas (94) y ningun like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT
- Modelo base (stage2): https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-Bi-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Paper arXiv 2611.41554: https://arxiv.org/abs/2611.41554
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Modelo hermano Qwen2.5 (base preentrenada): https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Modelo hermano Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT
- Modelo hermano Mistral: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Licencia MIT: https://opensource.org/license/mit/
