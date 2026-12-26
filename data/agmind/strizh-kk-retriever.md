# AGmind/strizh-kk-retriever

## Resumen

strizh-kk-retriever es un modelo de embeddings de frases (sentence-similarity) desarrollado por AGmind, especializado en recuperacion de informacion y RAG para el idioma kazajo. Con 25,5 millones de parametros y vectores de 384 dimensiones, esta disenado para busqueda dentro de documentos propios en servidores sin GPU. Su rasgo diferencial es que entiende preguntas en kazajo escritas tanto con el alfabeto kazajo completo (ә ғ қ ң ө ұ ү һ і) como con letras rusas sin esos caracteres, un patron de escritura muy habitual en la practica.

El modelo es un finetune por destilacion de conocimiento de intfloat/multilingual-e5-small, usando BAAI/bge-m3 como profesor y la Wikipedia kazaja abierta (200.000 pares pregunta-parrafo) como datos de entrenamiento. La relevancia actual reside en que ofrece un rendimiento competitivo en kazajo real frente a esperar modelos mucho mayores como bge-m3, con una velocidad de procesamiento de 189,7 pasajes por segundo en CPU de ocho hilos, 22 veces menor tamano y un archivo GGUF de 29 MB para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, derivado de intfloat/multilingual-e5-small con vocabulario reducido y 6 de 12 capas) |
| Parametros totales | 25,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (29 MB, coseno 0,9998 frente al original) |
| Idiomas soportados | kk (kazajo), ru (ruso); ingles presente pero degradado |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Dimension del embedding | 384 |
| Prefijos requeridos | `query: ` y `passage: ` (anadidos por `encode_query` / `encode_document`) |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | sentence-transformers, llama.cpp, text-embeddings-inference |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small. Durante la adaptacion se conservaron unicamente los subconjuntos de tokens (word pieces) necesarios para kazajo (en sus dos grafias) y ruso, y solo seis de las doce capas del transformer original, lo que explica el tamano de 25,5 M de parametros frente a los 118 M del modelo base. La salida es un vector de 384 numeros por texto, normalizado para similitud coseno.

El entrenamiento combino tres elementos: datos abiertos de Wikipedia kazaja convertidos en 200.000 pares pregunta-parrafo sin etiquetado manual; destilacion de conocimiento por ordenacion (el estudiante aprende a ordenar los parrafos de un lote del mismo modo que el profesor BAAI/bge-m3); y un 35 % de probabilidad por pregunta de presentar la consulta con la grafia coloquial (letras rusas) para emular la escritura real. Se entrenaron 6 epocas en 23 minutos sobre una RTX 5070 Ti. El script de entrenamiento es generico y reutilizable para otros idiomas.

## Capacidades

- Generacion de embeddings de 384 dimensiones normalizados para similitud coseno.
- Recuperacion de informacion y RAG en kazajo, incluido texto con grafia rusa (sin ә ғ қ ң ө ұ ү һ і).
- Similitud de frases y busqueda semantica intra-documental.
- Manejo de prefijos especificos de tarea (`query: ` y `passage: `) para diferenciar consulta y documento.
- Soporte de `encode_query` y `encode_document` en sentence-transformers.
- Inferencia en CPU sin GPU (189,7 pasajes/s en 8 hilos de Ryzen 9 9955HX).
- Despliegue via llama.cpp con servidor compatible con la API `/v1/embeddings`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.

## Casos de uso

- Busqueda interna de documentacion: el modelo indexa parrafos de documentos empresariales y recupera pasajes relevantes ante consultas kazajas, incluido texto tecleado con letras rusas, gracias a los 512 tokens de contexto por fragmento.
- RAG sobre conocimiento enciclopedico kazajo: uso como recuperador en pipelines RAG que alimentan a un LLM con parrafos de Wikipedia u otros corpus kazajos.
- Atencion al cliente en kazajo: similitud coseno rapida para emparejar preguntas frecuentes de usuarios que escriben sin caracteres kazajos especiales con respuestas predefinidas.
- Servicio de busqueda en servidor sin GPU: despliegue via llama.cpp con 29 MB de GGUF para servir embeddings en CPU con 189,7 pasajes por segundo.
- Clasificacion y deduplicacion de textos kazajos: comparacion de embeddings de frases para agrupar documentos similares o duplicados.
- Indice vectorial para busqueda de contratos y catalogos (tras validar con preguntas propias): el modelo es ligero para alojar e indexar a gran escala en memoria de servidor.
- Pipelines multilingues kazajo-ruso con reserva: util como primer nivel de recuperacion rapido antes de pasar a un modelo mayor como bge-m3.

## Benchmarks y rendimiento

Proporcion de preguntas con el pasaje correcto en primera posicion (% ) sobre Belebele (900 preguntas, 488 pasajes, no usados en entrenamiento):

| Escenario | strizh-kk-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta kazaja, pasaje kazajo | 71,6 | 65,6 | 84,0 |
| Pregunta kazaja en letras rusas | 64,3 | 40,8 | 66,4 |
| Misma grafia variada por autor | 64,0 | 40,8 | 66,2 |
| Pregunta rusa, pasaje kazajo | 55,0 | 73,4 | 85,0 |
| Pregunta rusa, pasaje ruso | 70,1 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje ingles | 49,4 | 90,9 | 91,6 |
| Parametros (M) | 25,5 | 118 | 568 |
| Pasajes/segundo (8 hilos, Ryzen 9 9955HX) | 189,7 | 99,3 | 8,4 |

## Requisitos de hardware

- Inferencia en CPU con llama.cpp: funciona sin GPU, 189,7 pasajes por segundo en 8 hilos de Ryzen 9 9955HX.
- VRAM estimada: minima; con 25,5 M de parametros y 384 dimensiones cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 5070 Ti usada en el entrenamiento).
- Archivo GGUF Q8_0 de 29 MB para llama.cpp.
- Despliegue: sentence-transformers, llama.cpp (`llama-server --embedding`), text-embeddings-inference y endpoints compatibles.
- Comando de ejemplo: `llama-server -m strizh-kk-retriever.Q8_0.gguf --embedding -c 4096 -b 4096 -ub 4096 -np 8 --port 8080`.
- Latencia/throughput conocidos: 189,7 pasajes/s en CPU; llama.cpp rechaza textos mayores de 512 tokens, sentence-transformers los trunca, por lo que hay que trocear documentos.

## Comparativa con modelos similares

| Aspecto | strizh-kk-retriever | multilingual-e5-small | bge-m3 |
|---|---|---|---|
| Parametros | 25,5 M | 118 M | 568 M |
| Dimension embedding | 384 | 384 | 1024 |
| Contexto | 512 tokens | 512 tokens | 512 tokens |
| Kazajo limpio (Belebele) | 71,6 | 65,6 | 84,0 |
| Kazajo grafia rusa | 64,3 | 40,8 | 66,4 |
| Ruso (pregunta/pasaje) | 70,1 | 87,1 | 90,0 |
| Ingles (pregunta/pasaje) | 49,4 | 90,9 | 91,6 |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | Hugging Face (safetensors, GGUF) | Hugging Face | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con pares kazajos: preguntas en ruso o ingles sobre textos kazajos son su punto debil (55,0 y 49,4 en Belebele).
- Ingles muy degradado frente al modelo base (49,4 frente a 90,9).
- Entrenado sobre enciclopedias; contratos, medicina y catalogos comerciales no se han probado, por lo que se recomienda validar primero con cincuenta preguntas propias.
- La imitacion de la grafia rusa se hizo por reglas: mensajes reales mezclan idiomas y contienen erratas no cubiertas.
- Contexto limitado a 512 tokens; hay que trocear documentos. llama.cpp rechaza entradas mayores.
- Riesgo de alucinacion no aplica en el sentido generativo (es un modelo de embeddings), pero si puede haber falsos positivos en la recuperacion.
- Restricciones de licencia: MIT, uso comercial permitido; el corpus Wikipedia es CC BY-SA y el modelo base MIT.
- Los autores reconocen no dominar el kazajo suficiente para evaluar a ojo y se basan solo en las pruebas automaticas.

## Enlaces

- Hugging Face: https://huggingface.co/AGmind/strizh-kk-retriever
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor: https://huggingface.co/BAAI/bge-m3
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
- Belebele: https://huggingface.co/datasets/facebook/belebele
- Informe en ingles: https://agmind.ai/reports/kazakh-embedding-model/
- Informe en ruso: https://agmind.ai/ru/reports/kazakh-embedding-model/
- Repositorio de experimentos: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Codigo de entrenamiento generico: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Informe de entrenamiento multilingue: https://agmind.ai/reports/train-search-model-any-language/
- Sitio del autor: https://agmind.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
