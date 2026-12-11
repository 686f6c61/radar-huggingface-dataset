# Devseis/hive-source

## Resumen

Hive es una aplicacion de codigo abierto desarrollada por Devseis para construir flujos de trabajo de IA en local, orientada a un unico usuario. No se trata de un modelo de lenguaje, sino de una plataforma de orquestacion de agentes que permite leer documentos, invocar sistemas externos y pausar la ejecucion para solicitar confirmacion humana antes de actuar. Se distribuye como imagen Docker que se ejecuta en `localhost:3000` y se apoya en modelos externos: la cuenta propia de Cloudflare Workers AI del usuario o una instancia local de Ollama.

El repositorio de Hugging Face actua como punto de entrada y distribucion del proyecto (instaladores, imagen Docker y checksums), no como alojamiento de pesos. La aplicacion deriva de Flowise, de la que se conservan unicamente las partes publicadas bajo Apache 2.0, eliminando los componentes sujetos a la licencia comercial de FlowiseAI. Incluye un lienzo visual de agentes, construccion de flujos asistida por IA, un pipeline RAG con embeddings de Ollama e indice Faiss local, gestion cifrada de credenciales y un servidor MCP por flujo.

Su relevancia actual reside en el enfoque de despliegue local y control de datos: todo el estado reside en `~/Hive/data`, las claves se cifran y no se vuelven a mostrar, y el modelo subyacente es elegible por el usuario. Al no incluir pesos propios, las capacidades reales dependen del proveedor de inferencia configurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion de orquestacion de agentes sobre Flowise (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no incluye pesos propios) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo configurado en Cloudflare Workers AI u Ollama) |
| Tipos de cuantizacion | no disponible (delegado en el runtime del modelo elegido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (imagen Docker; el repositorio de Hugging Face pesa 0.0 GB) |

## Arquitectura y entrenamiento

Hive no entrena ni publica modelos. Su arquitectura es la de una aplicacion web contenedorizada que actua como capa de orquestacion: un lienzo visual de "Agent Flows" con nodos de Start, Agent, LLM, Condition, Condition Agent, Human Input, Retriever, Tool, HTTP, Custom Function, Direct Reply, Execute Flow, Loop, Iteration y Sticky Note. El nodo Human Input implementa la pausa para aprobacion humana, y Execute Flow permite componer flujos dentro de otros flujos.

El subsistema RAG integra cargadores de documentos, divisores (splitters), un visor de fragmentos con busqueda, embeddings servidos por Ollama y un indice Faiss local, ademas de una pagina de prueba de recuperacion. La inferencia se delega en Cloudflare Workers AI (cuenta del usuario) o en Ollama local. La construccion de flujos asistida por IA genera un borrador a partir de una descripcion en lenguaje natural. El codigo base procede de Flowise, recompilado en `fw/hive-flowise/Dockerfile` para generar la imagen `devseis/hive`.

## Capacidades

- Orquestacion visual de agentes mediante flujos con nodos condicionales, bucles e iteraciones.
- Human-in-the-loop: pausa la ejecucion y solicita entrada de una persona antes de continuar.
- RAG sobre documentos propios: carga, division, indexacion en Faiss y recuperacion con embeddings de Ollama.
- Construccion de flujos asistida por IA a partir de una descripcion textual.
- Invocacion de sistemas externos mediante nodos HTTP y Custom Function.
- Tool calling a traves del nodo Tool y del modelo configurado.
- Servidor MCP (Model Context Protocol) por cada flujo.
- Gestion cifrada de credenciales, sin reexposicion posterior.
- Programaciones (schedules), webhooks, historial de chat e historial de ejecuciones.
- Copia de seguridad y restauracion de datos.
- Panel de prueba de chat y comprobacion de flujos.
- Capacidades linguisticas y de razonamiento: no disponibles (dependen del modelo externo).

## Casos de uso

- Automatizacion documental interna: indexar el corpus de la organizacion con el pipeline RAG (loaders, splitters, Faiss) y consultarlo mediante un flujo de agente con recuperacion, manteniendo los documentos en local.
- Aprobacion de acciones sensibles: insertar un nodo Human Input antes de un nodo HTTP que modifique un sistema externo, de modo que ninguna accion irreversible se ejecute sin validacion humana.
- Asistente personal sobre datos propios: desplegar en `localhost:3000` para un unico usuario con Ollama, evitando enviar datos a terceros.
- Integracion con herramientas internas: exponer cada flujo como servidor MCP para que clientes compatibles con MCP lo invoquen como herramienta.
- Automatizacion programada: usar schedules y webhooks para lanzar flujos recurrentes (por ejemplo, resumenes periodicos de documentos) sin intervencion manual.
- Prototipado rapido de agentes: describir el flujo en lenguaje natural y dejar que la construccion asistida por IA genere el borrador, reduciendo el tiempo de configuracion inicial.
- Entornos con restricciones de red: al ejecutarse en Docker con datos en `~/Hive/data`, permite operar con Ollama local en maquinas sin acceso a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere Docker con soporte para `linux/amd64` (la imagen se construye con `--platform linux/amd64`).
- VRAM: no disponible para la aplicacion; depende del modelo elegido en Ollama o Cloudflare Workers AI.
- GPU recomendadas: no disponibles; si se usa Ollama local, la GPU debe ajustarse al modelo seleccionado.
- Cabe en GPU de consumo: solo si el modelo configurado en Ollama cabe; la aplicacion en si no consume VRAM.
- Despliegue: imagen Docker `devseis/hive`, expuesta en `127.0.0.1:3000`; instaladores para macOS/Linux (`install.sh`) y Windows (`install.ps1`) que verifican Docker, descargan la imagen y comprueban su SHA-256.
- Persistencia: volumen montado en `~/Hive/data` (en el contenedor, `/root/.hive`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Producto | Tipo | Modelo incluido | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Hive (Devseis) | Plataforma de agentes y RAG | No (Cloudflare Workers AI u Ollama) | Depende del modelo | Apache 2.0 | Docker local |
| Flowise | Plataforma de agentes y RAG | No | Depende del modelo | Apache 2.0 + licencia comercial en partes | Docker / Node |
| n8n | Automatizacion de flujos | No | Depende del nodo | Licencia sostenible | Docker / cloud |
| Langflow | Plataforma visual de agentes | No | Depende del modelo | MIT | Docker / Python |

Hive se distingue de Flowise por conservar solo los componentes Apache 2.0 y anadir nodos propios (Human Input, Execute Flow, MCP por flujo, construccion asistida por IA). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo; toda la calidad depende del proveedor configurado.
- Disenado para un unico usuario en `localhost`; no se documenta soporte multiusuario ni autenticacion para exposicion en red.
- Solo se distribuye imagen `linux/amd64`; en equipos ARM (Apple Silicon) puede requerir emulacion.
- Las capacidades multilingues no estan declaradas y dependen del modelo externo.
- Riesgo de alucinacion: inherente al modelo subyacente; el nodo Human Input y la pagina de prueba de recuperacion mitigan pero no eliminan el riesgo.
- Licencia: el codigo es Apache 2.0, pero las marcas "Devseis" y "Hive" no estan licenciadas para productos propios; las partes de terceros conservan sus licencias.
- El proyecto deriva de Flowise y no esta afiliado ni respaldado por FlowiseAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.
- Fecha de creacion del repositorio: 2026-12-11; verificar la vigencia de los instaladores antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Devseis/hive-source
- Pagina principal e instaladores: https://huggingface.co/spaces/Devseis/hive
- Releases (imagen Docker y checksums): https://huggingface.co/datasets/Devseis/hive-releases
- Instalador macOS/Linux: https://devseis-hive.static.hf.space/install.sh
- Instalador Windows: https://devseis-hive.static.hf.space/install.ps1
- Flowise (proyecto base): https://github.com/FlowiseAI/Flowise
