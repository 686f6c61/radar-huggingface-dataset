# acedatacloud/GPTImageAPI

## Resumen

`acedatacloud/GPTImageAPI` no es un modelo de pesos abiertos, sino un repositorio de Hugging Face que actua como punto de entrada documental a una API de generacion de imagenes operada por Ace Data Cloud. El repositorio no contiene pesos, artefactos de entrenamiento ni configuracion de inferencia: unicamente ejemplos de llamada (curl) y enlaces a la guia de integracion publica. La generacion real se ejecuta en `api.acedata.cloud`, que expone endpoints compatibles con el esquema de OpenAI Images (`/openai/images/generations` y `/openai/images/edits`).

El modelo subyacente referenciado en los ejemplos es `gpt-image-2`, un generador texto-a-imagen de tipo propietario. Al tratarse de un servicio cerrado, no se publican parametros, arquitectura, datos de entrenamiento ni licencia del modelo. La relevancia del repositorio es practica: sirve como ejemplo de integracion de un endpoint de generacion de imagenes con soporte de composicion original y edicion de imagenes existentes, con tamano de lienzo configurable (`WIDTHxHEIGHT`) y respuesta asincrona basada en `task_id`.

Dado que el pipeline declarado es `text-to-image` y la inferencia esta marcada como `inference: false` en el propio repositorio, cualquier evaluacion tecnica del modelo subyacente queda fuera del alcance de la informacion disponible. Esta ficha documenta lo que el repositorio y su model card declaran explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio propietario; no se exponen detalles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo ejemplos de llamada a API) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente (`gpt-image-2`). El repositorio declara explicitamente que no contiene pesos ni artefactos de entrenamiento, y que la inferencia se ejecuta en la infraestructura de Ace Data Cloud. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas (atencion, decodificacion, difusion, etc.).

La unica informacion tecnica verificable es la interfaz: endpoints HTTP compatibles con el esquema de OpenAI Images, parametros `model`, `n`, `prompt`, `size` (en formato `WIDTHxHEIGHT`, con ejemplo `1024x1536`), `response_format` (`url`) y `async` (booleano). El flujo asincrono devuelve un `task_id` que se consulta contra `/openai/tasks` con `action: retrieve`, y el resultado final aparece en `response.data[].url`.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (texto-a-imagen) mediante `/openai/images/generations`.
- Edicion de imagenes existentes preservando el contenido original mediante `/openai/images/edits`.
- Control del tamano de lienzo en formato `WIDTHxHEIGHT` (ejemplo documentado: `1024x1536`, composicion vertical).
- Composicion editorial con encuadre fijo, pensada para integrarse directamente en maquetas.
- Generacion de multiples imagenes por peticion mediante el parametro `n`.
- Respuesta en formato URL (`response_format: "url"`) para descarga y reutilizacion del archivo.
- Ejecucion asincrona con `task_id` consultable para trabajos de larga duracion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Ilustracion editorial de producto: generar una composicion vertical con lienzo fijo (`1024x1536`) que encaje directamente en una maqueta de revista o catalogo, como el ejemplo del repositorio (taza de ceramica sobre mesa azul cobalto).
- Creacion de assets para marketing: producir variantes de una misma descripcion con `n` mayor que 1 para seleccionar la mejor composicion antes de publicar.
- Edicion de imagenes existentes: usar `/openai/images/edits` para modificar un asset ya aprobado sin perder el encuadre ni el contenido original.
- Prototipado rapido de conceptos visuales: lanzar peticiones asincronas y consultar el `task_id` mientras se continua trabajando en otros pasos del pipeline.
- Integracion en aplicaciones de terceros: cualquier producto que ya hable el esquema de OpenAI Images puede apuntar a `api.acedata.cloud` cambiando la URL base y la clave.
- Generacion por lotes en backoffice: automatizar la creacion de imagenes para fichas de producto a partir de descripciones estructuradas, guardando localmente las URLs devueltas.
- Pruebas de integracion y demos: el repositorio sirve como ejemplo reproducible de llamada a un endpoint de imagenes con gestion de errores (`--fail-with-body`) y reanudacion por `task_id`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en local; la inferencia se ejecuta en `api.acedata.cloud`.
- GPU recomendadas: no disponible (infraestructura gestionada por el proveedor).
- Compatibilidad con GPU de consumo: no aplica, al no distribuirse pesos.
- Opciones de despliegue: no es posible desplegar el modelo; el unico modo de uso es la API HTTP de Ace Data Cloud. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos que cargar.
- Latencia y throughput: no disponibles. El flujo es asincrono y requiere consultar el `task_id` hasta que el trabajo finalice.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acedatacloud/GPTImageAPI (gpt-image-2 via API) | API propietaria texto-a-imagen | no disponible | no disponible | no disponible | API de pago en api.acedata.cloud |
| Alternativas de pesos abiertos (p. ej. Stable Diffusion, FLUX) | Modelos abiertos texto-a-imagen | no disponible en esta ficha | no disponible | no disponible | Descarga local |
| Otros servicios de imagenes compatibles con esquema OpenAI | API propietaria | no disponible | no disponible | no disponible | API de pago |

No se dispone de datos verificables para comparar parametros, contexto o rendimiento con alternativas concretas. La comparativa se limita al modo de acceso (API frente a pesos abiertos).

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento: no es posible ejecutar el modelo localmente ni auditarlo.
- No se publica licencia, por lo que el uso comercial queda sujeto a los terminos de servicio de Ace Data Cloud, no a una licencia de modelo abierta.
- La generacion es de pago: la model card enlaza a la pagina de tarifas y recomienda consultarlas antes de enviar peticiones.
- La clave de API debe tener permisos sobre `/openai/images/generations` y `/openai/tasks`; una clave restringida fallara.
- El flujo es asincrono: es necesario conservar el `task_id` para reanudar o reportar fallos, y no se debe reenviar la generacion para comprobar el progreso.
- Un error en la respuesta final indica fallo de generacion; no hay garantia de resultados deterministas (la propia model card advierte que la misma peticion puede producir un resultado distinto).
- Riesgo de alucinacion visual y sesgos: no hay informacion publicada sobre sesgos, filtros de contenido ni tasas de error del modelo subyacente.
- Idiomas soportados: no disponibles; los ejemplos estan en ingles.
- No se documentan garantias de disponibilidad, limites de tasa ni politica de retencion de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/acedatacloud/GPTImageAPI
- Guia de integracion publica (ingles y chino): https://platform.acedata.cloud/documents/openai-images-generations-integration
- Consola de aplicaciones de Ace Data Cloud: https://platform.acedata.cloud/console/applications
- Tarifas de GPT Image: https://platform.acedata.cloud/services/06f2acb7-e4d4-43de-9909-76e27b4e2355?tab=pricing
- Workflows adicionales (repositorio GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/gpt-image-2-5/SKILL.md
- Imagen de ejemplo: https://cdn.acedata.cloud/18240dc44b9c.png
