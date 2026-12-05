# GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0

## Resumen

Giga-Embeddings-instruct-3B-0826-ft-2.0 es un adaptador LoRA publicado por el usuario GeorgeCU sobre el modelo de embeddings ai-sage/Giga-Embeddings-instruct-3B-0826. El adaptador especializa el modelo base para tareas de recuperacion de informacion, clasificacion, clustering y similitud semantica en el dominio financiero y bancario, entrenandose sobre documentos publicos del Banco Central de Rusia (Bank of Russia) distribuidos en 22 dominios tematicos.

El modelo resuelve el problema de la baja calidad de recuperacion y clasificacion de embeddings genericos en corpus regulatorios financieros altamente especializados: normativa de politica monetaria, prevencion de blanqueo de capitales, proteccion al consumidor financiero, mercados de valores, seguros, fondos de pensiones, microfinanzas, sistema de pagos nacional, moneda digital, etc. Al tratarse de un adaptador PEFT, no modifica los pesos del modelo base: se carga como un delta de 33 millones de parametros (66,1 MB en BF16) sobre el transformer subyacente de 3B.

Su relevancia practica radica en que demuestra que un ajuste fino ligero (LoRA con r=64) sobre un modelo de embeddings de 3B puede mejorar de forma sustancial el rendimiento en dominios regulatorios verticales sin degradar las tareas generales en ruso, ya que en el entrenamiento se mezclaron datos de lenguaje general. La ficha se publica en diciembre de 2026 y acumula 207 descargas y 5 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer de embeddings (modelo base ai-sage/Giga-Embeddings-instruct-3B-0826) |
| Parametros totales | 33 030 144 parametros del adaptador (modelo base de 3B no incluido en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en BF16; el modelo base admite las cuantizaciones que soporte su formato) |
| Idiomas soportados | no disponible de forma explicita; los datos de entrenamiento y las evaluaciones son en ruso |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT/LoRA, BF16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de embeddings de 3B de parametros. El ajuste es un LoRA con rango r=64, alpha=128 y dropout 0,05, insertado en las proyecciones q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizo en dos etapas con BF16 y la funcion de perdida Cached Multiple Negatives Ranking Loss, una variante de contrastive learning que reutiliza embeddings cacheados para permitir mini-batches efectivos grandes.

La primera etapa entreno 1 epoca (3693 pasos) con learning rate 6e-5, batch por dispositivo de 256 y mini-batch de 64, seleccionando el checkpoint del paso 2772 por MRR@10 de validacion. La segunda etapa partio de ese checkpoint y entreno 800 pasos adicionales (aproximadamente 0,166 epocas) con learning rate 3e-5, batch 256 y mini-batch 32, eligiendo el paso 300 por un MRR@10 de validacion del 91,85%. Los datos de entrenamiento combinan pares pregunta-respuesta extraidos de documentos del Banco de Rusia en 22 dominios (con solapamiento entre ellos) y un conjunto de clasificacion de 6112/774/695 muestras train/validation/test con etiquetas tematicas aplicadas tanto a preguntas como a respuestas. Se mezclaron datos de lenguaje general para preservar el rendimiento fuera del dominio financiero.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica densa (dense retrieval) en corpus financieros y regulatorios.
- Busqueda de respuestas (question answering retrieval) sobre pares pregunta-respuesta de normativa del Banco de Rusia.
- Clasificacion tematica de textos financieros en 22 dominios (evaluada con regresion logistica y kNN sobre los embeddings).
- Clustering de documentos por tematica (evaluado con ARI y V-measure).
- Evaluacion de similitud semantica de textos (STS).
- Capacidades multilingues: no disponibles de forma explicita; el entrenamiento y las evaluaciones son en ruso.
- Soporte de tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo).
- Capacidad especial: adaptador PEFT cargable dinamicamente sobre el modelo base sin duplicar los 3B de parametros.

## Casos de uso

- Busqueda normativa interna en entidades financieras: indexar la normativa del Banco de Rusia y permitir consultas en lenguaje natural, usando el adaptador para mejorar el MRR@10 en dominios como politica monetaria, seguridad de la informacion o sistema de pagos nacional.
- Atencion al cliente en banca: recuperar el fragmento normativo o la respuesta oficial relevante ante preguntas de usuarios sobre productos, comisiones o requisitos regulatorios, con pares pregunta-respuesta ya presentes en el dataset de entrenamiento.
- Clasificacion automatica de tickets y consultas regulatorias: asignar cada consulta a uno de los 22 dominios tematicos mediante un clasificador ligero (regresion logistica o kNN) entrenado sobre los embeddings del adaptador.
- Cumplimiento normativo (compliance): agrupar por similitud semantica comunicaciones, contratos y circulares para detectar duplicados, solapamientos o cambios regulatorios entre versiones.
- Investigacion economica y regulatoria: agrupar y explorar grandes volumenes de documentos del banco central por tematica (clustering) para analisis de tendencias y elaboracion de informes.
- Deteccion de riesgos en prevencion de blanqueo de capitales (AML) y control de divisas: recuperar la normativa aplicable a un caso concreto a partir de una descripcion textual del mismo.
- Construccion de bases de conocimiento RAG en el sector financiero: usar el adaptador como retriever en pipelines de generacion aumentada por recuperacion sobre documentacion regulatoria, manteniendo el modelo base para generacion.

## Benchmarks y rendimiento

La model card presenta resultados en forma de graficas (imagenes) sin valores numericos tabulados, salvo el MRR@10 de validacion de la segunda etapa (91,85%). No se dispone de cifras concretas de MTEB, MRR por dominio, ARI, V-measure ni weighted F1 en la informacion proporcionada.

| Metrica | Valor |
|---|---|
| MRR@10 en validacion (etapa II, paso 300) | 91,85% |
| MRR@10 por dominio (22 dominios) | solo disponible como grafica, sin cifras |
| ARI / V-measure de clustering | solo disponible como grafica, sin cifras |
| Weighted F1 de clasificacion (LR y kNN) | solo disponible como grafica, sin cifras |
| MTEB ruso v1.1 | solo disponible como grafica, sin cifras |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 66,1 MB en BF16; el modelo base de 3B requiere aproximadamente 6 GB en BF16, 3-4 GB en cuantizacion de 8 bits y 2 GB en 4 bits (estimaciones estandar para 3B, no confirmadas en la model card).
- GPU recomendadas: el modelo base de 3B cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; para servir en produccion con alto throughput se recomienda A100 o H100.
- Cabe en GPU de consumo: si, el modelo base de 3B entra en GPUs con 8 GB o mas en BF16 y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el modelo base), vLLM (para servir embeddings del modelo base con el adaptador fusionado), llama.cpp/Ollama solo si el modelo base dispone de version GGUF; TGI no soporta de forma nativa embeddings en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Giga-Embeddings-instruct-3B-0826-ft-2.0 | 33M de adaptador sobre base de 3B | no disponible | Financiero/regulatorio (Banco de Rusia) | no disponible | Hugging Face (PEFT) |
| ai-sage/Giga-Embeddings-instruct-3B-0826 (base) | 3B | no disponible | General, ruso | no disponible | Hugging Face |
| Otros embeddings rusos (p. ej. familia ruBERT/ru-en) | no disponible | no disponible | General | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador esta especializado en el dominio financiero y regulatorio ruso; su rendimiento fuera de ese dominio depende de los datos generales mezclados y no esta cuantificado en la model card.
- Los idiomas soportados no se declaran de forma explicita; el entrenamiento y las evaluaciones son en ruso, por lo que el uso en castellano u otros idiomas no esta validado.
- Riesgo de sesgo derivado del corpus: los documentos del Banco de Rusia reflejan una perspectiva regulatoria concreta y pueden no cubrir practicas de otros mercados.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; es necesario contactar con el autor antes de usarlo en produccion.
- Al ser un adaptador PEFT, requiere cargar el modelo base por separado; el repo solo contiene el delta de 33M de parametros y no es utilizable de forma autonoma.
- La model card no publica cifras numericas de benchmarks (solo graficas), lo que limita la reproducibilidad y la comparacion objetiva.
- Es un modelo de embeddings, no generativo: no soporta tool calling, razonamiento multi-paso ni generacion de texto.
- No se especifica la longitud de contexto efectiva del modelo base en la informacion proporcionada; conviene verificarla antes de indexar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Banco de Rusia (fuente de los datos): https://www.cbr.ru/
