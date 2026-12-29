# mradermacher/torenia-4B-GGUF

## Resumen

Torenia-4B es un modelo de lenguaje de 4,8 mil millones de parametros desarrollado por tkhshtsh0917 y etiquetado en el Hub como modelo de decision orientado a busqueda, recuperacion y reranking en japones. Esta ficha describe la version cuantizada en GGUF publicada por mradermacher, que convierte los pesos originales del modelo base en formatos de precision reducida listos para su uso con llama.cpp y motores compatibles.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo: los archivos GGUF van desde 2,3 GB (Q2_K) hasta 9,8 GB (f16), lo que permite ejecutar el modelo en GPU de consumo con cuantizaciones de 4 bits de unos 3 GB. El repositorio acumula 2.468 descargas y se distribuye bajo licencia Apache 2.0, lo que habilita el uso comercial sin restricciones adicionales conocidas.

El modelo esta especializado en japones y en tareas de recuperacion y decision sobre documentos, por lo que su ambito de aplicacion es mas acotado que el de un modelo generalista de proposito multiple. No se dispone de informacion publicada sobre arquitectura interna, ventana de contexto ni datos de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers, conversational) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base tkhshtsh0917/torenia-4B en la informacion disponible: no consta el tipo de transformer ni si emplea mecanismos de atencion lineal, mezcla de expertos u otras variantes. Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

La publicacion cuantizada de mradermacher es una conversion estatica de los pesos originales a GGUF mediante su herramienta de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion y que pueden solicitarse mediante una discusion comunitaria. Los metadatos del Hub describen el modelo con las etiquetas search, retrieval, reranking, japanese y decision-model, lo que sugiere un uso principal como modelo de decision para tareas de busqueda y ordenacion de resultados.

## Capacidades

- Generacion de texto y tareas de decision en japones, segun las etiquetas del modelo.
- Busqueda, recuperacion de informacion y reranking, es decir, evaluacion de la pertinencia de documentos o pasajes candidatos.
- Etiquetado y puntuacion de pares consulta-documento para sistemas de recuperacion.
- Uso conversacional basico, segun la etiqueta conversational del Hub.
- No consta soporte de tool calling o function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta soporte de vision, audio ni modo de razonamiento extendido.
- No consta rango de contexto (no hay informacion sobre la ventana de contexto en la informacion disponible).

## Casos de uso

- Reranking en sistemas RAG en japonés: el modelo se integra como segunda etapa tras un recuperador ligero (BM25 o un retriever de vectores) y puntua los pasajes candidatos en japones para mejorar la precision del contexto entregado al modelo generador.
- Busqueda semantica corporativa: se emplea para filtrar y ordenar documentos internos en japones antes de presentarlos al usuario, aprovechando las etiquetas search y retrieval del modelo.
- Moderacion de resultados de busqueda: el modelo puede utilizarse como clasificador de pertinencia para descartar resultados irrelevantes en motores de busqueda en japones, dado su caracter de modelo de decision.
- Evaluacion automatica de calidad de respuestas: puntuar en japones si un fragmento recuperado responde a la consulta, como paso previo a la generacion en pipelines de preguntas y respuestas.
- Despliegue local en entornos con recursos limitados: la cuantizacion Q4_K_M (3,2 GB) permite ejecutar el modelo en GPU de consumo de 6 u 8 GB con llama.cpp, Ollama o LM Studio, sin depender de la nube.
- Clasificacion de relevancia en pipelines de extraccion de datos: usar el modelo para etiquetar pares (consulta, documento) en conjuntos de entrenamiento en japones, generando datos supervisados para reentrenar un retriever.
- Prototipado de asistentes en japones: la cuantizacion Q8_0 (5,3 GB) o Q6_K (4,1 GB) ofrece mayor calidad para pruebas conversacionales locales antes de pasar a un despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K, 2,3 GB; Q3_K_S, 2,4 GB; Q3_K_M, 2,7 GB; Q3_K_L, 2,9 GB; IQ4_XS, 3,0 GB; Q4_K_S, 3,0 GB; Q4_K_M, 3,2 GB; Q5_K_S, 3,5 GB; Q5_K_M, 3,6 GB; Q6_K, 4,1 GB; Q8_0, 5,3 GB; f16, 9,8 GB. A esas cifras hay que añadir la memoria del contexto KV y el overhead del runtime.
- Cabe en GPU de consumo: con Q4_K_M (3,2 GB) o Q5_K_M (3,6 GB) se ejecuta en tarjetas de 6 u 8 GB como RTX 3060, RTX 4060 o RTX 4070; con Q8_0 (5,3 GB) se ajusta a tarjetas de 8 a 12 GB como RTX 4070 Ti o RTX 3060 de 12 GB.
- GPU de gama profesional o de datacenter: A100, H100, L40S o RTX 4090 permiten ejecutar f16 (9,8 GB) con holgura y servir varias consultas concurrentes.
- Entorno de CPU: las cuantizaciones Q4_K_M y Q3_K_M pueden ejecutarse en CPU con llama.cpp, aunque no se dispone de cifras de throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; no consta soporte nativo en vLLM o TGI para estos archivos, aunque los pesos base se distribuyen via transformers y el tag endpoints_compatible esta presente en el Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor marca Q4_K_S, Q4_K_M y Q8_0 como "fast", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| torenia-4B-GGUF (esta ficha) | 4,84 B | no disponible | Apache 2.0 | GGUF en Hugging Face | Especializado en busqueda y reranking en japones |
| tkhshtsh0917/torenia-4B (base) | 4,84 B | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Version sin cuantizar del mismo modelo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar con otros modelos de reranking en japones |

## Limitaciones y advertencias

- El modelo solo declara japones como idioma soportado; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Al ser un modelo etiquetado como decision-model y de reranking, su calidad como generador abierto de texto largo esta por verificar y puede no ser comparable a la de modelos generativos generalistas del mismo tamaño.
- No se han publicado benchmarks, por lo que no hay datos objetivos para estimar su calidad frente a alternativas ni para verificar sus capacidades exactas.
- Riesgo de alucinacion: no evaluado; al no disponer de datos de entrenamiento ni de evaluaciones, no se puede acotar el riesgo en tareas generativas.
- No consta la ventana de contexto, lo que impide planificar su uso en documentos largos o conversaciones multi-turno extensas.
- Las cuantizaciones Q2_K y Q3_K_M se señalan con calidad inferior (Q3_K_M aparece marcado como "lower quality" en la tabla del autor); para produccion se recomienda Q4_K_M o superior.
- El autor no ha publicado cuantizaciones ponderadas ni con imatrix; si se necesita una cuantizacion de mayor calidad por bit, debe solicitarse o generarse por cuenta propia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base tkhshtsh0917/torenia-4B por si el autor original añade condiciones adicionales.
- El repo ocupa 44,6 GB por incluir todos los archivos GGUF; no es necesario descargar el repositorio completo, basta con el archivo de la cuantizacion elegida.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/torenia-4B-GGUF
- Modelo base: https://huggingface.co/tkhshtsh0917/torenia-4B
- Pagina de resumen y descargas de cuantizaciones: https://hf.tst.eu/model#torenia-4B-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
