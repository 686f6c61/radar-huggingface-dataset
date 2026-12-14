# litote/LFM2.5-350M-motis-ONNX

## Resumen

motis-lfm350m-tools6 es un ajuste fino (fine-tuning) del modelo LiquidAI/LFM2.5-350M, un transformer de 350 millones de parametros desarrollado originalmente por Liquid AI. El autor del ajuste es el usuario de Hugging Face litote, responsable tambien de la aplicacion motis-mcp-app, un cliente de transporte publico que consulta un servidor MCP con datos abiertos de Transitous. El modelo resuelve un problema muy concreto: convertir lenguaje natural en llamadas a herramientas (tool calling) para esa aplicacion, de modo que pueda ejecutarse directamente en el navegador mediante Transformers.js sobre WebGPU.

La relevancia de esta ficha es doble. Por un lado, ilustra el patron de modelos pequenos y especializados que se despliegan en el cliente (on-device), sin depender de una API remota. Por otro, documenta un flujo de trabajo reproducible: se parte de un export ONNX ya cuantizado, se aplican adaptadores LoRA entrenados sobre plantillas multilingues y se vuelven a cuantizar los pesos resultantes. El resultado es un paquete de 0,8 GB en formato ONNX con cuantizacion de 4 bits, pensado para inferencia en el navegador.

El modelo conserva la licencia LFM Open License v1.0 del modelo base y no publica datos propios de benchmarks ni de idiomas soportados mas alla de los siete idiomas usados en el entrenamiento (frances, ingles, aleman, espanol, italiano, neerlandes y portugues).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM2.5, modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 350 millones (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q4f16 (4 bits, bloques de 32); pesos de las capas modificadas recuantizados igual; resto del export original |
| Idiomas soportados | Entrenado con plantillas en frances, ingles, aleman, espanol, italiano, neerlandes y portugues; lista oficial de idiomas no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (onnx/model_q4f16.onnx), libreria transformers.js |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 350 millones de parametros de la familia LFM2.5 de Liquid AI. Sobre el se aplicaron adaptadores LoRA orientados al chat de motis-mcp-app. El punto de partida fue el export ONNX de onnx-community (onnx/model_q4f16.onnx); tras fusionar los adaptadores, los pesos de las capas afectadas se volvieron a cuantizar con el mismo esquema (4 bits, bloques de 32), mientras que el resto de pesos se mantuvieron tal cual del export original.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas a partir de plantillas en siete idiomas, ejecutadas contra el servidor MCP real: los lugares ambiguos se reintentan y los identificadores se copian de los resultados reales. Las respuestas finales las redacta un modelo y se conservan solo si pasan las comprobaciones del pipeline (carpeta web/eval/finetune de la aplicacion). Las herramientas cubiertas son diez: plan_journey, departures, search_places, explore_area, route_details, trip_details, reachability, rentals, data_sources y server_info, con las descripciones cortas del perfil de navegador de la aplicacion (web/eval/lite.ts). El prompt usa la plantilla de chat del modelo y un system prompt identico para cada pregunta (web/src/agent.ts), lo que permite calcular su estado una sola vez y reutilizarlo.

## Capacidades

- Generacion de texto conversacional en el contexto de un asistente de transporte publico.
- Tool calling / function calling restringido al conjunto de diez herramientas de motis-mcp-app.
- Razonamiento de varios pasos dentro del flujo del agente (seleccion de herramienta, extraccion de parametros, uso de resultados).
- Capacidades multilingues limitadas a los siete idiomas de las plantillas de entrenamiento: frances, ingles, aleman, espanol, italiano, neerlandes y portugues.
- Inferencia en navegador con Transformers.js sobre WebGPU, con cuantizacion q4f16.
- No se documentan capacidades de vision, audio, modo thinking ni matematicas avanzadas.

## Casos de uso

- Asistente de transporte publico en el navegador: el modelo interpreta la pregunta del usuario y emite la llamada a plan_journey o departures con los parametros correctos, sin salir del cliente web.
- Busqueda de lugares y areas: traduce consultas como "que hay cerca de aqui" en llamadas a search_places o explore_area, copiando identificadores de los resultados reales del servidor.
- Consulta de detalles de rutas y viajes: usa route_details y trip_details para recuperar informacion concreta de un trayecto ya seleccionado.
- Calculo de accesibilidad: invoca reachability para responder preguntas sobre que se puede alcanzar en un tiempo dado desde un punto.
- Informacion sobre alquiler de bicicletas o vehiculos: emplea rentals cuando la pregunta lo requiere.
- Transparencia de fuentes: responde con data_sources y server_info cuando el usuario pregunta por el origen de los datos o el estado del servidor.
- Demo educativa de tool calling on-device: sirve como ejemplo reproducible de fine-tuning LoRA sobre un export ONNX cuantizado y despliegue en WebGPU.
- Prototipado rapido de agentes MCP: el patron de entrenamiento con plantillas ejecutadas contra el servidor real es reutilizable para otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es de latencia: la primera llamada a herramienta tarda aproximadamente 0,3 s en un Apple M4 con el prefijo del prompt en cache. La evaluacion cubre alrededor de 25 de los 30 escenarios de la aplicacion (carpeta web/eval), sin cifras agregadas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ONNX q4f16 ocupa 0,8 GB en disco; en memoria, un modelo de 350 millones en 4 bits ronda los 0,2-0,3 GB de pesos mas overhead de activaciones y KV cache (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; el autor cita un Apple M4 como referencia.
- Cabe en GPU de consumo: si, en la practica totalidad de GPU modernas e incluso en navegadores de portatiles, dado el tamano del modelo.
- Opciones de despliegue: Transformers.js sobre WebGPU (dtype q4f16); otros runners ONNX no estan documentados en la informacion disponible.
- Latencia y throughput: primera llamada a herramienta en torno a 0,3 s en Apple M4 con prefijo en cache; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| motis-lfm350m-tools6 (este) | 350 M | no disponible | ONNX q4f16 | LFM Open License v1.0 | Tool calling de transporte publico en navegador |
| LiquidAI/LFM2.5-350M | 350 M | no disponible | safetensors / ONNX (via onnx-community) | LFM Open License v1.0 | Modelo base generalista |
| onnx-community/LFM2.5-350M-ONNX | 350 M | no disponible | ONNX | LFM Open License v1.0 | Export ONNX del base, sin ajuste |
| Otros modelos pequenos para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en las diez herramientas de motis-mcp-app; fuera de ese conjunto su utilidad es limitada y puede emitir llamadas invalidas.
- Riesgo de alucinacion en identificadores y parametros: el entrenamiento copia ids de resultados reales, pero en produccion conviene validar toda llamada contra el servidor.
- Idiomas: solo se entrenaron plantillas en siete idiomas; el resto no esta cubierto y la lista oficial de idiomas del modelo base no esta disponible.
- Longitud de contexto no documentada; el diseno asume un system prompt fijo y cacheado, lo que condiciona el uso con prompts largos o variables.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de un uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- El ajuste se hizo sobre un export ya cuantizado y los pesos modificados se recuantizaron; puede haber una perdida adicional de precision frente al modelo base en tareas ajenas al tool calling.
- No se publican benchmarks ni evaluacion cuantitativa agregada, solo la cobertura de escenarios y la latencia en un dispositivo concreto.
- El autor no ofrece garantias de mantenimiento ni de compatibilidad con versiones futuras de Transformers.js o WebGPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Export ONNX de referencia: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Repositorio de la aplicacion: https://github.com/Litote/motis-mcp-app
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Datos abiertos de transporte: https://transitous.org
- Licencia LFM Open License v1.0: https://huggingface.co/litote/LFM2.5-350M-motis-ONNX/blob/main/LICENSE
