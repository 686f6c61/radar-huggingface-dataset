# Mohamad04/e5-small-travail

## Resumen

`e5-small-travail` es un modelo de embeddings de frases derivado de `intfloat/multilingual-e5-small` (arquitectura BERT, 117.653.760 parámetros) y ajustado por Mohamad04 para una tarea muy concreta: recuperar, a partir de una pregunta formulada en frances cotidiano por un trabajador, los articulos del *Code du travail* frances que la responden. El modelo no genera texto ni responde preguntas: produce vectores normalizados que se comparan por similitud coseno contra pasajes indexados, y se usa como recuperador en un pipeline RAG.

Su relevancia es acotada pero clara: demuestra que un ajuste fino con unas 2.150 preguntas sinteticas generadas con un LLM sobre 457 articulos mejora de forma medible la recuperacion respecto al modelo base (recall@5 del 50 % al 67 % solo con embeddings y del 77 % al 93 % combinado con reescritura de consulta), entrenando en unos 3 minutos en una GPU de portatil con 6 GB. Es un proyecto de estudiante, con evaluacion sobre solo 30 preguntas y sin datos de rendimiento fuera de los 457 articulos de entrenamiento.

La ficha cubre sus especificaciones, el procedimiento de entrenamiento, los resultados publicados y las limitaciones que impiden tratarlo como componente de produccion sin validacion adicional en un corpus propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder de tipo transformer), heredada de `intfloat/multilingual-e5-small` |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repo contiene pesos en safetensors (tamano del repo 0.5 GB) |
| Idiomas soportados | frances (fr) para la tarea ajustada; el modelo base es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del vector de embedding | 384 dimensiones (valores observados en los ejemplos de la model card; no se confirma como dimension propia del ajuste) |
| Etiquetas de tarea | retrieval, legal, sentence-similarity |
| Uso recomendado | prefijos `query: ` y `passage: `, embeddings normalizados y producto escalar |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder BERT multilingue de 117.653.760 parametros, y se ha ajustado de forma completa (*full fine-tuning*) para similitud de frases, sin cambio de arquitectura ni destilacion. La salida es un vector por frase, pensado para busqueda semantica: las preguntas se codifican con el prefijo `query: ` y los articulos con `passage: `, y la relevancia se calcula por similitud coseno.

La particularidad esta en los datos y en el regimen de entrenamiento. Se generaron unas 2.150 preguntas sinteticas con `gpt-5.4-mini` a partir de 457 articulos del *Code du travail*, aproximadamente 5 por articulo: 4 redactadas en lenguaje coloquial (por ejemplo, "je me change au boulot, c'est paye ?") y 1 en lenguaje juridico. Para controlar fugas de datos se eliminaron las preguntas asociadas al mismo articulo que alguna pregunta de evaluacion cuando su similitud coseno superaba 0,90. La perdida empleada fue `CachedMultipleNegativesRankingLoss`, con la restriccion de que ningun lote contuviera un articulo duplicado. El ajuste se hizo durante 5 epocas, con tamano de lote 32 y tasa de aprendizaje 2e-5, y la mejor epoca se eligio sobre un conjunto de validacion separado.

## Capacidades

- Recuperacion semantica de pasajes: devuelve embeddings normalizados que permiten ordenar 457 articulos por similitud coseno frente a una pregunta.
- Correspondencia entre registro coloquial y juridico: al haberse entrenado con 4 preguntas coloquiales y 1 pregunta juridica por articulo, alinea preguntas no tecnicas de trabajadores con texto legal formal.
- Soporte del protocolo E5: es obligatorio anteponer los prefijos `query: ` y `passage: ` para replicar los resultados publicados.
- Integracion con sentence-transformers: `SentenceTransformer.stream`/`encode` con `normalize_embeddings=True` y producto escalar.
- Compatible con text-embeddings-inference y endpoints de Hugging Face segun las etiquetas del modelo.
- No es un modelo generativo: no responde preguntas, no resume, no razona y no hace tool calling ni function calling ni soporte multi-paso. La dimension agentica corresponde al pipeline RAG en el que se inserta.
- Multilingue: no disponible de forma verificada; el comentario solo declara `language: fr` y la evaluacion descrita es en frances. El modelo base es multilingue, pero no hay mediciones del ajuste en otros idiomas.
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponibles.

## Casos de uso

- Busqueda semantica sobre el *Code du travail* en parlamento de trabajador: se codifican los 457 articulos con el prefijo `passage: ` y se indexa con un buscador vectorial; cada consulta en frances coloquial se codifica con `query: ` y se devuelven los 5 articulos mas similares. Es exactamente el escenario para el que existe el ajuste y donde se mide un recall@5 del 67 % solo con embeddings.
- Primer nivel de un RAG juridico sin framework: el modelo actua como recuperador barato (117 millones de parametros) delante de un re-ranker cross-encoder y de un LLM que redacta la respuesta, tal como se hace en `rag-droit-du-travail`.
- Atencion de primera linea en un sindicato o servicio de informacion laboral: la pregunta del afiliado se traduce a un listado de articulos candidatos que un asesor humano revisa, reduciendo el tiempo de localizacion frente a la busqueda por palabras clave.
- Enrutado de consultas a la rama correcta: preguntas sobre vacaciones, jornada, despido o vestuario se clasifican de forma indirecta comparando el embedding de la consulta con centroides de clusters de articulos; es util para derivar tickets sin llamar a un modelo generativo.
- Deteccion de duplicados y consistencia en una base documental interna: articulos o clausulas de convenio repetidos en un corpus se agrupan por similitud coseno alta; el ajuste ayuda porque ha aprendido a separar articulos cercanos como el tiempo de trabajo efectivo frente al tiempo de habillage.
- Evaluacion comparativa de variantes de recuperador jursimo: sirve como linea base reducida para probar reescritura de consultas con LLM (paso de 70 % a 93 % de recall@5 con re-ranking y reescritura) antes de invertir en modelos mayores.
- Re-escritura inversa en sistemas de calidad: dada una respuesta o cita legal, se recuperan las preguntas coloquiales mas cercanas para comprobar que el par recuperado es coherente con el lenguaje del usuario.

## Benchmarks y rendimiento

Tabla publicada en la model card. Metrica: recall@5, es decir, si el articulo esperado aparece entre los 5 primeros de un corpus de 457 articulos, sobre 30 preguntas reservadas.

| Configuracion | multilingual-e5-small | e5-small-travail |
|---|---|---|
| Solo embeddings | 50 % | 67 % |
| Embeddings + re-ranking con cross-encoder | 53 % | 70 % |
| Re-ranking + reescritura de consulta con LLM (media de 3 ejecuciones) | 77 % | 93 % |

Notas sobre la medicion: el conjunto de test tiene 30 preguntas (cada pregunta vale 3,33 puntos porcentuales), la mayoria fueron redactadas por un LLM y solo parcialmente revisadas a mano, y las preguntas versan sobre los mismos 457 articulos que se usaron para entrenar. No hay MMLU, HumanEval, GSM8K ni resultados de BEIR o MTEB, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM para inferencia en fp32: unos 0,47 GB solo de pesos; la matriz de activaciones para lotes de frases cortas es pequena. La ejecucion real quedo demostrada en una GPU de portatil de 6 GB durante el entrenamiento completo.
- En fp16: aproximadamente 0,24 GB de pesos.
- GPU recomendadas: cualquiera con 6 GB o mas; el propio autor entrenó en una GPU de 6 GB. Para inferencia basta con una GPU consumer (GTX 1660, RTX 2060/3060/4060) o incluso CPU.
- Cabe en GPU consumer sin problemas; tambien en entornos sin GPU, incluido un Raspberry Pi para volumenes bajos, aunque no hay latencias publicadas.
- Opciones de despliegue: sentence-transformers en Python, text-embeddings-inference (etiquetado como compatible en el Hub), endpoints de Hugging Face; al ser un encoder BERT de 117 millones de parametros tambien es exportable a ONNX u otros runtimes de inferencia de sentence-transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. La unica cifra temporal publicada es la del entrenamiento: aproximadamente 3 minutos en una GPU de 6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@5 (misma evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e5-small-travail | 117.653.760 | no disponible | 67 % (solo embeddings) / 93 % (con re-ranking y reescritura) | MIT | Hugging Face, `Mohamad04/e5-small-travail` |
| intfloat/multilingual-e5-small | 117.653.760 | no disponible | 50 % / 77 % | MIT | Hugging Face, ampliamente usado |
| multilingual-e5-base / e5-large | no disponible en la informacion | no disponible | no evaluado en esta tabla | MIT (modelos E5) | Hugging Face |
| cross-encoder de re-ranking | no disponible | no disponible | actua como segunda etapa, no comparable en la misma metrica | no disponible | no disponible |

La comparativa relevante es contra el modelo base: mismo tamano, misma licencia y misma arquitectura, con una mejora de 17 puntos en recall@5 solo con embeddings y de 16 puntos en la configuracion mas completa. Frente a modelos E5 de mayor tamano, no hay mediciones en la informacion disponible; el compromiso observado es claro (3 minutos de entrenamiento en 6 GB) frente al coste de un re-ranker o un modelo mayor.

## Limitaciones y advertencias

- Muestra de evaluacion minima: 30 preguntas; cada acierto o fallo mueve 3,33 puntos de recall@5, por lo que las diferencias publicadas tienen alta varianza.
- Sobreajuste al corpus de entrenamiento: el modelo se entreno y se evaluo sobre preguntas relacionadas con los mismos 457 articulos del *Code du travail*. No hay ninguna medicion sobre articulos distintos, otros codigos ni otros idiomas.
- Etiquetas sinteticas: la mayoria de las preguntas de test se redactaron con LLM y solo se comprobaron a mano en parte; el autor lo declara como limitacion explicita.
- Es un proyecto de estudiante, no un producto: no existe soporte, versionado de datos ni garantia de mantenimiento, y la model card indica que "no es asesoramiento juridico".
- Dependencia del protocolo E5: sin los prefijos `query: ` y `passage: ` los resultados pueden degradarse; es un error de integracion frecuente.
- No es un generador: no produce respuestas ni citas, no verifica juridicamente lo recuperado y un fallo de recuperacion se propaga al sistema. No debe usarse como unico filtro en decisiones laborales.
- El campo de idiomas declara solo frances: el rendimiento en castellano u otros idiomas no esta medido.
- Sesgos: no disponibles en la informacion proporcionada. No hay analisis de sesgo por genero, colectivo ni tipo de contrato, ni de cobertura desigual de los articulos.
- Licencia MIT: permisiva, permite uso comercial con atribucion y sin garantia; los datos de entrenamiento sintetico generados con `gpt-5.4-mini` pueden tener restricciones propias derivadas de los terminos del proveedor que genero las preguntas, no documentadas en la model card.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Mohamad04/e5-small-travail
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio del RAG donde se usa: https://github.com/Mohamad04/rag-droit-du-travail
- Documentacion de sentence-transformers: https://www.sbert.net
- Paper de E5 (modelo base): no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
