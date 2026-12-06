# fermentedDairy/Agents-A1-Q4_K_M-GGUF-Text-Only

## Resumen

Agents-A1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por InternScience, disenado especificamente para tareas agenticas: busqueda de largo horizonte, ingenieria, investigacion cientifica, seguimiento de instrucciones y uso de herramientas. Con aproximadamente 35.000 millones de parametros totales y una arquitectura MoE, el modelo busca alcanzar un rendimiento comparable a sistemas de escala billonaria (como los citados GPT-5.5, DeepSeek-V4-pro o Kimi-K2.6) sin necesidad de ese orden de magnitud en parametros.

La variante aqui descrita es una cuantizacion GGUF Q4_K_M publicada por el usuario fermentedDairy, etiquetada como "Text-Only" (solo texto), lo que sugiere que se ha descartado la torre de vision presente en el modelo base. El repositorio ocupa 22,1 GB y los pesos en safetensors del modelo base suman 34.660.610.688 parametros reales. El modelo base se distribuye bajo licencia Apache 2.0.

El modelo resulta relevante porque propone un paradigma de escalado centrado en el horizonte de trayectorias y en la heterogeneidad de habilidades agenticas, en lugar del escalado puro de parametros. Su entrenamiento en tres etapas (SFT de dominio completo, profesores por dominio y destilacion on-policy multi-profesor) es la innovacion tecnica central que la model card destaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; modelo base con capacidad de vision (VLM) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | no disponible (la model card no detalla el numero de expertos ni los activos; el nombre "35B-A3B" sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (esta variante); el autor del modelo base publica multiples variantes cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta variante); safetensors en el modelo base (compatible con Transformers, vLLM, SGLang) |

## Arquitectura y entrenamiento

Agents-A1 es un modelo MoE de aproximadamente 35B parametros totales (la nomenclatura "35B-A3B" del anuncio sugiere unos 3B parametros activos por token, aunque la model card no lo confirma explicitamente). El modelo base incorpora capacidades de vision (etiquetas vlm y vision), que esta variante GGUF "Text-Only" parece haber eliminado.

El entrenamiento se estructura en tres etapas segun la model card: primero, un ajuste supervisado (SFT) de dominio completo para alinear el modelo base con comportamientos agenticos amplios; segundo, el entrenamiento de modelos profesores a nivel de dominio para capturar experiencia especializada en cada area; y tercero, una destilacion on-policy multi-profesor y multi-dominio con optimizacion consciente de la heterogeneidad, orientada a mejorar la transferencia de conocimiento entre dominios. Ademas, el modelo se entrena con una infraestructura de conocimiento-accion anclada al dominio que construye conjuntamente acciones, observaciones y resultados de verificadores, convirtiendo el proceso del agente en un objetivo entrenable. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Razonamiento agentico: descomposicion de tareas complejas en subpasos ejecutables, planificacion anticipada y adaptacion de estrategia segun resultados intermedios.
- Uso de herramientas: soporte nativo de function calling e integracion con APIs, interpretes de codigo, motores de busqueda y otras herramientas externas.
- Razonamiento cientifico y profesional con integracion de herramientas.
- Seguimiento de instrucciones multi-restriccion en dominios diversos.
- Busqueda de largo horizonte (long-horizon search).
- Tareas de ingenieria y resolucion de problemas tecnicos.
- Capacidades de vision en el modelo base (no presentes en esta variante Text-Only).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de busqueda profunda: el modelo puede gestionar trayectorias largas de busqueda web con multiples saltos, reformulando consultas y verificando resultados intermedios, gracias a su entrenamiento especifico en busqueda de largo horizonte (destaca en BrowseComp con 75,5).
- Automatizacion de investigacion cientifica: integrado con herramientas de calculo y bases de datos cientificas, puede asistir en la formulacion de hipotesis, recuperacion de literatura y analisis de resultados experimentales (respaldado por sus resultados en FrontierScience-Olympiad y FrontierScience-Research).
- Asistentes de codigo en pipelines de CI/CD: con soporte de tool calling, puede integrarse en flujos de revision de codigo, generacion de tests y depuracion automatizada (SciCode 44,3).
- Atencion al cliente con agentes multi-turno: su capacidad de seguimiento de instrucciones (IFEval 94,8, IFBench 80,6) lo hace adecuado para flujos conversacionales con restricciones estrictas de formato y politica.
- Orquestacion de agentes en produccion: como modelo central de un sistema multi-agente que delega en APIs externas, interpretes y buscadores, aprovechando su function calling nativo.
- Razonamiento profesional asistido por herramientas: respuesta a preguntas de dominio especializado con acceso a calculadoras, bases de datos o motores de busqueda (HLE con herramientas 47,6).
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M en GGUF permite ejecutar el modelo en hardware de consumo o servidores modestos mediante llama.cpp u Ollama, a costa de cierta perdida de precision frente al modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card del modelo base (no especificos de la cuantizacion Q4_K_M):

| Benchmark | Resultado |
|---|---|
| Seal-0 | 56,4 (SOTA general) |
| HiPhO | 46,4 (SOTA general) |
| FrontierScience-Olympiad | 79,0 (SOTA general) |
| FrontierScience-Research | 40,00 (SOTA general) |
| IFBench | 80,6 (SOTA general) |
| IFEval | 94,8 (SOTA general) |
| BrowseComp | 75,5 (mejor entre comparables ~35B) |
| XBench-DS-2510 | 86,0 (mejor entre comparables ~35B) |
| GAIA | 96,0 (mejor entre comparables ~35B) |
| SciCode | 44,3 (mejor entre comparables ~35B) |
| HLE con herramientas | 47,6 (mejor entre comparables ~35B) |
| MolBench-bind | 56,8 (mejor entre comparables ~35B) |

La model card afirma que el modelo es competitivo frente a GPT-5.5, DeepSeek-V4-pro y Kimi-K2.6. No se han publicado resultados especificos de la version cuantizada Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 22,1 GB, por lo que se necesitan al menos ~24 GB de VRAM para cargar los pesos completos en GPU; con offloading parcial a RAM puede ejecutarse en GPUs de 12-16 GB a costa de latencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia completa en GPU. En GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) requerira offloading.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) de forma ajustada y en RTX 3090 (24 GB); en GPUs de 16 GB con offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio u otros runners compatibles con GGUF. El modelo base es compatible con vLLM, SGLang y Transformers, pero esta variante GGUF esta pensada para runners de cuantizacion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agents-A1 (esta ficha) | ~35B totales (MoE) | no disponible | Apache 2.0 | Orientado a agentes, busqueda de largo horizonte y ciencia; SOTA en varios benchmarks segun su model card |
| DeepSeek-V4-pro | no disponible | no disponible | no disponible | Citado como referencia de frontera en la model card; mayor escala |
| Kimi-K2.6 | no disponible | no disponible | no disponible | Citado como referencia de frontera en la model card; mayor escala |
| GPT-5.5 | no disponible (propietario) | no disponible | propietario | Citado como referencia de frontera; no open source |

No se dispone de datos detallados de parametros, contexto ni licencia de los modelos de comparacion en la informacion proporcionada; las referencias provienen unicamente de la model card del autor.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en safetensors; los benchmarks reportados corresponden al modelo original, no a esta variante.
- Esta variante es "Text-Only": se ha eliminado la capacidad de vision del modelo base, por lo que no procesa imagenes.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas cientificas y de busqueda donde el modelo puede generar referencias o resultados no verificados; se recomienda validacion externa.
- No se detalla en la informacion disponible la composicion del dataset de entrenamiento ni los sesgos conocidos; cabe esperar sesgos presentes en los datos web y cientificos utilizados.
- Idiomas soportados no documentados: el rendimiento fuera del ingles (presumiblemente el idioma principal) no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion (fermentedDairy) no ofrece garantias sobre el artefacto; conviene verificar la trazabilidad respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria del artefacto cuantizado.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/fermentedDairy/Agents-A1-Q4_K_M-GGUF-Text-Only
- Modelo base en Hugging Face: https://huggingface.co/InternScience/Agents-A1
- Pagina del proyecto: https://internscience.github.io/Agents-A1/
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.30616
- Repositorio GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Agents-A1
- Coleccion de variantes cuantizadas: https://huggingface.co/collections/InternScience/agents-a1
- Cuantizaciones de mlx-community: https://huggingface.co/collections/mlx-community/agents-a1
