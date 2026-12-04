# jackomak/biomarkit-imrad-laya

## Resumen

biomarkit-imrad-laya es un clasificador de encabezados cientificos desarrollado por el usuario jackomak, afinado a partir del modelo base convaiinnovations/laya, un encoder ModernBERT-large con cabeza de eleccion multiple. Su funcion es etiquetar cada encabezado de un articulo de investigacion convertido a Markdown (procedente de PDF via MinerU, XML de Elsevier o BioC XML de PMC) para que la libreria biomarkit pueda normalizarlo a las secciones estandar IMRaD: Introduction, Methods, Results y Discussion.

El modelo resuelve un problema muy concreto de los pipelines de mineria de literatura cientifica: la estructura de secciones varia enormemente entre editoriales y formatos, y la heuristica basada en expresiones regulares falla en muchos casos. Este clasificador sustituye el fallback anterior de biomarkit, que invocaba gemma3:12b via Ollama, por un modelo encoder de 421 millones de parametros mucho mas rapido y con mejor precision en la tarea.

Con 421.293.830 parametros, licencia Apache 2.0 y un repositorio de 0,8 GB, es un modelo pequeno y ligero, disenado exclusivamente para clasificacion de encabezados en articulos cientificos en ingles. No es un modelo generativo: su salida es una de seis etiquetas por encabezado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large encoder con cabeza de eleccion (choice head), afinado desde convaiinnovations/laya |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya, un encoder ModernBERT-large con una cabeza de eleccion multiple que formula la clasificacion como una pregunta de opcion multiple. Cada encabezado se presenta como una pregunta de tipo choice (definida en questions.json) cuyo estado se construye con el texto del encabezado, su nivel, su posicion relativa en el articulo (encabezado k de n, porcentaje de avance), el encabezado anterior, el siguiente y los primeros 200 caracteres del parrafo posterior. El modelo elige entre seis etiquetas: introduction, methods, results, discussion, flatten y cut.

El entrenamiento uso 26.487 encabezados: etiquetas automaticas para 842 articulos de PMC BioC (primero mediante una regex "Cleaner" y despues con los tipos de seccion propios de BioC) y etiquetas manuales para 156 articulos de los corpus de cambio climatico, cancer RAS y roya del trigo, con un maximo de tres articulos por revista. Se reservaron 400 elementos para calibracion de temperatura. El afinado se realizo con laya.train.finetune durante 4 epocas, batch efectivo de 64, entropia cruzada suave y orden de opciones barajado en cada epoca, sobre una GCD AMD MI250X en Pawsey Setonix.

## Capacidades

- Clasificacion de encabezados de articulos cientificos en seis categorias (introduction, methods, results, discussion, flatten, cut).
- Normalizacion de estructura de secciones a IMRaD para pipelines de mineria de literatura.
- Manejo de encabezados combinados: un "Results and Discussion" se etiqueta como results; un "Conclusions" se etiqueta como discussion solo si no existe encabezado de Discussion, y en caso contrario como flatten.
- Distincion de materia frontal y final (titulo, autores, abstract, palabras clave, agradecimientos, financiacion, declaraciones, disponibilidad de datos, material suplementario, referencias) mediante la etiqueta cut.
- Procesamiento por lotes de estados y preguntas mediante agent.predict_batch.
- Integracion con la libreria Python laya y con el paquete biomarkit.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Normalizacion de secciones en pipelines de revision sistematica: el modelo etiqueta cada encabezado de cientos de articulos convertidos a Markdown para que biomarkit los reorganice en Introduction, Methods, Results y Discussion, reduciendo el trabajo manual de curacion.
- Extraccion de metadatos estructurados: al identificar que encabezados corresponden a materia frontal o final (cut) y cuales al cuerpo del articulo, permite separar titulo, autores, abstract y referencias del contenido sustantivo antes de indexar.
- Procesamiento de articulos de PMC BioC y XML de Elsevier: el modelo fue entrenado con estos formatos, por lo que puede aplicarse directamente a corpus descargados de estas fuentes sin reentrenamiento.
- Preprocesamiento para mineria de texto biomedico: al aislar la seccion de Methods o Results, los pipelines posteriores de extraccion de entidades o relaciones pueden operar solo sobre el texto relevante.
- Deteccion de estructura en articulos convertidos desde PDF con MinerU: el modelo maneja encabezados ruidosos o mal tipografiados gracias a las caracteristicas de posicion, nivel y texto circundante.
- Sustitucion de un LLM generativo en produccion: reemplaza el fallback con gemma3:12b por un encoder de 421 millones de parametros, con menor coste computacional y mayor precision (0,976 frente a 0,737 de accuracy).
- Control de calidad de corpus: permite verificar que un articulo tiene las secciones IMRaD esperadas y marcar articulos con estructura atipica para revision manual.

## Benchmarks y rendimiento

Validacion sobre 536 encabezados etiquetados manualmente de 24 articulos cuyas revistas no estan entre las de entrenamiento manual:

| Sistema | Accuracy | Macro-F1 | Precision de inicio de seccion |
|---|---:|---:|---:|
| Este modelo, regex Cleaner primero | 0,976 | 0,965 | 0,920 |
| Este modelo solo | 0,968 | 0,960 | 0,919 |
| convaiinnovations/laya, zero-shot | 0,196 | 0,256 | 0,157 |
| gemma3:12b (Ollama), regex primero | 0,737 | 0,710 | 0,397 |
| Solo regex Cleaner | 0,261 | 0,711 | 0,845 |

La precision de inicio de seccion se calcula sobre los encabezados etiquetados o predichos como uno de los cuatro inicios de seccion. El articulo de biomarkit reporta ademas un conjunto de test separado de 70 articulos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,7 GB en fp16 (421 millones de parametros) y en torno a 0,4-0,9 GB en cuantizacion de 8 o 4 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entreno en una AMD MI250X GCD, pero la inferencia es viable en hardware mucho menor.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la libreria laya (agent.predict_batch) es la via documentada; al ser un encoder ModernBERT, es compatible con frameworks de inferencia de transformers, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Accuracy (validacion) | Licencia |
|---|---|---:|---|---:|---|
| biomarkit-imrad-laya | 421 M | no disponible | Clasificacion de encabezados IMRaD | 0,976 | Apache 2.0 |
| convaiinnovations/laya (zero-shot) | no disponible | no disponible | Clasificacion general por eleccion | 0,196 | no disponible |
| gemma3:12b (Ollama) | 12 B (aprox.) | no disponible | Fallback generativo de biomarkit | 0,737 | no disponible |
| Regex Cleaner (heuristica) | no aplica | no aplica | Reglas sobre encabezados | 0,261 | no aplica |

La comparativa se limita a los sistemas evaluados en la model card; no se dispone de datos de otros clasificadores de estructura de articulos cientificos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con articulos de investigacion en ingles; no cubre otros idiomas.
- Entrenado solo con texto de articulos de ciencias biologicas; otros campos y tipos de documento (revisiones, tesis, plantillas de preprint) no han sido probados.
- Los encabezados se juzgan uno a uno, por lo que las reglas a nivel de articulo (un solo inicio por seccion) deben aplicarse despues mediante biomarkit.
- El modelo esta disenado para integrarse con el paquete Python biomarkit; su uso aislado requiere construir manualmente los estados y las preguntas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir etiquetas erroneas en encabezados atipicos o ambiguos.
- No se documentan sesgos especificos; al entrenarse con corpus de revistas biologicas, puede estar sesgado hacia las convenciones estructurales de esas publicaciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base convaiinnovations/laya debe verificarse por separado.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackomak/biomarkit-imrad-laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio biomarkit: https://github.com/AppliedBioinformatics/biomarkit
