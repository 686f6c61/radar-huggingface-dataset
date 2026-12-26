# AGmind/strizh-hy-retriever

## Resumen

strizh-hy-retriever es un modelo de embeddings entrenado por AGmind para recuperación de pasajes (retrieval) en armenio y ruso, con una peculiaridad importante: también entiende preguntas en armenio escritas con letras latinas (transliteración informal). Se construye mediante destilación de conocimiento a partir de intfloat/multilingual-e5-small (118 M parámetros) recortando su vocabulario a los tokens necesarios para armenio y ruso y conservando solo seis de sus doce capas, resultando en un modelo de 28,7 M parámetros.

El interés práctico inmediato es su tamaño: ocupa unos 100 MB en formato safetensors y 32 MB en GGUF Q8_0, por lo que puede ejecutarse en CPU de servidor sin GPU con un throughput alto (según la model card, 110,4 pasajes/segundo con 8 hilos de un Ryzen 9 9955HX). Esto lo convierte en una opción realista para búsqueda local y pipelines RAG en entornos con recursos limitados y documentos mayoritariamente en armenio.

El punto débil del modelo es la recuperación entre idiomas: se entrenó con pares armenio-armenio únicamente, y su rendimiento en inglés o en búsqueda ruso→armenio cae considerablemente frente a alternativas más grandes como BAAI/bge-m3. Para búsqueda multiidioma o multilingüe real, la propia model card recomienda bge-m3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder de 6 capas; destilado de multilingual-e5-small con vocabulario recortado y la mitad de capas) |
| Parametros totales | 28,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Dimensionalidad del embedding | 384 (normalizado) |
| Tipos de cuantizacion | GGUF Q8_0 (tamano 32 MB; similitud coseno 0.9998 frente al modelo original) |
| Idiomas soportados | armenio (hy) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (llama.cpp) |
| Libreria | sentence-transformers |
| Prefijos requeridos | `query: ` y `passage: ` |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small (BERT multilingue con 12 capas y 118 M de parametros). Durante el entrenamiento se recortó el vocabulario a los pieces necesarios para armenio (en ambas grafias: alfabeto armenio y transcripcion en letras latinas) y ruso, y se conservaron solo 6 de las 12 capas, reduciendo el tamaño a 28,7 M de parametros. El resultado es un encoder BERT de 6 capas con dimensionalidad de 384 por embedding.

El entrenamiento siguió un esquema de destilación: se tomaron 200.000 pares consulta-párrafo generados automaticamente a partir de la Wikipedia en armenio (dataset wikimedia/wikipedia), y BAAI/bge-m3 actuando como profesor reordenando los párrafos de cada lote. El estudiante aprendió el mismo orden con 6 epochs en 23 minutos sobre una RTX 5070 Ti. Adicionalmente, en cada consulta se aplicaba una probabilidad del 35 % de presentarla en la grafia informal que usan los hablantes reales (armenio transcrito con letras latinas), lo que refuerza el comportamiento con texto mal escrito o transcrito. Los scripts y experimentos están publicados en el repositorio github.com/botAGI/AGmind-ML.

## Capacidades

- Generacion de embeddings de 384 dimensiones (normalizados) para recuperacion y similitud de frases, orientado a pipelines de RAG y busqueda semantica.
- Manejo de armenio en alfabeto armenio y en transcripcion con letras latinas (sin necesidad de reglas de normalizacion previas).
- Manejo de ruso como segundo idioma, aunque con menor calidad que en el modelo original (ver benchmarks).
- Compatibilidad con `encode_query` y `encode_document` de sentence-transformers, que aplican automaticamente los prefijos de entrenamiento `query: ` y `passage: `.
- Exportacion a GGUF para llama.cpp; puede servirse como endpoint de embeddings HTTP (`/v1/embeddings`).
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con el protocolo de endpoints de Hugging Face.
- No soporta tool calling, agentes, visión ni modo de razonamiento: es un modelo puramente de embeddings.

## Casos de uso

- **Busqueda semantica en wikipedia o corpus enciclopedico armenio**: el modelo fue entrenado con pares extraidos de Wikipedia en armenio y obtiene 66,2 % de top-1 en Belebele (armenio-armenio), por lo que es adecuado para construir indices locales de articulos enciclopedicos y responder a consultas semantica sin busqueda exacta.
- **RAG sobre documentación en armenio en servidor sin GPU**: sus 32 MB en GGUF Q8_0 permiten servir el modelo en un endpoint llama.cpp (`--embedding -c 4096 -b 4096 -ub 4096 -np 8`) y atender 110,4 pasajes/segundo con 8 hilos de CPU, lo que lo hace viable para servicios de bajo coste.
- **Manejo de consultas de usuarios reales con transliteración**: una parte de los hablantes escribe armenio en letras latinas. El modelo (48,1 % top-1 con el mismo Belebele en latin) supera ampliamente a multilingual-e5-small (8,9 %) y bge-m3 (18,1 %) para esas consultas, por lo que reduce la necesidad de normalizar la entrada.
- **Buscador de soporte o base de conocimiento en armenio**: puede integrarse en un chatbot que antes de llamar a un LLM recupere pasajes relevantes de contratos, procedimientos o articulos. La model card advierte que no se ha probado en dominios como contratos o medicina, por lo que conviene validar con cincuenta consultas propias.
- **Indexación masiva de documentos para motores de busqueda**: el coste de embedding es muy bajo (6 capas, 28,7 M parámetros), lo que permite indexar grandes volumenes en CPU y recalcular indices sin GPU dedicada.
- **Pipeline de búsqueda dentro de una aplicación de escritorio o edge**: por su reducido tamaño y su exportación Q8_0 se puede empotrar en aplicaciones offline en armenio sin depender de APIs externas.
- **Clasificación por similitud de frases**: al devolver embeddings normalizados de 384 dimensiones puede usarse para tareas de agrupamiento, deduplicación o clasificación zero-shot a nivel de frase en armenio.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al porcentaje de preguntas con el pasaje correcto en primera posición (top-1) sobre Belebele (900 preguntas, 488 pasajes, no usados en entrenamiento) y ArmBench gold set (184 preguntas humanas, 5.055 pasajes). La comparación se hace con el modelo base multilingual-e5-small (118 M) y BAAI/bge-m3 (568 M).

| Tarea | strizh-hy-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta armenia, pasaje armenio (Belebele) | 66,2 | 53,7 | 81,0 |
| Misma pregunta escrita en letras latinas | 48,1 | 8,9 | 18,1 |
| Cada escritor a su modo | 50,8 | 8,3 | 16,4 |
| Pregunta rusa, pasaje armenio | 45,4 | 64,1 | 80,6 |
| Pregunta rusa, pasaje ruso | 73,8 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje ingles | 56,3 | 90,9 | 91,6 |
| ArmBench gold set | 32,1 | 26,1 | 55,4 |
| ArmBench en letras latinas | 22,3 | 2,7 | 6,0 |
| Parametros (M) | 28,7 | 118 | 568 |
| Pasajes/segundo (8 hilos Ryzen 9 9955HX) | 110,4 | 68,7 | 6,5 |

La model card tambien menciona que si se aplica la regla de normalizacion de github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py antes de la busqueda, bge-m3 obtiene 61,9 % frente al 50,8 % de strizh-hy-retriever sin regla, es decir, bge-m3 con normalizacion sigue siendo superior cuando hay mezcla de grafias.

## Requisitos de hardware

- **VRAM**: no requiere GPU. En safetensors el repo ocupa 0,1 GB (modelo de 28,7 M de parametros). En inferencia en CPU el consumo de RAM ronda las decenas de MB para el modelo y las decenas de KB por embedding almacenado en el indice (384 dimensiones).
- **GPU recomendadas**: cualquier GPU consumer puede ejecutarlo; no se requiere A100 ni H100. La model card indica que el entrenamiento completo del estudiante cupo en una RTX 5070 Ti en 23 minutos.
- **Cabe en GPU consumer**: sí, en cualquier GPU con al menos unos cientos de MB de VRAM libre (por ejemplo RTX 3060, RTX 4060, RTX 4090). En la practica se usa principalmente en CPU.
- **Opciones de despliegue**: sentence-transformers (Python), llama.cpp / llama-server (`--embedding`), Text Embeddings Inference (te) y endpoints de Hugging Face (tag `endpoints_compatible`).
- **Latencia y throughput estimados**: 110,4 pasajes/segundo con 8 hilos de Ryzen 9 9955HX en CPU; se desconoce la latencia por peticion individual, aunque al ser un modelo de 6 capas y 384 dimensiones debe ser del orden de milisegundos.
- **Cuantizacion**: GGUF Q8_0 de 32 MB con similitud coseno 0.9998 frente a los pesos originales. El script de llama-server en la model card refiere `-c 4096 -b 4096 -ub 4096 -np 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Armenian-armenian top-1 | Latin-script top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| strizh-hy-retriever | 28,7 M | 512 | 66,2 | 48,1 | MIT | Hugging Face (safetensors, GGUF) |
| intfloat/multilingual-e5-small | 118 M | 512 | 53,7 | 8,9 | MIT | Hugging Face |
| BAAI/bge-m3 | 568 M | 8.192 | 81,0 | 18,1 | MIT | Hugging Face |

Resumen de la comparativa: strizh-hy-retriever gana en consultas con grafia latina y en coste/throughput (20 veces mas pequeño y 17 veces mas rapido que bge-m3 en el test de Ryzen 9 9955HX), pero bge-m3 es mejor en armenio limpio (81,0 frente a 66,2), en recuperacion multilingue (pregunta rusa o inglesa frente a pasaje armenio) y en ArmBench (55,4 frente a 32,1). Si la GPU no es un limite, bge-m3 es la opcion recomendada por el propio autor. La model card no menciona otras alternativas especificas para armenio.

## Limitaciones y advertencias

- **Entrenado solo con pares armenio-armenio**: la recuperacion entre idiomas (ruso o ingles contra pasajes armenios) da resultados claramente inferiores a multilingual-e5-small y bge-m3 (por ejemplo 45,4 frente a 64,1 y 80,6 en ruso→armenio).
- **Ingles degradado frente al modelo base**: 56,3 frente a 90,9 en ingles-ingles. No es un modelo para uso general en ingles ni como sustituto de multilingual-e5-small.
- **Dominio limitado a enciclopedico**: los datos de entrenamiento provienen de Wikipedia en armenio. La model card advierte explicitamente que no se ha probado en contratos, medicina ni catalogos comerciales, y recomienda validar con cincuenta consultas propias antes de produccion.
- **Transliteracion modelada por reglas**: el manejo de letras latinas se simulo con reglas, no con mensajes reales; los mensajes reales mezclan idiomas y contienen erratas que el modelo puede no resolver correctamente.
- **Contexto limitado a 512 tokens**: sentence-transformers corta el texto y llama.cpp rechaza entradas mas largas. Es necesario dividir los documentos en pasajes.
- **Prefijos obligatorios**: si se usa la API directamente hay que anteponer `query: ` y `passage: ` con el espacio incluido; sin ellos los resultados empeoran.
- **Riesgo de alucinacion**: como modelo de embeddings no genera texto, pero su retrieval no es infalible (ArmBench top-1 32,1, es decir, casi dos de cada tres preguntas no tienen el pasaje correcto en primer lugar) y puede degradar un sistema RAG si se presenta el resultado sin verificacion.
- **Idiomas soportados solo hy y ru**: no es multilingue en sentido amplio.
- **Licencia MIT**: no impone restricciones comerciales, pero la model card recuerda que el modelo se apoya en multilingual-e5-small (MIT), bge-m3 (MIT) como profesor y Wikipedia (CC BY-SA) como textos, cuyos terminos podrian repercutir en la distribucion de datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGmind/strizh-hy-retriever
- Página del autor: https://agmind.ai
- Informe de evaluacion (RU): https://agmind.ai/ru/reports/armenian-embedding-model/
- Informe de evaluacion (EN): https://agmind.ai/reports/armenian-embedding-model/
- Informe sobre entrenamiento multiidioma: https://agmind.ai/reports/train-search-model-any-language/
- Repositorio de experimentos: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Codigo de entrenamiento: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Regla de normalizacion de texto latino: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/BAAI/bge-m3
- Dataset utilizado: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluacion: https://huggingface.co/datasets/facebook/belebele
- llama.cpp: https://github.com/ggml-org/llama.cpp
