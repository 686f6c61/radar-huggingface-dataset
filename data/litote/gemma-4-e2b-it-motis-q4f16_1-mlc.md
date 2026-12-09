# litote/gemma-4-E2B-it-motis-q4f16_1-MLC

## Resumen

gemma-4-E2B-it-motis-q4f16_1-MLC es un ajuste fino del modelo google/gemma-4-E2B-it, publicado por el desarrollador litote. No se trata de un modelo generalista nuevo, sino de una especialización con adaptadores LoRA orientada a una única aplicación: el chat de motis-mcp-app, un cliente de transporte público que se ejecuta en el navegador y que invoca un servidor MCP (Model Context Protocol) para consultar trayectos, salidas y lugares. El resultado se ha cuantizado en formato q4f16_1 para poder ejecutarse con WebLLM, la librería de mlc-ai que permite inferencia local en el navegador mediante WebGPU.

El modelo parte del paquete ya cuantizado mlc-ai/gemma-4-E2B-it-q4f16_1-MLC, y solo se recuantizan aquellos tensores afectados por los adaptadores; el resto de pesos se conservan tal cual. El entrenamiento se realizó con preguntas y llamadas a herramientas generadas a partir de plantillas multilingües, ejecutadas contra el servidor MCP real, y las respuestas finales se conservaron únicamente cuando superaron comprobaciones automáticas, sin modelo profesor. Las herramientas soportadas son tres: plan_journey, departures y search_places.

La relevancia de esta ficha es acotada: se trata de un artefacto muy específico, con cero descargas y cero likes en el momento de la consulta, cuyo interés principal es servir como ejemplo de flujo de trabajo (fine-tuning con LoRA sobre un modelo cuantizado para WebLLM y especialización en tool calling de dominio restringido) más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E2B-it), ajuste con adaptadores LoRA fusionados en las últimas capas |
| Parametros totales | no disponible (el modelo base se denomina E2B; el dato exacto no se indica en la model card) |
| Parametros activos | no disponible (no se confirma que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (pesos de 4 bits con activaciones en float16), formato MLC/WebLLM |
| Idiomas soportados | no disponible (el entrenamiento usó plantillas en varios idiomas, sin listado explícito) |
| Licencia | apache-2.0 |
| Formato de pesos | MLC (mlc-llm / WebLLM); tamaño del repo 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo google/gemma-4-E2B-it, un transformer instruction-tuned. Sobre él se aprendieron adaptadores LoRA para el diálogo de motis-mcp-app; los pesos de las últimas capas se modificaron al fusionar los adaptadores y, en el paquete publicado, esos tensores se volvieron a cuantizar en q4f16_1, mientras que el resto de tensores son los del paquete original de mlc-ai. El modelo se ejecuta con la librería de modelos de WebLLM correspondiente a gemma-4-E2B-it-q4f16_1-MLC.

El entrenamiento se basó en preguntas y llamadas a herramientas generadas a partir de plantillas en múltiples idiomas, ejecutadas contra el servidor MCP real. Las respuestas finales las escribió el propio modelo y se conservaron solo cuando pasaron comprobaciones de calidad; no se empleó modelo profesor (destilación). El prompt utilizado es la plantilla de chat de Gemma 4 (chat_template.jinja del modelo base), con las herramientas declaradas y el modo de razonamiento desactivado, renderizada por la aplicación. Las herramientas cubiertas son plan_journey, departures y search_places.

## Capacidades

- Generación de texto conversacional en el contexto del chat de motis-mcp-app.
- Llamada a herramientas (tool calling) restringida a tres funciones de transporte público: plan_journey, departures y search_places.
- Razonamiento multi-paso limitado a la secuencia consulta → llamada a herramienta → respuesta final, orquestado por la aplicación.
- Manejo de la plantilla de chat de Gemma 4 con herramientas declaradas y modo de razonamiento desactivado.
- Cobertura multilingüe derivada de las plantillas de entrenamiento (sin listado cerrado de idiomas).
- Ejecución local en el navegador mediante WebLLM y WebGPU.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni generación de código general.

## Casos de uso

- Asistente de transporte público en el navegador: el modelo interpreta la consulta del usuario y emite llamadas a plan_journey, departures o search_places para responder con trayectos, salidas o lugares, sin salir del cliente web.
- Planificación de trayectos multi-paso: ante una petición como "cómo llego de A a B saliendo a las 8:00", el modelo encadena la búsqueda de lugares y la planificación del trayecto usando las herramientas disponibles.
- Consulta de salidas en tiempo real: el modelo extrae la parada y la ventana temporal de la pregunta y llama a departures, devolviendo la información al usuario en lenguaje natural.
- Búsqueda de lugares con desambiguación: search_places permite resolver nombres ambiguos de estaciones o direcciones antes de planificar, tarea para la que el ajuste LoRA fue entrenado explícitamente.
- Demostración de inferencia local en el navegador: sirve como ejemplo reproducible de despliegue de un modelo cuantizado q4f16_1 con WebLLM y WebGPU, sin backend de inferencia.
- Base para especializaciones similares: el flujo (LoRA sobre paquete cuantizado, recuantización de tensores afectados, validación contra servidor MCP real) es reutilizable para otros dominios con tool calling acotado.
- Integración en aplicaciones MCP: cualquier cliente que renderice la plantilla de chat de Gemma 4 con las herramientas declaradas puede usar el modelo como motor de decisión de llamadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,8 GB en formato q4f16_1; la inferencia requiere al menos ese orden de magnitud de memoria de GPU disponible para los pesos, más overhead de contexto y activaciones (no cuantificado en la model card).
- GPU recomendadas: no disponible. Al ejecutarse vía WebLLM/WebGPU, depende de la GPU del navegador; se necesita soporte de WebGPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del paquete (2,8 GB), aunque no se documentan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: WebLLM (librería mlc-ai/web-llm) con la librería de modelos gemma-4-E2B-it-q4f16_1-MLC; el formato es MLC, no GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litote/gemma-4-E2B-it-motis-q4f16_1-MLC | no disponible | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| mlc-ai/gemma-4-E2B-it-q4f16_1-MLC (base cuantizado) | no disponible | no disponible | no disponible en esta ficha | apache-2.0 (heredada) | Hugging Face |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste LoRA está entrenado para el chat de motis-mcp-app y las tres herramientas de transporte público; su comportamiento fuera de ese dominio no está validado.
- Riesgo de alucinación en las respuestas finales: aunque las llamadas a herramientas se validaron contra el servidor real, el texto final lo genera el modelo y puede contener imprecisiones.
- Dependencia de la plantilla de chat: el prompt debe renderizarse con chat_template.jinja de google/gemma-4-E2B-it, con las herramientas declaradas y el modo de razonamiento desactivado; otro formato puede degradar el rendimiento.
- Idiomas no documentados: la model card menciona plantillas en varios idiomas pero no publica la lista, por lo que la cobertura lingüística real es desconocida.
- Sin benchmarks: no hay métricas publicadas de precisión en tool calling, calidad de respuesta ni latencia.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it y del paquete cuantizado de mlc-ai del que deriva.
- Madurez: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- Formato exclusivo MLC/WebLLM: no se distribuyen pesos en safetensors ni GGUF, lo que limita su uso fuera del ecosistema WebLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litote/gemma-4-E2B-it-motis-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Paquete cuantizado de origen: https://huggingface.co/mlc-ai/gemma-4-E2B-it-q4f16_1-MLC
- Aplicación motis-mcp-app: https://github.com/Litote/motis-mcp-app
- WebLLM: https://github.com/mlc-ai/web-llm
