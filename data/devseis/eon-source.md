# Devseis/eon-source

## Resumen

Eon no es un modelo de lenguaje, sino una aplicacion de escritorio construida con Electron y desarrollada por Devseis. Su proposito es gestionar flujos de trabajo de n8n mediante lenguaje natural: permite crear, ejecutar, modificar, publicar y eliminar workflows a traves del servidor MCP de n8n, ademas de validarlos con datos de ejemplo, explicar ejecuciones fallidas y ofrecer historial con deshacer en un clic.

La aplicacion no incluye pesos de ningun modelo propio. La inferencia se delega en la cuenta de Cloudflare Workers AI del propio usuario, que puede seleccionar cualquier modelo de texto disponible en dicha plataforma (el autor recomienda Llama 3.3 70B). El repositorio de Hugging Face tiene un tamano de 0,1 GB, sin descargas ni likes registrados, y la model card no documenta parametros, arquitectura ni contexto, ya que el artefacto distribuido es codigo de aplicacion.

Su relevancia radica en el patron de integracion: un cliente de escritorio que orquesta agentes sobre n8n mediante MCP, con soporte para n8n Cloud o instancia local, instalacion automatica de n8n y un tunel de Cloudflare en Docker, y acceso desde el movil por Wi-Fi mediante codigo QR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; aplicacion de escritorio Electron con orquestacion de agentes sobre n8n MCP |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (depende del modelo de texto elegido en Cloudflare Workers AI) |
| Tipos de cuantizacion | No disponible (la inferencia se ejecuta en Cloudflare Workers AI) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de codigo, 0,1 GB) |

## Arquitectura y entrenamiento

Eon es una aplicacion cliente escrita sobre Electron (MIT) que se comunica con el servidor MCP de n8n. La capa de IA no reside en el repositorio: las peticiones se envian a Cloudflare Workers AI usando la cuenta del usuario, con el modelo de texto que este seleccione. El autor recomienda Llama 3.3 70B, pero la eleccion queda abierta a cualquier modelo de texto disponible en la plataforma.

El flujo funcional se apoya en las herramientas expuestas por el MCP de n8n: `search_nodes`, `get_node_types` y `validate_node_config`, que permiten buscar nodos, consultar sus tipos y validar configuraciones antes de aplicar cambios. La aplicacion soporta tanto n8n Cloud como instancias locales, con conmutacion entre ambas, y ofrece una rutina de "Set up n8n for me" que instala n8n y un tunel de Cloudflare en Docker, los conecta y verifica su estado en cada arranque. Incluye ademas un acceso desde el movil por Wi-Fi mediante codigo QR y un componente denominado PM Playbook que agrupa diez areas de gestion de proyectos en un unico workflow de n8n.

No se dispone de informacion sobre entrenamiento, datasets, RLHF ni innovaciones de inferencia, porque el artefacto no es un modelo entrenado.

## Capacidades

- Generacion y edicion de workflows de n8n a partir de lenguaje natural mediante "Ask AI".
- Ejecucion, modificacion, publicacion y eliminacion de workflows.
- Validacion segura con datos de ejemplo antes de aplicar cambios.
- Explicacion de ejecuciones fallidas con propuesta de correccion.
- Historial de cambios con deshacer en un clic.
- Descubrimiento y comprobacion de nodos disponibles en la instancia del usuario (`search_nodes`, `get_node_types`, `validate_node_config`).
- Soporte de n8n Cloud y de n8n local, con conmutacion entre ambos.
- Instalacion asistida de n8n y tunel de Cloudflare en Docker, con verificacion en cada arranque.
- Acceso desde el movil por Wi-Fi mediante codigo QR.
- PM Playbook: diez areas de gestion de proyectos empaquetadas como un workflow de n8n.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o vision: no disponible.

## Casos de uso

- Automatizacion de tareas internas sin conocimientos de n8n: un usuario describe en lenguaje natural el flujo deseado y Eon construye el workflow llamando a las herramientas MCP, valida la configuracion de cada nodo y lo publica.
- Gestion de incidencias en produccion: cuando una ejecucion falla, Eon explica la causa y propone la correccion, lo que reduce el tiempo de diagnostico en pipelines automatizados.
- Control de versiones de automatizaciones: el historial con deshacer en un clic permite revertir cambios erroneos en workflows criticos sin editar manualmente el JSON.
- Despliegue de n8n en entornos nuevos: la rutina "Set up n8n for me" instala n8n y el tunel de Cloudflare en Docker, los conecta y comprueba el estado en cada arranque, util para equipos que necesitan una instancia operativa en minutos.
- Operacion remota desde el movil: el acceso por Wi-Fi con codigo QR permite lanzar o revisar workflows desde un telefono en la misma red.
- Estandarizacion de procesos de gestion de proyectos: el PM Playbook encapsula diez areas de PM en un workflow reutilizable que puede adaptarse por equipo.
- Prototipado rapido de integraciones: al consultar los nodos disponibles en la propia instancia antes de disenar, Eon evita proponer integraciones inexistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto es una aplicacion y no un modelo evaluable con MMLU, HumanEval, GSM8K u otras metricas de LLM.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; la inferencia se ejecuta en Cloudflare Workers AI con la cuenta del usuario.
- GPU recomendadas: no aplica; el requisito de computo recae en la plataforma de Cloudflare.
- Ejecucion en GPU de consumo: no aplica para el modelo; la aplicacion Electron funciona en equipos de escritorio convencionales.
- Opciones de despliegue: aplicacion Electron de escritorio; n8n Cloud o n8n local; instalacion opcional de n8n y tunel de Cloudflare en Docker; acceso desde movil por Wi-Fi con codigo QR.
- Latencia y throughput: no disponibles; dependen del modelo de texto seleccionado en Cloudflare Workers AI y de la instancia de n8n.

## Comparativa con modelos similares

No disponible. Eon no es un modelo de lenguaje y no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria (clientes de escritorio que orquesten n8n mediante MCP con inferencia delegada en Cloudflare Workers AI).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal. El repositorio contiene codigo de aplicacion, no pesos.
- Dependencia de terceros: requiere una cuenta de Cloudflare Workers AI y una instancia de n8n (Cloud o local); ambos servicios tienen sus propios terminos.
- La calidad de las respuestas depende por completo del modelo de texto elegido por el usuario en Cloudflare; el autor recomienda Llama 3.3 70B, pero no se documentan evaluaciones.
- Riesgo de alucinacion: las propuestas de workflows pueden incluir nodos o configuraciones incorrectas; la aplicacion mitiga esto con `validate_node_config` y pruebas con datos de ejemplo, pero no elimina el riesgo.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de conservar LICENSE y NOTICE y marcar los archivos modificados; las marcas "Devseis" y "Eon" no estan licenciadas para productos derivados.
- El software se distribuye "as is", sin garantia.
- Idiomas soportados y cobertura linguistica: no disponibles.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta; madurez del proyecto no verificable con datos publicos.

## Enlaces

- Hugging Face: https://huggingface.co/Devseis/eon-source
- PROGRESS.md (referenciado en la model card): https://huggingface.co/Devseis/eon-source/blob/main/PROGRESS.md
- README-DEVELOPERS.md (referenciado en la model card): https://huggingface.co/Devseis/eon-source/blob/main/README-DEVELOPERS.md
- LICENSE (referenciado en la model card): https://huggingface.co/Devseis/eon-source/blob/main/LICENSE
- NOTICE (referenciado en la model card): https://huggingface.co/Devseis/eon-source/blob/main/NOTICE
