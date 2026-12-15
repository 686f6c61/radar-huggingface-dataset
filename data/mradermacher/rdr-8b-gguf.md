# mradermacher/RDR-8B-GGUF

## Resumen

RDR-8B-GGUF es la version cuantizada en formato GGUF del modelo RDR-8B, desarrollado originalmente por el grupo UKPLab (Universidad de Darmstadt) y convertido a GGUF por mradermacher. Se trata de un modelo de 7.567 millones de parametros disenado especificamente para recuperacion densa de informacion (dense retrieval), con soporte para recuperacion multi-salto (multi-hop) y recuperacion recursiva (recursive retrieval), ademas de seguir instrucciones.

El modelo esta pensado para tareas de feature extraction y busqueda semantica, no como un modelo generativo de proposito general. Su relevancia radica en que ofrece una alternativa abierta (licencia Apache 2.0) para pipelines de recuperacion de informacion que requieren razonamiento iterativo sobre multiples documentos, un caso de uso cada vez mas demandado en sistemas RAG avanzados.

Esta version GGUF facilita el despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, ofreciendo cuantizaciones desde Q2_K (3,2 GB) hasta f16 (15,2 GB). El repositorio ocupa 68,1 GB en total al incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base UKPLab/RDR-8B, orientado a sentence-transformers) |
| Parametros totales | 7.567.295.488 (~7,57 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/safetensors |
| Libreria | transformers, compatible con llama.cpp |
| Pipeline | feature-extraction |
| Tamano del repo | 68,1 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base UKPLab/RDR-8B es un transformer denso de aproximadamente 7,57 mil millones de parametros, etiquetado como modelo de sentence-transformers para feature extraction. Los tags indican que esta especializado en dense-retrieval, multi-hop-retrieval, recursive-retrieval e instruction-following, lo que sugiere que fue entrenado o ajustado para producir representaciones vectoriales utiles en tareas de recuperacion de informacion, incluyendo escenarios donde se requiere encadenar multiples pasos de recuperacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. La model card de esta version GGUF no incluye esos detalles, y solo referencia el modelo base. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (no ponderadas/imatrix, segun indica el autor).

## Capacidades

- Recuperacion densa de informacion (dense retrieval): genera embeddings para busqueda semantica sobre corpus documentales.
- Recuperacion multi-salto (multi-hop retrieval): capacidad de encadenar multiples pasos de recuperacion para responder consultas complejas.
- Recuperacion recursiva (recursive retrieval): soporte para estrategias iterativas de recuperacion.
- Seguimiento de instrucciones (instruction-following): el modelo responde a instrucciones en el contexto de tareas de recuperacion.
- Extraccion de caracteristicas (feature extraction): pipeline principal del modelo.
- Capacidades multilingues: limitadas al ingles segun los metadatos disponibles.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Sistemas RAG con recuperacion multi-salto: el modelo puede encadenar varias consultas de recuperacion para localizar informacion distribuida en multiples documentos, util en asistentes de investigacion y bases de conocimiento corporativas.
- Busqueda semantica en motores documentales: genera embeddings para indexar y consultar grandes volumenes de documentos en ingles, con despliegue ligero gracias a las cuantizaciones GGUF.
- Preguntas y respuestas sobre documentacion tecnica: integrado en pipelines de sentence-transformers o llama.cpp para recuperar fragmentos relevantes antes de pasar la respuesta a un modelo generativo.
- Recuperacion recursiva en agentes de investigacion: el modelo puede servir como componente de recuperacion iterativa dentro de flujos agenticos que refinan consultas sucesivamente.
- Clasificacion y filtrado de documentos por similitud: uso de los embeddings para agrupar, deduplicar o priorizar documentos en pipelines de ingestion.
- Despliegue en entornos con GPU consumer: al disponer de cuantizaciones Q4_K_S (4,6 GB) y Q4_K_M (4,8 GB), puede ejecutarse en GPUs de gama media con 8 GB de VRAM para tareas de recuperacion en produccion ligera.
- Evaluacion comparativa de estrategias de recuperacion: util como baseline abierto en experimentos academicos sobre multi-hop retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,2 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,2 GB (los tamanos de archivo son una aproximacion del consumo de memoria, que suele ser algo superior).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q4-Q5; RTX 4090 o A100/H100 para f16 o Q8_0 con mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para cuantizaciones Q4_K_S/Q4_K_M; en tarjetas de 6 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con GGUF; el modelo base es compatible con transformers y sentence-transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RDR-8B-GGUF (este) | 7,57 B | No disponible | Dense/multi-hop retrieval | Apache 2.0 | Hugging Face (GGUF) |
| UKPLab/RDR-8B (base) | 7,57 B | No disponible | Dense/multi-hop retrieval | Apache 2.0 | Hugging Face (transformers) |
| Otros modelos de retrieval de ~7-8 B | No disponible | No disponible | Retrieval | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos concretos documentados en la informacion proporcionada. La comparativa mas directa es con el modelo base UKPLab/RDR-8B, del que esta version es una cuantizacion GGUF con licencia Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles, puede tener sesgos linguisticos y culturales propios de ese dominio.
- Riesgo de alucinacion: al ser un modelo de recuperacion/feature extraction, el riesgo se traslada al sistema que consuma los resultados; no genera texto libre, pero la calidad de la recuperacion puede degradarse con cuantizaciones muy agresivas (Q2_K, Q3_K_S).
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar la licencia del modelo base UKPLab/RDR-8B por si hubiera condiciones adicionales no reflejadas aqui.
- Caveats para produccion: las cuantizaciones estaticas (no imatrix/ponderadas) pueden ofrecer peor calidad que cuantizaciones ponderadas equivalentes en tamano; el autor indica que las ponderadas no estan disponibles por el momento. Las cuantizaciones Q3_K_M y Q2_K estan marcadas como de menor calidad. El repositorio de 68,1 GB incluye todas las variantes, por lo que conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/RDR-8B-GGUF
- Modelo base UKPLab/RDR-8B: https://huggingface.co/UKPLab/RDR-8B
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#RDR-8B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
