# Clear-Sail26/Cameo-Cart

## Resumen

Cameo-Cart es una extensión de navegador para Firefox (128+) que automatiza la investigación y comparación de productos en tiendas en línea. El repositorio `Clear-Sail26/Cameo-Cart` en Hugging Face no contiene pesos de un modelo de lenguaje, sino el código y los artefactos de esta extensión, publicados bajo licencia MIT. El autor es Clear-Sail26 y el repositorio fue creado el 30 de diciembre de 2026, con un tamaño de 0,0 GB y sin descargas ni likes registrados.

La herramienta funciona mediante un flujo de tres pasos desde la barra lateral del navegador: el usuario escribe un producto, pulsa "Plan it" y después "Approve & open". La extensión solicita permiso de acceso a todos los sitios web (necesario porque las tiendas que devolverá la búsqueda web no se conocen de antemano), abre pestañas en segundo plano en la misma ventana, extrae la información de cada una, las cierra y presenta los resultados en la barra lateral. Con la prueba de recarga activada, el proceso de investigación tarda aproximadamente 1,5 minutos.

Es relevante ahora porque ilustra un patrón creciente: distribuir agentes de navegador y automatización web como artefactos versionados en plataformas de modelos, aunque no incluyan pesos. No se dispone de información sobre el modelo subyacente que utiliza la extensión para planificar o resumir la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una extensión de navegador, no un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de código; incluye `manifest.json` de extensión de Firefox) |

## Arquitectura y entrenamiento

El repositorio no documenta ningún modelo entrenado. Lo que describe la model card es una extensión de Firefox con un `manifest.json`, una barra lateral con una vista denominada "Research" y un flujo de automatización que combina una búsqueda web con la apertura y lectura de pestañas. El mecanismo concreto de planificación ("Plan it"), de extracción de contenido de las páginas y de síntesis de resultados no se detalla en la información disponible.

No hay datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas asociadas a un modelo. Tampoco se indica qué modelo de lenguaje, si alguno, ejecuta la extensión en local o en remoto.

## Capacidades

- Automatización de investigación de productos en tiendas en línea a partir de una consulta en texto.
- Planificación previa a la ejecución: el usuario revisa un plan y lo aprueba antes de que se abran pestañas.
- Apertura de pestañas en segundo plano en la misma ventana y cierre automático tras la lectura.
- Gestión de permisos amplios de acceso a sitios web, solicitados una sola vez.
- Ejecución asíncrona: el usuario puede seguir navegando mientras la investigación continúa, siempre que mantenga abierta la barra lateral.
- Prueba de recarga integrada para validar el flujo completo.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo más allá de lo implícito en la interfaz.

## Casos de uso

- Comparación de precios entre tiendas: el usuario introduce el nombre de un producto, aprueba el plan y la extensión abre las tiendas encontradas por la búsqueda web, extrae los datos y presenta una comparativa en la barra lateral; es adecuado porque automatiza una tarea repetitiva de apertura y lectura de pestañas.
- Investigación previa a una compra: permite reunir especificaciones de varias fichas de producto sin cambiar de ventana, ya que las pestañas se abren detrás de la página activa.
- Validación de flujos de automatización web: la prueba de recarga y el tiempo de ejecución medido (aproximadamente 1,5 minutos) permiten comprobar la fiabilidad del pipeline antes de un uso continuado.
- Prototipado de agentes de navegador: al publicarse bajo MIT y con el código en GitHub, sirve como base para desarrolladores que quieran adaptar el flujo de planificación, apertura de pestañas y extracción de contenido.
- Auditoría de permisos en extensiones: el caso ilustra el patrón de solicitar acceso a todos los sitios web cuando los dominios de destino se descubren en tiempo de ejecución, útil para evaluar riesgos de privacidad.
- Uso personal en escritorio: la instalación como complemento temporal en Firefox permite probar la herramienta sin firmar la extensión, adecuada para pruebas puntuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una extensión de navegador que se ejecuta en Firefox de escritorio 128 o superior.
- Requiere un equipo de escritorio con Firefox 128+; no se menciona soporte para versiones móviles.
- El consumo de recursos depende de las pestañas abiertas durante la investigación; no se proporcionan cifras de memoria.
- Despliegue: carga como complemento temporal desde `about:debugging#/runtime/this-firefox` mediante "Load Temporary Add-on" seleccionando `manifest.json`, o instalación permanente previa firma gratuita en Firefox Add-ons (AMO).
- Latencia: aproximadamente 1,5 minutos por investigación con la prueba de recarga activada; no se dan datos de throughput.
- Los complementos temporales se eliminan al cerrar Firefox.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Instalación | Notas |
|---|---|---|---|---|
| Cameo-Cart | Extensión de Firefox con automatización de investigación de productos | MIT | Complemento temporal o firmado en AMO | Flujo planificar, aprobar y abrir pestañas; ~1,5 min por investigación |
| Extensiones de comparación de precios comerciales | Extensiones de navegador | Propietaria | Tienda de complementos | No se dispone de datos verificados en la información proporcionada |
| Frameworks de agentes de navegador (por ejemplo, Playwright con LLM) | Librería y orquestación | Variable | Requiere programación | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de un modelo; no debe tratarse como un modelo de lenguaje evaluable.
- No hay información sobre el modelo o servicio que ejecuta la planificación y la extracción, por lo que no se pueden evaluar sesgos, alucinaciones ni calidad de los resultados.
- La extensión solicita acceso a todos los sitios web, un permiso amplio con implicaciones de privacidad y seguridad.
- La instalación permanente exige firma mediante Firefox Add-ons (AMO); los complementos temporales se pierden al cerrar el navegador.
- La barra lateral debe permanecer abierta durante la investigación; cerrarla puede interrumpir el proceso.
- No se documentan idiomas soportados ni comportamiento con páginas dinámicas, muros de pago o contenido tras inicio de sesión.
- El repositorio figura con 0 descargas y 0 likes, sin historial de mantenimiento ni versiones publicadas.
- La licencia MIT permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Clear-Sail26/Cameo-Cart
- Repositorio GitHub: https://github.com/Clear-Sail/Cameo-Cart
- Vídeo de demostración: https://huggingface.co/Clear-Sail26/Cameo-Cart/resolve/main/cameo-cart-ad-720p.mp4
- Firma de complementos en Firefox Add-ons (AMO): no disponible (no se proporciona URL concreta)
