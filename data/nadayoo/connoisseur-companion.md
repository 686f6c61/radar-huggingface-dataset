# nadayoo/Connoisseur-Companion

## Resumen

Connoisseur-Companion no es un modelo de lenguaje en sentido estricto, sino un repositorio de aplicacion publicado en Hugging Face por la desarrolladora Nada Wael Mustafa (usuario nadayoo). El repositorio contiene el codigo de un asistente conversacional de recomendacion de restaurantes de California construido sobre el modelo IBM Granite 4 H Small, servido a traves de IBM watsonx.ai y orquestado con LangChain, FastMCP y Gradio. El peso real del repositorio es de 0,0 GB, lo que confirma que no aloja pesos de modelo.

El sistema implementa un agente ReAct (Reason + Act) que utiliza el Model Context Protocol (MCP) para descubrir y ejecutar herramientas externas en tiempo de ejecucion. Estas herramientas permiten buscar restaurantes por nombre, recomendar locales por ambiente o "vibe" y recuperar resenas detalladas. La arquitectura separa un host MCP (la interfaz Gradio y el bucle del agente) de un servidor MCP que expone tres herramientas sobre datos JSON estructurados.

Su relevancia es fundamentalmente didactica: forma parte del certificado profesional IBM RAG and Agentic AI y demuestra patrones practicos de integracion de LLM con herramientas externas, descubrimiento dinamico de tools y ejecucion asincrona. No debe evaluarse como un modelo fundacional, sino como una plantilla de referencia para construir agentes con MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion de agente ReAct sobre LLM externo (IBM Granite 4 H Small); no se publican pesos propios |
| Parametros totales | no disponible (el LLM subyacente es IBM Granite 4 H Small, servido via watsonx.ai) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia se delega a IBM watsonx.ai) |
| Idiomas soportados | no disponible (la model card no lo especifica; las consultas de ejemplo estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | no aplica; el repositorio contiene codigo Python y datos JSON, sin pesos |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. La arquitectura es una aplicacion de tres capas: una interfaz Gradio que recibe consultas y muestra respuestas; un host MCP que se conecta al servidor y descubre dinamicamente sus herramientas mediante `client.list_tools()` de FastMCP; y un servidor MCP que ejecuta las herramientas `get_restaurant_info`, `recommend_by_vibe` y `get_review` sobre ficheros JSON (`structured-restaurant-data.json`, `augmented-user-review.json`) y un fichero de referencia textual (`California-Culinary-Map.txt`).

El bucle del agente sigue el ciclo ReAct: consulta del usuario, razonamiento, seleccion y ejecucion de herramientas, observacion de resultados y repeticion hasta generar la respuesta final. El LLM utilizado es IBM Granite 4 H Small, accedido a traves de `langchain-ibm` contra IBM watsonx.ai, con ejecucion asincrona de las llamadas a herramientas. No se documentan datos de entrenamiento, RLHF ni innovaciones de decodificacion, ya que el modelo subyacente no forma parte de este repositorio.

## Capacidades

- Busqueda de restaurantes por nombre con recuperacion de cocina, valoracion, rango de precios y platos signature.
- Recomendacion por ambiente o estado de animo (romantico, moody, zen) mediante la herramienta `recommend_by_vibe`.
- Recuperacion de resenas detalladas de restaurantes a traves de `get_review`.
- Descubrimiento dinamico de herramientas MCP en tiempo de ejecucion, sin definirlas manualmente en el host.
- Razonamiento multi-paso con bucle ReAct: el LLM decide que herramientas invocar, procesa los resultados y compone la respuesta.
- Llamadas a multiples herramientas en una misma consulta y ejecucion asincrona.
- Interfaz de chat interactiva con prompts de inicio rapido en Gradio.
- Capacidades multilingues: no disponibles de forma explicita; las consultas de ejemplo estan en ingles.

## Casos de uso

- Prototipo de asistente de recomendacion local: el agente consulta la base de datos JSON de restaurantes y devuelve fichas con cocina, precio y platos, sin inventar datos al apoyarse en las herramientas MCP.
- Plantilla didactica de agentes MCP: sirve para que desarrolladores aprendan a construir un host MCP, descubrir herramientas con `client.list_tools()` y orquestar un bucle ReAct con LangChain.
- Busqueda conversacional por atributos subjetivos: la herramienta `recommend_by_vibe` permite mapear lenguaje natural ("moody", "zen", "romantic") a recomendaciones filtradas sobre el catalogo.
- Sistema de resenas asistido: integrable en portales gastronomicos para que el usuario pregunte por un restaurante y reciba resenas completas recuperadas de `augmented-user-review.json`.
- Base para extension a otros dominios: la separacion host/servidor MCP permite sustituir las herramientas de restaurantes por otras (hoteles, eventos, comercio) manteniendo el mismo bucle de agente.
- Demostracion de ejecucion asincrona de herramientas: util como referencia para equipos que necesiten paralelizar llamadas a APIs externas dentro de un agente.
- Integracion en interfaces Gradio con `share=True`: permite desplegar una demo publica del asistente para validacion con usuarios sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en local; la inferencia del LLM se delega a IBM watsonx.ai, por lo que el consumo de GPU depende del servicio remoto.
- GPU recomendadas: no disponibles para este repositorio; el modelo subyacente (IBM Granite 4 H Small) se ejecuta en la infraestructura de watsonx.ai.
- Cabe en GPU consumer: el repositorio en si no requiere GPU; solo ejecuta Python, Gradio y llamadas HTTP al servicio de inferencia.
- Opciones de despliegue: ejecucion local con `python app.py` o `gradio app.py`; dependencias fijadas a `gradio==6.9.0`, `fastmcp==3.1.0`, `langchain-ibm==1.0.4` y `langchain-core==1.2.18`.
- Latencia y throughput: no disponibles; dependen de la latencia de IBM watsonx.ai y del numero de iteraciones del bucle ReAct por consulta.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo subyacente | Herramientas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Connoisseur-Companion | Agente MCP + Gradio | IBM Granite 4 H Small (watsonx.ai) | 3 tools MCP (restaurantes) | no disponible | Hugging Face (codigo) |
| Alternativas de agentes MCP genericos | Frameworks (LangChain, FastMCP) | Configurable | Depende del servidor MCP | Licencias de cada framework | PyPI / GitHub |
| Aplicaciones RAG de referencia IBM | Demos didacticas | Granite | Variables | Segun el curso | IBM SkillsBuild / GitHub |

No se dispone de datos de rendimiento comparables entre estos proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no puede evaluarse como modelo fundacional ni reproducirse sin acceso a IBM watsonx.ai y credenciales de IBM Cloud.
- Requiere configurar `WATSONX_AI_PROJECT_ID` y credenciales de IBM; sin ellas la aplicacion no arranca.
- El alcance de datos esta limitado a restaurantes de California incluidos en los ficheros JSON del repositorio; fuera de ese dominio el agente no tiene informacion.
- Las respuestas dependen de la calidad y cobertura de los datos JSON; no hay mecanismo documentado de actualizacion automatica.
- Riesgo de alucinacion residual: aunque el diseno ReAct busca apoyarse en herramientas, el LLM subyacente puede generar detalles no presentes en los resultados si el agente no invoca la herramienta adecuada.
- Licencia no especificada: no se puede confirmar el uso comercial del codigo ni de los datos incluidos.
- Idiomas soportados no documentados; los ejemplos y datos estan en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Proyecto academico con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni versionado documentado.
- Dependencias con versiones fijas muy recientes (Gradio 6.9.0, FastMCP 3.1.0) que pueden no ser compatibles con entornos mas antiguos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nadayoo/Connoisseur-Companion
- Perfil de GitHub de la autora: https://github.com/nadayoo
- Perfil de Hugging Face de la autora: https://huggingface.co/nadayoo
- LinkedIn de la autora: https://linkedin.com/in/WMnada
- IBM watsonx.ai: https://www.ibm.com/watsonx
- LangChain: https://www.langchain.com
- FastMCP: https://github.com/jlowin/fastmcp
- Model Context Protocol: https://modelcontextprotocol.io
- Gradio: https://www.gradio.app
- IBM RAG and Agentic AI Professional Certificate: https://www.coursera.org/professional-certificates/ibm-rag-and-agentic-ai
