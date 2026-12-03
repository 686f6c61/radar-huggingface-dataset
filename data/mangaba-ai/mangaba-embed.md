# mangaba-ai/Mangaba-Embed

## Resumen

Mangaba-Embed es un modelo de embeddings de frases publicado por Mangaba AI, derivado directamente de intfloat/multilingual-e5-base. Su funcionamiento es el de un encoder XLM-RoBERTa de 278 millones de parametros que proyecta texto a vectores densos de 768 dimensiones, pensado para busqueda semantica y recuperacion aumentada por generacion (RAG) en portugues. La model card es explicita: los pesos son identicos a los del modelo base, sin ajuste fino adicional, y lo que aporta el autor es una evaluacion en portugues y un empaquetado con licencia MIT.

La relevancia practica del modelo esta en su perfil coste-calidad: segun los datos publicados por el autor, iguala a BGE-M3 (568 M de parametros) en recuperacion pregunta-trecho sobre SQuAD v1 en portugues, con la mitad de parametros y por tanto menor coste de inferencia y de almacenamiento de indices vectoriales. Para equipos que construyen RAG sobre corpus en portugues, es una alternativa ligera a modelos multilingues de mayor tamano.

Conviene subrayar que no se trata de un modelo nuevo en sentido estricto: es una redistribucion de multilingual-e5-base con una evaluacion especifica de dominio idiomatico. Su interes esta en la trazabilidad de esa evaluacion y en la licencia permisiva, no en una innovacion arquitectonica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), derivado de intfloat/multilingual-e5-base |
| Parametros totales | 278.044.162 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base e5-base admite hasta 512 tokens) |
| Dimension del embedding | 768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) y multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Tamano del repositorio | 1,1 GB |
| Prefijos requeridos | `query: ` para consultas, `passage: ` para fragmentos |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

La arquitectura es la de multilingual-e5-base: un encoder XLM-RoBERTa de 12 capas y 768 dimensiones ocultas, entrenado originalmente por Microsoft con objetivos de similitud contrastiva sobre pares de texto multilingues y con el esquema de prefijos `query:`/`passage:` caracteristico de la familia E5. El autor declara de forma explicita que los pesos se publican sin alteracion respecto al modelo base.

No hay, por tanto, entrenamiento adicional, RLHF, DPO ni ajuste especifico por parte de Mangaba AI. El valor anadido declarado es la evaluacion en portugues: un conjunto de validacion derivado de SQuAD v1 en portugues con 10.570 preguntas, cada una recuperada frente a 2.067 fragmentos de Wikipedia, midiendo acierto en primera posicion, acierto en el top 10 y MRR@10. La model card no detalla hiperparametros de entrenamiento del modelo base ni la composicion exacta del corpus original.

## Capacidades

- Generacion de embeddings de frases y parrafos con normalizacion opcional, para similitud coseno.
- Recuperacion densa pregunta-trecho (retrieval) en portugues, con esquema de prefijos query/passage.
- Busqueda semantica sobre corpus documentales y construccion de indices vectoriales.
- Base para pipelines RAG: codificacion de fragmentos para indexacion y de consultas en tiempo de inferencia.
- Capacidades multilingues heredadas del modelo base, con evaluacion publicada centrada en portugues.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un encoder de embeddings.

## Casos de uso

- RAG sobre documentacion en portugues: indexar fragmentos con el prefijo `passage:` y codificar la consulta del usuario con `query:`; el modelo devuelve vectores de 768 dimensiones comparables por producto escalar.
- Busqueda semantica en bases de conocimiento internas: su tamano de 278 M permite mantener indices densos con coste de almacenamiento moderado frente a modelos de 500 M o mas.
- Atencion al cliente con recuperacion de respuestas: localizar el fragmento de FAQ o manual mas relevante antes de pasarlo a un modelo generador.
- Deduplicacion y agrupamiento de documentos: similitud entre embeddings para detectar contenido duplicado o casi duplicado en corpus en portugues.
- Clasificacion zero-shot por similitud: comparar la representacion de un texto con descripciones de categorias para etiquetado sin entrenamiento supervisado.
- Filtrado previo en pipelines de moderacion o compliance: recuperar los pasajes normativos pertinentes antes de una revision humana o automatica.
- Evaluacion comparativa de proveedores de embeddings: al estar publicado con licencia MIT y pesos identicos al base, sirve como referencia reproducible en pruebas internas de calidad de recuperacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Tarea: SQuAD v1 en portugues (validacion), 10.570 preguntas recuperadas frente a 2.067 fragmentos de Wikipedia.

| Modelo | Acierto en 1ª posicion | Acierto en top 10 | MRR@10 | Parametros |
|---|---|---|---|---|
| multilingual-e5-small | 67,5% | 93,2% | 0,765 | 118 M |
| BGE-M3 | 70,3% | 94,5% | 0,790 | 568 M |
| Mangaba Embed | 70,3% | 94,5% | 0,791 | 278 M |

No se han publicado otros resultados de benchmarks (MTEB, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB solo para pesos; con activaciones y batches pequenos, 2-3 GB son suficientes.
- En fp16: aproximadamente 0,6 GB de pesos, holgadamente dentro de cualquier GPU consumer.
- Cabe en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y equivalentes, incluso con batches grandes.
- Funciona en CPU para cargas moderadas; para indexacion masiva conviene GPU.
- Despliegue: sentence-transformers directamente, text-embeddings-inference (etiqueta del repo), y servidores de embeddings compatibles con endpoints. No se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | MRR@10 (SQuAD pt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mangaba Embed | 278 M | 768 | no disponible | 0,791 | MIT | Hugging Face |
| intfloat/multilingual-e5-base | 278 M | 768 | no disponible | no disponible | MIT | Hugging Face |
| BGE-M3 | 568 M | 1024 | no disponible | 0,790 | MIT | Hugging Face |
| multilingual-e5-small | 118 M | 384 | no disponible | 0,765 | MIT | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. Mangaba Embed y multilingual-e5-base comparten pesos, por lo que su diferencia de rendimiento deberia ser nula; el autor no publica la cifra del base en su tabla.

## Limitaciones y advertencias

- No es un modelo ajustado: los pesos son identicos a multilingual-e5-base, por lo que no cabe esperar mejoras sobre el base mas alla de la evaluacion publicada.
- La evaluacion se limita a un unico conjunto (SQuAD v1 en portugues) y a una tarea de recuperacion; no hay evidencia publicada sobre otros dominios, longitudes o idiomas.
- El uso correcto exige los prefijos `query:` y `passage:`; omitirlos degrada la calidad de recuperacion.
- Es un encoder de embeddings: no genera texto ni soporta razonamiento, agentes o tool calling.
- Riesgo de sesgos y alucinacion indirecta: los sesgos del corpus original de multilingual-e5-base se heredan sin mitigacion adicional; en RAG, una recuperacion incorrecta puede inducir respuestas erroneas en el modelo generador.
- Limite de longitud de entrada no documentado en la ficha; el modelo base admite hasta 512 tokens, por lo que fragmentos mas largos deben trocearse.
- La model card indica que la titularidad del ajuste, pesos y card esta registrada a nombre del fundador hasta la constitucion de la empresa; la licencia declarada es MIT, pero conviene revisar esa clausula antes de un uso comercial critico.
- Modelo con muy poca traccion (39 descargas, 0 likes en el momento de la consulta): no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Informe del autor: https://www.mangaba.ia.br/artigos/busca-semantica-portugues-embeddings
- Sitio del autor: https://mangaba.ia.br
