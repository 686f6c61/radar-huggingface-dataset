# editrig/context-search

## Resumen

`editrig/context-search` es un repositorio de Hugging Face publicado por Editrig que contiene una copia sin modificar del export ONNX en precisión fp32 del modelo de embeddings `intfloat/multilingual-e5-small`. No se trata de un modelo entrenado por Editrig: el propio autor indica que los ficheros son copias exactas del repositorio oficial de Microsoft (`intfloat/multilingual-e5-small`, revisión `614241f622f53c4eeff9890bdc4f31cfecc418b3`), concretamente `onnx/model.onnx` y `onnx/tokenizer.json`. Editrig lo utiliza para la búsqueda semántica en el índice de contexto de su asistente, ejecutándolo con ONNX Runtime sobre GPU.

El modelo subyacente es un encoder de frases multilingüe derivado de XLM-RoBERTa, con 384 dimensiones de embedding y una ventana máxima de 512 tokens, que cubre aproximadamente 100 idiomas. Su función es la extracción de características (`feature-extraction`): convertir texto en vectores densos para recuperación semántica, clustering, deduplicación o reranking.

Su relevancia práctica es de despliegue: al ofrecer un ONNX fp32 listo para ONNX Runtime, simplifica la integración en pipelines de búsqueda vectorial sin depender de PyTorch, y su licencia MIT permite uso comercial sin restricciones. El repositorio ocupa unos 0,5 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, familia E5) |
| Parametros totales | no disponible (modelo base `multilingual-e5-small`; el export ONNX fp32 pesa 470.268.510 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (unico formato incluido en este repositorio) |
| Idiomas soportados | multilingue (aproximadamente 100 idiomas, segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) + tokenizer en JSON (XLM-RoBERTa SentencePiece) |
| Dimension de embedding | 384 |
| Libreria | ONNX Runtime |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo base `intfloat/multilingual-e5-small` es un encoder transformer de la familia XLM-RoBERTa, entrenado por Microsoft Research dentro de la linea E5 (EmbEddings from bidirEctional Encoder rEpresentations). La arquitectura es un encoder bidireccional estándar que produce representaciones de frase mediante pooling sobre la salida del encoder; el resultado es un vector de 384 dimensiones por texto de entrada, con un límite de 512 tokens.

Este repositorio concreto no aporta entrenamiento ni ajuste adicional: según la model card, los ficheros son copias literales del export ONNX fp32 oficial y del tokenizer del repositorio upstream, con hashes SHA-256 documentados (`ca456c06...` para `model.onnx` y `0b44a9d7...` para `tokenizer.json`). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el informe técnico de referencia es "Multilingual E5 Text Embeddings: A Technical Report" (arXiv:2402.05672, 2024), de Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang, Rangan Majumder y Furu Wei.

## Capacidades

- Generacion de embeddings de texto multilingues de 384 dimensiones para busqueda semantica y recuperacion.
- Extraccion de caracteristicas (`feature-extraction`) sobre textos de hasta 512 tokens.
- Soporte de aproximadamente 100 idiomas, incluyendo familias latinas, germánicas, eslavas, asiaticas y otras, segun la model card.
- Uso como encoder para similitud coseno, clustering, deduplicacion y reranking.
- Ejecucion mediante ONNX Runtime, con soporte declarado por el autor para GPU.
- No es un modelo generativo: no produce texto, no hace razonamiento autoregresivo, no soporta tool calling ni function calling, ni agentes multi-paso.
- No dispone de modo de vision, audio ni modo "thinking".
- No se documenta soporte nativo de instrucciones de tarea (prompt de instruccion) en este repositorio; la model card no lo menciona.

## Casos de uso

- Busqueda semantica en indices de contexto de asistentes: el modelo genera embeddings de 384 dimensiones para fragmentos de hasta 512 tokens, lo que permite recuperar pasajes relevantes por similitud coseno en lugar de coincidencia exacta de palabras; es el uso declarado por Editrig.
- Recuperacion aumentada (RAG) multilingue: indexar documentos en varios idiomas y consultar en otro distinto usando un unico espacio vectorial, gracias a la cobertura de unos 100 idiomas del modelo base.
- Deduplicacion de contenidos: calcular embeddings de articulos, tickets o registros y agrupar los que superan un umbral de similitud para eliminar duplicados o casi duplicados.
- Clasificacion y enrutado de tickets de soporte: convertir cada mensaje en un vector y asignarlo a la cola o categoria mas cercana mediante un clasificador ligero sobre los embeddings, sin necesidad de un LLM generativo.
- Reranking de resultados de busqueda: usar la similitud entre consulta y candidatos como segunda fase de ordenacion tras una recuperacion inicial por BM25 o por otro indice vectorial.
- Deteccion de similitud entre documentos legales o contractuales: comparar clausulas o versiones de un texto y localizar secciones equivalentes entre idiomas.
- Filtrado previo en pipelines de moderacion o recomendacion: generar embeddings de publicaciones o items y calcular vecinos cercanos para recomendar o agrupar contenido tematicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye metricas (MTEB, MIRACL, etc.) ni comparativas numericas; solo remite al informe tecnico arXiv:2402.05672 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el export es fp32 y pesa 470.268.510 bytes (unos 470 MB); en GPU se recomienda al menos 1-2 GB de VRAM libres para pesos, activaciones y overhead de ONNX Runtime, aunque el valor exacto no esta documentado.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor indica que Editrig lo ejecuta con ONNX Runtime sobre GPU, sin especificar modelo de GPU.
- Cabe en GPU de consumo: si, por el tamano del fichero (menos de 0,5 GB en fp32), es compatible con GPUs de consumo con al menos 1-2 GB de VRAM, aunque no se documenta una lista concreta.
- Opciones de despliegue: ONNX Runtime (uso declarado por el autor); al ser un export ONNX estandar, tambien es teoricamente desplegable con servidores compatibles con ONNX, aunque no se documentan integraciones concretas (vLLM, llama.cpp, Ollama o TGI no aplican a un encoder de embeddings de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `editrig/context-search` (copia de `multilingual-e5-small`) | no disponible (repo de 0,5 GB en fp32) | 512 tokens | 384 | MIT | ONNX | Copia sin modificar del export oficial; ~100 idiomas |
| `intfloat/multilingual-e5-small` (upstream) | no disponible | 512 tokens | 384 | MIT | PyTorch y ONNX | Repositorio original de Microsoft; misma arquitectura y pesos |
| `intfloat/multilingual-e5-base` | no disponible | 512 tokens | 768 | MIT | PyTorch y ONNX | Version mayor de la misma familia; mayor dimension de embedding |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | no disponible | 128 tokens (segun su model card habitual) | 384 | Apache 2.0 | PyTorch, ONNX | Alternativa multilingue popular; contexto mas corto |

Los datos de parametros de los modelos comparables no se detallan en la informacion proporcionada; la comparativa se limita a los atributos documentados en las fichas publicas conocidas.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni genera texto; solo produce embeddings.
- Ventana de contexto limitada a 512 tokens: los documentos mas largos deben trocearse antes de la indexacion, lo que puede perder contexto entre fragmentos.
- El repositorio no introduce mejoras sobre el modelo base: cualquier limitacion de `multilingual-e5-small` se hereda integramente.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperacion erronea cuando los textos son muy cortos, ambiguos o estan fuera de dominio.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al ser un modelo multilingue entrenado con datos web, puede reflejar sesgos de esos corpus.
- Cobertura linguistica: la model card declara unos 100 idiomas, pero el rendimiento puede variar mucho entre idiomas mayoritarios y minoritarios; no se aportan metricas por idioma.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al ser una copia, conviene conservar el aviso de licencia y la referencia al repositorio upstream.
- El autor advierte explicitamente de que no es un export propio de Editrig y de que nada fue entrenado ni modificado por ellos; para produccion conviene verificar los hashes SHA-256 publicados frente a los del repositorio oficial.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta: no hay evidencia comunitaria de uso ni soporte activo.
- Solo se distribuye fp32; no se incluyen variantes cuantizadas (int8, fp16) en este repositorio, lo que puede ser relevante si se busca reducir huella de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/context-search
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Revision del modelo base citada: `614241f622f53c4eeff9890bdc4f31cfecc418b3`
- Paper de referencia: https://arxiv.org/abs/2402.05672 ("Multilingual E5 Text Embeddings: A Technical Report", 2024)
- Sitio del autor: https://editrig.app
