# AGmind/strizh-ka-retriever

## Resumen

strizh-ka-retriever es un modelo de embeddings de frases desarrollado por AGmind, especializado en recuperación de información (retrieval) para georgiano, con soporte adicional para ruso. Se obtiene por destilación de conocimiento a partir de BAAI/bge-m3 como profesor y poda del modelo base intfloat/multilingual-e5-small, conservando solo los subconjuntos de vocabulario y seis de las doce capas necesarias para georgiano (en sus dos grafías) y ruso. El resultado es un modelo de 28,9 millones de parámetros que produce un vector de 384 dimensiones por texto.

Su rasgo diferencial es que entiende consultas en georgiano escritas con letras latinas (transliteración informal), un caso muy frecuente en la práctica real de los usuarios georgianos. Está pensado para búsqueda dentro de documentos propios en servidores sin GPU: procesa 162,9 pasajes por segundo con ocho hilos de CPU (Ryzen 9 9955HX), frente a 7,2 de bge-m3. La ventana de contexto es de 512 tokens. Se distribuye en formato safetensors para sentence-transformers y en GGUF cuantizado para llama.cpp, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), podado de intfloat/multilingual-e5-small (6 de 12 capas) |
| Parametros totales | 28,9 M (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (fichero de 33 MB; otras cuantizaciones no disponibles) |
| Idiomas soportados | Georgiano (alfabeto georgiano y transcripción en latín) y ruso; inglés de forma residual |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small (118 M de parámetros) y aplica una poda estructurada: se conservan tres de las doce capas y solo los subconjuntos de vocabulario por piezas de palabra necesarios para georgiano (en alfabeto georgiano y en transliteración latina) y ruso. Sobre esa base se realiza destilación de conocimiento tomando BAAI/bge-m3 como profesor, que puntúa cada texto una sola vez. El estudiante aprende a ordenar los párrafos de un lote de la misma forma que el profesor, durante 6 épocas, en 23 minutos de entrenamiento con una RTX 5070 Ti de portátil.

Los datos de entrenamiento son 200.000 pares consulta-párrafo extraídos automáticamente de la Wikipedia abierta en georgiano (dataset wikimedia/wikipedia), sin anotación humana. A cada consulta se le aplica una probabilidad del 35 % de convertirse a la transcripción en letras latinas que usan los usuarios, imitada mediante reglas. El modelo consume etiquetas de prefijo `query: ` y `passage: ` (con espacio), que las funciones `encode_query` y `encode_document` de sentence-transformers añaden automáticamente.

## Capacidades

- Generación de embeddings de frases para búsqueda y recuperación (retrieval) dentro de corpus propios.
- Emparejamiento semántico consulta-pasaje con vectores de 384 dimensiones, normalizables para similitud coseno.
- Comprensión de consultas en georgiano tanto en alfabeto georgiano como en transliteración con letras latinas.
- Soporte de consultas y pasajes en ruso.
- Integración con pipelines RAG y búsqueda por similitud en base a embeddings.
- Inferencia en CPU con llama.cpp (opción de servidor de embeddings compatible con la API `/v1/embeddings`) y con sentence-transformers.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión.

## Casos de uso

- Búsqueda interna de documentación en georgiano: indexación de manuales o normativas con `encode_document` y recuperación de párrafos relevantes ante consultas escritas por usuarios georgianos, incluidos los que transcriben con letras latinas, gracias a su tolerancia a ambas grafías.
- RAG sobre corpus propios en servidores sin GPU: el modelo procesa unos 163 pasajes por segundo en CPU, lo que permite indexar y consultar corpus medianos sin tarjeta gráfica.
- Atención al usuario en sitios web georgianos: recuperación de respuestas frecuentes o fragmentos de ayuda a partir de mensajes de usuarios que mezclan alfabetos o escriben en transliteración.
- Búsqueda bilingüe ruso-georgiano en secciones concretas: emparejamiento de consultas en ruso con pasajes en georgiano (con precisión moderada, 50,1 %, según la model card) para catálogos o artículos con ambos idiomas.
- Construcción de bases vectoriales ligeras: el peso en memoria (28,9 M de parámetros, GGUF de 33 MB) hace viable desplegar el modelo en contenedores pequeños o dispositivos con recursos limitados.
- Prototipado de motores de búsqueda con llama-server: un único fichero GGUF sirve un endpoint `/v1/embeddings` escuchando en local, útil para pruebas de integración antes de escalar a otros modelos.
- Investigación sobre destilación y poda multilingüe: el repositorio de código y los experimentos publicados permiten reproducir el entrenamiento y adaptarlo a otros idiomas.

## Benchmarks y rendimiento

Métrica: porcentaje de preguntas con el pasaje correcto en primera posición (Recall@1) sobre el dataset Belebele (900 preguntas, 488 pasajes, no usado en entrenamiento).

| Escenario | strizh-ka-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta georgiana, pasaje georgiano | 68,4 | 56,4 | 85,6 |
| Misma pregunta escrita en letras latinas | 54,6 | 12,8 | 23,9 |
| Pregunta en estilo mixto (cada escritor a su manera) | 54,8 | 12,4 | 24,1 |
| Pregunta rusa, pasaje georgiano | 50,1 | 63,2 | 83,7 |
| Pregunta rusa, pasaje ruso | 72,8 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje inglés | 58,2 | 90,9 | 91,6 |
| Parámetros (M) | 28,9 | 118 | 568 |
| Pasajes por segundo (8 hilos, Ryzen 9 9955HX) | 162,9 | 84,2 | 7,2 |

Además, según la model card, la regla de conversión de latín a georgiano combinada con bge-m3 obtiene 70,8 % en el caso de escritura mixta, frente a 54,8 % de este modelo sin la regla.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo en safetensors ocupa aproximadamente 0,1 GB (tamaño del repo) y el GGUF Q8_0 pesa 33 MB, por lo que cabe en memoria de CPU sin problema.
- GPU recomendadas: no aplican para su uso previsto; cualquier GPU con pocos GB de VRAM es suficiente si se desea acelerar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con más de 1 GB de VRAM, aunque su orientación es CPU.
- Opciones de despliegue: sentence-transformers, llama.cpp / llama-server (`--embedding`), Text Embeddings Inference (tag presente) y endpoints compatibles.
- Latencia y throughput: 162,9 pasajes por segundo con 8 hilos de CPU Ryzen 9 9955HX; latencia individual no disponible.
- Precisión numérica: GGUF Q8_0 con coseno de 0,9998 frente a los vectores originales; otras precisiones no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Contexto | Georgiano (normal) | Georgiano transliterado | Licencia |
|---|---:|---|---:|---:|---|
| strizh-ka-retriever | 28,9 | 512 tokens | 68,4 | 54,6 | MIT |
| intfloat/multilingual-e5-small | 118 | 512 tokens | 56,4 | 12,8 | MIT |
| BAAI/bge-m3 | 568 | no disponible en la información | 85,6 | 23,9 | MIT |
| georgian-e5-small-lite | 58 | no disponible en la información | Superior en georgiano limpio según la model card (sin cifra) | no disponible | MIT |

La model card reconoce explícitamente que bge-m3 es superior en georgiano limpio y que georgian-e5-small-lite también lo es si los usuarios escriben en alfabeto georgiano. strizh-ka-retriever gana en velocidad en CPU y en el escenario de transcripción latina.

## Limitaciones y advertencias

- Entrenado únicamente sobre enciclopedia (Wikipedia); no ha sido probado con contratos, textos médicos ni catálogos de tienda. Se recomienda validar con cincuenta preguntas propias antes de desplegarlo.
- La imitación de la forma real de escribir de los usuarios se hizo mediante reglas; los mensajes reales mezclan idiomas y contienen erratas que el modelo no ha visto en entrenamiento.
- Debilidad en consultas en ruso o inglés sobre textos en georgiano: solo aprendió de pares georgianos; para búsqueda entre idiomas conviene bge-m3.
- Rendimiento en inglés notablemente inferior al del modelo original (58,2 % frente a 90,9 %).
- Ventana de contexto de 512 tokens: sentence-transformers recorta los textos más largos y llama.cpp los rechaza, por lo que hay que dividir los documentos en pasajes.
- Requiere escribir manualmente los prefijos `query: ` y `passage: ` fuera de sentence-transformers, con el espacio incluido.
- El propio autor señala que no evalúa el georgiano por inspección visual y confía únicamente en los tests.
- Licencia MIT: permite uso comercial y modificación, manteniendo el aviso de copyright.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGmind/strizh-ka-retriever
- Sitio del autor (informe en inglés): https://agmind.ai/reports/georgian-embedding-model/
- Sitio del autor (informe en ruso): https://agmind.ai/ru/reports/georgian-embedding-model/
- Experimento de entrenamiento multilingüe: https://agmind.ai/reports/train-search-model-any-language/
- Código de entrenamiento: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Regla de conversión latín-georgiano: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py
- Resultados y scripts de evaluación: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/BAAI/bge-m3
- Alternativa en georgiano: https://huggingface.co/nkatsitadze/georgian-e5-small-lite
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación: https://huggingface.co/datasets/facebook/belebele
- llama.cpp: https://github.com/ggml-org/llama.cpp
