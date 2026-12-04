# Mozilla/en-de-embedding-distilled

## Resumen

Mozilla/en-de-embedding-distilled es un modelo de embeddings de frases (sentence embeddings) bilingüe inglés-alemán desarrollado por Mozilla para su uso en el navegador Firefox y en aplicaciones on-device. Se trata de un derivado de intfloat/multilingual-e5-small al que se le ha podado el vocabulario a un conjunto conjunto de 24.000 tokens EN+DE y que ha sido destilado a partir de Snowflake/snowflake-arctic-embed-m-v2.0, un modelo profesor de 311 MB en q8. El resultado es un modelo compacto de 30,7 millones de parámetros que produce embeddings de 256 dimensiones en un espacio compartido cross-lingual, de modo que una consulta en inglés puede recuperar texto en alemán y viceversa.

La relevancia del modelo reside en su tamaño: 31,6 MB como ONNX int8, lo que lo hace viable para ejecución local en el navegador mediante transformers.js u onnxruntime sin depender de servidores. Frente a all-MiniLM-L6-v2 (23 MB) mantiene un rendimiento muy superior en alemán y en recuperación cross-lingual, y frente a multilingual-e5-small (118 MB) reduce el tamaño a la cuarta parte con pérdidas acotadas en recuperación de pasajes largos.

El modelo está pensado para tareas de recuperación de memoria, historial de navegación, agrupación de pestañas y búsqueda web multilingüe, con licencia MIT que permite uso comercial. La model card documenta benchmarks propios sobre conjuntos de Mozilla (Memories, History, Tab grouping) además de MTEB, WebFAQ, MIRACL, GermanQuAD, MLQA y MASSIVE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), derivado de intfloat/multilingual-e5-small con vocabulario podado a 24k EN+DE |
| Parametros totales | 30.707.712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 dinamica per-channel (q8 ONNX, 31,6 MB); fp32 (ONNX y safetensors) |
| Idiomas soportados | ingles (en) y aleman (de) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/sentence-transformers), ONNX (fp32 y q8), transformers.js |
| Dimension del embedding | 256 |
| Prefijos requeridos | `query: ` para consultas; documentos sin prefijo |
| Modelo base | intfloat/multilingual-e5-small |
| Modelo profesor | Snowflake/snowflake-arctic-embed-m-v2.0 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT de multilingual-e5-small, un encoder transformer con pooling medio y normalizacion L2. Sobre esa base se aplican dos transformaciones principales. Primero, una poda de vocabulario a un conjunto conjunto de 24.000 tokens para ingles y aleman, lo que reduce el tamano de la matriz de embeddings y acelera la inferencia. Segundo, una proyeccion de 384 a 256 dimensiones aplicada por token dentro de los grafos ONNX, de modo que la media de los embeddings de token seguida de normalizacion L2 produce directamente el vector final.

El entrenamiento es de destilacion: el modelo estudiante se entrena para imitar las representaciones de Snowflake/snowflake-arctic-embed-m-v2.0 (311 MB en q8), un modelo profesor multilingue de mayor capacidad. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque indica que se eliminaron del conjunto de evaluacion los elementos que solapaban con el texto de entrenamiento del estudiante. El pipeline de sentence-transformers incluye los modulos `1_Pooling`, `2_Dense` y `3_Normalize`, y se ofrece una version ONNX con cuantizacion dinamica int8 per-channel que mantiene una similitud coseno de al menos 0,999 con la version fp32 en textos de prueba.

## Capacidades

- Generacion de embeddings de frases y pasajes de 256 dimensiones para similitud semantica y recuperacion.
- Espacio compartido cross-lingual EN-DE: consultas en un idioma recuperan documentos en el otro.
- Recuperacion de memoria personal (memories) con alta precision, orientada a funciones de navegador.
- Recuperacion sobre historial de navegacion y agrupacion de pestañas por similitud.
- Busqueda web sobre preguntas FAQ naturales en ingles y aleman.
- Recuperacion de servicios publicos alemanes (GermanGovService).
- Clasificacion de intenciones mediante linear probe (evaluado en MASSIVE).
- Recuperacion de bitexto DE-EN (recall@1 entre enunciados paralelos).
- Inferencia on-device en navegador via transformers.js y onnxruntime.
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Recuperacion de memorias del navegador: el modelo indexa resumenes de memoria del usuario y recupera los relevantes para una consulta, con nDCG@5 de 0,821 en ingles y 0,741 en aleman, adecuado para ejecucion local sin enviar datos a servidores.
- Historial de navegacion: busqueda semantica sobre paginas visitadas (nDCG@5 de 0,793 en el benchmark History matched), con la ventaja de que el modelo cabe en 31,6 MB y puede cargarse en el navegador.
- Agrupacion de pestañas: clustering por similitud coseno de titulos de pestañas (ARI de 0,533 en el benchmark de Mozilla), util para organizar ventanas con muchas pestañas abiertas.
- Busqueda web multilingue: recuperacion de respuestas FAQ en ingles y aleman (nDCG@5 de 0,889 y 0,832 en WebFAQ) para motores de busqueda o asistentes que operen en ambos idiomas.
- Recuperacion cross-lingual en soporte al cliente: una consulta en ingles puede recuperar documentacion en aleman (EN→DE nDCG@5 de 0,785) y viceversa (DE→EN de 0,784), util para bases de conocimiento bilingues.
- Deduplicacion y agrupacion de documentos bilingues: el espacio compartido permite detectar pares de textos equivalentes en EN y DE (bitext DE→EN recall@1 de 0,769).
- Clasificacion de intenciones en asistentes de voz o chat: los embeddings sirven como caracteristicas para un clasificador lineal (exactitud de 0,826 en ingles y 0,802 en aleman en MASSIVE).
- Recuperacion en servicios publicos alemanes: indexacion de tramites y documentacion administrativa (nDCG@5 de 0,849 en GermanGovService) para asistentes ciudadanos.

## Benchmarks y rendimiento

Resultados nDCG@5 (salvo indicacion) en q8 ONNX, cada modelo con sus prefijos documentados. En negrita, el mejor entre los modelos distintos de la familia profesora (arctic), que es la referencia.

| Modelo | Tamano q8 | Memory EN | Memory DE | EN→DE | DE→EN | WebFAQ en | WebFAQ de | MIRACL en | MIRACL de | GermanQuAD | GovService | MLQA EN→DE | MLQA DE→EN | MASSIVE en / de | bitext DE→EN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **este modelo** | 31,6 MB | **0,821** | **0,741** | **0,785** | **0,784** | **0,889** | **0,832** | 0,407 | **0,440** | 0,899 | **0,849** | 0,496 | 0,573 | 0,826 / **0,802** | **0,769** |
| snowflake-arctic-embed-m-v2.0 (profesor) | 310,9 MB | 0,868 | 0,783 | 0,815 | 0,845 | 0,940 | 0,899 | 0,520 | 0,517 | 0,932 | 0,881 | 0,645 | 0,706 | 0,858 / 0,830 | 0,822 |
| multilingual-e5-small | 118,3 MB | 0,779 | 0,660 | 0,631 | 0,745 | 0,882 | 0,828 | **0,422** | 0,436 | **0,927** | 0,816 | **0,589** | **0,647** | 0,803 / 0,740 | 0,743 |
| granite-embedding-97m-multilingual-r2 | 98,2 MB | 0,778 | 0,714 | 0,712 | 0,758 | 0,862 | 0,779 | 0,354 | 0,366 | 0,850 | 0,757 | 0,445 | 0,487 | 0,786 / 0,712 | 0,581 |
| all-MiniLM-L6-v2 | 23,0 MB | 0,804 | 0,489 | 0,577 | 0,550 | 0,883 | 0,427 | 0,258 | 0,076 | 0,642 | 0,583 | 0,316 | 0,252 | **0,850** / 0,699 | 0,191 |

Benchmark de funciones de Firefox (locale en-US, nDCG@5 para recuperacion, ARI para agrupacion de pestañas):

| Modelo | Memories | History (matched) | History (public) | Tab grouping ARI (umbral) |
|---|---|---|---|---|
| **este modelo** | 0,973 | 0,793 | 0,972 | 0,533 (0,525) |
| snowflake-arctic-embed-m-v2.0 (profesor) | 0,978 | 0,881 | 0,980 | 0,695 (0,4) |
| multilingual-e5-small | **0,985** | **0,854** | 0,944 | 0,634 (0,17) |
| granite-embedding-97m-multilingual-r2 | 0,937 | 0,812 | **0,980** | 0,628 (0,26) |
| all-MiniLM-L6-v2 | 0,958 | 0,824 | no disponible | no disponible |

Referencia solo de investigacion (datos CC BY-NC): SciFact nDCG@5 de 0,692 para este modelo, frente a 0,765 de e5-small y 0,767 de arctic. La model card advierte que el punto mas debil del modelo respecto a su base es la recuperacion pregunta→pasaje sobre pasajes largos (MLQA, MIRACL, GermanQuAD), donde empata o queda por detras de e5-small.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para la version q8 ONNX (31,6 MB de pesos mas activaciones y overhead de runtime); alrededor de 150-200 MB para fp32.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; tambien puede ejecutarse en CPU sin problemas de latencia.
- GPU recomendadas para lotes grandes: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha VRAM adicional salvo para aumentar el tamano de lote.
- Despliegue: transformers.js y onnxruntime para navegador (version q8), sentence-transformers en PyTorch (safetensors con modulos 1_Pooling, 2_Dense y 3_Normalize), text-embeddings-inference (tag `text-embeddings-inference`), y ONNX Runtime en servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano y dimension de embedding (256), se espera latencia de milisegundos en CPU y sub-milisegundo en GPU para frases cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Idiomas | Licencia | Tamano q8 | Memory EN (nDCG@5) | WebFAQ de (nDCG@5) |
|---|---|---|---|---|---|---|---|---|
| **Mozilla/en-de-embedding-distilled** | 30,7 M | 256 | no disponible | en, de | MIT | 31,6 MB | 0,821 | 0,832 |
| intfloat/multilingual-e5-small | no disponible | 384 | no disponible | multilingue | MIT | 118,3 MB | 0,779 | 0,828 |
| Snowflake/snowflake-arctic-embed-m-v2.0 | no disponible | no disponible | no disponible | multilingue | no disponible | 310,9 MB | 0,868 | 0,899 |
| all-MiniLM-L6-v2 | no disponible | 384 | no disponible | ingles | Apache 2.0 | 23,0 MB | 0,804 | 0,427 |

Frente a all-MiniLM-L6-v2, el modelo de Mozilla es ligeramente mayor (31,6 frente a 23 MB) pero mantiene aleman y recuperacion cross-lingual, donde MiniLM cae drasticamente (WebFAQ de 0,427, bitext DE→EN 0,191). Frente a multilingual-e5-small, reduce el tamano a la cuarta parte y mejora en memoria, cross-lingual y GovService, aunque pierde en recuperacion de pasajes largos (MLQA, MIRACL). El profesor arctic sigue siendo superior en todas las metricas, pero a casi diez veces el tamano.

## Limitaciones y advertencias

- Solo soporta ingles y aleman; no es un modelo multilingue general pese a derivar de e5-small.
- Punto debil documentado: recuperacion pregunta→pasaje sobre pasajes largos (MLQA, MIRACL, GermanQuAD), donde empata o queda por detras de e5-small.
- Requiere el prefijo `query: ` en las consultas; los documentos se embeden sin prefijo. Omitir el prefijo degrada la recuperacion.
- Los resumenes de memoria en aleman del conjunto de evaluacion son traducciones automaticas con correcciones y estan pendientes de revision por hablantes nativos, por lo que las metricas en aleman pueden variar.
- Los conjuntos de evaluacion de Firefox son pequeños (12-44 casos); diferencias inferiores a 0,05 se consideran ruido.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero los embeddings pueden producir falsos positivos en recuperacion cuando los textos comparten dominio sin ser equivalentes.
- Sesgos: no documentados en la model card; al derivar de e5-small puede heredar sesgos de su corpus de entrenamiento, no cuantificados.
- Licencia MIT permite uso comercial sin restricciones, pero el modelo profesor arctic puede tener condiciones propias si se redistribuyen sus pesos (no es el caso, aqui solo se destila).
- La fecha de creacion del repositorio (2026) y el bajo numero de descargas (31) sugieren un modelo reciente y poco validado por la comunidad.
- No hay informacion sobre la longitud de contexto maxima soportada; asumir el limite de BERT (512 tokens) es lo prudente, pero no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/en-de-embedding-distilled
- Modelo hermano EN-FR: https://huggingface.co/Mozilla/en-fr-embedding-distilled
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Dataset de evaluacion de Firefox: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Dataset WebFAQ: https://huggingface.co/datasets/mteb/WebFAQRetrieval
- Mozilla: https://www.mozilla.org/
- Firefox: https://www.firefox.com/
