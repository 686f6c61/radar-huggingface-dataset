# litote/LFM2.5-350M-motis-ONNX

## Resumen

LFM2.5-350M-motis-ONNX es una version afinada mediante LoRA del modelo base LiquidAI/LFM2.5-350M, publicada por el usuario litote y convertida a ONNX para su ejecucion en navegador con Transformers.js sobre WebGPU. El ajuste se ha realizado especificamente para las herramientas del servidor MCP de motis-mcp-app, una aplicacion que consulta datos de transporte publico de Transitous desde el navegador.

El modelo resultante incorpora diez herramientas de function calling orientadas al dominio del transporte publico: `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`. Con solo 350 millones de parametros, el modelo esta disenado para ejecutarse en cliente, sin servidor, lo que lo hace relevante para aplicaciones conversacionales de bajo coste que necesitan llamadas a herramientas sobre datos abiertos.

El repositorio contiene exclusivamente artefactos ONNX cuantizados en 4 bits (bloques de 32) y ocupa 1,3 GB, con la variante `model_q4f16.onnx` como formato recomendado para WebGPU. La distribucion del modelo se realiza bajo la licencia LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (segun modelo base LFM2.5-350M; detalles completos no disponibles en la ficha del autor) |
| Parametros totales | 350 millones (modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX q4f16 (4 bits, bloques de 32); otras variantes no especificadas |
| Idiomas soportados | No disponibles en metadatos; los datos de entrenamiento incluyen frances, ingles, aleman, espanol, italiano, neerlandes y portugues |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y de su exportacion ONNX en `onnx-community/LFM2.5-350M-ONNX`. Sobre esos pesos se aprendieron adaptadores LoRA especificos para el chat de motis-mcp-app, cuyo servidor MCP expone herramientas de planificacion de trayectos, consulta de salidas, busqueda de lugares, exploracion de areas, detalles de rutas, alcanzabilidad, alquileres de bicicletas o vehiculos y consulta de fuentes de datos. Los adaptadores se fusionaron y los pesos resultantes se volvieron a cuantizar en 4 bits con bloques de 32, mientras que el resto de tensores conservan la cuantizacion de la exportacion original.

Los datos de entrenamiento se generaron a partir de plantillas de preguntas y llamadas a herramientas en siete idiomas (frances, ingles, aleman, espanol, italiano, neerlandes y portugues), ejecutadas contra el servidor MCP real de motis-mcp-app. En el proceso se reintentaron los lugares ambiguos y los identificadores se copiaron directamente de los resultados de las herramientas. Las respuestas finales fueron redactadas por un modelo y se conservaron unicamente cuando superaban las comprobaciones automaticas del proyecto, un esquema de filtrado que limita la presencia de alucinaciones en las llamadas a herramientas. El prompt utilizado es la plantilla de chat del propio modelo y el prompt de sistema es constante para todas las preguntas, lo que permite precomputar su estado.

## Capacidades

- Generacion de texto orientada a conversacion con llamada a herramientas (tool calling) sobre las diez herramientas del servidor MCP de motis-mcp-app.
- Razonamiento de varios pasos: el modelo encadena busquedas de lugares, consulta de salidas o rutas y composicion de la respuesta final.
- Razonamiento sobre datos de transporte publico: planificacion de trayectos, salidas proximas, detalles de ruta y de trayecto y calculo de alcanzabilidad.
- Soporte multilingue limitado a los idiomas presentes en los datos de ajuste: frances, ingles, aleman, espanol, italiano, neerlandes y portugues.
- Ejecucion cliente en navegador mediante Transformers.js y WebGPU, sin necesidad de servidor de inferencia.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- No se documenta soporte de function calling generico fuera del conjunto de herramientas especifico de motis-mcp-app.

## Casos de uso

- Asistente de transporte publico en navegador: la aplicacion de motis-mcp-app puede ejecutar el modelo directamente en el cliente con Transformers.js y WebGPU, consultando al servidor MCP de Transitous las herramientas de trayectos y salidas para responder preguntas del usuario sin enviar datos a un servicio de inferencia.
- Planificacion de viajes urbanos multi-paso: el modelo combina `search_places` para resolver un origen o destino ambiguo con `plan_journey` y luego `trip_details` o `route_details` para ofrecer una respuesta detallada sobre transbordos y lineas.
- Consulta de salidas en tiempo real: el modelo invoca `departures` tras resolver la parada mediante `search_places` y presenta al usuario las siguientes salidas por linea y destino.
- Exploracion de areas y directorios de datos: con `explore_area` y `data_sources`, el modelo permite que un usuario descubra que zonas y fuentes de transporte cubre una instalacion concreta del servidor MCP.
- Consulta de alquileres y alcanzabilidad en entorno urbano: el modelo usa `rentals` para localizar bicicletas o vehiculos compartidos y `reachability` para responder preguntas del tipo "que puedo alcanzar desde aqui en N minutos".
- Evaluacion y ajuste de asistentes MCP sin GPU servidor: al ser un modelo de 350 millones cuantizado en 4 bits, puede usarse como referencia para afinar, comparar o sustituir modelos mas grandes en pipelines de evaluacion de llamadas a herramientas en navegador.
- Formacion y demostraciones interactivas: el modelo cabe en un navegador moderno y permite publicar demos de agentes de transporte sin infraestructura de servidor, mostrando llamadas a herramientas reales sobre datos abiertos de Transitous.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,3 GB y la variante recomendada es `onnx/model_q4f16.onnx` en 4 bits con bloques de 32; el tamano efectivo de esa variante concreta no esta detallado en la ficha.
- GPU recomendadas: al estar pensado para WebGPU en navegador, funciona con GPUs integradas compatibles con WebGPU y con GPUs de escritorio; no se especifica un hardware de referencia en la informacion disponible.
- Cabe en GPU de consumo: si, por el tamano de 350 millones en 4 bits; el autor no detalla modelos concretos (RTX 4090, GTX, Apple Silicon, etc.).
- Opciones de despliegue: Transformers.js sobre WebGPU (`dtype: "q4f16"`) segun el autor; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI porque el repositorio solo distribuye ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos ajustados para herramientas de transporte ni con otras variantes de LFM2.5-350M.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para las diez herramientas del servidor MCP de motis-mcp-app; fuera de ese conjunto se puede comportar como un modelo base de 350 millones sin garantias de calidad.
- El prompt de sistema y la plantilla de chat son fijos en el proceso de ajuste; cambiar el prompt o el esquema de las herramientas puede degradar la precision de las llamadas.
- Alucinacion: aunque el filtrado de datos descarta respuestas que no pasan las comprobaciones, persiste el riesgo de invocar herramientas con identificadores o parametros incorrectos.
- El modelo base de 350 millones tiene capacidades reducidas de razonamiento y mundo; preguntas abiertas fuera del dominio de transporte pueden responder de forma superficial.
- Idiomas soportados segun los datos de ajuste limitados a siete lenguas europeas; no se garantiza cobertura de otras y los metadatos del repositorio no listan idiomas.
- Licencia LFM Open License v1.0: revisar los terminos antes de uso comercial; el modelo hereda las condiciones de LiquidAI y el autor no modifica la licencia.
- Solo se distribuye en formato ONNX cuantizado en 4 bits; no hay en el repositorio pesos safetensors, GGUF ni variantes de mayor precision.
- Repositorio pequeno (1,3 GB) y con bajo numero de descargas y likes, por lo que la validacion por terceros es escasa.
- El ajuste LoRA modifica los pesos del modelo base al fusionarlos, por lo que no es posible revertir al modelo original desde este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Exportacion ONNX base: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Aplicacion motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Datos de transporte abierto Transitous: https://transitous.org
- Licencia LFM Open License v1.0: https://huggingface.co/litote/LFM2.5-350M-motis-ONNX/blob/main/LICENSE
