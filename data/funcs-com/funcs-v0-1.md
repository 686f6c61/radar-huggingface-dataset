# funcs-com/funcs-v0.1

## Resumen

Funcs v0.1.0 es un conjunto de modelos cuantizados, vocabularios y "cartuchos" de dominio (cartridges) publicado por funcs-com para el runtime Funcs v0.1.0, orientado a ejecutar extraccion estructurada y enrutado de intenciones (intent routing) de forma local en JavaScript y TypeScript. El problema que resuelve es la necesidad de procesar texto estructurado y clasificar intenciones sin salir del entorno JS/TS del desarrollador, apoyandose en WebGPU y WebAssembly como objetivos de ejecucion.

El repositorio agrupa los modelos base cuantizados (variantes light, standard y pro), vocabularios y los cartuchos booking, invoice, support, editor y commerce. Las variantes light, standard y pro emplean el vocabulario de Ettin, mientras que el modelo de intencion usa MiniLM. El repo ocupa aproximadamente 0,1 GB y la distribucion se realiza mediante `npx funcs@0.1.0 pull light --out ./models`, con Node.js 24 o posterior.

La relevancia de este lanzamiento es practica: propone un flujo de inferencia en cliente (navegador o Node) empacado como artefactos cuantizados con checksums SHA-256 verificables y licencias declaradas por archivo en `models.manifest.json`, lo que facilita auditar procedencia y terminos de uso en despliegues que no pueden depender de APIs remotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos base cuantizados para extraccion estructurada y enrutado de intenciones (variantes light, standard y pro; modelo de intencion basado en MiniLM). Detalle de arquitectura subyacente no disponible |
| Parametros totales | No disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion indicada en el nombre del repositorio, sin detalle de niveles (Q4, Q8, etc.) no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT y Apache 2.0 (declaradas en el repo; MIT en metadata de Hugging Face y ambas en la model card, con detalle por archivo en NOTICES.txt) |
| Formato de pesos | no disponible (el repositorio distribuye modelos cuantizados, vocabularios y cartuchos; formato concreto no especificado) |

## Arquitectura y entrenamiento

La informacion disponible indica que el repositorio contiene modelos base cuantizados junto con vocabularios y cartuchos de dominio. Las variantes light, standard y pro utilizan el vocabulario de Ettin, mientras que el modelo de intencion emplea MiniLM. Los cartuchos booking, invoice y support se apoyan en la variante light, y los cartuchos editor y commerce en el modelo de intencion. No se detalla el tipo de arquitectura interna (transformer total o parcial, MoE, SSM ni hibrida), ni el numero de parametros, ni la longitud de contexto.

Tampoco se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion de los datos, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Los objetivos de ejecucion declarados son JavaScript, TypeScript, WebGPU y WebAssembly, y la longitud minima del entorno de ejecucion es Node.js 24.

## Capacidades

- Extraccion estructurada de datos a partir de texto.
- Enrutado de intenciones (intent routing), es decir, clasificar la intencion de una consulta para dirigirla a la accion o dominio correspondiente.
- Ejecucion local en JavaScript y TypeScript, sin dependencia obligada de servicios remotos.
- Soporte de aceleracion mediante WebGPU y empaquetado orientado a WebAssembly.
- Cartuchos de dominio incluidos: booking, invoice, support, editor y commerce, cada uno con una variante de modelo asignada (light o intent).
- Distribucion de artefactos con verificacion de integridad mediante checksums SHA-256 en `models.manifest.json`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Procesamiento de formularios y documentos en navegador: extraccion estructurada de campos (por ejemplo, facturas con el cartucho invoice) ejecutandose en el cliente con WebGPU, evitando enviar datos sensibles a un servidor externo.
- Enrutado de intenciones en asistentes integrados en aplicaciones web: el modelo de intencion (MiniLM) clasifica la peticion del usuario y la deriva al flujo adecuado, reduciendo latencia al no requerir un salto de red.
- Automatizacion de reservas (cartucho booking): extraccion de fechas, personas y servicios de mensajes o formularios y conversion a estructuras consumibles por el backend de reservas.
- Triaje de tickets de soporte (cartucho support): clasificacion y extraccion de entidades como producto, version o severidad para encaminar incidencias antes de que un operador humano las revise.
- Herramientas de edicion asistida (cartucho editor): extraccion de instrucciones estructuradas desde texto libre para transformaciones o ediciones controladas en editores integrados.
- Flujos de comercio (cartucho commerce): identificacion de intenciones de compra, consulta de producto o postventa en interfaces de e-commerce, ejecutando la clasificacion en el propio cliente.
- Pipelines de Node.js sin GPU dedicada: uso del paquete `npx funcs@0.1.0 pull` para descargar y desplegar los modelos ligeros en entornos de servidor o CI con requisitos de datos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa aproximadamente 0,1 GB, lo que indica modelos cuantizados de tamano reducido.
- GPU recomendadas: no disponible de forma especifica; la ejecucion declarada se apoya en WebGPU, por lo que se requiere una GPU compatible con WebGPU en navegador o en el entorno de ejecucion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los artefactos (0,1 GB), aunque no se publica el perfil de memoria exacto.
- Opciones de despliegue: runtime Funcs v0.1.0 mediante `npx funcs@0.1.0 pull light --out ./models` con Node.js 24 o posterior. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de ficha tecnica de los modelos base (variantes light, standard, pro y modelo de intencion MiniLM) como para establecer una comparativa cuantitativa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Funcs v0.1 (conjunto de modelos base y cartuchos) | no disponible | no disponible | no disponible | MIT y Apache 2.0 | Hugging Face (funcs-com/funcs-v0.1) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta el dataset de entrenamiento ni su composicion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de extraccion estructurada conviene validar los campos extraidos contra esquemas.
- Limitaciones de contexto o idioma: longitud de contexto no disponible y lista de idiomas no declarada, por lo que el soporte multilingue no esta garantizado.
- Restricciones de licencia: la metadata declara MIT, pero la model card indica MIT y Apache 2.0 conjuntamente; es necesario consultar `NOTICES.txt` y `models.manifest.json` para conocer la licencia efectiva de cada archivo.
- Caveats de produccion: la version es v0.1.0 (estado inicial no consolidado), el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el runtime requiere Node.js 24 o superior. La ejecucion depende de soporte WebGPU del entorno, lo que puede limitar despliegues en clientes o servidores sin dicha capacidad.
- La pipeline de Hugging Face no esta informada, por lo que no se integra directamente con inferencia gestionada del hub.

## Enlaces

- Hugging Face: https://huggingface.co/funcs-com/funcs-v0.1
- Web del proyecto: https://funcs.com
- Repositorio del runtime v0.1.0: https://github.com/rosswaycaster/funcs/releases/tag/v0.1.0
