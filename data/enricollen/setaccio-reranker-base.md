# enricollen/setaccio-reranker-base

## Resumen

Setaccio es un reranker (cross-encoder) monolingue en italiano desarrollado por enricollen. Su funcion es reordenar los candidatos devueltos por un recuperador de primera etapa (BM25, un modelo denso de embeddings o una fusion de ambos) en pipelines de busqueda y de generacion aumentada por recuperacion (RAG). Se construye sobre Italian-ModernBERT-base y se entrena exclusivamente con Nostrano, un corpus de recuperacion en italiano nativo generado a partir de textos escritos originalmente en esa lengua (Wikipedia y legislacion nacional de Normattiva), no traducidos del ingles.

El modelo se destila de un profesor de 8B (Nemotron-3.5-Rerank-8B) mediante destilacion listwise: aprende el ordenamiento completo que el profesor asigna a cada consulta sobre su pasaje positivo y 10 negativos duros. Con 135 millones de parametros, el autor afirma que iguala al mejor reranker multilingue de hasta unos 300 millones de parametros en benchmarks publicos en italiano y que es 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU.

Es relevante para quien construye sistemas de recuperacion en italiano y necesita un reranker compacto, rapido y con licencia permisiva (Apache 2.0) que quepa en infraestructura modesta. El autor es explicito: no es estado del arte global, y los rerankers de 4 a 13 veces mas grandes siguen por delante, sobre todo en dominios generales y en JuriFindIT. El modelo se publica junto a un articulo (arXiv:2612.08384) que describe el dataset, el entrenamiento y la evaluacion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT (encoder transformer, base) |
| Parametros totales | 135.499.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenado y evaluado con pares truncados a 512 tokens |
| Tipos de cuantizacion | INT8 (usada en la demo del navegador); bf16 y float32 en evaluacion; no se detallan otras en la informacion disponible |
| Idiomas soportados | Italiano (monolingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Setaccio es un cross-encoder: recibe un par (consulta, pasaje) y produce una puntuacion de relevancia, sin prefijo ni instruccion. Se apoya en Italian-ModernBERT-base, un encoder de la familia ModernBERT adaptado al italiano, con 135 millones de parametros. El modelo base admite hasta 8.192 tokens, pero el entrenamiento y la evaluacion se hicieron con pares truncados a 512 tokens, por lo que el autor recomienda pasajes de hasta unas 400 palabras y advierte que las entradas mas largas no estan probadas.

El entrenamiento usa solo el dataset Nostrano, generado a partir de Wikipedia y legislacion italiana de Normattiva en su lengua original. La innovacion principal es la destilacion listwise desde Nemotron-3.5-Rerank-8B: en lugar de aprender etiquetas binarias, el modelo aprende el ordenamiento completo que el profesor asigna a un pasaje positivo y 10 negativos duros por consulta. No se mencionan en la informacion disponible detalles sobre RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Reordenamiento de pasajes para una consulta dada en tareas de recuperacion de informacion y RAG.
- Puntuacion de pares (consulta, pasaje) mediante cross-encoder, con salida de logits (mayor valor, mayor relevancia).
- Integracion con la libreria sentence-transformers mediante `CrossEncoder` y con Transformers mediante `AutoModelForSequenceClassification`.
- Funcionamiento monolingue en italiano, con datos nativos no traducidos.
- Rendimiento destacado en texto legal y en preguntas de razonamiento, segun el autor.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo de ranking, no generativo.

## Casos de uso

- RAG sobre documentacion legal italiana: el modelo reordena los fragmentos recuperados por BM25 o un recuperador denso antes de pasarlos al generador, y rinde especialmente bien en derecho de la UE (NanoMuPLeR-it) y en preguntas de casos practicos.
- Busqueda interna en empresas italianas: se coloca como segunda etapa sobre un indice BM25 existente para mejorar la precision del top 10 sin reindexar todo el corpus.
- Atencion al cliente con base de conocimiento en italiano: reordena articulos de ayuda y FAQ recuperados para que el fragmento mas relevante llegue primero al modelo generativo.
- Recuperacion sobre Wikipedia en italiano: util para asistentes de consulta y sistemas de preguntas y respuestas con documentos largos truncados a 512 tokens.
- Filtrado de candidatos en pipelines de busqueda federada: al ser rapido en CPU (2,3 veces mas rapido que bge-reranker-v2-m3), permite reordenar en entornos sin GPU.
- Prototipado y demos en el navegador: la version INT8 cuantizada permite ejecutar el modelo localmente en el navegador, util para validar el comportamiento del ranking antes de desplegar.
- Evaluacion de calidad de recuperadores: sirve como reranker de referencia para comparar la primera etapa (BM25 frente a denso) en proyectos en italiano.

## Benchmarks y rendimiento

La evaluacion reordena los mismos 50 candidatos por consulta (top 100 de BM25 con stemmer italiano y top 100 de bge-m3, fusionados con reciprocal rank fusion), con entradas truncadas a 512 tokens, pesos en bf16 y metrica nDCG@10 con relevancia binaria. La informacion proporcionada incluye la tabla de resultados de forma parcial: solo consta la fila de la primera etapa (BM25 + bge-m3), con 0,565 en NanoBEIR-it y 0,893 en NanoMuPLeR-it. Los valores del propio Setaccio y de los modelos comparados no estan disponibles en el extracto recibido.

| Modelo | Parametros | NanoBEIR-it | NanoMuPLeR-it | JuriFindIT | MLDR-it | Media publica | Test A | Test B |
|---|---|---|---|---|---|---|---|---|
| Primera etapa (BM25 + bge-m3) | no aplica | 0,565 | 0,893 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Setaccio reranker base | 135M | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Segun el autor, el modelo iguala al mejor reranker multilingue de hasta unos 300 millones de parametros en benchmarks publicos en italiano, esta a la altura de la mayoria de rerankers de 0,6 a 1,7B en NanoMuPLeR-it (solo Nemotron-3.5-Rerank-1B es claramente mejor) y empata con el mejor modelo evaluado en su test de preguntas de razonamiento (Test B). Los rerankers de 4 a 13 veces mas grandes siguen por delante en dominios generales y en JuriFindIT.

## Requisitos de hardware

- VRAM estimada: unos 0,3 GB en bf16 para los 135M de parametros, mas el coste de activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100 o H100 con batching; en consumer, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU consumer: si, sin problema, incluidas tarjetas de gama baja.
- CPU: viable en produccion; el autor indica que es 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU.
- Opciones de despliegue: sentence-transformers, Transformers, text-embeddings-inference (declarado compatible con endpoints), y cuantizacion INT8 para ejecucion local en navegador.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; en GPU, bf16 ofrece la misma calidad que float32 (diferencia media de nDCG@10 de 0,001) y es unas 2,5 veces mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Setaccio reranker base | 135M | 8.192 en base; 512 entrenado | Italiano | Apache 2.0 | Destilado de un profesor de 8B; rapido en CPU |
| bge-reranker-v2-m3 | no disponible en la informacion | no disponible | Multilingue | no disponible en la informacion | Referencia de velocidad en CPU; Setaccio es 2,3 veces mas rapido |
| Nemotron-3.5-Rerank-1B | 1B | no disponible | no disponible | no disponible | Claramente mejor que Setaccio en NanoMuPLeR-it segun el autor |
| Nemotron-3.5-Rerank-8B | 8B | no disponible | no disponible | no disponible | Profesor usado para la destilacion listwise |

## Limitaciones y advertencias

- No es estado del arte global: los rerankers de 4 a 13 veces mas grandes siguen por delante, especialmente en NanoBEIR-it (dominio general) y en JuriFindIT.
- Monolingue en italiano: no esta pensado ni evaluado para otros idiomas.
- Contexto efectivo limitado a 512 tokens en entrenamiento y evaluacion; aunque el modelo base admite 8.192, las entradas mas largas no estan probadas.
- Las puntuaciones no son probabilidades calibradas: solo sirven para ordenar pasajes de una misma consulta; no usar un umbral fijo entre consultas sin validarlo con datos propios.
- Riesgo de alucinacion no aplica directamente al ser un modelo de ranking, pero un mal ordenamiento puede degradar la calidad del generador en un pipeline RAG.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al entrenarse con Wikipedia y legislacion italiana, puede heredar los sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Italian-ModernBERT-base) y del dataset Nostrano.
- La demo del navegador usa una version INT8 cuantizada, por lo que sus puntuaciones pueden diferir del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enricollen/setaccio-reranker-base
- Modelo base: https://huggingface.co/DeepMount00/Italian-ModernBERT-base
- Dataset Nostrano: https://huggingface.co/datasets/enricollen/nostrano
- Articulo (arXiv:2612.08384): https://arxiv.org/abs/2612.08384
- Demo en el navegador: https://huggingface.co/spaces/enricollen/Setaccio-demo
- Profesor de destilacion: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Recuperador denso de referencia: https://huggingface.co/BAAI/bge-m3
