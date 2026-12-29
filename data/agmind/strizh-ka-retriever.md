# AGmind/strizh-ka-retriever

## Resumen

strizh-ka-retriever es un modelo de embeddings de frases (sentence-similarity) desarrollado por AGmind, especializado en recuperación de información en georgiano, incluyendo consultas escritas con caracteres latinos (transliteración informal). Deriva de intfloat/multilingual-e5-small mediante poda de vocabulario y de capas, y se ha destilado a partir de BAAI/bge-m3 como profesor sobre pares extraídos de Wikipedia en georgiano.

Con 28,9 millones de parámetros y vectores de 384 dimensiones, el modelo está pensado para búsqueda semántica y pipelines RAG en servidores sin GPU. Su relevancia radica en que cubre un nicho poco atendido: usuarios georgianos que escriben las consultas con el alfabeto latino, un caso en el que los modelos multilingües genéricos rinden muy por debajo.

La ventana de contexto es de 512 tokens y la licencia es MIT. Se distribuye en formatos safetensors (vía sentence-transformers) y GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer podado, 6 de 12 capas respecto al modelo base) |
| Parametros totales | 28,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF Q8_0 y F16 (publicados en el repositorio GGUF) |
| Idiomas soportados | Georgiano (alfabeto georgiano y transliterado a latino), ruso; inglés con rendimiento degradado |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Dimension de embedding | 384 |
| Modelo base | intfloat/multilingual-e5-small |
| Libreria | sentence-transformers, compatible con text-embeddings-inference y llama.cpp |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT derivado de multilingual-e5-small al que se le han eliminado seis de las doce capas y se ha recortado el vocabulario, conservando únicamente los subwords necesarios para georgiano (en ambas grafías) y ruso. Produce un vector normalizado de 384 dimensiones por texto, con prefijos `query: ` y `passage: ` según el rol del texto.

El entrenamiento se realizó por destilación de conocimiento usando bge-m3 como profesor: 200.000 pares consulta-párrafo generados automáticamente a partir de Wikipedia abierta en georgiano, sin anotación manual. El estudiante aprendió a ordenar los párrafos de cada lote según el profesor durante 6 épocas (23 minutos en una RTX 5070 Ti). En cada consulta había un 35% de probabilidad de aplicar reglas de transliteración para simular cómo escriben realmente los usuarios.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y similitud textual.
- Recuperación en georgiano con consultas en alfabeto georgiano y en transliteración latina.
- Soporte de recuperación en ruso, tanto de consultas rusas contra pasajes rusos como rusas contra georgianos (esta última con rendimiento moderado).
- Compatible con pipelines RAG y motores de búsqueda vectorial.
- Prefijos `query: ` y `passage: ` integrados mediante `encode_query` y `encode_document` en sentence-transformers.
- Ejecución en CPU eficiente (162,9 pasajes por segundo con 8 hilos en Ryzen 9 9955HX).
- Compatible con llama.cpp en modo embedding y con text-embeddings-inference.

## Casos de uso

- Búsqueda interna sobre documentación en georgiano: indexar pasajes de manuales o artículos y responder consultas de usuarios que escriben indistintamente en georgiano o en transliteración latina.
- Pipeline RAG sin GPU: desplegar en un servidor modesto con llama.cpp en modo embedding para alimentar un generador en producción.
- Atención al cliente en georgiano: normalizar preguntas de usuarios con errores de transliteración típicos y recuperar respuestas de una base de conocimiento.
- Búsqueda bilingüe georgiano-ruso en corpus mixtos: recuperar pasajes rusos para consultas georgianas o viceversa, con la advertencia de que el cruce ruso-georgiano es la parte más débil.
- Clasificación y deduplicación de textos georgianos: reutilizar los embeddings para agrupar documentos similares o detectar duplicados en un CMS.
- Indexación rápida de grandes volúmenes en CPU: con 162,9 pasajes por segundo por núcleo en 8 hilos, permite indexar corpus de cientos de miles de fragmentos en minutos sin acelerador.
- Sistema de búsqueda para aplicaciones web o móviles con presupuesto reducido, donde el tamaño del modelo (33 MB en GGUF Q8_0) permite empaquetarlo junto a la aplicación.

## Benchmarks y rendimiento

Resultados publicados por el autor en Belebele (900 preguntas, 488 pasajes, no usados en entrenamiento). Métrica: porcentaje de preguntas con el pasaje correcto en primera posición.

| Escenario | strizh-ka-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta georgiana, pasaje georgiano | 68,4 | 56,4 | 85,6 |
| Misma pregunta en letras latinas | 54,6 | 12,8 | 23,9 |
| Cada autor escribe a su manera | 54,8 | 12,4 | 24,1 |
| Pregunta rusa, pasaje georgiano | 50,1 | 63,2 | 83,7 |
| Pregunta rusa, pasaje ruso | 72,8 | 87,1 | 90,0 |
| Pregunta inglesa, pasaje ingles | 58,2 | 90,9 | 91,6 |
| Parámetros (M) | 28,9 | 118 | 568 |
| Pasajes por segundo (8 hilos Ryzen 9 9955HX) | 162,9 | 84,2 | 7,2 |

El autor indica además que el archivo GGUF Q8_0 (33 MB) produce vectores con similitud coseno 0,9998 respecto al original en safetensors.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo tiene 28,9 M de parámetros, lo que permite inferencia en CPU sin GPU; el tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: no aplica de forma específica; cualquier GPU consumer es suficiente. El autor entrenó en una RTX 5070 Ti, pero la inferencia está orientada a CPU.
- Cabe en cualquier GPU consumer y también en servidores sin gráfica: el uso publicado apunta a procesadores.
- Opciones de despliegue: sentence-transformers, llama.cpp (llama-server en modo `--embedding` con `-c 4096`), text-embeddings-inference, endpoints compatible.
- Rendimiento aproximado: 162,9 pasajes por segundo con 8 hilos en Ryzen 9 9955HX; con bge-m3 serían 7,2 pasajes por segundo en la misma máquina.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Georgiano limpio (Belebele) | Georgiano en latino | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| strizh-ka-retriever | 28,9 M | 512 | 68,4 | 54,6 | MIT | Hugging Face (safetensors y GGUF) |
| multilingual-e5-small | 118 M | 512 | 56,4 | 12,8 | MIT | Hugging Face |
| bge-m3 | 568 M | 8192 | 85,6 | 23,9 | MIT | Hugging Face |
| georgian-e5-small-lite | 58 M | no disponible | mejor en georgiano limpio según el autor | no disponible | MIT | Hugging Face (nkatsitadze/georgian-e5-small-lite) |

El autor posiciona el modelo como una opción para CPU y para usuarios que escriben de forma mixta; recomienda bge-m3 si hay GPU o si se busca calidad máxima en georgiano limpio y en cruce de idiomas, y georgian-e5-small-lite si todos los usuarios escriben en alfabeto georgiano. También menciona una regla de conversión de latino a georgiano (typed.py) que aplicada a bge-m3 alcanza el 70,8% en el escenario mixto frente al 54,8% de este modelo sin la regla.

## Limitaciones y advertencias

- Entrenado sobre Wikipedia: no se han probado dominios como contratos, medicina o catálogos de comercio. El autor recomienda validar con 50 preguntas propias antes de usar en producción.
- La transliteración latina se simuló con reglas; los mensajes reales mezclan idiomas y contienen erratas.
- El cruce ruso-georgiano es el punto más débil (50,1% frente a 63,2 de multilingual-e5-small y 83,7 de bge-m3).
- El rendimiento en inglés baja mucho respecto al modelo original (58,2 frente a 90,9).
- Contexto limitado a 512 tokens: llama.cpp rechaza textos más largos y sentence-transformers los recorta; es necesario dividir los documentos en pasajes.
- El autor reconoce que no hablan georgiano con suficiente soltura para evaluar por inspección visual y confían únicamente en el test.
- Licencia MIT sin restricciones para uso comercial; incluye créditos a multilingual-e5-small (MIT), bge-m3 (MIT) y Wikipedia (CC BY-SA).
- Riesgo de sesgo derivado exclusivamente de Wikipedia en georgiano como fuente de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGmind/strizh-ka-retriever
- Repositorio GGUF: https://huggingface.co/AGmind/strizh-ka-retriever-GGUF
- Informe en inglés: https://agmind.ai/reports/georgian-embedding-model/
- Informe en ruso: https://agmind.ai/ru/reports/georgian-embedding-model/
- Informe sobre el método entrenado en cuatro idiomas: https://agmind.ai/reports/train-search-model-any-language/
- Script de conversión de transliteración (typed.py): https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py
- Código de entrenamiento: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Experimentos y scripts de evaluación: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Modelo base intfloat/multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Alternativa nkatsitadze/georgian-e5-small-lite: https://huggingface.co/nkatsitadze/georgian-e5-small-lite
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- llama.cpp: https://github.com/ggml-org/llama.cpp
