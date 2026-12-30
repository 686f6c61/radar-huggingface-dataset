# funcs-com/funcs-v0.1

## Resumen

Funcs v0.1 (identificador `funcs-com/funcs-v0.1`) es un conjunto de modelos base, vocabularios y cartuchos de demostración publicados por funcs-com para la librería Funcs, una herramienta en JavaScript y TypeScript que extrae campos estructurados y empareja comandos de aplicación de forma local. El repositorio de Hugging Face ocupa 0,1 GB y se distribuye con doble licencia MIT y Apache 2.0.

El proyecto está orientado a la ejecución en el navegador y en entornos Node.js mediante WebGPU y WebAssembly, lo que lo diferencia de los modelos generativos convencionales: no plantea una ventana de chat generalista, sino tareas cerradas de extracción de campos y clasificación de intenciones o comandos. La model card citada corresponde a la versión 0.2.1 del proyecto, que mantiene los pesos base sin cambios respecto a 0.1.0 y añade cartuchos entrenados para dominios como reservas, facturas, soporte, editores y comercio electrónico.

La relevancia actual reside en su enfoque de despliegue local sin servidor: los cartuchos se entrenan con definiciones de campo o identificadores de comando y se ejecutan en navegador, Node.js o aplicaciones móviles iOS y Android. No hay información pública sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT y Apache 2.0 (doble licencia) |
| Formato de pesos | no disponible (el proyecto distribuye modelos, vocabularios y cartuchos; se mencionan checksums SHA-256 en `models.manifest.json`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura de los modelos base en la información proporcionada. La model card indica que el repositorio aloja pesos base, vocabularios y cartuchos de demostración, y que los pesos base no cambiaron en la versión 0.2.1. Se mencionan dos vocabularios: Ettin, asociado a los modelos Light, Standard y Pro, y MiniLM, asociado al modelo Intent.

El mecanismo de personalización se basa en cartuchos entrenados con el Trainer del proyecto o mediante la CLI: cada cartucho incorpora las definiciones de campo o los identificadores y etiquetas de comando de la tarea concreta. Los demos de extracción incluyen esquemas anidados entrenados por separado. No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Extracción de campos estructurados a partir de texto, con soporte de esquemas anidados entrenados por separado.
- Emparejamiento de comandos de aplicación (clasificación de intención) mediante el modelo Intent.
- Ejecución local en JavaScript y TypeScript, con soporte de WebGPU y WebAssembly.
- Despliegue en navegador, Node.js (versión 24 o superior) y aplicaciones móviles iOS y Android.
- Entrenamiento de cartuchos personalizados para dominios concretos mediante el Trainer o la CLI.
- Verificación de integridad de los modelos descargados mediante el subcomando `verify`.
- No se documentan capacidades de generación libre de texto, razonamiento multi-paso, tool calling genérico, visión ni audio en la información disponible.

## Casos de uso

- Extracción de datos de facturas: el cartucho `invoice` (en variantes Light, Standard y Pro) permite obtener campos estructurados de documentos de facturación en el navegador, sin enviar datos a un servidor externo.
- Gestión de reservas: los cartuchos `booking` extraen los campos relevantes de solicitudes de reserva, lo que facilita formularios inteligentes en aplicaciones web con procesamiento local.
- Clasificación de tickets de soporte: el cartucho `support` empareja la consulta del usuario con comandos o categorías predefinidas para enrutar incidencias.
- Automatización de editores: el cartucho `intent-editor` identifica la intención del usuario sobre comandos de edición, útil para asistentes integrados en herramientas de edición.
- Comercio electrónico: el cartucho `intent-commerce` clasifica intenciones de compra o consulta en catálogos, ejecutándose en el cliente.
- Procesamiento en dispositivos móviles: los cartuchos pueden integrarse en aplicaciones iOS y Android para tareas de extracción y clasificación sin conexión.
- Pipelines de datos en Node.js: la CLI permite descargar, verificar y ejecutar modelos en scripts del lado del servidor para preprocesar texto de forma determinista.
- Prototipado de esquemas personalizados: el Trainer permite crear cartuchos con definiciones de campo propias y validarlos con ejemplos reservados antes de automatizar decisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,1 GB, por lo que el almacenamiento necesario es reducido; el tamaño por modelo individual no está disponible.
- Ejecución prevista en navegador mediante WebGPU y WebAssembly, y en Node.js 24 o superior; no se especifican requisitos de VRAM.
- No se indican GPU recomendadas ni si los modelos caben en GPU de consumo.
- Opciones de despliegue documentadas: paquete npm `@rosswaycaster/funcs@0.2.1` con subcomandos `pull` y `verify`, ejecución en navegador, Node.js y aplicaciones móviles iOS y Android.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (extracción de campos y clasificación de comandos ejecutables en navegador con WebGPU/WASM).

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero tampoco se ha publicado información sobre los datos de entrenamiento.
- Riesgo de alucinación no evaluado; la model card recomienda comparar resultados en ejemplos reservados antes de usar un cartucho para decisiones automatizadas.
- No se especifican idiomas soportados ni longitud de contexto.
- La model card citada corresponde a la versión 0.2.1, mientras que el repositorio de Hugging Face está etiquetado como v0.1; conviene verificar la correspondencia exacta de pesos y cartuchos.
- Es necesario emparejar cada cartucho con su modelo y vocabulario (Ettin para Light, Standard y Pro; MiniLM para Intent) y respetar el orden original de las definiciones de campo.
- La doble licencia MIT y Apache 2.0 permite uso comercial, pero deben revisarse `NOTICES.txt` y las fuentes upstream listadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de adopción.

## Enlaces

- Hugging Face: https://huggingface.co/funcs-com/funcs-v0.1
- Sitio del proyecto: https://funcs.com
- Repositorio GitHub: https://github.com/rosswaycaster/funcs
- Release v0.2.1: https://github.com/rosswaycaster/funcs/releases/tag/v0.2.1
- Manifiesto de modelos: https://github.com/rosswaycaster/funcs/blob/v0.2.1/models.manifest.json
- Avisos legales: https://github.com/rosswaycaster/funcs/blob/v0.2.1/NOTICES.txt
- Definiciones de demos: https://github.com/rosswaycaster/funcs/blob/v0.2.1/site/data/demos.mjs
- Trainer: https://funcs.com/trainer
- Guía de cartuchos: https://funcs.com/docs/cartridges
- Documentación móvil: https://funcs.com/docs/mobile#mobile-tasks
