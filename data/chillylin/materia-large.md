# chillylin/MaterIA-Large

## Resumen

MaterIA-Large es un modelo de clasificación de texto desarrollado por el autor independente chillylin, orientado a la evaluacion de divulgaciones corporativas segun las 26 categorias de cuestiones generales del estandar SASB (Sustainability Accounting Standards Board). El modelo recibe una frase de un informe corporativo y devuelve 26 puntuaciones independientes en el intervalo [0, 1], una por categoria, lo que permite que una misma frase puntue alto en varias categorias simultaneamente. Es relevante para equipos de analisis ESG, contabilidad y cumplimiento normativo que necesitan procesar grandes volumenes de informes 10-K, 10-Q y 8-K de forma automatizada y auditable.

Tecnicamente se construye sobre el encoder DeBERTaV3-large de Microsoft (434 millones de parametros), al que se anade una cabeza lineal de 26 salidas. El modelo se entrena en cuatro etapas que incluyen adaptacion de dominio sobre un corpus de 33,8 millones de frases de informes SEC, supervision debil, especializacion por dimension SASB y destilacion. La ventana de contexto efectiva es de 256 tokens, suficiente para frases individuales pero no para documentos completos.

El modelo se distribuye con licencia MIT, incluye un identificador de pesos verificable mediante SHA-256 y se acompana de un programa de puntuacion open source que aplica la matriz de materialidad SASB segun el sector SICS de la empresa. Es una herramienta de nicho, no un modelo de proposito general, y su adopcion debe entenderse en el contexto de pipelines de analisis financiero y de sostenibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTaV3-large) con cabeza lineal de 26 salidas |
| Parametros totales | 434.012.160 (encoder 435,2M segun model card; cabeza adicional de 1024x26) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32; la model card no documenta cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder) + head.pt (PyTorch state dict) |
| Modelo base | microsoft/deberta-v3-large |
| Dimension de salida | 26 logits (uno por categoria SASB) |
| Tamano del repositorio | 1,7 GB |
| Identificador de pesos | d40ccc383cdf9e643a3843c17ccbadd5b58952e245fae5a8288ef421beadbd94 |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTaV3-large (transformer con atencion desenredada y embeddings de posicion relativos) seguido de un pooling medio sobre los tokens no de padding y una capa lineal de 1.024 a 26 logits. Cada logit se divide por una temperatura especifica de categoria registrada en `scoring_meta.json` y se aplica una sigmoide para obtener la puntuacion final. Las 26 categorias se organizan en cinco dimensiones SASB: medio ambiente (GHG, AQ, EM, WWM, WHMM, EI), capital social (HR, CP, DS, AA, PQ, CW, SP), capital humano (LP, EHS, EDI), modelo de negocio e innovacion (SCM, MSE, PICC, PDLM, BMR) y liderazgo y gobernanza (BE, CB, LRE, CIRM, SRM).

El entrenamiento consta de cuatro etapas. Primero, adaptacion de dominio de DeBERTaV3-large al SEC Filing Corpus v1.0 (33.853.168 frases anonimizadas de formularios 10-K, 10-Q y 8-K) mediante modelado de lenguaje enmascarado, con tres epocas, 196.377 pasos de optimizacion y una perplejidad de 2,01 en el conjunto de validacion. Segundo, supervision debil sobre frases puntuadas por un modelo profesor. Tercero, especializacion en cinco modelos DeBERTaV3-large, uno por dimension SASB. Cuarto, destilacion de esos cinco modelos en un unico encoder con 26 salidas, entrenado sobre 1.639.829 frases (la model card se interrumpe en este punto). No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificacion multietiqueta de frases de divulgacion corporativa en 26 categorias SASB, con puntuaciones independientes en [0, 1].
- Deteccion de contenido material en las cinco dimensiones SASB (medio ambiente, capital social, capital humano, modelo de negocio e innovacion, liderazgo y gobernanza).
- Puntuacion calibrada por temperatura y ajustable a distintas tasas base mediante la formula registrada en `prior_adjustment`.
- Integracion con el programa de puntuacion `materia-large`, que procesa CSV y XLSX y aplica la matriz de materialidad SASB segun el sector SICS de la empresa.
- Verificacion de integridad de pesos mediante identificador SHA-256 y comando `--identify`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.
- No es un modelo generativo: no produce texto, solo puntuaciones.

## Casos de uso

- Analisis ESG automatizado de informes anuales: el modelo puntua frase a frase los formularios 10-K y 10-Q de una cartera de empresas y permite identificar que categorias SASB cubre cada compania y con que intensidad, alimentando informes de sostenibilidad internos.
- Cumplimiento normativo y reporting CSRD/SASB: las puntuaciones por categoria permiten verificar que una divulgacion cubre las cuestiones materiales exigidas para el sector SICS de la empresa, usando la matriz de materialidad del programa de puntuacion.
- Investigacion academica en contabilidad y finanzas: el identificador de pesos y el DOI permiten reproducir exactamente los resultados de un estudio, algo critico en trabajos que analizan grandes corpus de divulgacion.
- Construccion de indices de materialidad: agregando las 26 puntuaciones a nivel de documento se pueden construir metricas de cobertura y profundidad de la divulgacion ESG por empresa y sector.
- Filtrado y triaje de documentos: en pipelines de ingestion de miles de informes, el modelo permite descartar frases irrelevantes o priorizar las que puntuan alto en categorias concretas antes de un analisis manual.
- Monitorizacion de cambios en divulgaciones: comparando las puntuaciones de un mismo emisor entre trimestres se detectan variaciones en la cobertura de categorias como emisiones (GHG) o gestion de residuos (WWM).
- Enriquecimiento de bases de datos financieras: las 26 puntuaciones pueden anadirse como columnas a datasets existentes para alimentar modelos predictivos o dashboards de analistas.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con las 26 categorias y las tasas base de entrenamiento (`prior_train`), pero el contenido proporcionado se interrumpe antes de mostrar las cifras. No se han publicado resultados completos de benchmarks en la informacion disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en float32 segun la model card; el programa de puntuacion funciona con una tarjeta grafica de unos 4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para procesamiento por lotes a gran escala se recomienda A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: el programa oficial `materia-large` (recomendado, con soporte de precision mixta automatica), transformers con PyTorch, y text-embeddings-inference segun los tags del repositorio. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo procesa frases de hasta 256 tokens y esta pensado para puntuacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaterIA-Large | 434M | 256 tokens | Clasificacion SASB (26 categorias) | MIT | Hugging Face, Zenodo |
| microsoft/deberta-v3-large | 435M | 512 tokens | Modelo base general (NLU) | MIT | Hugging Face |
| Modelos de clasificacion ESG genericos | no disponible | no disponible | Clasificacion binaria o multietiqueta ESG | variable | variable |

La comparacion directa con alternativas es limitada porque no se han identificado en la informacion proporcionada modelos publicos equivalentes que realicen la misma tarea de clasificacion en las 26 categorias SASB. DeBERTa-v3-large sirve como referencia del encoder base, pero no resuelve la tarea sin fine-tuning. Cualquier comparacion de rendimiento queda pendiente de los datos de evaluacion no incluidos en el extracto disponible.

## Limitaciones y advertencias

- Solo soporta ingles; las divulgaciones en otros idiomas no pueden procesarse directamente.
- Ventana de contexto de 256 tokens: no captura contexto a nivel de documento ni relaciones entre frases o secciones.
- Modelo de clasificacion, no generativo: no razona, no responde preguntas ni genera texto.
- Las puntuaciones son multietiqueta e independientes; una frase puede puntuar alto en varias categorias, lo que exige umbrales y logica de agregacion por parte del usuario.
- Las puntuaciones estan calibradas a una tasa base de entrenamiento concreta; para usarlas con otra distribucion hay que aplicar la formula de `prior_adjustment`, que el programa de puntuacion no aplica por defecto.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en frases ambiguas o con terminologia no vista en el corpus SEC.
- Sesgos potenciales derivados del corpus de entrenamiento (informes SEC de empresas estadounidenses) y del modelo profesor usado en la supervision debil; no se documentan analisis de sesgo.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso `NOTICE` con la licencia de DeBERTaV3-large.
- Los pesos deben cargarse en float32; versiones recientes de transformers cargan DeBERTaV3 en float16 por defecto, lo que altera las puntuaciones.
- El rendimiento en produccion depende de la calidad del profesor y de la destilacion, cuyos detalles completos no estan en el extracto disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chillylin/MaterIA-Large
- DOI del modelo: https://doi.org/10.5281/zenodo.22005141
- Paper (Ma y Schiehll, 2026, SSRN): https://doi.org/10.2139/ssrn.7714298
- Programa de puntuacion: https://github.com/chillylin/Materia
- Programa de entrenamiento: https://github.com/chillylin/Materia_training
- Corpus SEC Filing Corpus v1.0: https://doi.org/10.5281/zenodo.23817210
- Encoder adaptado al dominio: https://doi.org/10.5281/zenodo.22758014
- Modelo base DeBERTaV3-large: https://huggingface.co/microsoft/deberta-v3-large
