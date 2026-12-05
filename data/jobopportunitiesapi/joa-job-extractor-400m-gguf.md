# JobOpportunitiesAPI/joa-job-extractor-400m-gguf

## Resumen

joa-job-extractor-400m-gguf es un modelo de extraccion de informacion especializado en ofertas de empleo, desarrollado por Job Opportunities API. Se trata de un ajuste fino (LoRA fusionado) del modelo IBM Granite 3.1 1B-A400M Instruct, una arquitectura Mixture-of-Experts con 1.334 millones de parametros totales y aproximadamente 400 millones activos por token. El modelo recibe el texto de una oferta de empleo y devuelve un unico objeto JSON plano con 13 campos: si la oferta sigue abierta, titulo, empresa, ubicacion, salario (moneda, minimo, maximo, periodo), fecha de publicacion, si el anunciante es una agencia, tipo de trabajo remoto y seniority.

Su proposito es sustituir o complementar parsers basados en reglas en la extraccion de salarios y metadatos de ofertas publicas. Segun su model card, su punto mas fuerte es el salario: detecta cifras que los parsers de reglas no encuentran, incluido texto en aleman, frances y neerlandes. El autor lo concibe como una segunda pasada despues de un parser de reglas, ejecutandose en hardware propio y en lote.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp en tres precisiones (Q4_K_M, Q8_0 y f16), con licencia Apache 2.0. Esta disenado para un unico prompt fijo de sistema de unos 1,4K tokens y un mensaje de usuario con estructura de "evidence bundle" de cinco secciones; el contexto recomendado es de al menos 24K tokens, ya que los bundles tipicos rondan los 4,8K tokens y el mayor evaluado alcanzo unos 17,7K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Granite 3.1 1B-A400M) |
| Parametros totales | 1.334.628.352 |
| Parametros activos | Aproximadamente 400 millones por token |
| Longitud de contexto | No disponible en la model card; el autor recomienda ejecutar con al menos 24K tokens |
| Tipos de cuantizacion | Q4_K_M (0,82 GB), Q8_0 (1,42 GB), f16 (2,67 GB) |
| Idiomas soportados | Ingles, aleman, frances, neerlandes |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 3.1 1B-A400M Instruct, un transformer con capas Mixture-of-Experts en el que solo se activan aproximadamente 400 millones de parametros por token de los 1.334 millones totales. Sobre esa base se aplico un ajuste fino con un adaptador LoRA orientado a una tarea unica de extraccion estructurada; el adaptador se fusiono en los pesos base y el resultado se convirtio a GGUF para su uso con llama.cpp.

El entrenamiento se realizo sobre un prompt de sistema fijo de unos 1,4K tokens que define las reglas de decision (oferta abierta o cerrada), las reglas de cada campo (salario, ubicacion, seniority, etc.) y el formato de salida JSON. El mensaje de usuario sigue una estructura de "evidence bundle" con cinco secciones ordenadas por prioridad: pagina renderizada, JSON-LD JobPosting, registros de API del ATS, senales de liveness y texto almacenado por JOA. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Extraccion de informacion estructurada: convierte el texto de una oferta de empleo en un objeto JSON plano con 13 campos y un esquema fijo.
- Deteccion de salario: extrae moneda (codigo ISO), salario minimo, salario maximo y periodo (hora, dia, semana, mes o ano), incluyendo ofertas en aleman, frances y neerlandes.
- Clasificacion de estado de la oferta: determina si la oferta sigue abierta y, si no lo esta, asigna un motivo (hard_404, soft_404, redirect_to_search, server_error, login_wall, wrong_job o expired_notice).
- Normalizacion de ubicacion: formato "Ciudad, Region, Pais", con estados de EE. UU. en dos letras y pais "USA"; deja partes vacias en lugar de inventarlas.
- Clasificacion de seniority en ocho niveles (Entry Level 0 y 1 ano, Mid, Senior, Lead, Manager, Director, Executive).
- Deteccion de agencia: indica si el anunciante no es el empleador directo (portal de empleo o empresa de seleccion).
- Clasificacion de modalidad: onsite, hybrid o remote.
- Fecha de publicacion en formato dd/mm/yyyy cuando la oferta la declara.
- Multilingue en cuatro idiomas: ingles, aleman, frances y neerlandes.
- No soporta tool calling, function calling ni uso como agente; no navega ni descarga paginas, solo procesa el texto que recibe.

## Casos de uso

- Extraccion de salarios en lote: procesar un corpus de ofertas ya descargadas y recuperar cifras salariales que un parser de reglas no detecta, ejecutando el modelo con temperatura 0 en hardware propio. Es el uso principal declarado por el autor.
- Segunda pasada sobre un parser de reglas: integrar el modelo como etapa de recuperacion despues de un extractor basado en reglas, de modo que solo procese los registros donde el parser no encontro salario.
- Agregacion de ofertas multilingues: normalizar ofertas en aleman, frances y neerlandes a un mismo esquema JSON para construir bases de datos comparables entre mercados.
- Monitorizacion de portales de empleo: detectar ofertas cerradas mediante el campo job_in_url y el motivo de inactividad, para retirar anuncios caducados de un indice.
- Analisis de mercado laboral: agregar salarios por puesto, region y nivel de seniority a partir de los campos normalizados (salary_min, salary_max, salary_period, seniority, location).
- Clasificacion de anunciantes: distinguir ofertas publicadas por el empleador directo de las publicadas por agencias o portales, usando el campo is_agency.
- Enriquecimiento de pipelines de datos de empleo: alimentar un almacen de datos con registros estructurados a partir de texto no estructurado, con un coste de inferencia bajo gracias a sus aproximadamente 400 millones de parametros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones internas sobre salarios (afirma que supera a los parsers de reglas, especialmente en aleman, frances y neerlandes) y que el bundle mas largo evaluado fue de unos 17,7K tokens, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni metricas de extraccion (precision, recall o F1).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, 1,5-2 GB con Q8_0 y 3 GB con f16, mas el espacio de contexto (con 24K tokens de ventana el consumo de KV cache es adicional y depende de la configuracion de llama.cpp).
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; el modelo cabe holgadamente en una RTX 3060 de 12 GB, RTX 4060, RTX 4090 o incluso en GPUs de 4-6 GB con Q4_K_M. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y cualquier servidor compatible con GGUF (por ejemplo, llama.cpp server o endpoints compatibles con la API de Hugging Face, segun las etiquetas del repositorio). vLLM y TGI no se mencionan en la model card para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (400M activos) y la temperatura 0 con max_tokens 1024, se espera una generacion rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| joa-job-extractor-400m-gguf | 1.334M totales / ~400M activos | No disponible (recomendado >= 24K) | Extraccion JSON de ofertas de empleo | Apache 2.0 | GGUF |
| ibm-granite/granite-3.1-1b-a400m-instruct (base) | 1.334M totales / ~400M activos | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Safetensors, GGUF |
| Parsers de reglas (no neuronales) | No aplica | No aplica | Extraccion de campos de ofertas | Variable | Codigo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa con otros extractores neuronales especializados en ofertas de empleo no esta disponible.

## Limitaciones y advertencias

- Dependencia estricta del prompt: el modelo solo funciona bien con el prompt de sistema exacto de system_prompt.txt (con el marcador {today} sustituido por la fecha de captura) y con el formato de evidence bundle de cinco secciones; usarlo con otro prompt degrada la salida.
- Salida restringida a un unico esquema JSON plano de 13 claves; no admite otros formatos ni instrucciones arbitrarias.
- No navega, no descarga paginas y no tiene herramientas: solo procesa el texto que se le entrega.
- Riesgo de alucinacion en campos como salario o ubicacion; la model card indica que las partes desconocidas deben quedar vacias o en null, pero no hay garantia y conviene validar la salida en produccion.
- Contexto: los bundles tipicos rondan los 4,8K tokens y el mayor evaluado fue de unos 17,7K; el autor recomienda al menos 24K de ventana, por lo que bundles mas largos pueden truncarse.
- Idiomas limitados a ingles, aleman, frances y neerlandes; no se declara soporte para castellano.
- Uso previsto limitado: no debe emplearse para decidir sobre personas, puntuar candidatos ni extraer datos de paginas que no sean ofertas de empleo.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base IBM Granite 3.1.
- Sin datos publicados de benchmarks ni de sesgos; no hay evaluacion independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobOpportunitiesAPI/joa-job-extractor-400m-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-1b-a400m-instruct
- Sitio del autor: https://jobopportunitiesapi.org
- Prompt de sistema: system_prompt.txt dentro del repositorio de Hugging Face
- Ejemplos de entrada y salida: carpeta examples/ dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
