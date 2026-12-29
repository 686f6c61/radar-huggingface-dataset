# AGmind/strizh-kk-retriever

## Resumen

strizh-kk-retriever es un modelo de embeddings para recuperacion (retrieval) y generacion aumentada por recuperacion (RAG) orientado al kazajo, desarrollado por AGmind. Se obtiene por destilacion de conocimiento y poda a partir de intfloat/multilingual-e5-small: conserva unicamente los subokens necesarios para kazajo (en las dos ortografias: cirilica kazaja y transliteracion informal a letras rusas) y ruso, y seis de las doce capas del original. El resultado es un modelo BERT de 25,5 millones de parametros que produce un vector de 384 dimensiones por texto.

Su rasgo diferencial es que entiende kazajo escrito con letras rusas sin los caracteres propios (ә, ғ, қ, ң, ө, ұ, ү, һ, і), que es como mucha gente escribe en la practica. Segun la model card, pasa de 40,8 a 64,3 puntos en esa condicion frente a multilingual-e5-small, y procesa 189,7 pasajes por segundo en ocho hilos de CPU. Incluye una version GGUF para llama.cpp de 29 MB, pensada para ejecutar busqueda semantica en servidores sin GPU.

Es relevante por su enfoque: destilacion desde bge-m3 (568 M) a un estudiante de 25,5 M entrenado sobre 200.000 pares extraidos de Wikipedia en kazajo, con una receta reproducible y publicada. Esta bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) podado a partir de intfloat/multilingual-e5-small; 6 capas y vocabulario reducido a subokens de kazajo (ambas ortografias) y ruso |
| Parametros totales | 25,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (Q8_0 y F16 en AGmind/strizh-kk-retriever-GGUF); tamano del repo 0,1 GB |
| Idiomas soportados | kk, ru (ingles presente pero degradado respecto al modelo original) |
| Licencia | MIT |
| Formato de pesos | safetensors (sentence-transformers), GGUF (llama.cpp) |
| Dimension de embedding | 384 |
| Prefijos de entrenamiento | "query: " y "passage: " (con espacio) |
| Pipeline | sentence-similarity / feature-extraction, retrieval, RAG |

## Arquitectura y entrenamiento

El modelo parte de multilingual-e5-small y aplica dos recortes: poda del vocabulario (se conservan solo los subokens que kazajo y ruso necesitan, en kazajo con las dos grafias) y reduccion a 6 de las 12 capas. El estudiante se distila de BAAI/bge-m3, que actua como docente generando embeddings de referencia; el estudiante aprende a ordenar los pasajes de un lote con el mismo criterio que el docente. Entrenamiento de 6 epocas, 23 minutos en una RTX 5070 Ti de portatil.

Los datos son 200.000 pares (consulta, parrafo) extraidos automaticamente de Wikipedia en abierto en kazajo, sin anotacion manual. Con un 35 por ciento de probabilidad, la consulta se genera en la grafia informal rusa, de forma que el modelo aprende la variacion ortografica. No se emplea RLHF ni DPO; no hay datos proporcionados sobre curacion adicional del dataset.

## Capacidades

- Generacion de embeddings de frases y parrafos (un vector de 384 dimensiones por texto), normalizados para busqueda por similitud coseno.
- Recuperacion densa (dense retrieval) dentro de conjuntos de documentos propios, orientada a pipelines RAG.
- Comprension de consultas en kazajo escritas en cirilica estandar y en la grafia rusa sin caracteres propios.
- Recuperacion de consultas en ruso sobre pasajes en ruso (mas debil que el modelo base).
- Api `encode_query` y `encode_document` en sentence-transformers, que aplican automaticamente los prefijos de entrenamiento.
- Compatibilidad con text-embeddings-inference y endpoints compatibles; soporte de llama.cpp con modo embedding y servidor HTTP (`/v1/embeddings`).
- No dispone de tool calling, modo agente, vision, audio ni generacion de texto: es un modelo de representacion, no generativo.

## Casos de uso

- Busqueda semantica en servidores sin GPU: con 25,5 M de parametros y un GGUF de 29 MB, puede servir el endpoint `/v1/embeddings` mediante llama-server con pocos recursos de CPU.
- RAG sobre corpus en kazajo: indexar documentos en fragmentos de hasta 512 tokens, generar embeddings con `encode_document` y recuperar el contexto pertinente antes de pasarlo a un LLM generativo.
- Normalizacion de turnos en atencion al cliente: lidiar con avisos o consultas escritas sin caracteres kazajos, condicion que degrada a multilingual-e5-small de 65,6 a 40,8 puntos pero a este modelo solo a 64,3.
- Indexacion de Wikipedia y corpus enciclopedicos en kazajo: el modelo se ha entrenado con esa composicion, por lo que es el escenario mas alineado con la distribucion de entrenamiento.
- Sistemas de busqueda en aplicativos web y moviles: al caber en 0,1 GB de repositorio y no requerir GPU, resulta viable incluirlo en despliegues en contenedor con CPU.
- Duplicados y deteccion de contenido similar masiva: procesa 189,7 pasajes por segundo en ocho hilos de un Ryzen 9 9955HX, lo que permite calcular distancias coseno sobre lotes grandes sin infraestructura GPU.
- Dedicado a busqueda monolingue en kazajo, no para recuperacion cruzada; para consultas en ruso o ingles sobre corpus en kazajo la model card recomienda bge-m3.

## Benchmarks y rendimiento

Porcentaje de preguntas cuyo pasaje correcto aparece en primer lugar, sobre Belebele (900 preguntas, 488 pasajes, no usados en entrenamiento):

| Prueba | strizh-kk-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta kazaja, pasaje kazajo | 71,6 | 65,6 | 84,0 |
| Pregunta kazaja escrita solo con letras rusas | 64,3 | 40,8 | 66,4 |
| Pregunta kazaja en grafia mixta por cada usuario | 64,0 | 40,8 | 66,2 |
| Pregunta rusa, pasaje kazajo | 55,0 | 73,4 | 85,0 |
| Pregunta rusa, pasaje ruso | 70,1 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje ingles | 49,4 | 90,9 | 91,6 |
| Parametros (M) | 25,5 | 118 | 568 |
| Pasajes por segundo (8 hilos, Ryzen 9 9955HX) | 189,7 | 99,3 | 8,4 |

Los resultados provienen de la model card y de agmind-lab; no hay otros benchmarks proporcionados (no se informan MMLU, HumanEval ni GSM8K, ajenos a un modelo de embeddings).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 25,5 M de parametros y un GGUF Q8_0 de 29 MB, la inferencia es posible en CPU sin GPU. El repo completo ocupa 0,1 GB.
- GPU recomendadas: no se especifican; el modelo se ha entrenado en una RTX 5070 Ti de portatil y no se describe ningun requisito minimo de GPU.
- Cabe en cualquier GPU de consumo (incluso integrada) y puede ejecutarse enteramente en CPU.
- Opciones de despliegue: sentence-transformers, llama.cpp/llama-server (modo `--embedding`), text-embeddings-inference y endpoints compatibles con la API de embeddings.
- Rendimiento en CPU: 189,7 pasajes por segundo en 8 hilos de Ryzen 9 9955HX con el backend de sentence-transformers; la model card no da latencia ni throughput para GPU.
- En llama.cpp con el GGUF Q8_0, los vectores coinciden con los originales con un coseno de 0,9998.
- Longitud de contexto: 512 tokens. sentence-transformers trunca textos largos; llama.cpp los rechaza, por lo que hay que dividir los documentos en pasajes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento kazajo (Belebele, top-1) | Grafia rusa en kazajo | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| strizh-kk-retriever | 25,5 M | 512 tokens | MIT | 71,6 | 64,3 | Hugging Face (safetensors y GGUF) |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | MIT | 65,6 | 40,8 | Hugging Face |
| BAAI/bge-m3 | 568 M | 512 tokens (segun la card) | MIT | 84,0 | 66,4 | Hugging Face |

Notas de comparacion: bge-m3 es superior en kazajo limpio, en ruso, en ingles y en recuperacion cruzada rusa-kazaja (85,0 frente a 55,0), pero es 22 veces mas grande y procesa 8,4 pasajes por segundo frente a 189,7 del modelo de AGmind. multilingue-e5-small mantiene mejor ruso (87,1) e ingles (90,9), pero cae notablemente en kazajo en grafia rusa (40,8).

## Limitaciones y advertencias

- Se ha entrenado con datos enciclopedicos (Wikipedia): la model card advierte que no se han probado contratos, medicina ni catalogos de tienda y recomienda validar con 50 preguntas propias antes de adoptarlo.
- La imitacion de la grafia informal rusa se hizo por reglas; los mensajes reales mezclan idiomas y contienen erratas que este modelo no cubre.
- No hay evaluacion humana por hablantes nativos de kazajo: la calidad se ha valorado solo con el conjunto de test.
- Recuperacion cruzada rusa-kazaja e inglesa es debil; para busqueda multilingue la model card indica bge-m3.
- Ingles degradado respecto al modelo base (49,4 frente a 90,9 en la prueba inglesa).
- Contexto limitado a 512 tokens: hay que fragmentar los documentos; llama.cpp rechaza entradas largas y sentence-transformers las trunca.
- Licencia MIT, sin restricciones para uso comercial; los datos de entrenamiento (Wikipedia) estan bajo CC BY-SA, por lo que no afectan al modelo, solo a los textos.
- Riesgo de sesgo y alucinacion propio de modelos de embeddings: los vectores se aprenden de Wikipedia y no hay auditoria de sesgo publicada; no genera texto, por lo que no alucina contenido, pero puede recuperar pasajes irrelevantes con alta similitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGmind/strizh-kk-retriever
- Version GGUF: https://huggingface.co/AGmind/strizh-kk-retriever-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Docente (bge-m3): https://huggingface.co/BAAI/bge-m3
- Dataset de entrenamiento (Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluacion (Belebele): https://huggingface.co/datasets/facebook/belebele
- Web del autor: https://agmind.ai
- Informe sobre modelos de embedding en kazajo: https://agmind.ai/reports/kazakh-embedding-model/
- Informe en ruso: https://agmind.ai/ru/reports/kazakh-embedding-model/
- Experimentos y scripts: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Codigo de entrenamiento generico: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Informe del entrenamiento en cuatro idiomas: https://agmind.ai/reports/train-search-model-any-language/
- llama.cpp: https://github.com/ggml-org/llama.cpp
