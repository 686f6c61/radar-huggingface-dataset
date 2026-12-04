# ai-forever/FRIDA-Embeddings-V2-2B

## Resumen

FRIDA-Embeddings-V2-2B es un modelo de embeddings de 2.213 millones de parametros desarrollado por ai-forever (Sber). Se construye sobre el backbone Qwen/Qwen3.5-2B y esta disenado para recuperacion semantica en ingles y ruso, con soporte adicional para codigo y documentos visuales. Su innovacion principal es que un unico forward pass del backbone produce simultaneamente un vector denso de 2.048 dimensiones y vectores a nivel de token de 128 dimensiones, lo que permite usar el mismo modelo para recuperacion densa, late interaction (multivector) y recuperacion en dos etapas sin necesidad de desplegar dos modelos separados.

El modelo incorpora Matryoshka Representation Learning (MRL), de modo que los vectores pueden truncarse sin reentrenar: el vector denso a 1.024 o 512 dimensiones y los vectores de token a 64 o 32 dimensiones. Ademas, se entrena con k-means pooling hacia presupuestos fijos de 32, 64, 128, 256 y 512 vectores por documento, lo que reduce el almacenamiento en corpus de documentos largos. La ventana de contexto por defecto es de 4.096 tokens.

Es relevante ahora porque unifica en un solo modelo las tres estrategias habituales de recuperacion (densa, late interaction y mixta) con licencia MIT, y porque ofrece soporte nativo en Sentence Transformers, vLLM y SGLang. Esto simplifica la infraestructura de busqueda semantica y permite ajustar el compromiso entre latencia, memoria y almacenamiento segun el tamano del corpus, sin cambiar de modelo ni reindexar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone Qwen3.5-2B) adaptado a embeddings; pooling de ultimo token para vector denso y proyeccion sin sesgo para vectores de token |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por defecto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y ruso |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension del vector denso | 2.048 (truncable a 1.024 y 512 via MRL) |
| Dimension de vector por token | 128 (truncable a 64 y 32 via MRL) |
| Presupuestos de token pooling | 32, 64, 128, 256 y 512 vectores por documento |
| Modalidades | Texto, codigo e imagenes (documentos visuales en el mix de entrenamiento) |
| Runtimes de inferencia | Sentence Transformers, vLLM, SGLang |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-2B, un transformer de 2.213 millones de parametros, y lo adapta a tareas de representacion. La cabeza densa aplica last-token pooling y normalizacion L2 para producir un vector de 2.048 dimensiones. En paralelo, una proyeccion sin sesgo genera un vector de 128 dimensiones por token, tambien normalizado con L2. Ambos tipos de representacion salen del mismo forward pass, lo que evita duplicar coste de inferencia cuando se combinan recuperacion densa y reranking multivector.

El entrenamiento combina Matryoshka Representation Learning (MRL) con k-means pooling jerarquico. MRL permite truncar los vectores a dimensiones menores (1.024 y 512 en denso; 64 y 32 en token) manteniendo calidad util, y el k-means pooling agrupa los vectores de token en presupuestos fijos de 32 a 512 por documento, lo que reduce el footprint de almacenamiento en documentos largos. El mix de datos incluye pasajes de texto, documentos completos, codigo y documentos visuales, orientado a los idiomas ingles y ruso. La model card no detalla el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de embeddings densos de 2.048 dimensiones para busqueda semantica y similitud de frases.
- Produccion conjunta de vectores por token de 128 dimensiones para late interaction (MaxSim) y reranking multivector.
- Recuperacion en dos etapas (mixta): seleccion de candidatos por vector denso y reranking con vectores de token.
- Truncamiento Matryoshka de vectores densos (1.024, 512) y de token (64, 32) sin reentrenamiento.
- Token pooling con k-means a presupuestos de 32, 64, 128, 256 y 512 vectores por documento.
- Recuperacion de codigo (tag code-retrieval) ademas de texto natural.
- Recuperacion de documentos visuales (pipeline visual-document-retrieval).
- Soporte multilingue limitado a ingles y ruso.
- Despliegue en Sentence Transformers, vLLM y SGLang, con serving conjunto de representacion densa y multivector en vLLM.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito; es un modelo de embeddings, no un modelo generativo de proposito general.

## Casos de uso

- Busqueda semantica en corpus bilingues ingles-ruso: el modelo indexa pasajes en ambos idiomas y recupera por similitud densa, adecuado para bases documentales corporativas con contenido mixto en esas dos lenguas.
- Reranking de resultados en motores de busqueda: usando el modo `mixed_k`, se recuperan los top-k candidatos por vector denso y se reordenan con MaxSim sobre los vectores de token, mejorando la precision sin desplegar un segundo modelo.
- Recuperacion de codigo en asistentes de desarrollo: la etiqueta code-retrieval y el entrenamiento con codigo permiten indexar fragmentos de repositorios y recuperar funciones o snippets relevantes por descripcion en lenguaje natural.
- Recuperacion de documentos visuales: el pipeline visual-document-retrieval permite indexar paginas escaneadas o documentos con layout visual y recuperarlos por contenido, util en gestion documental y archivos.
- Sistemas RAG con presupuesto de almacenamiento ajustado: el truncamiento MRL a 512 dimensiones en denso y el k-means pooling a 32-128 vectores por documento reducen el footprint de indices sobre corpus de millones de documentos.
- Deduplicacion y clustering de documentos: los embeddings densos permiten agrupar documentos similares y detectar near-duplicates en pipelines de curacion de datos.
- Busqueda en atencion al cliente o bases de conocimiento internas: la ventana de 4.096 tokens cubre pasajes y documentos medios, y el modo denso mantiene latencia baja para consultas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de resultados y otra de latencia y almacenamiento, pero los valores concretos no se han proporcionado en la informacion accesible; no se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.213 millones de parametros, en fp16 se requieren aproximadamente 4,4 GB de pesos mas overhead de activaciones; en cuantizacion de 8 bits, unos 2,2 GB, y en 4 bits, alrededor de 1,1 GB (los tipos de cuantizacion soportados no estan documentados en la model card).
- GPU recomendadas: A100, H100 o L40S para serving de alto throughput con vLLM o SGLang; RTX 4090 o A10 para despliegues de menor volumen.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); en cuantizacion de 4 bits podria caber en GPUs de 6-8 GB, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: Sentence Transformers (referencia), vLLM (con serving conjunto de denso y multivector), SGLang. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la model card anuncia una seccion de benchmarks de latencia y almacenamiento, pero los valores no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Representacion | Idiomas | Licencia |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B | 2,21 B | 4.096 | Densa 2.048 + token 128, MRL y k-means pooling | en, ru | MIT |
| Alternativas de embeddings multilingues de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y ruso; el rendimiento en otros idiomas no esta documentado y probablemente sea degradado.
- Ventana de contexto de 4.096 tokens por defecto; documentos mas largos requieren troceado, lo que puede perder contexto global.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse como un LLM.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver pasajes irrelevantes si la distribucion del corpus difiere del mix de entrenamiento (texto, codigo y documentos visuales en en/ru).
- El truncamiento MRL y el k-means pooling reducen calidad de recuperacion a medida que se disminuye la dimension o el presupuesto de vectores; conviene validar el punto de operacion sobre el corpus real.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- El modelo tiene pocas descargas (409) y likes (13) en el momento de la consulta, con creacion en noviembre de 2026; la validacion en produccion por terceros es aun limitada.
- No se documentan tipos de cuantizacion soportados ni resultados de benchmarks publicos, lo que dificulta estimar el rendimiento antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- Repositorio GitHub: https://github.com/ai-forever/FRIDA
- Articulo en Habr (RU): https://habr.com/ru/companies/sberbank/articles/1112312/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
