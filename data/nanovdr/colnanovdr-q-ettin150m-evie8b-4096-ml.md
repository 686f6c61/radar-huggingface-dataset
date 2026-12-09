# nanovdr/ColNanoVDR-Q-Ettin150M-EVIE8B-4096-ML

## Resumen

ColNanoVDR-Q-Ettin150M-EVIE8B-4096-ML es una torre de consulta (query tower) destilada para recuperación visual de documentos (Visual Document Retrieval, VDR) multi-vector. Sustituye el codificador de consultas de miles de millones de parámetros de un recuperador VDR multi-vector por un pequeño encoder solo de texto de 150M parámetros, dejando intacto el lado del documento. El modelo lo desarrolla el autor nanovdr y se publica bajo licencia Apache 2.0.

La innovación clave es la destilación sin documentos: el estudiante reproduce las embeddings de tokens de consulta del profesor bajo un objetivo de transporte óptimo (OTW), de modo que nunca se codifica una imagen de página ni se utiliza una etiqueta de relevancia. En tiempo de servicio, el índice de páginas existente del profesor se puntúa con MaxSim sin cambios y, al no haber torre de visión en la ruta de consulta, una consulta puede codificarse en CPU.

Esta torre está dirigida a tencent/EVIE-8B, el recuperador insignia de EVIE con 8.4B parámetros y una proyección única de 4096 dimensiones. Conserva el 94.0% del NDCG@5 y el 94.0% del NDCG@10 del profesor en ViDoRe v3. Es relevante porque reduce drásticamente el coste de inferencia en la ruta de consulta de un sistema de búsqueda documental, manteniendo una calidad de recuperación próxima a la del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, Ettin encoder) con proyección lineal sin sesgo a 4096-d, normalización L2 por token y cabecera de pesos aprendidos |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés y cinco lenguas europeas de escritura latina (mezcla multilingüe de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder Ettin (jhu-clsp/ettin-encoder-150m), un transformer encoder de tipo ModernBERT. Sobre él se aplica una proyección lineal sin sesgo a 4096 dimensiones, seguida de una normalización L2 por token y una cabecera de pesos aprendidos (una capa lineal sobre los estados ocultos previos a la proyección, con softmax sobre los tokens de la consulta). Cada token se escala por su peso, por lo que los vectores emitidos no son de longitud unitaria y sus normas suman 1 por consulta. Los tokens especiales se excluyen del scoring.

El entrenamiento usa el dataset nanovdr/NanoVDR-Train, con 1.49M consultas (711K en inglés más 778K traducciones automáticas a cinco lenguas europeas de escritura latina). Solo se utiliza el texto de la consulta; las embeddings de consulta de EVIE-8B se cachean una vez, de modo que el profesor nunca se ejecuta durante el entrenamiento. La pérdida es OTW: se trata cada lado como un conjunto ponderado sobre la esfera unitaria y se minimiza el coste de transporte óptimo entrópico entre ellos bajo c(s,t) = 1 - <s,t>, con un peso aprendido por token del estudiante. Los ajustes son eps = 0.05, 50 iteraciones de Sinkhorn, AdamW one-cycle, LR máximo 3e-4, 3% de warmup, batch efectivo de 1024 (128 por GPU x 2 GPUs x 4 de acumulación) y 10 épocas.

## Capacidades

- Generación de embeddings de consulta multi-vector para recuperación visual de documentos: produce un conjunto de vectores de 4096 dimensiones por consulta, puntuables con MaxSim contra índices de páginas del profesor.
- Codificación de consultas en CPU: al no incluir torre de visión en la ruta de consulta, no requiere GPU para codificar consultas.
- Multilingüe: entrenado con consultas en inglés y cinco lenguas europeas de escritura latina.
- Compatible con sentence-transformers (MultiVectorEncoder) y con text-embeddings-inference.
- Integración con el índice de páginas de EVIE-8B (1024 tokens visuales por página) sin necesidad de reindexar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representación, no generativo.
- No soporta visión, audio ni modo thinking.

## Casos de uso

- Búsqueda documental empresarial: se indexan las páginas una vez con EVIE-8B y cada consulta se codifica en CPU con este modelo, lo que permite desplegar la ruta de consulta en servidores sin GPU y mantener la calidad de recuperación cerca del profesor.
- Atención al cliente sobre base documental: consultas de usuarios en varios idiomas europeos se codifican y se puntúan contra un índice de manuales y FAQs, reduciendo el coste por consulta al eliminar el modelo de 8.4B de la ruta en línea.
- Recuperación aumentada (RAG) sobre documentos escaneados: recupera páginas relevantes por su contenido visual sin OCR previo, ya que el índice lo genera el profesor sobre imágenes de página.
- Archivística y gestión documental: búsqueda semántica sobre corpus de facturas, contratos o informes escaneados, con la consulta codificada en hardware modesto.
- Sistemas de búsqueda multilingües: al cubrir inglés y cinco lenguas latinas, permite consultas en distintos idiomas contra un único índice de páginas.
- Prototipado e investigación en VDR: al ser un modelo pequeño (0.6 GB de repo) y Apache 2.0, sirve para experimentar con destilación sin documentos y late interaction sin grandes recursos.
- Despliegue en entornos con latencia estricta: la codificación de consulta en CPU reduce la latencia y el coste frente a ejecutar el profesor de 8.4B por consulta.

## Benchmarks y rendimiento

La model card reporta resultados en ViDoRe v3 (8 datasets públicos, todos los idiomas de consulta), con páginas codificadas por EVIE-8B a 1024 tokens visuales. Las columnas del profesor puntúan con las consultas de EVIE y las del estudiante con las de ColNanoVDR, de modo que todo el error se atribuye a la torre de consulta.

| Métrica | EVIE-8B (profesor) | ColNanoVDR (estudiante) |
|---|---|---|
| NDCG@5 en ViDoRe v3 | referencia | 94.0% del profesor |
| NDCG@10 en ViDoRe v3 | 66.44 (medido con su harness; 66.75 en el informe de EVIE) | 94.0% del profesor |

Los resultados por dataset individual no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 149M parámetros y un repo de 0.6 GB; en la ruta de consulta puede ejecutarse en CPU, sin GPU.
- GPU recomendadas: no requiere GPU para codificar consultas; si se usa GPU, cualquier tarjeta con suficiente memoria para 0.6 GB de pesos es suficiente.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3090, etc.) e incluso en CPU.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder), text-embeddings-inference; requiere sentence-transformers >= 6.0 y transformers >= 5.0 (probado con 6.1 y 5.13.1).
- Latencia y throughput: no disponibles en la información proporcionada.
- El indexado de páginas requiere ejecutar EVIE-8B (8.4B parámetros) una vez, offline, con GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| ColNanoVDR-Q-Ettin150M-EVIE8B-4096-ML | 149M | no disponible | Torre de consulta destilada para EVIE-8B | Apache 2.0 |
| ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML | no disponible | no disponible | Torre de consulta destilada para EVIE-4.5B (2048-d) | no disponible |
| tencent/EVIE-8B (profesor) | 8.4B | no disponible | Recuperador VDR multi-vector completo | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Una torre solo es válida con el profesor del que fue destilada: este modelo exige páginas indexadas por tencent/EVIE-8B.
- Es un modelo de representación de consultas, no generativo: no produce texto ni responde preguntas por sí mismo.
- Debe pasarse la consulta en bruto, sin prefijo de instrucción, y no renormalizar la salida, ya que los pesos de token aprendidos están plegados en las normas de los vectores.
- La cobertura lingüística se limita al inglés y cinco lenguas europeas de escritura latina; otras lenguas no están garantizadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, aunque errores de recuperación pueden propagarse a sistemas RAG posteriores.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del profesor EVIE-8B para el indexado.
- El rendimiento medido depende de la configuración de indexado (1024 tokens visuales por página); otras configuraciones pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanovdr/ColNanoVDR-Q-Ettin150M-EVIE8B-4096-ML
- Página del proyecto: https://ryenhails.github.io/NanoVDR/
- Paper: https://arxiv.org/abs/2609.34899
- Modelos del autor: https://huggingface.co/nanovdr
- Código: https://github.com/Ryenhails/NanoVDR
- Dataset: https://huggingface.co/datasets/nanovdr/NanoVDR-Train
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Profesor EVIE-8B: https://huggingface.co/tencent/EVIE-8B
- Torre para EVIE-4.5B: https://huggingface.co/nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML
