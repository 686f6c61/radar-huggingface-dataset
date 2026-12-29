# AGmind/strizh-hy-retriever

## Resumen

Strizh-hy-retriever es un modelo de embeddings para recuperación de información (retrieval) especializado en armenio, desarrollado por AGmind. Genera un vector de 384 dimensiones por texto y está pensado para búsqueda semántica dentro de colecciones documentales propias en entornos sin GPU, con un tamaño de 28,7 millones de parámetros y una ventana de 512 tokens.

El modelo parte de intfloat/multilingual-e5-small, al que se le recortaron el vocabulario y la profundidad, y se destila a partir de bge-m3 usando 200.000 pares consulta-párrafo extraídos de Wikipedia en armenio. Su rasgo diferencial es que también entiende armenio escrito con letras latinas, un fenómeno habitual en la práctica real de usuarios armenios, donde los modelos multilingües genéricos caen drásticamente.

Es relevante ahora porque cubre un hueco poco servido: pipelines RAG en armenio sobre hardware modesto. Frente a bge-m3 (568 M de parámetros) es unas 20 veces menor y procesa más pasajes por segundo en CPU, a costa de un rendimiento inferior en texto armenio limpio y en consultas cruzadas entre idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (12 capas en el modelo base; 6 capas conservadas en el finetune) |
| Parametros totales | 28,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF Q8_0 y F16 (pagina GGUF separada); safetensors en precision original |
| Idiomas soportados | armenio (hy) y ruso (ru); ingles soportado de forma residual pero degradado |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (llama.cpp) |
| Dimension del embedding | 384 |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction / sentence-similarity |
| Tamano del repo | 0,1 GB |
| Modelo base | intfloat/multilingual-e5-small (MIT) |
| Profesor de destilacion | BAAI/bge-m3 (MIT) |
| Dataset de entrenamiento | wikimedia/wikipedia (CC BY-SA) |
| Descargas | 228 |
| Fecha de creacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT derivado de multilingual-e5-small. Del modelo base se conservaron unicamente las piezas de vocabulario necesarias para armenio (en sus dos grafias: alfabeto armenio y transliteracion latina) y ruso, y se redujo la profundidad de 12 a 6 capas, lo que explica el recorte hasta 28,7 M de parámetros.

El entrenamiento siguió un esquema de destilacion de conocimiento: se construyeron 200.000 pares consulta-párrafo a partir de Wikipedia abierta en armenio sin anotacion humana; bge-m3 genero los embeddings de referencia de cada texto y el estudiante aprendio a ordenar los párrafos de un lote igual que el profesor. El entrenamiento duro 6 epocas, 23 minutos en una RTX 5070 Ti. Durante el entrenamiento, cada consulta tenia un 35% de probabilidad de presentarse con la ortografia que usan realmente los hablantes (armenio en letras latinas). El pipeline usa prefijos obligatorios `query: ` y `passage: `, gestionados automaticamente por `encode_query` y `encode_document` en sentence-transformers. El script de entrenamiento es generico y no esta atado a un idioma concreto.

## Capacidades

- Generacion de embeddings de 384 dimensiones para similitud semantica y recuperacion de pasajes.
- Codificacion de consultas y documentos con prefijos especificos (`query: ` y `passage: `).
- Comprension de armenio en alfabeto armenio y en transliteracion latina (armenio escrito con teclado latino).
- Soporte de ruso como idioma secundario.
- Uso en pipelines RAG, busqueda semantica y sentence-similarity.
- Compatible con llama.cpp mediante GGUF y con text-embeddings-inference / endpoints compatibles con la API de OpenAI (`/v1/embeddings`).
- Vectores del GGUF Q8_0 coinciden con el original con una similitud coseno de 0,9998.
- No soporta tool calling, agentes, generacion de texto, vision ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda dentro de una base documental en armenio en servidor sin GPU: el modelo procesa 110,4 pasajes por segundo en 8 hilos de un Ryzen 9 9955HX, suficiente para indexacion incremental y consultas en tiempo real sobre corpus de tamaño medio.
- RAG sobre documentacion interna en armenio: con 384 dimensiones por vector y 512 tokens de contexto por fragmento, se pueden mantener decenas de miles de fragmentos en memoria y recuperar los pasajes relevantes para alimentar un LLM generador.
- Atencion al usuario en armenio con consultas escritas en teclado latino: el modelo puntua 48,1% frente al 8,9% de multilingual-e5-small en consultas en latin, lo que lo hace adecuado para buscadores donde los usuarios teclean armenio con caracteres latinos.
- Busqueda en centros de documentacion bilingües armenio-ruso: aunque la consulta en ruso sobre pasajes armenios es su punto debil (45,4%), la consulta rusa sobre pasajes rusos alcanza 73,8%, util para secciones diferenciadas por idioma.
- Despliegue en dispositivos o contenedores ligeros via llama.cpp: un unico fichero GGUF Q8_0 de 32 MB con `llama-server --embedding` permite servir embeddings en 8080 sin dependencias de Python ni GPU.
- Filtrado y deduplicacion semantica de corpus armenios: la generacion de vectores normalizados permite agrupar y detectar duplicados en bases de noticias o articulos antes de indexarlos.
- Prototipado rapido de buscadores academicos en armenio: 23 minutos de entrenamiento de referencia y un modelo de 28,7 M permiten iterar sobre dominios especificos (por ejemplo, catalogos bibliograficos) con hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor: porcentaje de preguntas con el pasaje correcto en primera posicion, sobre Belebele (900 preguntas, 488 pasajes, no usado en entrenamiento) y ArmBench gold set (184 preguntas humanas, 5.055 pasajes).

| Metrica | strizh-hy-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta armenia, pasaje armenio | 66,2 | 53,7 | 81,0 |
| Misma pregunta en letras latinas | 48,1 | 8,9 | 18,1 |
| Misma, cada escritor a su manera | 50,8 | 8,3 | 16,4 |
| Pregunta rusa, pasaje armenio | 45,4 | 64,1 | 80,6 |
| Pregunta rusa, pasaje ruso | 73,8 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje ingles | 56,3 | 90,9 | 91,6 |
| ArmBench gold set | 32,1 | 26,1 | 55,4 |
| Mismas preguntas en letras latinas | 22,3 | 2,7 | 6,0 |
| Parametros (M) | 28,7 | 118 | 568 |
| Pasajes por segundo (8 hilos Ryzen 9 9955HX) | 110,4 | 68,7 | 6,5 |

Con la regla externa de conversion de letras latinas aplicada antes de la busqueda, bge-m3 obtiene 61,9% frente al 50,8% de este modelo sin regla en el escenario de escritura heterogenea.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 28,7 M de parametros. En precision original ocupa menos de 150 MB en memoria, y el GGUF Q8_0 ocupa 32 MB; cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU. En GPU, cualquier tarjeta con al menos 1 GB de memoria es suficiente; una RTX 4090 o superior solo aporta ventaja en latencia de lotes muy grandes.
- Cabe en cualquier GPU de consumo (incluso integradas) por su tamano reducido.
- Opciones de despliegue: sentence-transformers, llama.cpp (`llama-server --embedding -c 4096 -b 4096 -ub 4096 -np 8`), text-embeddings-inference y endpoints compatibles con la API de OpenAI.
- Throughput medido: 110,4 pasajes por segundo en 8 hilos de un Ryzen 9 9955HX, frente a 68,7 de multilingual-e5-small y 6,5 de bge-m3 en el mismo procesador.
- Latencia por lotes no disponible en la informacion proporcionada.
- En llama.cpp, textos de mas de 512 tokens se rechazan; en sentence-transformers se truncan. Hay que trocear documentos en fragmentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Armenio (Belebele) | Armenio en latin | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| strizh-hy-retriever | 28,7 M | 512 | 66,2% | 48,1% | MIT | HF, GGUF, llama.cpp |
| multilingual-e5-small | 118 M | 512 | 53,7% | 8,9% | MIT | HF |
| bge-m3 | 568 M | no disponible | 81,0% | 18,1% | MIT | HF |
| bge-m3 + regla de transliteracion | 568 M | no disponible | 81,0% | 61,9% (escritura heterogenea) | MIT | HF + script externo |

La eleccion depende del escenario: bge-m3 lidera en armenio limpio y en consultas cruzadas entre idiomas; strizh-hy-retriever gana en coste computacional, velocidad en CPU y consultas escritas en letras latinas.

## Limitaciones y advertencias

- Entrenado solo con textos enciclopedicos: contratos, textos medicos y catalogos comerciales no se han probado. El autor recomienda validar con cincuenta preguntas propias antes de usarlo en produccion.
- La transliteracion latina se imito mediante reglas; los mensajes reales mezclan idiomas y tienen erratas que el modelo no cubre.
- El autor no habla armenio con fluidez suficiente para juzgar cualitativamente y se apoya solo en pruebas automaticas.
- Debilidad en consultas en ruso o ingles sobre textos armenios (45,4% y 56,3% respectivamente), porque solo aprendio de pares en armenio. Para busqueda entre idiomas se recomienda bge-m3.
- El rendimiento en ingles cae respecto al modelo base (56,3% frente a 90,9%); no debe usarse como modelo generalista multilingue.
- Ventana de 512 tokens: documentos largos deben dividirse en fragmentos antes de indexarlos.
- Riesgo de alucinacion no aplicable en sentido generativo (no produce texto), pero si hay riesgo de recuperar pasajes incorrectamente cuando la consulta mezcla idiomas.
- Licencia MIT con creditos obligatorios: modelo base intfloat/multilingual-e5-small (MIT), profesor bge-m3 (MIT) y textos de Wikipedia (CC BY-SA), lo que puede condicionar la redistribucion de derivados si el corpus de entrenamiento se considera cubierto por la licencia de Wikipedia.
- Sin soporte de tool calling ni funciones de generacion: solo devuelve embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGmind/strizh-hy-retriever
- Repositorio GGUF: https://huggingface.co/AGmind/strizh-hy-retriever-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor de destilacion: https://huggingface.co/BAAI/bge-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluacion Belebele: https://huggingface.co/datasets/facebook/belebele
- Informe del autor: https://agmind.ai/reports/armenian-embedding-model/
- Informe en ruso: https://agmind.ai/ru/reports/armenian-embedding-model/
- Repositorio de experimentos y scripts: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Codigo de entrenamiento generico: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Regla de transliteracion de letras latinas: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py
- Informe multilingue del pipeline: https://agmind.ai/reports/train-search-model-any-language/
- Sitio del autor: https://agmind.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
