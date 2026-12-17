# KRLabsOrg/verbatim-rag-ultrabert-380m

## Resumen

verbatim-rag-ultrabert-380m es un modelo de extraccion de evidencia (token classification) desarrollado por KRLabsOrg, afinado a partir del encoder dmis-lab/UltraBERT-380M. Su funcion es recibir una pregunta y un documento —potencialmente muy largo— y marcar los fragmentos exactos (spans) del documento que responden a la pregunta o la sustentan, de modo que un sistema RAG pueda citar la fuente literalmente en lugar de parafrasearla.

Se trata de un especialista de tarea unica con 377,5 millones de parametros y una ventana de 32.768 tokens por pasada, disenado especificamente para documentos largos como articulos cientificos completos, contratos y paginas de Wikipedia. Su relevancia actual radica en que aborda uno de los puntos debiles de los sistemas RAG: la trazabilidad y verificabilidad de las respuestas, permitiendo extraer la evidencia verbatim en una sola pasada sobre el documento.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y codigo de modelado propio incluido en el repositorio (requiere `trust_remote_code=True` y transformers 5). Esta orientado principalmente al ingles, aunque incorpora entrenamiento en versiones traducidas a 18 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT-380M), clasificador binario de tokens sobre los tokens del documento |
| Parametros totales | 377.539.586 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por ventana; documentos mas largos se dividen en ventanas solapadas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles primero; entrenado tambien con versiones traducidas a 18 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | dmis-lab/UltraBERT-380M |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT-380M adaptado como clasificador binario de tokens: cada token del documento recibe una probabilidad de pertenecer a un span de evidencia. La pregunta y el documento se codifican como un par (pregunta primero). Los tokens con probabilidad igual o superior al umbral forman runs; los runs de menos de 10 caracteres se descartan y los separados por 20 caracteres o menos se fusionan. El repositorio incluye dos umbrales calibrados sobre el split de desarrollo: 0,1 para documentos de hasta 2.048 tokens y 0,15 para documentos mas largos, porque el modelo es menos confiado en entradas largas.

El entrenamiento consta de dos etapas. La primera: 2 epocas (9.944 pasos) desde dmis-lab/UltraBERT-380M sobre KRLabsOrg/verbatim-spans train (spans plateados de ACL-Verbatim, RAGBench y filas de salida de herramienta de squeez) mas versiones traducidas automaticamente de esas filas en 18 idiomas, con AdamW a lr 2e-5 y ventanas de hasta 32.768 tokens. La segunda: 1 epoca a lr 1e-5 (warmup del 5 %, decaimiento lineal) sobre documentos largos con spans de evidencia, incluyendo el split de entrenamiento de QASPER (articulos completos), CUAD (contratos completos), ContractNLI (NDAs completos) y paginas completas de Wikipedia (Natural Questions).

## Capacidades

- Extraccion de spans de evidencia verbatim: dado un par pregunta-documento, devuelve los intervalos de caracteres (inicio y fin) del documento que responden o sustentan la respuesta.
- Deteccion de spans a nivel de token con post-procesado configurable (descarte de runs cortos, fusion de runs proximos).
- Procesamiento de documentos largos en una sola ventana de hasta 32.768 tokens, con segmentacion en ventanas solapadas para documentos mayores.
- Umbrales diferenciados para entradas cortas y largas, calibrados en desarrollo.
- Capacidad multilingue limitada: entrenamiento con datos traducidos a 18 idiomas, aunque el rendimiento es claramente inferior al ingles.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio: es un extractor de evidencia de tarea unica.

## Casos de uso

- Respuestas citadas en RAG: enviar la pregunta del usuario y el documento recuperado; el modelo devuelve los spans de caracteres que deben citarse como evidencia, permitiendo que el sistema generador muestre la fuente literal en lugar de una parafrasis.
- Resaltado de evidencia en articulos cientificos: con una pregunta y un paper completo (hasta 32.768 tokens por ventana), se obtienen los pasajes que la responden, util para revisiones sistematicas y lectura asistida.
- Revision de contratos: con una pregunta como "cual es el plazo de preaviso?" y un contrato completo, el modelo localiza las clausulas relevantes; fue entrenado con contratos completos de CUAD y ContractNLI.
- Verificacion de respuestas contra su fuente: extraer los spans de evidencia para la pregunta y compararlos con lo que afirma la respuesta generada, como comprobacion de fidelidad en pipelines de auditoria.
- Construccion de conjuntos de datos de evaluacion: generar automaticamente spans de evidencia plateados sobre corpus largos para entrenar o evaluar otros componentes del pipeline RAG.
- Indexacion y resaltado en buscadores documentales: marcar en la interfaz del usuario los fragmentos exactos de un documento largo que justifican un resultado de busqueda.
- Analisis de documentacion tecnica y normativa: localizar pasajes concretos en manuales o normativas extensas sin necesidad de trocear el documento en fragmentos pequenos que pierdan contexto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| ACL-Verbatim ingles (100 filas gold, protocolo word-F1) | 57,4 word-F1 | 53,6 para acl-verbatim-modernbert; 48,7 para el mejor extractor LLM (GLM-5) |
| QASPER, papers completos (1.141 preguntas) | 56,8 word-F1 | No es zero-shot: el split de entrenamiento de QASPER se uso en el entrenamiento |
| Media en 18 versiones traducidas del test set | 30,4 word-F1 | 47,1 para el modelo multilingue verbatim-rag-mmbert-base |
| ACL-Verbatim ingles (evaluacion head-to-head con regla uniforme de documento largo) | 57,29 | 57,17 (audit-small), 54,40 (audit-large), 54,47 (audit-9b) |
| QASPER papers completos (misma evaluacion head-to-head) | 56,80 | 48,49 (audit-small), 57,36 (audit-large) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 377,5 millones de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 1,5 GB, y en fp16/bf16 aproximadamente 0,75 GB, mas el coste de activaciones y atencion para ventanas de hasta 32.768 tokens, que puede ser sustancial.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de modelo, cabe en GPUs de consumo, pero la ventana de 32.768 tokens condiciona la memoria necesaria.
- Cabe en GPU consumer: si, por tamano de pesos; la viabilidad con ventanas maximas depende de la memoria disponible para activaciones.
- Opciones de despliegue: transformers 5 (probado con 5.16.1) y torch 2.8, con `trust_remote_code=True`; el repositorio incluye `inference.py` que devuelve spans de caracteres. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ACL-Verbatim / QASPER) | Licencia | Notas |
|---|---|---|---|---|---|
| verbatim-rag-ultrabert-380m | 377,5 M | 32.768 tokens | 57,4 / 56,8 word-F1 | Apache-2.0 | Especialista de tarea unica |
| acl-verbatim-modernbert | No disponible | No disponible | 53,6 / no disponible | No disponible | Baseline citado en la model card |
| verbatim-rag-mmbert-base | No disponible | No disponible | 47,1 en las 18 versiones traducidas (frente a 30,4) | No disponible | Alternativa multilingue |
| audit-small / audit-large / audit-9b | No disponible | No disponible | 57,17 / 54,40 / 54,47 en ACL-Verbatim; 48,49 / 57,36 / no disponible en QASPER | No disponible | Modelos de auditoria de KRLabsOrg que responden la misma pregunta de evidencia como una de sus comprobaciones |

## Limitaciones y advertencias

- El resultado de 56,8 word-F1 en QASPER no es zero-shot: el split de entrenamiento de QASPER se utilizo durante el entrenamiento, por lo que la cifra esta optimista respecto a documentos completamente nuevos.
- Rendimiento multilingue bajo: 30,4 word-F1 de media en las 18 versiones traducidas del test set, frente a 47,1 del modelo multilingue verbatim-rag-mmbert-base. El modelo es ingles primero.
- El umbral de decision depende de la longitud de la entrada (0,1 hasta 2.048 tokens, 0,15 por encima); un umbral mas bajo intercambia precision por recall.
- Documentos de mas de 32.768 tokens se dividen en ventanas solapadas y los spans se unen, lo que puede introducir artefactos en los bordes de ventana.
- Parte de los datos de entrenamiento son spans plateados (etiquetados por modelo, no a mano), lo que puede propagar sesgos del etiquetador.
- Requiere transformers 5 y `trust_remote_code=True`, con codigo de modelado propio en el repositorio: hay que revisar y fijar la version del codigo remoto antes de desplegar en produccion.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- No se han publicado datos de sesgos, tasas de alucinacion (no aplica directamente a un extractor) ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRLabsOrg/verbatim-rag-ultrabert-380m
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Modelo relacionado (audit checker): https://huggingface.co/KRLabsOrg/audit-small
- Dataset de entrenamiento citado: KRLabsOrg/verbatim-spans (no se proporciona URL en la informacion disponible)
