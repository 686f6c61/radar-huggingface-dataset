# marin-community/atlantic-cc-modernbert

## Resumen

Atlantic-CC ModernBERT es un clasificador de texto afinado a partir del encoder Ettin-68M (arquitectura ModernBERT) que asigna a cada pagina web una probabilidad P(useful): la probabilidad de que su contenido merezca conservarse. Lo desarrolla la comunidad Marin y constituye la ultima etapa de la cascada de clasificadores que construyo Atlantic-CC, un corpus de Common Crawl procesado con modelos que suma 17,1 billones de tokens y que esta alojado en Common Crawl. Su funcion concreta es decidir sobre las paginas que el clasificador anterior (un transformer con pooling) no pudo resolver con suficiente confianza.

El modelo es pequeno: 68.408.322 parametros, un fichero de pesos de 0,3 GB y una ventana de entrada de 2.048 tokens en produccion. Se entreno durante una epoca sobre 10 millones de paginas procedentes de 345 ficheros WARC de Common Crawl, etiquetadas segun si un pipeline de extraccion basado en un LLM conservaba o descartaba cada pagina. Alcanza un F1 de 0,8805 sobre 6.477 paginas de 89 WARC reservados para evaluacion, por encima del 0,8196 de fastText y del 0,8483 del transformer con pooling.

Su relevancia actual es practica: demuestra como un encoder de 68 millones de parametros puede sustituir a un LLM como juez en la ultima fase de un filtro de datos a escala de web completa, con un coste de inferencia minimo y una fidelidad numerica del 99 % o superior respecto a la ejecucion original en TPU. Es, por tanto, una pieza reutilizable para quien construya pipelines propios de curacion de datos de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), afinado desde jhu-clsp/ettin-encoder-68m |
| Parametros totales | 68.408.322 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en produccion (tokenizador ModernBERT-base; el ejemplo de uso trunca a 2.048) |
| Tipos de cuantizacion | no disponible en la model card; produccion en bfloat16 |
| Idiomas soportados | no disponibles (no se evaluo por idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde el encoder Ettin-68M de JHU CLSP y con el tokenizador de ModernBERT-base. La cabeza de clasificacion es de secuencia (AutoModelForSequenceClassification) con dos clases, y la salida relevante es la probabilidad de la clase 1, interpretada como P(useful). El texto de entrada sigue el contrato de la cascada: texto principal extraido con resiliparse-rs, normalizado colapsando espacios en blanco, en minusculas y truncado a 65.536 caracteres antes de la tokenizacion a 2.048 tokens.

El entrenamiento consistio en un ajuste fino de una epoca sobre 10 millones de paginas de 345 WARC de Common Crawl (conjunto interno "ettin68-10M"), con etiquetas derivadas de si un pipeline de extraccion con LLM conservaba la pagina. La evaluacion se hizo sobre 6.477 paginas de 89 WARC reservados, con un mejor F1 de 0,8805. En produccion el modelo se ejecuto en bfloat16 sobre TPU; sobre 1.629 documentos publicos puntuados por produccion, las ejecuciones en bfloat16 en otro hardware toman la misma decision de conservar en el 99 % o mas de los casos, y toda discrepancia cae dentro de 0,0055 del umbral. El repositorio incluye una implementacion en JAX que reproduce la ejecucion de produccion en TPU.

## Capacidades

- Clasificacion binaria de texto web: devuelve P(useful), la probabilidad de que una pagina tenga contenido que merezca conservarse para preentrenamiento.
- Filtrado de datos a gran escala: pensado para integrarse como etapa final de una cascada de clasificadores sobre Common Crawl.
- Evaluacion de texto principal extraido: asume el formato de resiliparse-rs y la normalizacion concreta de la cascada (espacios colapsados, minusculas).
- Procesamiento por lotes con padding y truncacion a 2.048 tokens.
- Inferencia en bfloat16 con fidelidad alta respecto a la ejecucion original en TPU.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.
- No ofrece capacidades multilingues verificadas: no se evaluo por idioma ni por dominio.

## Casos de uso

- Curacion de corpus de preentrenamiento: usar el modelo como ultimo filtro de una cascada propia, conservando las paginas cuya P(useful) supere el umbral calibrado y descartando el resto, con un coste de inferencia de un encoder de 68M en lugar de un LLM juez.
- Reproduccion del pipeline Atlantic-CC: aplicar el punto de operacion documentado (conservar si P(useful) >= 0,4378 sobre los primeros 2.048 tokens para paginas que el transformer con pooling puntuo en [0,079, 0,8883)) para regenerar o auditar el corpus.
- Deduplicacion y limpieza de crawls propios: pasar texto principal extraido con resiliparse-rs por el clasificador para eliminar paginas de navegacion, logins o plantillas sin contenido sustantivo antes de indexar o entrenar.
- Construccion de datasets de dominio especifico: filtrar un crawl vertical (por ejemplo, documentacion tecnica o articulos divulgativos) y revisar manualmente solo la banda de puntuaciones cercana al umbral, reduciendo el esfuerzo de anotacion.
- Auditoria de calidad de un corpus existente: puntuar una muestra de documentos ya publicados y comparar la distribucion de P(useful) con la del corpus Atlantic-CC para detectar deriva o contaminacion.
- Servicio de clasificacion en produccion: desplegar el modelo con Text Embeddings Inference o con transformers en un endpoint compatible, dado que la model card declara compatibilidad con endpoints y con text-embeddings-inference.
- Investigacion sobre filtrado de datos: usar el modelo como linea base barata frente a jueces LLM al estudiar el efecto del filtrado en la calidad del preentrenamiento.

## Benchmarks y rendimiento

| Metrica | Atlantic-CC ModernBERT | fastText | Transformer con pooling |
|---|---|---|---|
| F1 (mejor) en 6.477 paginas de 89 WARC reservados | 0,8805 | 0,8196 | 0,8483 |

En la ejecucion completa de Atlantic-CC v1.0, este modelo vio el 34,5 % de las paginas que pasaron fastText y conservo el 43,0 % de ellas. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad general, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los 68,4 M de parametros, mas el coste de activaciones de lotes de 2.048 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 o float16, desde una RTX 3060 en adelante; tambien CPU para volumenes moderados. En produccion original se ejecuto en TPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, e incluso en CPU.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (declarado compatible), endpoints compatibles; el repositorio ofrece ademas una implementacion en JAX para TPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a modo de referencia cualitativa, el tamano del modelo y la ventana de 2.048 tokens lo situan en el rango de milisegundos por lote en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en la evaluacion de Atlantic-CC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantic-CC ModernBERT | 68,4 M | 2.048 tokens (produccion) | 0,8805 | OpenMDW-1.1 | Hugging Face |
| Atlantic-CC pooled transformer | no disponible | no disponible | 0,8483 | no disponible | Hugging Face (marin-community/atlantic-cc-pooled-transformer) |
| fastText (clasificador de la cascada) | no disponible | no aplica | 0,8196 | no disponible | no disponible en la informacion |

No se dispone de datos para comparar con clasificadores de calidad web de terceros (por ejemplo, clasificadores basados en fastText o en LLM jueces de otros proyectos) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Hereda la nocion de "contenido util" de un unico pipeline de extraccion con LLM; no se evaluo por idioma ni por dominio, ni sobre texto procedente de otros extractores.
- No es un filtro de toxicidad, seguridad, informacion personal, valor educativo ni licencias; no debe usarse para esos fines.
- Las puntuaciones cercanas al umbral 0,4378 dependen de detalles de coma flotante; otro hardware decide de forma distinta para una fraccion pequena de esas paginas.
- El modelo se declara artefacto de investigacion sin pruebas ni evaluaciones exhaustivas y sin garantia de seguridad; su uso en produccion es responsabilidad del usuario.
- La licencia OpenMDW-1.1 conviene revisarse antes de uso comercial; el modelo base Ettin-68M es MIT y el tokenizador ModernBERT-base es Apache-2.0, con avisos de terceros en THIRD_PARTY_NOTICES.md.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en dominios o idiomas alejados de la distribucion de entrenamiento.
- No se documentan sesgos especificos; al derivarse de un unico juez LLM, puede reproducir sus preferencias y sesgos de seleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marin-community/atlantic-cc-modernbert
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Clasificador previo de la cascada: https://huggingface.co/marin-community/atlantic-cc-pooled-transformer
- Paper: https://arxiv.org/abs/2612.02061
- Repositorio del proyecto: https://github.com/marin-community/atlantic-cc
- Documentacion de clasificadores: https://github.com/marin-community/atlantic-cc/blob/main/docs/classifiers.md
- Comunidad en Discord: https://discord.gg/fFmDdZsQzV
