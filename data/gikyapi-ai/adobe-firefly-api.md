# gikyapi-ai/adobe-firefly-api

## Resumen

`gikyapi-ai/adobe-firefly-api` no es un modelo de IA en sentido estricto, sino una ficha de Hub que actúa como envoltorio documental y punto de integración para el modelo comercial Adobe Firefly, consumido a través de una API REST de pago por uso gestionada por el agregador Giky API. El repositorio describe el contrato `POST /v1/tasks`, la tabla de precios por operación y las integraciones disponibles (CLI, SDK de Node.js, SDK de Python, nodo de ComfyUI, nodo de n8n y servidor MCP alojado). El pipeline declarado es `text-to-image` y el autor de la ficha es la cuenta `gikyapi-ai`.

La relevancia de la ficha es operativa: permite a desarrolladores y equipos de automatización descubrir cómo invocar generación de imagen texto-a-imagen e imagen-a-imagen de Firefly con un contrato unificado compartido con otros 54 modelos de vídeo, imagen, 3D y música del mismo proveedor. No publica pesos, arquitectura ni datos de entrenamiento, ya que Adobe Firefly es un modelo propietario accesible únicamente mediante API.

El repositorio no incluye información sobre parámetros, longitud de contexto, cuantizaciones ni idiomas, y registra cero descargas y cero «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario accesible solo via API REST) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (no se distribuyen pesos) |
| Idiomas soportados | no disponible (la ficha no declara idiomas; las etiquetas de Hub indican «region:us») |
| Licencia | MIT (licencia de la ficha y del codigo de integracion; el modelo Adobe Firefly subyacente es propietario y se rige por los terminos de Adobe y de Giky API) |
| Formato de pesos | no disponible (no se publican pesos; la entrega es via API HTTP) |
| Operaciones declaradas | `text-to-image` e `image-to-image` |
| Niveles de resolucion | `1K` y `2K` |
| Precio de referencia | 0,0500 USD por imagen en `1K`; 0,1000 USD por imagen en `2K` (tanto en texto-a-imagen como en imagen-a-imagen) |
| Creditos de prueba | 20 creditos iniciales gratuitos |
| Endpoint | `POST https://gikyapi.com/v1/tasks` con `model: "adobe-firefly"` |
| Integraciones publicadas | CLI (`npx giky-cli`), SDK Node.js/TypeScript (`npm install gikyapi`), SDK Python (`pip install gikyapi`), nodo ComfyUI (`comfyui-gikyapi`), nodo n8n (`n8n-nodes-gikyapi`), servidor MCP alojado |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de Adobe Firefly en esta ficha: no se indica si emplea difusion latente, transformers de difusion ni ningun otro esquema, ni se detallan datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. El contenido del repositorio se limita a la capa de acceso: contrato REST, precios, ejemplos de `curl` y referencias a integraciones.

La unica innovacion tecnica documentada pertenece a la capa de orquestacion, no al modelo: un contrato unico `POST /v1/tasks` compartido entre 55 modelos en produccion, lo que permite cambiar de modelo editando el campo `model` sin reescribir la integracion. El nodo de ComfyUI y el de n8n empaquetan ese contrato para flujos visuales y de automatizacion, y el servidor MCP lo expone a clientes como Claude, Cursor o VS Code.

## Capacidades

- Generacion de imagen a partir de texto (`text-to-image`) en resoluciones `1K` y `2K`.
- Edicion o transformacion de imagen a partir de una imagen de entrada (`image-to-image`) en `1K` y `2K`.
- Invocacion mediante API REST con autenticacion por token Bearer (`GIKY_API_KEY`).
- Uso desde linea de comandos con `npx giky-cli generate --model adobe-firefly --prompt "..."`.
- Integracion programatica mediante SDK de Node.js/TypeScript y SDK de Python.
- Uso en flujos de nodos de ComfyUI a traves del nodo oficial `comfyui-gikyapi` del registro de ComfyUI.
- Automatizacion de flujos de trabajo en n8n mediante el nodo comunitario `n8n-nodes-gikyapi`.
- Acceso desde asistentes y agentes compatibles con MCP mediante servidor alojado.
- Interoperabilidad con los otros 54 modelos del catalogo del proveedor usando el mismo contrato de tarea.
- No se declaran capacidades de tool calling, razonamiento multi-paso, agentes autonomas, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generacion de imagenes para marketing a escala: llamadas a `POST /v1/tasks` con `model: "adobe-firefly"` y un prompt por pieza, con coste lineal de 0,05 USD por imagen en `1K`, adecuado para campanas con cientos de variantes donde el coste fijo de licencia no compensa.
- Edicion por lotes de material grafico existente: la operacion `image-to-image` permite reprocesar un catalogo de imagenes (fondos, encuadres, estilo) manteniendo el coste por imagen en 0,05 USD en `1K` o 0,10 USD en `2K`.
- Automatizacion en n8n: el nodo `n8n-nodes-gikyapi` permite encadenar disparadores (formulario, webhook, correo) con la generacion de imagen y el envio del resultado a un CMS o a un almacenamiento, sin escribir codigo.
- Pipelines de ComfyUI: el nodo `comfyui-gikyapi` del registro oficial permite insertar Firefly como nodo dentro de un grafo mayor de postprocesado, reescalado o composicion junto a otros modelos.
- Asistentes de codigo con MCP: el servidor MCP alojado expone la generacion de imagenes a clientes como Claude, Cursor o VS Code, de modo que un agente puede solicitar ilustraciones durante una sesion de desarrollo o documentacion.
- Prototipado rapido de producto: los 20 creditos iniciales gratuitos permiten validar prompts y calidad en `1K` antes de comprometer presupuesto en `2K`.
- Integracion en backend con Python o Node.js: los SDK `gikyapi` encapsulan la autenticacion y el contrato, lo que reduce el trabajo de integracion a una llamada de funcion por imagen.
- Comparativa de proveedores en produccion: al compartir contrato con los otros 54 modelos del catalogo, un equipo puede conmutar entre Firefly y otro generador cambiando solo el campo `model`, lo que facilita pruebas A/B de calidad y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye metricas de calidad de imagen (FID, CLIP score, evaluaciones humanas), ni latencias, ni throughput.

## Requisitos de hardware

- No se requiere hardware local: la inferencia ocurre en la infraestructura del proveedor y se consume via HTTPS.
- VRAM estimada para inferencia local: no aplica, no se distribuyen pesos.
- GPU recomendadas: no aplica; basta un cliente capaz de hacer peticiones HTTP.
- Cabe en GPU de consumo: no aplica, no hay ejecucion local.
- Opciones de despliegue: cliente REST generico, CLI `giky-cli`, SDK de Node.js/TypeScript, SDK de Python, nodo de ComfyUI `comfyui-gikyapi`, nodo de n8n `n8n-nodes-gikyapi` y servidor MCP alojado.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la cola del proveedor y del nivel de resolucion solicitado.
- Requisito operativo: clave de API (`GIKY_API_KEY`) y saldo o creditos en la cuenta del proveedor; 20 creditos iniciales gratuitos.

## Comparativa con modelos similares

| Aspecto | gikyapi-ai/adobe-firefly-api (Firefly via Giky API) | Modelos de difusion abiertos (p. ej. familia Stable Diffusion) | APIs de imagen de otros hiperescalares |
|---|---|---|---|
| Distribucion | API REST de pago por uso | Pesos descargables | API REST propietaria |
| Parametros | no disponible | Publicados por cada familia | No publicados |
| Pesos locales | No | Si (safetensors, GGUF en algunos casos) | No |
| Coste | 0,05 USD/imagen (1K), 0,10 USD/imagen (2K) | Coste de GPU propia | Tarifas propias del proveedor |
| Control de infraestructura | Nulo (servicio gestionado) | Total | Nulo |
| Licencia | MIT en la ficha; modelo subyacente propietario | Variables segun familia | Propietaria |
| Integraciones de automatizacion | ComfyUI, n8n, MCP, CLI, SDK Node y Python | Ecosistema amplio, heterogeneo | Depende del proveedor |

No se dispone de datos de rendimiento comparado en la informacion proporcionada, por lo que la comparativa se limita a aspectos de distribucion, coste y control. Otras alternativas de la misma categoria (APIs gestionadas de generacion de imagen) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene un modelo descargable: es documentacion de una API de terceros. Cualquier expectativa de ejecucion offline o local no se cumple.
- La licencia MIT declarada aplica a la ficha y al codigo de integracion; el uso comercial de Adobe Firefly esta sujeto a los terminos de Adobe y del agregador Giky API, que no se detallan en el repositorio.
- No se documentan sesgos conocidos, limites de idioma, ni politicas de filtrado de contenido del modelo subyacente; deben consultarse en la documentacion del proveedor.
- Riesgo de alucinacion y de artefactos visuales: no se aportan evaluaciones de calidad ni de fidelidad al prompt, por lo que no hay evidencia publicada en la ficha para estimarlo.
- Dependencia de un intermediario: el acceso se realiza a traves de Giky API, de modo que la disponibilidad, los precios y el contrato pueden cambiar sin modificar este repositorio.
- Los precios indicados (0,05 y 0,10 USD por imagen) son tarifas de referencia de la ficha y pueden variar; conviene verificarlas en la pagina de precios en vivo antes de dimensionar costes.
- La ficha registra cero descargas y cero «likes» en el momento de la consulta y fue creada el 31 de diciembre de 2026, por lo que no existe historial de uso que respalde su mantenimiento.
- No se publican datos de latencia, cuotas de peticiones ni limites de concurrencia, aspectos criticos para planificar cargas de produccion.
- Al no declararse idiomas soportados, no se puede asumir un rendimiento concreto en prompts en castellano.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/gikyapi-ai/adobe-firefly-api
- Pagina del modelo y playground: https://gikyapi.com/models/adobe-firefly/
- Catalogo completo de 55 modelos: https://gikyapi.com/models/
- Nodo oficial de ComfyUI: https://registry.comfy.org/nodes/comfyui-gikyapi
- Nodo comunitario de n8n: https://www.npmjs.com/package/n8n-nodes-gikyapi
- Documentacion del servidor MCP: https://gikyapi.com/docs/mcp/
- Workspace publico de Postman con los 55 modelos: https://www.postman.com/ningmeng8517-7869712/workspace/giky-api-unified-ai-image-video-music-api/overview
