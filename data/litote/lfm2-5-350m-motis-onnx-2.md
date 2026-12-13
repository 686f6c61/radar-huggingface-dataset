# Litote/LFM2.5-350M-motis-ONNX

## Resumen

LFM2.5-350M-motis-ONNX es un ajuste fino del modelo base LiquidAI/LFM2.5-350M, publicado por el usuario Litote. El modelo está especializado en el uso de herramientas (tool calling) para la aplicación motis-mcp-app, un cliente de transporte público que consulta un servidor MCP con datos abiertos de Transitous. El ajuste se realizó mediante adaptadores LoRA fusionados en los pesos y re-cuantizados a 4 bits, con el objetivo de ejecutarse en el navegador a través de Transformers.js sobre WebGPU.

La relevancia de este modelo radica en su enfoque práctico: demuestra cómo un modelo pequeño (350M parámetros) puede especializarse en un conjunto cerrado de herramientas y ejecutarse localmente en el navegador con latencia baja. El autor reporta que la primera llamada a herramienta se produce en aproximadamente 0,3 segundos en un Apple M4 con la caché de prefijo activada. El modelo se distribuye en formato ONNX cuantizado (q4f16) y está pensado para el ecosistema de Transformers.js.

El modelo conserva la licencia LFM Open License v1.0 del modelo original y no se han publicado datos detallados sobre la longitud de contexto, los idiomas soportados ni los resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5, segun modelo base) |
| Parametros totales | 350M (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (4 bits, bloques de 32) en formato ONNX |
| Idiomas soportados | no disponible (datos de entrenamiento en frances, ingles, aleman, espanol, italiano, neerlandes y portugues) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | ONNX (model_q4f16.onnx) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ha ajustado mediante adaptadores LoRA sobre el chat de la aplicación motis-mcp-app. Los adaptadores se fusionaron en los pesos y se re-cuantizaron a 4 bits con bloques de 32, partiendo del export ONNX de onnx-community/LFM2.5-350M-ONNX (concretamente el archivo model_q4f16.onnx). El resto de pesos no modificados provienen del export original.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas a partir de plantillas en frances, ingles, aleman, espanol, italiano, neerlandes y portugues, ejecutadas contra el servidor MCP real (con reintentos en lugares ambiguos y copia de identificadores desde los resultados). Las respuestas finales fueron escritas por un modelo y se conservaron solo cuando pasaron las comprobaciones de la aplicación. El conjunto de herramientas cubre diez funciones: plan_journey, departures, search_places, explore_area, route_details, trip_details, reachability, rentals, data_sources y server_info. El prompt del sistema es idéntico para cada pregunta, lo que permite calcular su estado una sola vez y cachear el prefijo.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) para las diez funciones del servidor MCP de motis-mcp-app.
- Generacion de respuestas conversacionales finales a partir de los resultados de las herramientas.
- Razonamiento multi-paso limitado al flujo de consulta de transporte (planificacion de trayectos, salidas, busqueda de lugares, detalles de rutas y viajes, accesibilidad, alquileres, fuentes de datos e informacion del servidor).
- Capacidad multilingue en el ambito de entrenamiento: frances, ingles, aleman, espanol, italiano, neerlandes y portugues.
- Ejecucion en navegador mediante Transformers.js sobre WebGPU con cuantizacion q4f16.
- Cache de prefijo del prompt del sistema para reducir la latencia de la primera llamada.

## Casos de uso

- Asistente de transporte publico en el navegador: el modelo gestiona la conversacion y emite llamadas a las herramientas del servidor MCP para planificar trayectos y consultar salidas, ejecutandose localmente sin enviar datos a un servidor externo.
- Planificacion de viajes multi-paso: el modelo encadena busquedas de lugares, planificacion de trayectos y consulta de detalles de ruta para responder a preguntas complejas del usuario.
- Consulta de salidas y llegadas en tiempo real: mediante la herramienta departures, el modelo puede responder a preguntas sobre proximos transportes en una parada concreta.
- Exploracion de areas y accesibilidad: las herramientas explore_area y reachability permiten responder a preguntas sobre que zonas son accesibles o que lugares de interes hay en un radio determinado.
- Integracion en aplicaciones web de terceros: al estar en formato ONNX y ser compatible con Transformers.js, puede integrarse en cualquier aplicacion web que necesite un asistente de transporte sin backend propio.
- Prototipado de agentes con tool calling en el borde (edge): sirve como ejemplo de ajuste fino de un modelo pequeno para un conjunto cerrado de herramientas, replicable en otros dominios con requisitos similares de latencia y privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta que la primera llamada a herramienta se produce en aproximadamente 0,3 segundos en un Apple M4 con la cache de prefijo activada, y que se evaluaron aproximadamente 25 de los 30 escenarios de la aplicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 350M parametros en cuantizacion de 4 bits, el peso de los pesos es de aproximadamente 0,2 GB; el repositorio completo ocupa 0,8 GB.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en WebGPU en el navegador, por lo que cualquier GPU compatible con WebGPU puede utilizarse.
- Cabe en GPU de consumo: si, al ser un modelo de 350M en 4 bits, cabe en practicamente cualquier GPU de consumo e incluso en hardware integrado compatible con WebGPU.
- Opciones de despliegue: Transformers.js sobre WebGPU (dtype q4f16); tambien podria desplegarse con otros runtimes compatibles con ONNX, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: primera llamada a herramienta en aproximadamente 0,3 s en un Apple M4 con cache de prefijo; no se dispone de mas datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-350M-motis-ONNX | 350M | no disponible | ONNX q4f16 | LFM Open License v1.0 | Tool calling para transporte publico en navegador |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | safetensors / ONNX | LFM Open License v1.0 | Modelo generalista sin ajuste |
| onnx-community/LFM2.5-350M-ONNX | 350M | no disponible | ONNX | LFM Open License v1.0 | Export ONNX del modelo base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las diez herramientas de motis-mcp-app; su uso fuera de ese dominio probablemente produzca resultados pobres o llamadas a herramientas incorrectas.
- No se han publicado datos sobre sesgos conocidos ni sobre el riesgo de alucinacion en la informacion disponible.
- La longitud de contexto no esta documentada; el modelo esta pensado para el prompt del sistema fijo de la aplicacion, lo que limita su uso en conversaciones genericas.
- Los idiomas soportados no estan documentados formalmente; el entrenamiento cubre siete idiomas, pero no se garantiza un rendimiento uniforme en todos ellos.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de utilizarlo en produccion.
- El modelo se distribuye unicamente en formato ONNX cuantizado a 4 bits; no se ofrecen pesos en otros formatos ni en precision completa en este repositorio.
- Al estar pensado para ejecutarse en el navegador, el rendimiento depende de la compatibilidad y el rendimiento de WebGPU del dispositivo del usuario.

## Enlaces

- [Hugging Face: Litote/LFM2.5-350M-motis-ONNX](https://huggingface.co/Litote/LFM2.5-350M-motis-ONNX)
- [Modelo base: LiquidAI/LFM2.5-350M](https://huggingface.co/LiquidAI/LFM2.5-350M)
- [Export ONNX: onnx-community/LFM2.5-350M-ONNX](https://huggingface.co/onnx-community/LFM2.5-350M-ONNX)
- [Repositorio motis-mcp-app](https://github.com/Litote/motis-mcp-app)
- [Transformers.js](https://huggingface.co/docs/transformers.js)
- [Transitous](https://transitous.org)
- [Licencia LFM Open License v1.0](https://huggingface.co/Litote/LFM2.5-350M-motis-ONNX/blob/main/LICENSE)
