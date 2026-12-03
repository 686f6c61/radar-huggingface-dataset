# jansowa/Bielik-SPLADE-static-test

## Resumen

Bielik-SPLADE-static-test es un encoder de consultas estático (inference-free) para recuperación de información dispersa (sparse retrieval) en polaco, publicado por el usuario jansowa como prueba técnica sobre el modelo completo speakleash/Bielik-SPLADE-82M-v1.0. La idea central es sustituir la red neuronal del lado de la consulta por una tabla de búsqueda: cada token de la consulta se mapea a un máximo de 6 dimensiones ponderadas del vocabulario, con filas adicionales para palabras completas y pares de palabras adyacentes. El vector de consulta resultante es el máximo sobre las filas activadas.

El modelo resuelve el coste de latencia en el lado de la consulta en motores de búsqueda: codificar una consulta requiere solo una pasada de tokenizador y una consulta a tabla, sin GPU ni transformer. Según la model card, en un hilo de CPU (AMD Ryzen 5 5600X, batch 1) una consulta tarda 0,56 ms de mediana (0,64 ms de media), de los cuales 0,19 ms son tokenización y 0,05 ms la consulta a tabla; el resto es sobrecarga de librería. Los documentos se siguen codificando con el modelo completo de 82M, de modo que el índice es idéntico al del modelo base y se puede cambiar el encoder de consultas sin reindexar.

La relevancia actual está en la combinación de calidad y coste: sobre el índice del modelo completo, el lado estático de consulta alcanza un nDCG@10 medio de 52,37 en las 32 tareas públicas de PIRB, por encima de sdadas/polish-splade (51,34) y 2,64 puntos por debajo del modelo completo (55,01), con 71,0 dimensiones y 9.046 postings por consulta frente a 123,0 y 13.945 del modelo completo. El repositorio ocupa 0,3 GB e incluye tanto la ruta de consulta (unos 20 MB) como la ruta de documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPLADE sparse encoder con ruta de consulta estática (tabla de búsqueda) y ruta de documento transformer MLM de 82M |
| Parametros totales | 82M en la ruta de documento; la ruta de consulta es una tabla de 250.001 filas x 6 slots (1.346.293 slots activos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (existen exports int8 ONNX en la colección Bielik-SPLADE v1.0, pero no se detallan en esta ficha) |
| Idiomas soportados | Polaco (pl) |
| Licencia | gemma |
| Formato de pesos | safetensors (static_query.safetensors, static_query.json) y pesos del modelo base; requiere sentence-transformers >= 5.0 y trust_remote_code=True |

## Arquitectura y entrenamiento

El modelo es un SparseEncoder de Sentence Transformers con dos rutas. La ruta de documento es el transformer MLM completo de 82M con pooling SPLADE (document_0_MLMTransformer y document_1_SpladePooling), con el mismo archivo de pesos que speakleash/Bielik-SPLADE-82M-v1.0 (SHA-256 idéntico). La ruta de consulta es un módulo de código remoto (static_query_expansion.py) que implementa una tabla en formato static-sparse-query/1: 50.001 filas de tokens más 200.000 filas para palabras y pares de palabras, cada una con 6 slots, y 1.346.293 slots activos en total. La tabla se destila del modelo completo, que actúa como profesor del lado de la consulta; la model card no detalla el número de tokens de entrenamiento ni la composición del dataset.

La innovación técnica principal es la inferencia libre de transformer en el lado de la consulta: el vector de consulta se obtiene como máximo sobre las filas que activan los tokens de la consulta, sin red neuronal. Además, la tabla funciona sobre índices construidos tanto con el modelo de 82M como con speakleash/Bielik-SPLADE-50M-v1.0, lo que permite intercambiar el encoder de consultas sin reindexar. El repositorio incluye la ruta de consulta (unos 20 MB) y la ruta de documento (unos 335 MB en total).

## Capacidades

- Recuperación de información dispersa (sparse retrieval) en polaco: codificación de consultas y documentos en vectores dispersos ponderados.
- Codificación de consultas sin GPU ni transformer: tokenizador más consulta a tabla, con latencia de 0,56 ms de mediana en un hilo de CPU.
- Codificación de documentos con el modelo completo de 82M, produciendo un índice compatible con Bielik-SPLADE-82M-v1.0 y Bielik-SPLADE-50M-v1.0.
- Expansión de consultas basada en tokens, palabras completas y pares de palabras adyacentes (hasta 6 dimensiones por token).
- Extracción de características (pipeline feature-extraction) mediante la API de Sentence Transformers.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un encoder de recuperación, no un modelo generativo.
- Capacidad multilingüe limitada al polaco.

## Casos de uso

- Motor de búsqueda documental en polaco: el modelo indexa documentos con la ruta completa de 82M y responde consultas con la tabla estática, reduciendo el coste por consulta a una fracción de milisegundo en CPU.
- Búsqueda en producción con presupuesto de latencia estricto: al no requerir GPU ni transformer en el lado de la consulta, se puede desplegar el encoder de consultas en servicios ligeros o en el propio cliente.
- Migración progresiva de un índice existente: si ya se indexó con Bielik-SPLADE-82M-v1.0 o Bielik-SPLADE-50M-v1.0, se puede sustituir el encoder de consultas sin reindexar, descargando solo la ruta de consulta (unos 20 MB).
- Recuperación en sistemas con recursos limitados: el repositorio completo ocupa 0,3 GB y la ruta de consulta unos 20 MB, adecuado para entornos con poca memoria.
- Búsqueda semántica en aplicaciones de dominio jurídico o financiero en polaco: la model card ejemplifica consultas sobre deducción de pérdidas en la declaración de la renta (PIT), un escenario típico de recuperación de documentación fiscal.
- Evaluación y benchmarking de recuperación: útil para comparar el equilibrio calidad-coste frente a SPLADE completo y BM25 en las tareas de PIRB.
- Filtrado previo en pipelines de RAG en polaco: la recuperación dispersa rápida puede actuar como primera etapa antes de un reranker más costoso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 32 tareas públicas de PIRB (de las 41 totales), nDCG@10 medio:

| Modelo | nDCG@10 medio | Dimensiones por consulta | Postings por consulta |
|---|---|---|---|
| Bielik-SPLADE-82M | 55,01 | 123,0 | 13.945 |
| Bielik-SPLADE-50M | 53,81 | No disponible | 12.725 |
| Bielik-SPLADE-static (esta ficha) | 52,37 | 71,0 | 9.046 |
| sdadas/polish-splade | 51,34 | No disponible | 16.807 |
| BM25 | 40,32 | No disponible | No disponible |

Los resultados de sdadas/polish-splade y BM25 proceden del leaderboard oficial de PIRB, promediados sobre las mismas tareas. El coste de consulta se mide sobre una muestra de 1.350 consultas.

## Requisitos de hardware

- Inferencia de consultas: sin GPU ni transformer; funciona en CPU. En un hilo de AMD Ryzen 5 5600X, 0,56 ms de mediana por consulta (batch 1); más hilos no mejoran el rendimiento.
- Inferencia de documentos: requiere ejecutar el transformer de 82M; no se especifican requisitos de VRAM en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: la ruta de documento de 82M es pequeña, pero no se confirman requisitos concretos en la información disponible.
- Opciones de despliegue: Sentence Transformers >= 5.0 con trust_remote_code=True; la colección incluye exports int8 ONNX, aunque no se detallan en esta ficha. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,56 ms de mediana y 0,64 ms de media por consulta en CPU de un solo hilo; no se publican cifras de throughput para la codificación de documentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (PIRB, 32 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-SPLADE-static (esta ficha) | 82M en ruta de documento; tabla estática en consulta | No disponible | 52,37 | gemma | Hugging Face (jansowa/Bielik-SPLADE-static-test) |
| speakleash/Bielik-SPLADE-82M-v1.0 | 82M | No disponible | 55,01 | No disponible en la información | Hugging Face (speakleash) |
| speakleash/Bielik-SPLADE-50M-v1.0 | 50M | No disponible | 53,81 | No disponible en la información | Hugging Face (speakleash) |
| sdadas/polish-splade | No disponible | No disponible | 51,34 | No disponible en la información | Hugging Face (sdadas) |
| BM25 (referencia léxica) | No aplica | No aplica | 40,32 | No aplica | Implementaciones múltiples |

## Limitaciones y advertencias

- Solo soporta polaco; no está pensado para otros idiomas.
- Es un encoder de recuperación, no un modelo generativo: no genera texto, no razona y no soporta tool calling ni agentes.
- La calidad del lado estático de consulta está 2,64 puntos por debajo del modelo completo (52,37 frente a 55,01 en nDCG@10 medio), por lo que hay una pérdida medible de rendimiento a cambio de latencia.
- Los resultados cubren solo 32 de las 41 tareas de PIRB; el rendimiento en las 9 tareas no públicas es desconocido.
- Requiere trust_remote_code=True para cargar el módulo de tabla remoto; la model card recomienda leer static_query_expansion.py antes de habilitarlo.
- La licencia es gemma, lo que impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- El repositorio parece una prueba técnica (nombre "static-test", 48 descargas y 0 likes), por lo que su mantenimiento y soporte no están garantizados; para producción conviene considerar los repositorios oficiales de la colección Bielik-SPLADE v1.0.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos en la información disponible; al ser un modelo de recuperación, el riesgo principal es devolver documentos poco relevantes en dominios alejados de los datos de entrenamiento.
- No se especifican la longitud de contexto ni los detalles del dataset de entrenamiento, lo que limita la evaluación de su comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jansowa/Bielik-SPLADE-static-test
- Modelo base: https://huggingface.co/speakleash/Bielik-SPLADE-82M-v1.0
- Modelo de 50M: https://huggingface.co/speakleash/Bielik-SPLADE-50M-v1.0
- Colección Bielik-SPLADE v1.0: https://huggingface.co/collections/speakleash/bielik-splade-v10
- Modelo comparable sdadas/polish-splade: https://huggingface.co/sdadas/polish-splade
