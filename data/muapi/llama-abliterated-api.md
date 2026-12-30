# Muapi/Llama-Abliterated-API

## Resumen

Muapi/Llama-Abliterated-API no es un modelo de pesos abiertos, sino una guia de integracion para una API REST alojada y de pago operada por MuAPI, un servicio independiente que no es el creador oficial de los modelos subyacentes. El repositorio expone dos rutas: una version abliterada de Llama 3.3 70B Instruct de Meta con 32K tokens de contexto, y NeuralDaredevil 8B Abliterated, un modelo de chat de 8B con 8K tokens de contexto. La "abliteracion" es una tecnica de modificacion de pesos orientada a reducir el comportamiento de rechazo del modelo.

El interes de esta publicacion es practico: permite consumir modelos abliterados de gran tamano sin infraestructura propia, mediante una clave unica y un esquema submit-and-poll, y ofrece tambien un servidor MCP remoto compatible con clientes de agentes. Es relevante ahora porque la oferta de APIs gestionadas de modelos abliterados es escasa y porque el repositorio incluye artefactos de integracion concretos (OpenAPI, configuracion de MCP y script de Python).

Hay que subrayar que el repositorio no contiene pesos: la licencia MIT declarada cubre unicamente el codigo de ejemplo, no los modelos servidos, cuyas condiciones de uso dependen de MuAPI y de los modelos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3 70B Instruct y NeuralDaredevil 8B, modificados por abliteracion); no se detalla la arquitectura interna |
| Parametros totales | 70B (endpoint `llama-3-3-70b-abliterated`) y 8B (endpoint `neuraldaredevil-8b-abliterated`) |
| Parametros activos | no disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | 32K tokens (Llama 3.3 70B Abliterated); 8K tokens (NeuralDaredevil 8B Abliterated) |
| Tipos de cuantizacion | no disponible (servicio gestionado; el usuario no elige cuantizacion) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT para el codigo de ejemplo del repositorio; condiciones del modelo y del servicio segun MuAPI y los modelos de origen |
| Formato de pesos | no disponible: el repositorio no contiene pesos; el acceso es via API REST |

## Arquitectura y entrenamiento

Los modelos servidos son versiones abliteradas de Llama 3.3 70B Instruct (Meta) y de NeuralDaredevil 8B. La abliteracion consiste en identificar la direccion de activacion asociada al comportamiento de rechazo y eliminarla o proyectarla fuera de las representaciones internas, de modo que el modelo responda con menos negativas ante solicitudes que un modelo ajustado con RLHF rechazaria. La model card no proporciona detalles sobre el proceso concreto de abliteracion, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de ajuste.

La capa de servicio de MuAPI expone ambos modelos mediante una API REST con URL base `https://api.muapi.ai/api/v1`, con endpoints `POST /llama-3-3-70b-abliterated` y `POST /neuraldaredevil-8b-abliterated`. El flujo es asincrono: se envia la peticion, se recibe un `request_id` y se consulta `GET /predictions/REQUEST_ID/result`. La autenticacion se realiza con cabecera `x-api-key`. Se ofrece tambien un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y token bearer.

## Capacidades

- Generacion de texto a partir de un `prompt` y un `system_prompt` opcional, con `max_tokens` configurable entre 1 y 32768.
- Reduccion del comportamiento de rechazo gracias a la modificacion por abliteracion.
- Conversacion con rol de sistema personalizable, lo que permite controlar el estilo y las restricciones de la respuesta.
- Consumo mediante API REST con patron submit-and-poll, apto para integraciones asincronas.
- Integracion con clientes de agentes a traves del servidor MCP remoto de MuAPI.
- Dos niveles de coste y capacidad: 70B con 32K de contexto y 8B con 8K de contexto para prompts economicos.
- Capacidad multilingue limitada al ingles segun los metadatos declarados.
- No se declaran capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto de larga extension: Llama 3.3 70B Abliterated permite salidas de hasta 32768 tokens, util para redactar documentos tecnicos completos en una sola llamada sin gestionar infraestructura de GPU.
- Experimentacion en investigacion sobre seguridad y alineamiento: disponer de una version abliterada gestionada facilita comparar tasas de rechazo frente al modelo original sin desplegar pesos de 70B.
- Redaccion creativa sin restricciones excesivas: el modelo responde a peticiones de ficcion, dialogos o escenas que otros modelos ajustados rechazan de forma innecesaria, manteniendo el control via `system_prompt`.
- Clasificacion y etiquetado por lotes de bajo coste: NeuralDaredevil 8B Abliterated, con 8K de contexto, sirve para tareas cortas y masivas donde el coste por llamada es determinante.
- Integracion en agentes y asistentes mediante MCP: el servidor MCP remoto permite conectar la API a clientes como Claude o Cursor con un solo comando, habilitando flujos de generacion dentro de herramientas de desarrollo.
- Prototipado rapido de aplicaciones de chat: el esquema submit-and-poll y el script `generate.py` permiten validar una integracion de texto a texto en minutos, sin aprovisionar GPU.
- Pipelines internos de generacion de texto: el endpoint REST con clave unica encaja en servicios backend que necesitan generacion bajo demanda con facturacion por uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware: el modelo se consume como servicio gestionado en la nube de MuAPI, por lo que no hay VRAM ni GPU que aprovisionar.
- No se publican especificaciones del hardware de inferencia del proveedor (tipo de GPU, cuantizacion ni paralelismo).
- No aplica el despliegue local con vLLM, llama.cpp, Ollama o TGI: el repositorio no contiene pesos y la opcion es la API REST o el servidor MCP.
- La latencia no esta documentada mas alla del patron asincrono submit-and-poll, que exige una segunda llamada para obtener el resultado.
- En caso de querer autoalojamiento, habria que acudir a los repositorios de origen de Llama 3.3 70B y NeuralDaredevil 8B, cuyos requisitos no figuran en esta informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acceso | Licencia | Notas |
|---|---|---|---|---|---|
| Muapi/Llama-Abliterated-API (Llama 3.3 70B Abliterated) | 70B | 32K tokens | API REST y MCP gestionada, de pago | MIT solo para el codigo de ejemplo | Version abliterada de Llama 3.3 70B Instruct |
| Muapi/Llama-Abliterated-API (NeuralDaredevil 8B Abliterated) | 8B | 8K tokens | API REST y MCP gestionada, de pago | MIT solo para el codigo de ejemplo | Alternativa ligera y barata del mismo servicio |
| Llama 3.3 70B Instruct (modelo de origen) | 70B | No indicado en esta informacion | Pesos abiertos | No indicada en esta informacion | Modelo original con comportamiento de rechazo estandar |
| No disponible | no disponible | no disponible | no disponible | no disponible | No se ofrecen otros modelos abliterados comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guia de integracion sobre una API de pago ajena al creador del modelo, y MuAPI no es la API oficial de Meta ni del autor de NeuralDaredevil.
- La licencia MIT del repositorio cubre unicamente el codigo de ejemplo; el uso comercial del modelo servido esta sujeto a los terminos de MuAPI y a la legislacion aplicable, que la model card indica de forma explicita.
- La abliteracion elimina o reduce las barreras de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inseguro; no es adecuado para productos orientados al publico sin filtros adicionales.
- Un modelo abliterado puede degradarse en tareas que dependen de un alineamiento fino, y la model card no aporta evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion no evaluado: no se publican benchmarks ni evaluaciones de fiabilidad.
- Soporte limitado al ingles segun los metadatos del repositorio.
- Ambiguedad en el campo `max_tokens`: los campos documentados aceptan 1 a 32768 para ambos endpoints, aunque el contexto de NeuralDaredevil 8B se declara en 8K tokens.
- Dependencia de un proveedor externo: la disponibilidad, el precio y la latencia dependen de MuAPI, sin SLA publicado en la informacion disponible.
- El modelo subyacente de 70B esta limitado a 32K tokens de contexto, inferior a modelos actuales con ventanas de 128K o superiores.
- No hay soporte documentado de tool calling nativo, vision ni audio.
- La ficha se basa en un repositorio con 0 descargas y 0 likes y creado en la misma fecha de consulta, por lo que no existen senales de adopcion ni de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Llama-Abliterated-API
- Pagina del servicio: https://muapi.ai/llama-abliterated-api
- Playground: https://muapi.ai/playground/llama-3-3-70b-abliterated
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API: https://api.muapi.ai/api/v1
