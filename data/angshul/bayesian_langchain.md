# Angshul/Bayesian_LangChain

## Resumen

Bayesian_LangChain es un repositorio de Hugging Face que contiene una implementación de recuperación aumentada por generación (RAG) sensible a la incertidumbre, construida sobre LangChain Core. Lo desarrolla el usuario Angshul (código fuente en el repositorio de GitHub AngshulMajumdar/Probabilistic-Bayesian-LangChain-API) y se distribuye con licencia MIT.

No es un modelo de lenguaje: es una librería de software que implementa una posterior de recuperación de tipo bayesiano generalizado para puntuar documentos candidatos frente a una consulta. Para una consulta `q` y un documento `d`, calcula `p(d | q) ∝ p(d) (similarity(q,d) + eps)^tau`, donde el prior `p(d)` se construye a partir de la media de fiabilidad Beta de la fuente, su autoridad y su frescura. El término de similitud se describe explícitamente como una verosimilitud de Bayes generalizado/Gibbs, no como una verosimilitud literal de modelo de lenguaje.

Su relevancia radica en que aborda un fallo habitual en pipelines RAG: premiar cualquier llamada a herramienta que tenga éxito en lugar de razonar sobre la calidad de la evidencia recuperada. Añade abstención explícita ante evidencia ausente o conflictos casi empatados sin resolver, síntesis de respuestas con citas y un benchmark RAG reproducible de extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Librería de software sobre LangChain Core con posterior de recuperación bayesiano generalizado; no es un modelo neuronal |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene código Python, no pesos) |

## Arquitectura y entrenamiento

El componente central es un índice bayesiano (`BayesianIndex`) que puntúa documentos mediante una posterior que combina un prior construido con la media de fiabilidad Beta (`reliability_alpha`, `reliability_beta`), la autoridad de la fuente y su frescura con un término de similitud. El repositorio incluye un utilitario SMC (Sequential Monte Carlo) con corrección de densidad de propuesta, concretamente el término `log target - log q` en los pesos de las partículas, que sustituye el comportamiento determinista de partículas idénticas por un SMC corregido por importancia.

Entre las correcciones declaradas respecto a versiones anteriores figuran: eliminación de comandos de shell de notebook y rutas hardcodeadas del código de librería, retirada del puntuador de haz no bayesiano `p_langchain` del runtime bayesiano, normalización corregida de pesos logarítmicos cuando todos son `-inf` y supresión del remuestreo en el paso final para preservar los pesos de la posterior. Se añade una implementación real de `BaseRetriever` y un punto de entrada `Runnable` de LangChain. No se indica ningún proceso de entrenamiento con datos ni de ajuste por RLHF/DPO, puesto que no hay modelo entrenado. El generador de evaluación por defecto es extractivo y anclado a evidencia; puede conectarse cualquier modelo compatible con LangChain para la respuesta generativa.

## Capacidades

- Puntuación probabilística de documentos candidatos con posterior bayesiana generalizada.
- Integración nativa con LangChain: implementación de `BaseRetriever` y exposición de `BayesianRAG.as_runnable()` como `RunnableLambda`.
- Abstención explícita cuando falta evidencia o cuando existe un conflicto entre fuentes con autoridad casi igual.
- Síntesis de respuestas ancladas a citas extraídas de la evidencia recuperada.
- Utilidad SMC con ponderación por importancia corregida para flujos que requieren partículas.
- Incorporación de metadatos de fiabilidad, autoridad y frescura por fuente en el prior.
- Funcionamiento sin GPU; el código es Python puro.
- Compatibilidad verificada con langchain-core 1.6.11.

## Casos de uso

- Atención al cliente sobre políticas internas: el modelo de posterior prioriza documentos oficiales y recientes frente a cachés obsoletas, de modo que preguntas como «¿cuál es el portal de RRHH actual?» devuelven la fuente vigente en lugar de la de mayor solapamiento léxico.
- Sistemas internos de conocimiento con fuentes de fiabilidad heterogénea: se asignan parámetros Beta por fuente (`reliability_alpha`, `reliability_beta`), autoridad y frescura, y el ranking refleja la calidad de la fuente además de la similitud.
- Pipelines RAG con requisito de abstención: en dominios regulados (legal, financiero, sanitario) el sistema devuelve abstención en lugar de inventar respuesta cuando no hay evidencia de soporte o cuando dos fuentes equiparables se contradicen.
- Integración en cadenas existentes de LangChain: al exponer un `BaseRetriever` y un `RunnableLambda`, puede sustituir a retrievers vectoriales o TF-IDF en cadenas ya desplegadas sin reescribir el flujo.
- Evaluación y auditoría de calidad de recuperación: el benchmark incluido permite medir Recall@1, MRR, exactitud de respuesta, exactitud de abstención y exactitud de extremo a extremo en conjuntos controlados de conflicto y evidencia ausente.
- Respuestas con trazabilidad documental: la síntesis anclada a citas facilita mostrar al usuario qué documento respalda cada afirmación en un buscador corporativo.
- Prototipado de filtrado probabilístico de partículas: el utilitario SMC permite experimentar con inferencia secuencial sobre flujos de recuperación sin dependencias de GPU.

## Benchmarks y rendimiento

Resultados publicados en el repositorio (pruebas controladas del propio repositorio, no una afirmación de exactitud universal de RAG):

| Suite | Sistema | Recall@1 | MRR | Exactitud de respuesta | Exactitud de abstención | Exactitud de extremo a extremo |
|---|---|---:|---:|---:|---:|---:|
| Clean RAG (8 QA) | Bayesian | 1.000 | 1.000 | 1.000 | no aplica | 1.000 |
| Clean RAG (8 QA) | Plain TF-IDF | 1.000 | 1.000 | 1.000 | no aplica | 1.000 |
| Conflict/missing RAG (18 QA) | Bayesian | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Conflict/missing RAG (18 QA) | Plain TF-IDF | 0.250 | 0.611 | 0.250 | 0.333 | 0.278 |

La suite de conflicto incluye documentos obsoletos con alto solapamiento, documentos actuales y autoritativos, preguntas sin evidencia de soporte y contradicciones entre fuentes de igual autoridad. En el test a nivel de framework (`BayesianRetriever(BaseRetriever) -> BayesianRAG.as_runnable() -> generación anclada o abstención`), validado con langchain-core 1.6.11, pasaron 8/8 casos limpios y 18/18 casos de conflicto o evidencia ausente. Los resultados están registrados en `artifacts/rag_benchmark_results.json` y `artifacts/framework_rag_benchmark_results.json`.

## Requisitos de hardware

- No requiere GPU: la librería es Python puro sobre LangChain Core.
- VRAM estimada: no aplica para la librería; si se conecta un modelo generativo compatible con LangChain, la VRAM dependerá de ese modelo (no especificada en la información disponible).
- GPU recomendadas: no aplica; la información disponible no indica requisitos de GPU para el componente bayesiano.
- Opciones de despliegue: instalación con `pip install -e .`; uso como `BaseRetriever` o `Runnable` dentro de aplicaciones LangChain. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos que servir.
- Latencia y throughput: no disponibles. El generador de evaluación por defecto es extractivo y se ejecuta en CPU.

## Comparativa con modelos similares

| Sistema | Tipo | Recuperación probabilística con prior de fuente | Abstención explícita | Licencia | Resultado en suite de conflicto (exactitud extremo a extremo) |
|---|---|---|---|---|---|
| Bayesian_LangChain | Librería RAG sobre LangChain | Sí (prior Beta, autoridad, frescura) | Sí | MIT | 1.000 (18 QA) |
| Plain TF-IDF (línea base del propio benchmark) | Recuperador léxico | No | No | no disponible | 0.278 (18 QA) |

No se dispone de datos comparativos frente a otros retrievers bayesianos o frameworks RAG en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo; la generación depende de un modelo externo compatible con LangChain o del generador extractivo por defecto.
- Los resultados del benchmark provienen de conjuntos de prueba controlados del propio repositorio (8 y 18 preguntas) y no deben extrapolarse como exactitud universal de RAG.
- Los parámetros Beta, la autoridad y la frescura de cada fuente se asignan manualmente; una calibración incorrecta degrada el ranking de la posterior.
- La licencia MIT permite uso comercial, pero no se detallan consideraciones adicionales sobre atribución o patentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se especifican idiomas soportados; el material de ejemplo está en inglés.
- El rango de sus afinidades y parámetros de calibración (`tau`, `eps`) no está documentado en la información disponible, lo que exige ajuste empírico por casos de uso.
- El aviso del propio README advierte que la anterior heurística «herramienta con éxito = verosimilitud alta» fue eliminada; código heredado que dependa de ese comportamiento puede requerir migración.

## Enlaces

- Hugging Face: https://huggingface.co/Angshul/Bayesian_LangChain
- Código fuente (GitHub): https://github.com/AngshulMajumdar/Probabilistic-Bayesian-LangChain-API
