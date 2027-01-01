# Angshul/Bayesian_LangGraph

## Resumen

Bayesian_LangGraph no es un modelo de lenguaje, sino un repositorio de codigo Python que implementa un pipeline de RAG (generacion aumentada por recuperacion) con orquestacion mediante un StateGraph real de LangGraph y recuperacion basada en inferencia bayesiana generalizada. Lo desarrolla el usuario Angshul (autor del repositorio de GitHub vinculado) y se publica en Hugging Face bajo licencia MIT el 20 de octubre de 2026.

El problema que resuelve es el de la recuperacion y respuesta con conciencia de incertidumbre: en lugar de ponderar documentos solo por similitud, aplica una posterior bayesiana generalizada con un prior Beta de fiabilidad y metadatos de autoridad y frescura, y ademas puede abstenerse de responder cuando falta evidencia o hay conflictos entre fuentes. Frente a la version original del repositorio, corrige varios defectos: sustituye un bucle Python propio por un StateGraph autentico, arregla la normalizacion de pesos logaritmicos y el remuestreo final del SMC, y anade una linea base TF-IDF y evaluacion reproducible.

Es relevante ahora porque el patron de "abstenerse ante incertidumbre" es una necesidad practica en RAG de produccion, y el proyecto demuestra una implementacion funcional y verificada (langgraph 1.2.16 y langchain-core 1.6.11) que no requiere GPU y cuya generacion por defecto es extractiva y con citas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de estados (LangGraph StateGraph) sobre recuperacion bayesiana generalizada; no es un modelo neural |
| Parametros totales | no disponible (no aplica: repositorio de codigo, sin pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del generador externo que se suministre; el generador por defecto es extractivo) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponibles (el autor no los declara; el ejemplo y la evaluacion estan en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible; distribucion como codigo Python instalable (`pip install -e .`) |

## Arquitectura y entrenamiento

El nucleo no es una red neuronal entrenada sino un sistema simbolicoprobalistico. El grafo de LangGraph ejecuta la topologia `START -> retrieve -> assess -> (generate | abstain) -> END`. La recuperacion usa la posterior bayesiana generalizada `p(d | q) ∝ p(d) (similarity(q,d) + eps)^tau`, combinada con un prior Beta de fiabilidad (`reliability_alpha`, `reliability_beta`) y metadatos de autoridad y frescura (`authority`, `freshness`). El modulo `src/bayesian_langgraph/smc.py` implementa un SMC (Sequential Monte Carlo) con ponderacion por importancia y correccion de densidad de propuesta.

No hay entrenamiento con datos en el sentido habitual: no se reportan tokens de entrenamiento, composicion de dataset, RLHF ni DPO. El componente generativo por defecto es extractivo y con citas, y el autor indica que se puede suministrar un generador respaldado por un modelo de lenguaje si se desea. Entre los cambios tecnicos destacados de esta version estan la eliminacion de configuracion exclusiva de Colab, la normalizacion correcta de casos con todos los pesos en `-inf`, la correccion del remuestreo del ultimo paso para evitar que la posterior vuelva a ser uniforme, y la incorporacion de una linea base TF-IDF y de una evaluacion RAG reproducible.

## Capacidades

- Recuperacion de documentos con ponderacion bayesiana sensible a fiabilidad, autoridad y frescura.
- Orquestacion real mediante LangGraph StateGraph con nodos de recuperacion, evaluacion y bifurcacion entre generacion y abstencion.
- Abstención consciente de la incertidumbre cuando falta evidencia o hay conflictos sin resolver entre fuentes.
- Generacion de respuestas extractiva y anclada a citas, con generador opcional respaldado por un modelo de lenguaje.
- Implementacion reutilizable de SMC con ponderacion por importancia y correccion de densidad de propuesta.
- Evaluacion reproducible con linea base TF-IDF y pruebas de integracion del grafo compilado.
- No se documenta soporte multilingue, vision ni audio.
- No se documenta tool calling ni razonamiento de multiples pasos mas alla del grafo de dos decisiones (generar o abstenerse).

## Casos de uso

- Atencion al cliente sobre politicas internas: el ejemplo de la model card (portal de RRHH PeopleHub frente a la fuente legacy WorkSphere) muestra como el sistema prioriza la fuente oficial con mayor autoridad y frescura y evita respuestas basadas en cache obsoleta.
- Sistemas de conocimiento con fuentes en conflicto: el nodo de evaluacion permite detectar contradicciones entre documentos y abstenerse o marcar la respuesta como conflictiva, algo util en bases de normativa o documentacion versionada.
- Pipelines RAG de bajo coste sin GPU: al no requerir aceleracion y usar un generador extractivo por defecto, es adecuado para entornos con restricciones de infraestructura donde solo se necesita localizar y citar evidencia.
- Control de calidad de un RAG existente: la linea base TF-IDF y los benchmarks incluidos sirven como referencia interna para medir mejoras de recuperacion y tasa de abstención antes de introducir un modelo generativo.
- Filtrado de evidencia obsoleta por frescura: el metadato `freshness` permite degradar documentos antiguos en la posterior, util en alertas operativas o fichajes de estado que caducan rapido.
- Evaluacion de metodos probabilistas de recuperacion: la utilidad SMC corregida facilita experimentos academicos sobre muestreo secuencial de documentos con pesos de importancia.

## Benchmarks y rendimiento

Resultados publicados por el autor en `artifacts/rag_benchmark_results.json`:

| Suite | Sistema | Recall@1 | MRR | Answer accuracy | Abstention accuracy | End-to-end accuracy |
|---|---|---:|---:|---:|---:|---:|
| Clean RAG (8 QA) | Bayesian | 1.000 | 1.000 | 1.000 | n/a | 1.000 |
| Clean RAG (8 QA) | Plain TF-IDF | 1.000 | 1.000 | 1.000 | n/a | 1.000 |
| Conflict/missing RAG (18 QA) | Bayesian | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Conflict/missing RAG (18 QA) | Plain TF-IDF | 0.250 | 0.611 | 0.250 | 0.333 | 0.278 |

Prueba a nivel de framework: `evaluation/framework_rag_benchmark.py` ejecuta los casos a traves del grafo LangGraph compilado con la topologia `START -> retrieve -> assess -> {generate | abstain} -> END`, validado con langgraph 1.2.16 y langchain-core 1.6.11. Resultado: 8/8 casos limpios y 18/18 casos de conflicto o evidencia ausente superados de extremo a extremo (salida en `artifacts/framework_rag_benchmark_results.json`).

El propio autor advierte que estas pruebas son controles internos del repositorio y no una garantia de precision universal en RAG. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de modelos de lenguaje, porque el proyecto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no requiere GPU con el generador extractivo por defecto; el consumo de VRAM depende del modelo generativo opcional que se conecte.
- GPU recomendadas: no aplica para la configuracion por defecto. Si se añade un generador neuronal, las recomendaciones dependen de ese modelo concreto.
- Cabe en GPU de consumo: si, la configuracion por defecto funciona en CPU; con un generador externo de pocos miles de millones de parametros cabria en GPUs de consumo, aunque no se especifican cifras en la informacion disponible.
- Opciones de despliegue: paquete Python instalable con `pip install -e .`; ejecucion mediante el grafo compilado de LangGraph; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque el proyecto no distribuye pesos.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de lenguaje, ya que este recurso es un framework RAG y no un modelo con pesos. Dentro de la misma categoria (frameworks RAG con orquestacion y gestion de incertidumbre) se puede contrastar unicamente con las herramientas mencionadas en la propia documentacion:

| Criterio | Bayesian_LangGraph | LlamaIndex / LangChain RAG estandar | TF-IDF puro (linea base del repo) |
|---|---|---|---|
| Tipo | Pipeline RAG con StateGraph y posterior bayesiana | Frameworks generales RAG con orquestacion | Recuperacion lexica sin inferencia |
| Gestion de incertidumbre | Abstención explicita por evidencia ausente o conflicto | No nativa (requiere implementarla) | No disponible |
| Licencia | MIT | MIT (Apache en algunos componentes, segun version) | Codigo de ejemplo del repositorio |
| Requiere GPU | No (generador extractivo por defecto) | Segun modelo generativo | No |
| Rendimiento en casos con conflicto | 1.000 end-to-end en la suite interna de 18 QA | No medido en la informacion disponible | 0.278 en la misma suite |

No se dispone de datos de benchmark comparables con otros frameworks de la comunidad en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generacion libre ni razonamiento general; solo recupera, evalua y responde de forma extractiva o absteniendose.
- La evaluacion se limita a suites internas controladas (8 y 18 preguntas) elaboradas por el autor; no hay evidencia de rendimiento en corpus reales amplios ni en otros idiomas.
- La calidad de la abstención depende completamente de los metadatos (fiabilidad, autoridad, frescura) que se asignen manualmente a cada documento; metadatos mal calibrados degradaran las decisiones.
- El umbral y la formulacion de la posterior (`tau`, `eps`) pueden requerir ajuste por dominio y no se documentan valores recomendados generales.
- La licencia MIT permite uso comercial sin restricciones, pero el codigo se distribuye sin garantias y el autor advierte que los resultados no implican precision universal.
- Sesgos: no se documentan sesgos como en un modelo entrenado, pero el resultado heredara los sesgos de los documentos indexados y de los metadatos suministrados.
- Alucinacion: reducida por el diseno extractivo con citas, pero si se conecta un generador neural opcional el riesgo de alucinacion reaparece y depende de ese modelo.
- Idiomas soportados no declarados: el ejemplo, la benchmark y la documentacion estan en ingles, por lo que el comportamiento en castellano u otros idiomas no esta verificado.
- Para produccion conviene fijar las versiones de LangGraph y langchain-core, ya que la validacion se realizo con versiones concretas (1.2.16 y 1.6.11) y cambios en la API del StateGraph pueden romper la integracion.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Angshul/Bayesian_LangGraph
- Repositorio de codigo fuente: https://github.com/AngshulMajumdar/Probabilistic-Bayesian-LangGraph-API
- Archivos citados en la documentacion: `VALIDATION.md`, `artifacts/rag_benchmark_results.json`, `artifacts/framework_rag_benchmark_results.json`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
