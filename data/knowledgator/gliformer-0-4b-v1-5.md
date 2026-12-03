# knowledgator/gliformer-0.4b-v1.5

## Resumen

GLiFormer 0.4B v1.5 es un modelo de extraccion de informacion desarrollado por Knowledgator que unifica multiples tareas de procesamiento de lenguaje natural bajo una sola arquitectura encoder compartida. A diferencia de los enfoques tradicionales donde cada tarea requiere un modelo especializado, GLiFormer utiliza un encoder DeBERTa-large junto con cabezas ligeras especificas por tarea, permitiendo reconocimiento de entidades, clasificacion de texto, extraccion de relaciones, extraccion estructurada y calculo de campos numericos en una sola pasada.

El modelo emplea el backbone `knowledgator/DeBERTa-large-joint-3000` con 434 millones de parametros, alcanzando 794 millones en total al incluir las cabezas de tareas. Su innovacion principal reside en que los tipos de entidades, etiquetas de clase, relaciones y esquemas de registros se especifican en tiempo de inferencia, eliminando la necesidad de reentrenamiento para nuevas categorias. Esto lo convierte en una herramienta versatil para pipelines de extraccion de informacion donde los esquemas cambian con frecuencia.

El checkpoint es exclusivamente de texto (sin soporte de layout, vision ni audio) y esta orientado a ingles. Con licencia Apache 2.0, resulta adecuado tanto para investigacion como para despliegues comerciales en produccion, especialmente en escenarios de procesamiento documental, atencion al cliente y analisis de datos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-large con cabezas de tarea ligeras (GLiFormer framework) |
| Parametros totales | 794M (434M backbone + cabezas de tarea) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/binario, no especificado) |

## Arquitectura y entrenamiento

GLiFormer se basa en un encoder DeBERTa-large (`knowledgator/DeBERTa-large-joint-3000`) que procesa conjuntamente el texto de entrada y la especificacion de la tarea (tipos de entidades, etiquetas, relaciones o esquemas). Sobre esta representacion compartida, cabezas ligeras generan las salidas correspondientes: entidades nombradas, clasificaciones, relaciones, registros estructurados o embeddings de texto. Esta separacion permite que multiples tareas se ejecuten en una sola pasada sobre el mismo encoder.

El modelo soporta campos tipados en la extraccion estructurada, incluyendo campos categoricos (seleccion entre opciones predefinidas), fechas y numeros parseados, asi como registros anidados mediante esquemas Pydantic. Ademas, incorpora campos calculados (`$calculate`) que ejecutan pequenos programas sobre numeros leidos del texto (suma, resta, multiplicacion, division) para responder preguntas cuantitativas. No se dispone de informacion detallada sobre el volumen de datos de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas (NER) con tipos definidos en tiempo de inferencia y umbral de confianza configurable.
- Clasificacion de texto con etiquetas personalizables, incluyendo grupos nombrados (por ejemplo, sentimiento y topico simultaneamente).
- Extraccion de relaciones conjuntas (joint relation extraction) especificando entidades y relaciones en la llamada.
- Extraccion estructurada de registros con campos tipados: texto, categorico (seleccion multiple o unica), fecha y numero.
- Soporte de esquemas anidados multinivel mediante modelos Pydantic con validacion de salida.
- Campos calculados que ejecutan operaciones aritmeticas sobre numeros extraidos del texto.
- Extraccion de embeddings de texto como tarea adicional.
- Procesamiento por lotes (batch) para extraccion eficiente.
- Capacidad de ejecutar multiples tareas en una sola pasada sobre el mismo texto.

## Casos de uso

- **Extraccion de entidades en documentos legales**: el modelo permite definir tipos de entidad como "parte demandante", "tribunal" o "fecha de sentencia" en tiempo de inferencia, sin reentrenar, lo que facilita adaptarse a distintos dominios juridicos.
- **Clasificacion de tickets de soporte**: usando clasificacion con grupos nombrados, se puede asignar simultaneamente categoria (hardware, software, facturacion) y prioridad (baja, media, alta) a cada ticket, como se muestra en la model card con el ejemplo del ticket #4821.
- **Extraccion estructurada de facturas y recibos**: los campos tipados (fecha, numero, categorico) permiten parsear importes, fechas de emision y tipos de gasto directamente a estructuras Python validadas con Pydantic.
- **Analisis de relaciones en noticias financieras**: la extraccion conjunta de relaciones permite identificar vinculos como "empresa A adquiere empresa B" o "directivo X trabaja en empresa Y" especificando las entidades y relaciones relevantes.
- **Calculo de metricas a partir de texto**: el campo `$calculate` permite responder preguntas como "cuanto crecio el ingreso entre 2022 y 2023" operando sobre cifras extraidas del texto, util para resumenes financieros automatizados.
- **Enriquecimiento de bases de datos CRM**: a partir de correos o notas de reuniones, el modelo extrae nombres, empresas, roles y fechas en registros anidados (empresa > departamento > empleado), facilitando la actualizacion automatica de fichas de clientes.
- **Moderacion y analisis de contenido**: la clasificacion multi-etiqueta con grupos nombrados permite detectar simultaneamente sentimiento, topico y otras dimensiones en resenas o comentarios de usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,2 GB en el repositorio, por lo que en precision FP16 requiere aproximadamente 1,6 GB de VRAM; en FP32, alrededor de 3,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (GTX 1660 en adelante con 6 GB o mas) puede alojar el modelo.
- Opciones de despliegue: el modelo requiere la libreria `gliformer` (instalable via `pip install gliformer` o desde el repositorio GitHub). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; el despliegue esta orientado al framework propio GLiFormer con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Idiomas |
|---|---|---|---|---|---|
| GLiFormer 0.4B v1.5 | 794M total (434M backbone) | No disponible | NER, clasificacion, relaciones, extraccion estructurada, calculo | Apache 2.0 | Ingles |
| DeBERTa-large (base) | 434M | 512 tokens (tipico) | Representaciones y clasificacion basica | MIT | Ingles |
| GLiNER (family) | Variable (desde 50M) | No disponible | NER zero-shot | Apache 2.0 | Multiples |

La comparativa directa con alternativas especificas es limitada porque GLiFormer integra en un solo checkpoint tareas que normalmente requieren modelos separados (NER, clasificacion, relation extraction, structured extraction). Frente a DeBERTa-large, GLiFormer anade cabezas de tarea y capacidad de especificar esquemas en inferencia. Frente a GLiNER, amplia el alcance mas alla de NER hacia clasificacion, relaciones y estructuras complejas. No se dispone de datos de rendimiento comparativo en benchmarks estandar.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no esta entrenado ni validado para otros idiomas.
- Es un modelo exclusivamente de texto: no procesa layout, imagenes ni audio, lo que limita su uso en documentos escaneados sin OCR previo.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas especificas no esta cuantificado publicamente.
- Riesgo de alucinacion en campos calculados o extracciones con esquemas muy abiertos: el modelo puede generar valores plausibles pero incorrectos cuando el texto no contiene la informacion solicitada.
- La longitud de contexto no esta especificada; textos muy largos pueden requerir truncamiento o segmentacion.
- La dependencia del framework `gliformer` limita la portabilidad frente a ecosistemas mas estandarizados (transformers, vLLM).
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantias sobre exactitud en dominios regulados (legal, medico, financiero).
- El modelo tiene un numero reducido de descargas (139) y likes (17), lo que sugiere una adopcion temprana y comunidad limitada para soporte.

## Enlaces

- Hugging Face: https://huggingface.co/knowledgator/gliformer-0.4b-v1.5
- Repositorio GitHub GLiFormer: https://github.com/Knowledgator/GLiFormer
- Documentacion GLiFormer: https://docs.knowledgator.com/docs/frameworks/gliformer/
- Blog de lanzamiento (system-one-model): https://knowledgator.com/blog/system-one-model
- API Extract-It: https://platform.knowledgator.com/inference/extract-it
- Modelo base DeBERTa-large-joint-3000: https://huggingface.co/knowledgator/DeBERTa-large-joint-3000
