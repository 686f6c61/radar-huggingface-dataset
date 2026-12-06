# mohitsaijith/ZebAI

## Resumen

ZebAI es un agente de investigación web y ejecución de tareas presentado por el autor mohitsaijith bajo la marca Blaze, filial de MCOS Private Limited. No se trata de un modelo de lenguaje entrenado desde cero, sino de una capa de orquestación de agentes construida sobre los modelos Gemini 3.1 y 3.5 Flash Lite de Google, según declara la propia model card. Su propuesta consiste en combinar razonamiento de baja latencia con un conjunto integrado de ocho herramientas en tiempo real para buscar, verificar y sintetizar información en el navegador.

El repositorio de Hugging Face no contiene pesos de modelo: la arquitectura descrita se apoya en un backend de Cloudflare Worker (`worker.js`) y un frontend de un único archivo (`index.html`), lo que el autor denomina "arquitectura sin build". El agente ofrece dos modos de ejecución (Quick y Expert) y encadena búsquedas multi-paso con citación en línea de las fuentes consultadas.

La relevancia del proyecto es limitada en términos de investigación: no publica parámetros, contexto, datos de entrenamiento ni benchmarks, y no especifica licencia ni idiomas soportados. Debe evaluarse como una aplicación de agente sobre modelos de terceros, no como un modelo open source autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente orquestado sobre Gemini 3.1 y 3.5 Flash Lite (modelos base de Google); backend en Cloudflare Worker |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; incluye `worker.js` e `index.html`) |

## Arquitectura y entrenamiento

La model card no describe un proceso de entrenamiento propio. ZebAI se presenta como una capa de agente que invoca los modelos Gemini 3.1 y 3.5 Flash Lite como motores de razonamiento y utiliza un stack de ocho herramientas para la ejecución de tareas: búsqueda web en vivo, lectura de página completa, agregación de noticias multi-fuente, clima, acciones, forex y ejecución de JavaScript en sandbox. La orquestación se implementa en un Cloudflare Worker, con un frontend estático de un solo archivo.

La innovación declarada es el encadenamiento multi-paso de búsquedas: el agente descompone la consulta, encadena búsquedas en medios considerados autoritativos (AP News, Politico), contrasta hechos y adjunta citas en línea a cada afirmación. No se especifican tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO, ya que el autor no entrena el modelo subyacente.

## Capacidades

- Búsqueda web en vivo y lectura de página completa como parte del flujo de razonamiento.
- Encadenamiento multi-paso de búsquedas con descomposición de consultas y contraste de fuentes.
- Citación en línea de cada afirmación con distintivos de fuente.
- Agregación de noticias multi-fuente.
- Consulta de datos en tiempo real: clima, acciones y forex.
- Ejecución de JavaScript en sandbox.
- Dos modos de ejecución: Quick (respuestas rápidas) y Expert (razonamiento multi-paso con trazas de investigación extendidas).
- Despliegue self-hosted mediante Cloudflare Worker y frontend estático.
- No se documentan capacidades de tool calling genérico, agentes multi-turno persistentes, visión, audio ni modo de pensamiento más allá de los modos Quick y Expert.

## Casos de uso

- Investigación de actualidad con verificación de fuentes: el agente descompone una pregunta, lanza búsquedas encadenadas en medios autoritativos y devuelve una síntesis con citas en línea, útil para periodistas o analistas que necesitan trazabilidad.
- Monitorización de noticias sectoriales: la agregación multi-fuente permite resumir cobertura reciente sobre un tema concreto y contrastar enfoques entre medios.
- Consulta de datos financieros en tiempo real: las herramientas de acciones y forex permiten responder preguntas sobre cotizaciones actuales sin salir del flujo conversacional.
- Asistente de clima para planificación operativa: integración de la herramienta meteorológica en flujos de decisión logística o de eventos.
- Ejecución de cálculos y transformaciones de datos: el sandbox de JavaScript permite al agente validar cálculos o procesar datos devueltos por las búsquedas.
- Prototipado rápido de agentes web self-hosted: al desplegarse como Cloudflare Worker con un único `index.html`, sirve para equipos que quieren experimentar con orquestación de agentes sin infraestructura propia.
- Automatización de research competitivo: el modo Expert con trazas extendidas permite generar informes con cadenas de razonamiento auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU local: la inferencia recae en los modelos Gemini 3.1 y 3.5 Flash Lite, servidos por Google.
- El despliegue propio se realiza sobre Cloudflare Workers (entorno serverless), sin requisitos de VRAM especificados.
- No se documentan latencia ni throughput medidos.
- No aplica cuantización local ni ejecución en GPU de consumo, ya que el repositorio no distribuye pesos.
- Opciones de despliegue: Cloudflare Worker (`worker.js`) más frontend estático (`index.html`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZebAI | Agente sobre Gemini Flash Lite | no disponible | no disponible | no disponible | Repositorio HF sin pesos |
| Maze (agente companion del mismo autor) | Agente local de coding con 19 herramientas | no disponible | no disponible | no disponible | Citado en la model card |
| Gemini 3.1 / 3.5 Flash Lite | Modelos base de Google | no disponible | no disponible | no disponible | API de Google |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es una aplicación de agente, no un modelo open source evaluable de forma independiente.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados; el comportamiento multilingüe dependerá de los modelos Gemini subyacentes.
- Riesgo de alucinación heredado del modelo base, mitigado solo parcialmente por la citación de fuentes; la verificación de las citas queda del lado del usuario.
- Dependencia total de servicios de terceros (Google Gemini y Cloudflare Workers), con implicaciones de coste, disponibilidad y privacidad de las consultas.
- Ausencia de benchmarks, evaluación de sesgos y documentación de seguridad.
- El proyecto muestra cero descargas y cero likes en el momento de la consulta, sin señales de adopción o mantenimiento comunitario.
- No se documentan límites de contexto ni comportamiento ante consultas largas o multi-turno.

## Enlaces

- Hugging Face: https://huggingface.co/mohitsaijith/ZebAI
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
