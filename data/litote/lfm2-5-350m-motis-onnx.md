# litote/LFM2.5-350M-motis-ONNX

## Resumen

LFM2.5-350M-motis-ONNX es una adaptación del modelo base LiquidAI/LFM2.5-350M, desarrollada por el usuario litote, especializada en la generación de llamadas a herramientas (tool calling) para el servidor MCP de la aplicación motis-mcp-app. El modelo original, creado por Liquid AI, es un transformer de 350 millones de parámetros orientado a generación de texto, y esta versión incorpora adaptadores LoRA entrenados específicamente para el dominio del transporte público mundial, utilizando los datos abiertos de Transitous.

La relevancia de esta ficha radica en que ejemplifica un patrón de despliegue en el navegador: el modelo se distribuye en formato ONNX cuantizado a 4 bits (q4f16) para ejecutarse con Transformers.js sobre WebGPU. El repositorio ocupa 0,3 GB y el modelo está pensado para que un agente conversacional en el navegador llame a herramientas como planificación de trayectos, salidas de transporte, búsqueda de lugares o consulta de fuentes de datos, sin depender de un servidor de inferencia remoto.

Esta ficha se basa exclusivamente en la información disponible en la model card y en los metadatos del repositorio; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5-350M de Liquid AI; adaptado con LoRA y re-cuantizado) |
| Parametros totales | 350 millones (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q4f16 (4 bits, bloques de 32); pesos originales re-cuantizados tras fusionar LoRA |
| Idiomas soportados | Entrenado con preguntas en francés, inglés, alemán, español, italiano, neerlandés y portugués; lista oficial de idiomas del modelo base no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (onnx/model_q4f16.onnx), para Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de 350 millones de parámetros, y se ha adaptado mediante adaptadores LoRA aprendidos sobre el chat de motis-mcp-app. Los pesos resultantes se fusionaron y se volvieron a cuantizar a 4 bits con bloques de 32, partiendo del export onnx-community/LFM2.5-350M-ONNX (concretamente onnx/model_q4f16.onnx). El resto de pesos no modificados conservan los del export original.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas a partir de plantillas en francés, inglés, alemán, español, italiano, neerlandés y portugués, ejecutadas contra el servidor MCP real (con reintentos en lugares ambiguos e identificadores copiados de los resultados). Las respuestas finales fueron escritas por un modelo y se conservaron solo cuando superaron las comprobaciones de validación. El prompt emplea la plantilla de chat del modelo con un system prompt idéntico para cada pregunta, lo que permite calcular su estado una sola vez y cachear el prefijo.

Las herramientas cubiertas son: plan_journey, departures, search_places, explore_area, route_details, trip_details, reachability, rentals, data_sources y server_info, con las descripciones cortas del perfil de navegador de la aplicación (web/eval/lite.ts).

## Capacidades

- Generación de texto conversacional en el contexto de un agente de transporte público.
- Tool calling / function calling sobre las diez herramientas del servidor MCP de motis-mcp-app.
- Razonamiento multi-paso dentro del flujo de agente (selección de herramienta, extracción de identificadores y composición de respuesta).
- Soporte multilingüe en siete idiomas para las consultas de entrenamiento: francés, inglés, alemán, español, italiano, neerlandés y portugués.
- Ejecución en el navegador con Transformers.js sobre WebGPU (dtype q4f16).
- Caché del prefijo del prompt (system prompt fijo) para reducir la latencia de la primera llamada a herramienta.

## Casos de uso

- Asistente de planificación de trayectos en el navegador: el modelo interpreta la consulta del usuario y llama a plan_journey con los parámetros adecuados, aprovechando que el system prompt es fijo y puede cachearse para responder en torno a 0,3 s en un Apple M4.
- Consulta de salidas de transporte en tiempo real: mediante la herramienta departures, el agente puede responder a preguntas sobre próximas salidas en una parada concreta sin salir del navegador.
- Búsqueda y desambiguación de lugares: con search_places y explore_area, el modelo resuelve nombres ambiguos de estaciones o zonas, un escenario para el que se entrenó explícitamente con reintentos sobre el servidor real.
- Detalle de rutas y viajes: las herramientas route_details y trip_details permiten al agente ampliar información sobre un trayecto concreto a partir de los identificadores devueltos por llamadas previas.
- Análisis de accesibilidad y cobertura: reachability permite responder preguntas sobre qué zonas son alcanzables desde un punto en un tiempo dado, integrándose en una interfaz web interactiva.
- Consulta de alquiler de bicicletas o vehículos compartidos: la herramienta rentals habilita respuestas sobre disponibilidad de flotas en el área consultada.
- Transparencia sobre fuentes de datos: data_sources y server_info permiten al agente explicar de dónde proceden los datos (Transitous) y el estado del servidor, útil en interfaces de atención al usuario.
- Despliegue de agentes ligeros sin backend de inferencia: al ejecutarse en WebGPU con un repo de 0,3 GB, es adecuado para demos y aplicaciones web que no quieren mantener infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una evaluación cualitativa: aproximadamente 25 de los 30 escenarios de la aplicación (web/eval) y una latencia de la primera llamada a herramienta de unos 0,3 s en un Apple M4 con el prefijo del prompt en caché.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,3 GB en formato q4f16, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponibles; el autor valida el funcionamiento en WebGPU sobre un Apple M4.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (dtype q4f16); otras opciones como vLLM, llama.cpp u Ollama no están documentadas para este repo.
- Latencia: primera llamada a herramienta en torno a 0,3 s en Apple M4 con prefijo cacheado; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| litote/LFM2.5-350M-motis-ONNX | 350 M | no disponible | ONNX q4f16 | LFM Open License v1.0 | Tool calling para transporte público en navegador |
| LiquidAI/LFM2.5-350M | 350 M | no disponible | safetensors (no disponible en la información) | LFM Open License v1.0 | Modelo base generalista de generación de texto |
| onnx-community/LFM2.5-350M-ONNX | 350 M | no disponible | ONNX | LFM Open License v1.0 | Export ONNX del modelo base para Transformers.js |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en las herramientas de motis-mcp-app; su comportamiento fuera de ese dominio no está documentado y probablemente sea limitado.
- El entrenamiento se realizó con datos sintéticos generados por plantillas y respuestas escritas por otro modelo; puede heredar sesgos y errores de ese proceso.
- Riesgo de alucinación en la extracción de identificadores o parámetros de herramientas, mitigado parcialmente por las comprobaciones de validación durante el entrenamiento, pero no eliminado.
- La lista oficial de idiomas del modelo base no está disponible; los siete idiomas citados corresponden a los datos de entrenamiento, no necesariamente a la cobertura completa.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de un despliegue en producción.
- El modelo está empaquetado para Transformers.js y WebGPU; su uso en otros runtimes requeriría conversión adicional.
- No se han publicado benchmarks estandarizados (MMLU, HumanEval, GSM8K) que permitan comparar su calidad con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Export ONNX de referencia: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Aplicación motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Datos abiertos de Transitous: https://transitous.org
