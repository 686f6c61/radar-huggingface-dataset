# MF180/FeedPilot

## Resumen

FeedPilot es un proyecto de orquestacion multi-agente publicado en Hugging Face bajo el identificador MF180/FeedPilot, orientado a la gestion automatizada de una cuenta de Instagram para un creador o negocio individual. No se trata de un modelo de lenguaje entrenado, sino de una aplicacion que combina CrewAI Flows, contratos Pydantic v2, inferencia remota mediante Groq (a traves de LiteLLM con backoff por rate limit, limitacion de RPM y cache de respuestas en SQLite), FastAPI y Streamlit, integrandose con la API oficial de Instagram con Business Login.

El proyecto se presenta como un MVP con cinco flujos encadenados y un modo de ejecucion seguro por defecto (`FEEDPILOT_DRY_RUN=true`) que permite ejecutar el pipeline completo sin credenciales de Instagram ni de Groq. Cuando se aporta `GROQ_API_KEY`, la inferencia real se ejecuta en Groq mientras la publicacion en Instagram permanece simulada hasta desactivar el modo dry-run.

Su relevancia actual es de caracter demostrativo: sirve como referencia de arquitectura para sistemas multi-agente aplicados a redes sociales, con enfasis en contratos tipados, evaluacion reproducible y separacion entre inferencia y efectos secundarios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: aplicacion multi-agente orquestada con CrewAI Flows sobre inferencia remota de Groq |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | MIT |
| Formato de pesos | No disponible (no aplica; el artefacto es codigo Python) |

## Arquitectura y entrenamiento

FeedPilot no entrena ni distribuye pesos. Su arquitectura es un pipeline de cinco flujos (CrewAI Flows) coordinados por agentes definidos en CrewAI, con contratos de entrada y salida validados mediante Pydantic v2. La capa de inferencia se delega en Groq a traves de LiteLLM, que aporta gestion de reintentos con backoff exponencial ante errores de rate limit, limitacion de peticiones por minuto (RPM throttling) y cache de respuestas persistida en SQLite para reducir llamadas repetidas.

La capa de servicio se expone con FastAPI y dispone de una interfaz de usuario en Streamlit (Streamlit Studio), que arranca de forma embebida el backend FastAPI. La integracion con la red social se realiza contra la API oficial de Instagram con Business Login for Instagram. El proyecto incluye un modo dry-run que ejecuta el pipeline completo sin credenciales externas, y un conjunto de evaluaciones reproducible en `evals/run_evals.py` con informe en `evals/eval_report.md`. No se documentan datos de entrenamiento, RLHF ni innovaciones de inferencia, ya que el modelo subyacente es externo (Groq).

## Capacidades

- Orquestacion multi-agente mediante CrewAI Flows con cinco flujos encadenados.
- Validacion de contratos entre agentes con Pydantic v2.
- Inferencia remota en Groq a traves de LiteLLM, con backoff por rate limit, limitacion de RPM y cache en SQLite.
- Servicio HTTP con FastAPI y panel de control en Streamlit.
- Integracion con la API oficial de Instagram con Business Login for Instagram (publicacion simulada en modo dry-run).
- Ejecucion segura sin credenciales mediante `FEEDPILOT_DRY_RUN=true`.
- Suite de evaluaciones reproducible y tests con pytest.
- Gestion de una cuenta de Instagram para un unico creador o negocio.
- Soporte de idioma limitado al ingles segun los metadatos declarados.

## Casos de uso

- Gestion automatizada de una cuenta de Instagram de creador individual: FeedPilot encadena los cinco flujos para orquestar tareas de gestion de contenidos sobre una unica cuenta, con validacion de contratos Pydantic entre agentes que reduce errores de formato en las salidas.
- Prototipado de sistemas multi-agente con CrewAI Flows: el repositorio sirve como plantilla ejecutable para experimentar con orquestacion de agentes, ya que `python demo.py` ejecuta un pipeline completo en modo dry-run sin necesidad de claves.
- Evaluacion reproducible de pipelines de agentes: la carpeta `evals/` con `run_evals.py` y `eval_report.md` permite medir el comportamiento del sistema de forma repetible antes de conectar servicios reales.
- Integracion en backend de servicios con FastAPI: el backend expuesto permite consumir el pipeline desde otras aplicaciones o automatizaciones, con Streamlit como interfaz de operacion.
- Demostracion de patrones de resiliencia en llamadas a LLM: la combinacion de LiteLLM con backoff, limitacion de RPM y cache SQLite documenta como mitigar errores de cuota en proveedores como Groq.
- Publicacion controlada en Instagram: el modo dry-run permite validar el flujo completo de publicacion sin efectos reales, y desactivarlo habilita la publicacion contra la API oficial con Business Login.
- Formacion y documentacion tecnica: `docs/architecture_and_agents.md` describe la arquitectura y los agentes, util como material de referencia para equipos que adopten CrewAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para el proyecto; la inferencia se ejecuta en Groq de forma remota, por lo que no se requiere GPU local.
- GPU recomendadas: no aplica; el sistema puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer: si, siempre que disponga de Python y conectividad con Groq cuando se use inferencia real.
- Opciones de despliegue: ejecucion local con `python demo.py`, `pytest -v`, `python evals/run_evals.py` y `streamlit run streamlit_app.py` (que arranca el backend FastAPI embebido).
- Latencia y throughput: no disponibles; dependen de la cuota y latencia del proveedor Groq y del throttling RPM configurado.

## Comparativa con modelos similares

No disponible. FeedPilot no es un modelo de lenguaje, sino una aplicacion multi-agente; no se dispone de datos de proyectos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede evaluarse ni compararse en terminos de parametros, contexto o benchmarks de LLM.
- Alcance limitado a una unica cuenta de Instagram de creador o negocio; no esta disenado para gestion multi-cuenta.
- Soporte de idioma restringido al ingles segun los metadatos.
- Dependencia critica de Groq y de LiteLLM para la inferencia; sin `GROQ_API_KEY` no hay inferencia real, solo dry-run.
- La publicacion en Instagram permanece simulada hasta desactivar el modo dry-run; desactivarlo implica efectos reales sobre la cuenta.
- El proyecto se presenta como MVP con cero descargas y cero likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- Riesgo de alucinacion y sesgos: no evaluables directamente, ya que dependen del modelo subyacente de Groq, no documentado en la ficha.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Las fechas de creacion y actualizacion registradas (diciembre de 2026) son posteriores a la consulta y deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/MF180/FeedPilot
- Repositorio GitHub: https://github.com/farazmalik180/FeedPilot
- Informe de evaluacion: https://github.com/farazmalik180/FeedPilot/blob/main/evals/eval_report.md
- Guia de arquitectura y agentes: https://github.com/farazmalik180/FeedPilot/blob/main/docs/architecture_and_agents.md
- CrewAI: https://github.com/crewAIInc/crewAI
- Groq: https://groq.com
- LiteLLM: https://github.com/BerriAI/litellm
- FastAPI: https://fastapi.tiangolo.com
- Streamlit: https://streamlit.io
- API de Instagram con Business Login: https://developers.facebook.com/docs/instagram-platform
