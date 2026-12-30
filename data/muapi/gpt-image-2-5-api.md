# Muapi/GPT-Image-2.5-API

## Resumen

Muapi/GPT-Image-2.5-API es un repositorio de Hugging Face que documenta una integracion de API REST alojada y de pago para acceder a GPT Image 2.5, el modelo de generacion y edicion de imagenes de OpenAI. El repositorio lo publica Muapi, un proveedor independiente que no pertenece a OpenAI, y no contiene pesos del modelo: es una guia de integracion con ejemplos de llamadas a endpoints. El pipeline declarado es text-to-image y la licencia indicada es MIT, aplicable segun la propia model card unicamente al codigo de ejemplo.

El interes practico del recurso es que expone dos variantes del modelo de terceros -Flare, la variante por defecto de GPT Image 2.5 con hasta un 50 % menos de latencia que GPT Image 2, y Sunburst, una variante mas lenta y de mayor precision orientada a ediciones criticas- a traves de cuatro endpoints: text-to-image e image-to-image para cada variante. Los precios publicados van de 0,01 USD por peticion en 1K con calidad baja hasta 1,015 USD en 4K con calidad maxima para edicion, y el acceso se realiza con una unica clave API contra la base `https://api.muapi.ai/api/v1`.

Para un desarrollador que evalua opciones de generacion de imagenes, este repositorio resulta relevante porque documenta parametros operativos (resolucion 1K/2K/4K, cinco niveles de calidad, trece relaciones de aspecto) y precios por combinacion, informacion que no suele aparecer en las model cards habituales de pesos abiertos. No obstante, no aporta informacion sobre arquitectura, numero de parametros, datos de entrenamiento ni benchmarks del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario accesible solo via API; el repositorio no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (segun la model card, cubre unicamente el codigo de ejemplo; el modelo subyacente es propietario de OpenAI y el servicio lo opera Muapi) |
| Formato de pesos | no disponible (no se publican pesos; acceso mediante API REST) |

Datos operativos adicionales de la integracion:

| Parametro | Valor |
|---|---|
| URL base de la API | `https://api.muapi.ai/api/v1` |
| Endpoints text-to-image | `POST /gpt-image-2.5-flare-text-to-image`, `POST /gpt-image-2.5-sunburst-text-to-image` |
| Endpoints image-to-image | `POST /gpt-image-2.5-flare-image-to-image`, `POST /gpt-image-2.5-sunburst-image-to-image` |
| Resoluciones | 1K, 2K (por defecto), 4K |
| Niveles de calidad | low, medium, high (por defecto), xhigh, max |
| Relaciones de aspecto | auto (por defecto), 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9, 27:16, 16:27, 9:8, 8:9 |
| Precio minimo | 0,01 USD por peticion (1K, calidad low) |
| Precio maximo | 1,015 USD por peticion (4K, calidad max, image-to-image) |
| Inferencia local en Hugging Face | no (`inference: false`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de GPT Image 2.5: ni el tipo de modelo, ni el numero de parametros, ni el tamano de la ventana, ni los datos de entrenamiento. La model card del repositorio se limita a describir la interfaz de acceso y no documenta detalles tecnicos del modelo generativo. Tampoco se indica si hubo etapas de ajuste por refuerzo, DPO u otras tecnicas de alineacion.

La unica informacion tecnica disponible se refiere a la segmentacion comercial en dos variantes: Flare, descrita por el autor como el nivel por defecto de GPT Image 2.5, con detalle mas nítido, texturas mas ricas y hasta un 50 % menos de latencia que GPT Image 2; y Sunburst, descrita como la variante mas lenta y de mayor precision, ajustada para obtener maxima precision en una edicion critica individual. Flare tambien incorpora, segun la model card, coherencia multi-turno que mantiene intactas las ediciones anteriores en una cadena de cambios. No se detalla el mecanismo que implementa esta coherencia.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones de 1K, 2K y 4K.
- Edicion y transformacion de imagenes existentes (image-to-image) mediante el campo `images_list`.
- Edicion de precision selectiva: segun la model card, los cambios solo afectan a lo solicitado y se preserva el resto de la escena.
- Coherencia multi-turno en cadenas de edicion consecutivas (documentada para la variante Flare).
- Control granular de la calidad de salida en cinco niveles (low, medium, high, xhigh, max).
- Trece relaciones de aspecto configurables mas seleccion automatica.
- Seleccion entre dos variantes de calidad y latencia (Flare y Sunburst) por endpoint.
- Consulta de coste previo a la ejecucion mediante un endpoint `estimate-cost`.
- Etiqueta `mcp` entre las etiquetas del repositorio, aunque la model card no documenta detalles de un servidor MCP.
- Capacidades de conversacion, razonamiento textual, codigo o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones para marketing digital: los endpoints text-to-image permiten crear imagenes de campana a 2K o 4K con relacion de aspecto fija (16:9, 1:1, 21:9) y controlar el coste por peticion entre 0,01 y 1 USD segun la calidad, lo que facilita presupuestar volumenes grandes.
- Edicion de fotografias de producto con cambios acotados: la variante Sunburst image-to-image esta orientada a "maxima precision en una edicion critica", escenario tipico de retoque de packaging o bodegon donde solo debe cambiar un elemento y preservarse el resto de la escena.
- Flujos iterativos de diseno con coherencia entre pasos: la coherencia multi-turno de Flare permite encadenar ediciones manteniendo intactas las anteriores, util en pruebas de concepto de campanas con multiples versiones.
- Generacion de variantes de anuncios en distintos formatos: las trece relaciones de aspecto (desde 9:8 hasta 21:9 y 27:16) permiten producir creatividades para feed, stories y carteleria desde el mismo prompt.
- Prototipado rapido con bajo coste: el nivel 1K calidad low a 0,01 USD por peticion hace viable generar decenas de bocetos antes de fijar prompts y escalar solo las finales a 4K, donde la peticion cuesta hasta 1 USD.
- Integracion en productos SaaS con clave unica: la API REST documentada con URL base y cuatro endpoints permite exponer generacion de imagenes en una aplicacion sin gestionar infraestructura de GPU ni claves de varios proveedores.
- Automatizacion de edicion sobre lotes de imagenes de cliente: el endpoint image-to-image con `images_list` admite transformar imagenes existentes de forma programatica, aunque la model card advierte de que la media de referencia puede incrementar el coste, por lo que conviene consultar `estimate-cost` antes de lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad ni compara la salida con otros generadores; la unica referencia comparativa es la afirmacion del autor de hasta un 50 % menos de latencia en Flare respecto a GPT Image 2, sin cifras absolutas de latencia ni de throughput.

## Requisitos de hardware

- VRAM para inferencia local: no aplicable. Es un servicio alojado (`inference: false`) y el repositorio no distribuye pesos; toda la computacion ocurre en la infraestructura de Muapi.
- GPU recomendadas: no disponibles para el usuario final del servicio; la model card no documenta el hardware que emplea el proveedor.
- Compatibilidad con GPU de consumo: no aplica en modo local; cualquier cliente con conexion HTTP puede invocar la API.
- Opciones de despliegue: llamadas HTTP REST contra `https://api.muapi.ai/api/v1` con una clave API; la model card no menciona SDK oficiales, ni soporte de vLLM, llama.cpp, Ollama o TGI, que no serian aplicables sin pesos.
- Latencia y throughput: la unica referencia es que Flare ofrece hasta un 50 % menos de latencia que GPT Image 2 segun el autor; no se publican segundos por imagen ni peticiones por minuto.
- Coste como medida de recursos: de 0,01 USD (1K, low, text-to-image) a 1,015 USD (4K, max, image-to-image) por peticion, consultable en el endpoint `estimate-cost`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT Image 2.5 (via Muapi, variante Flare) | no disponible | no disponible | hasta 50 % menos latencia que GPT Image 2 segun el autor | Modelo propietario; codigo de integracion MIT | API REST de pago de terceros |
| GPT Image 2.5 (via Muapi, variante Sunburst) | no disponible | no disponible | mayor precision de edicion a costa de mayor latencia; sin cifras publicadas | Modelo propietario; codigo de integracion MIT | API REST de pago de terceros |
| GPT Image 2 | no disponible | no disponible | referencia base citada por el autor para la mejora de latencia | Modelo propietario de OpenAI | no disponible en la informacion proporcionada |
| Alternativas de codigo abierto (por ejemplo, modelos text-to-image de pesos abiertos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo; toda la inferencia depende de la disponibilidad del servicio de Muapi.
- Muapi es un proveedor independiente y no la API oficial de OpenAI; la estabilidad, los terminos de servicio y la continuidad del endpoint dependen de terceros.
- La licencia MIT declarada cubre, segun la propia model card, unicamente el codigo de ejemplo, no el modelo subyacente ni el servicio; el uso comercial de la generacion queda sujeto a las condiciones de Muapi y de OpenAI, que no se detallan en la informacion disponible.
- Los precios se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como media de referencia pueden anadir coste, por lo que conviene consultar antes de ejecuciones grandes.
- Idioma declarado: unicamente ingles (`en`); no hay datos sobre el comportamiento con prompts en castellano.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos del modelo ni sobre tasas de error en generacion de imagenes.
- La coherencia multi-turno se documenta solo para la variante Flare; para Sunburst se enfatiza la precision en una edicion critica individual, no en cadenas largas.
- No se documentan limites de tasa, tamanos maximos de `images_list` ni formatos de imagen aceptados en la informacion disponible.
- La etiqueta `mcp` aparece en los metadatos, pero no hay documentacion del servidor MCP en la model card; no debe asumirse su funcionamiento sin verificarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/GPT-Image-2.5-API
- Pagina del modelo en Muapi: https://muapi.ai/gpt-image-2.5
- Playground: https://muapi.ai/playground/gpt-image-2.5-flare-text-to-image
- Obtencion de clave API: https://muapi.ai/access-keys
- Endpoint de estimacion de coste: `POST https://api.muapi.ai/api/v1/models/gpt-image-2.5-flare-text-to-image/estimate-cost`
