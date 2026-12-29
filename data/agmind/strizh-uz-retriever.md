# AGmind/strizh-uz-retriever

## Resumen
strizh-uz-retriever es un modelo de embeddings pequeno (32,0 M de parametros) especializado en recuperacion de pasajes en uzbeko, desarrollado por AGmind y publicado el 26 de diciembre de 2026. Se deriva por fine-tuning de intfloat/multilingual-e5-small y genera un vector normalizado de 384 dimensiones por texto, pensado para busqueda semantica y RAG sobre documentos propios.

Su rasgo diferencial es que maneja tanto el uzbeko escrito en alfabeto latino como el escrito en cirilico, un escenario frecuente en Uzbistan donde conviven ambas ortografias. El modelo se entreno por destilacion de conocimiento de BAAI/bge-m3, manteniendo solo seis de las doce capas y los tokenizadores relevantes para uzbeko y ruso, lo que reduce el coste de inferencia en CPU.

Es relevante ahora porque ofrece una alternativa ligera y con licencia MIT para busqueda en uzbeko en entornos sin GPU: segun las mediciones del autor, procesa 166,7 pasajes por segundo en ocho hilos de un Ryzen 9 9955HX, frente a 86,1 de multilingual-e5-small y 7,3 de bge-m3, con 76,2 % de precision Top-1 en Belebele en uzbeko latino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT, 6 capas, 384 dimensiones de embedding (extraido de multilingual-e5-small) |
| Parametros totales | 32,0 M (segun el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens de entrada maxima (los textos mas largos se dividen en pasajes) |
| Tipos de cuantizacion | GGUF Q8_0 y F16 (publicados); cuantizaciones safetensors segun sentence-transformers |
| Idiomas soportados | uz (latino y cirilico), ru; ingles y cruces entre idiomas con rendimiento inferior |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es una version reducida de intfloat/multilingual-e5-small: conserva solo los tokenizadores necesarios para uzbeko (ambos alfabetos) y ruso, y seis de las doce capas originales, resultando en 32,0 M de parametros y vectores densos de 384 dimensiones. Se usa con prefijos `query: ` y `passage: ` (gestionados por `encode_query` y `encode_document` en sentence-transformers).

El entrenamiento consistio en destilacion de conocimiento desde BAAI/bge-m3 como profesor. Los datos son pares pregunta-parrafo generados a partir de Wikipedia en uzbeko (200.000 pares, sin anotacion manual). El estudiante aprendio a ordenar los parrafos de cada lote como el profesor, durante 6 epocas y 24 minutos en una RTX 5070 Ti de portatil. El 35 % de las preguntas se generaron en la ortografia habitual de los usuarios (cirilico o latin sin apostrofos) y algunos pasajes tambien se presentaron en cirilico, para robustecer el modelo frente a variaciones tipograficas.

## Capacidades
- Generacion de embeddings de 384 dimensiones para textos en uzbeko (latino y cirilico) y ruso, normalizables para similitud coseno.
- Recuperacion de pasajes y busqueda semantica (sentence-similarity) con prefijos de query y passage.
- Uso dentro de pipelines RAG sobre documentos propios.
- Manejo de uzbeko escrito en cirilico y en latin sin apostrofos, imitado mediante reglas de conversion.
- Compatible con llama.cpp (embedding), sentence-transformers y text-embeddings-inference / endpoints compatibles.
- Multilingue limitado: ruso y algunos cruces; no disenado para ingles ni para busqueda entre idiomas.

## Casos de uso
- Busqueda en un corpus de documentos oficiales en uzbeko latino y cirilico: indexar pasajes de hasta 512 tokens y consultar con cualquiera de las dos ortografias, sin necesidad de GPU.
- RAG en atencion al ciudadano: el modelo recupera el parrafo relevante de una base documental y sirve de contexto a un LLM generativo, manteniendo baja latencia en CPU.
- Motores de busqueda interna para empresas uzbekas sin infraestructura GPU: con 166,7 pasajes/s en 8 hilos de CPU, permite indexar decenas de miles de fragmentos en minutos.
- Normalizacion de consultas en cirilico: convertir preguntas escritas en cirilico a latin con la regla ligera del autor y usar el modelo, alcanzando un 75,9 % de acierto Top-1 en Belebele.
- Despliegue en edge o servidores modestos mediante GGUF con llama.cpp: el archivo Q8_0 de 36 MB produce vectores con similitud coseno de 0,9998 frente al original safetensors.
- Sistemas de duplicados y clustering de documentos en uzbeko: las representaciones normalizadas permiten agrupar parrafos semanticamente cercanos.
- Filtro de primera fase en un pipeline de recuperacion multilingue: sirve como recuperador rapido para uzbeko antes de un reranker mas costoso.

## Benchmarks y rendimiento
Resultados publicados por el autor (proporcion de preguntas con el pasaje correcto en primer lugar, %; Belebele: 900 preguntas, 488 pasajes, no usados en entrenamiento):

| Prueba | strizh-uz-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta uzbeka, pasaje uzbeko | 76,2 | 58,7 | 84,8 |
| Misma pregunta en cirilico | 67,0 | 20,6 | 70,6 |
| Pregunta latina, pasaje cirilico | 67,7 | 37,0 | 75,6 |
| Pregunta cirilica, pasaje cirilico | 68,7 | 27,2 | 76,7 |
| Pregunta rusa, pasaje uzbeko | 46,2 | 65,8 | 80,6 |
| Pregunta rusa, pasaje ruso | 66,8 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje ingles | 63,4 | 90,9 | 91,6 |
| Parametros (M) | 32,0 | 118 | 568 |
| Pasajes por segundo (8 hilos Ryzen 9 9955HX) | 166,7 | 86,1 | 7,3 |

El autor tambien reporta un 75,9 % de acierto Top-1 cuando la pregunta en cirilico se convierte a latin con su regla (frente a 84,9 % de bge-m3). No se publican datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales: el modelo es de embeddings, no de generacion.

## Requisitos de hardware
- VRAM estimada: inferior a 0,2 GB en fp32 para los pesos (32 M de parametros); practicamente nula en CPU.
- GPUs recomendadas: no requiere GPU; funciona en CPU multihilo. En GPU puede ejecutarse en cualquier modelo consumer (RTX 3060, RTX 4090, RTX 5070 Ti) sin restricciones de VRAM. El entrenamiento del autor se realizo en una RTX 5070 Ti de portatil.
- Cabe en cualquier GPU consumer y en CPU ordinaria; es adecuado para entornos sin acelerador.
- Opciones de despliegue: sentence-transformers, llama.cpp (binario `llama-server` con `--embedding`, archivo Q8_0 de 36 MB), text-embeddings-inference y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: 166,7 pasajes/s con 8 hilos de Ryzen 9 9955HX; en llama.cpp con Q8_0 los vectores coinciden con el modelo original (coseno 0,9998).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uzbeko latino Top-1 | Uzbeko cirilico Top-1 | Ruso Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| AGmind/strizh-uz-retriever | 32,0 M | 512 tokens | 76,2 | 68,7 | 66,8 | MIT | Hugging Face, GGUF |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | 58,7 | 27,2 | 87,1 | MIT | Hugging Face |
| BAAI/bge-m3 | 568 M | no disponible en la informacion | 84,8 | 76,7 | 90,0 | MIT | Hugging Face |
| rustam1221/topqir-uzbek-embedding | 71 M | no disponible en la informacion | mejor en ambos alfabetos segun el autor | mejor en ambos alfabetos segun el autor | no disponible | solo pruebas gratuitas segun el autor | Hugging Face |

## Limitaciones y advertencias
- Se entreno solo con texto enciclopedico de Wikipedia en uzbeko; no se probaron contratos, medicina ni catalogos comerciales, por lo que conviene validar con cincuenta preguntas propias antes de produccion.
- La imitacion de la ortografia habitual se hizo mediante reglas; los mensajes reales mezclan idiomas y contienen erratas que el modelo no ha visto.
- Debil en consultas en ruso o ingles sobre textos en uzbeko (46,2 % en el cruce ruso-uzbeko): para busqueda entre idiomas el autor recomienda bge-m3.
- El rendimiento en ingles es inferior al del modelo base (63,4 % frente a 90,9 %).
- Contexto limitado a 512 tokens: los documentos largos deben dividirse en pasajes; llama.cpp rechaza entradas mas largas en lugar de truncarlas.
- Los autores admiten no dominar el uzbeko y confiar solo en las pruebas automatizadas, sin revision humana cualitativa.
- Licencia MIT, uso comercial permitido; los textos de Wikipedia usados en entrenamiento son CC BY-SA.
- El recuento de parametros no ha sido verificado externamente.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/AGmind/strizh-uz-retriever
- Repositorio GGUF: https://huggingface.co/AGmind/strizh-uz-retriever-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor de destilacion: https://huggingface.co/BAAI/bge-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Benchmark Belebele: https://huggingface.co/datasets/facebook/belebele
- Informe en ingles: https://agmind.ai/reports/uzbek-embedding-model/
- Informe en ruso: https://agmind.ai/ru/reports/uzbek-embedding-model/
- Script y regla de conversion cirilico-latin: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py
- Codigo de entrenamiento multilenguaje: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Resultados en cuatro idiomas: https://agmind.ai/reports/train-search-model-any-language/
- Experimentos y scripts: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Llama.cpp: https://github.com/ggml-org/llama.cpp
- Alternativa topqir-uzbek-embedding: https://huggingface.co/rustam1221/topqir-uzbek-embedding
