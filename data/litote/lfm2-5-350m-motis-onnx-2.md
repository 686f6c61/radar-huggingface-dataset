# Litote/LFM2.5-350M-motis-ONNX

## Resumen

`Litote/LFM2.5-350M-motis-ONNX` es un ajuste fino del modelo `LiquidAI/LFM2.5-350M` (familia LFM2.5 de Liquid AI, 350 millones de parametros) especializado en el uso de herramientas del servidor MCP de `motis-mcp-app`, una aplicacion web de transporte publico que consume datos abiertos de Transitous. El autor, Litote, aplico adaptadores LoRA sobre la exportacion ONNX de `onnx-community/LFM2.5-350M-ONNX` y volvio a cuantizar los pesos modificados en 4 bits con bloques de 32, manteniendo el resto de los pesos de la exportacion original.

El modelo esta pensado para ejecutarse integramente en el navegador mediante Transformers.js sobre WebGPU con `dtype: "q4f16"`, de modo que el cliente web puede invocar a su servidor MCP sin depender de una API remota de inferencia. Las diez herramientas cubiertas son `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`, con las descripciones cortas del perfil de navegador de la aplicacion (`web/eval/lite.ts`).

Su relevancia practica es acotada pero clara: demuestra que un modelo de 350 M cuantizado a 4 bits puede aprender a emitir llamadas a herramientas con identificadores validos y mantener el formato del chat template en produccion, en un dominio cerrado y multilingue. El repositorio ocupa 1,0 GB y registra 148 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5 de Liquid AI), exportado a ONNX |
| Parametros totales | 350 millones (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4F16 (4 bits, bloques de 32) en formato ONNX |
| Idiomas soportados | No disponible en metadatos; datos de entrenamiento en frances, ingles, aleman, espanol, italiano, neerlandes y portugues |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `other`) |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M`, una arquitectura transformer compacta de la familia LFM2.5, y de su exportacion a ONNX (`onnx-community/LFM2.5-350M-ONNX`, archivo `onnx/model_q4f16.onnx`). Sobre esa base se entrenaron adaptadores LoRA para el chat de `motis-mcp-app`; posteriormente los adaptadores se fusionaron en los pesos y estos se volvieron a cuantizar con el mismo esquema que la exportacion original (4 bits, bloques de 32). El resto de las capas conserva los pesos de la exportacion de `onnx-community`.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas a partir de plantillas en siete idiomas (frances, ingles, aleman, espanol, italiano, neerlandes y portugues), ejecutadas contra el servidor MCP real: los lugares ambiguos se reintentan y los identificadores se copian directamente de los resultados. Las respuestas finales las redacta un modelo y se conservan solo si superan las comprobaciones definidas en `web/eval/finetune` de la aplicacion. El prompt emplea el chat template del modelo con un system prompt identico para cada pregunta (`web/src/agent.ts`), lo que permite calcular su estado una sola vez. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a un dominio concreto: transporte publico y planificacion de viajes.
- Tool calling sobre diez herramientas MCP: `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`.
- Emision de llamadas con identificadores extraidos de resultados reales del servidor, segun el diseno del dataset de ajuste.
- Conversacion multilingue limitada a los siete idiomas presentes en los datos de entrenamiento: frances, ingles, aleman, espanol, italiano, neerlandes y portugues.
- Ejecucion en navegador con Transformers.js sobre WebGPU, sin backend de inferencia remoto.
- No se documentan capacidades de vision, audio, razonamiento matematico avanzado ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Planificacion de trayectos en aplicaciones web de transporte publico: el modelo traduce la peticion del usuario en una llamada a `plan_journey` con los identificadores de origen y destino obtenidos de `search_places`, y redacta la respuesta a partir de los resultados del servidor MCP.
- Consulta de salidas en tiempo real: ante preguntas del tipo "que trenes salen de aqui en los proximos 30 minutos", el modelo invoca `departures` con el identificador de parada y presenta la informacion devuelta.
- Exploracion de zonas y lugares: el modelo combina `explore_area` y `search_places` para listar puntos de interes cercanos y resolver nombres ambiguos reintentando la busqueda.
- Consulta de detalle de rutas y viajes: el modelo encadena `route_details` o `trip_details` con llamadas previas para responder sobre paradas intermedias, transbordos o estado de un viaje concreto.
- Analisis de accesibilidad y alcance: `reachability` permite responder que destinos son alcanzables en un tiempo dado desde un punto de origen, con el modelo a cargo de interpretar la pregunta y formatear la respuesta.
- Informacion sobre alquiler de bicicletas o vehiculos y sobre las fuentes de datos: `rentals` y `data_sources` cubren consultas operativas y de trazabilidad de datos abiertos de Transitous.
- Asistente empotrado en el navegador: al ejecutarse con Transformers.js y WebGPU, el modelo puede desplegarse como asistente de la propia aplicacion web sin coste de inferencia en servidor ni envio de conversaciones a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ni MMLU, ni HumanEval, ni GSM8K, ni exactitud en la seleccion de herramientas) y la ficha de Hugging Face solo reporta 148 descargas y 1 like.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 350 millones de parametros en Q4F16 (4 bits por peso), el peso teorico de los pesos ronda los 175 MB, aunque el repositorio completo ocupa 1,0 GB por incluir varias exportaciones y archivos auxiliares.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el caso de uso previsto (Transformers.js en navegador). No se especifican modelos concretos de GPU en la informacion disponible.
- Cabe en GPU de consumo: si, por el tamano del modelo (350 M en 4 bits); el autor no detalla que GPU de consumo concretas ha probado.
- Opciones de despliegue: Transformers.js con ONNX sobre WebGPU (`dtype: "q4f16"`), que es el escenario documentado. Otros servidores de inferencia como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible, y el repositorio solo distribuye pesos ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litote/LFM2.5-350M-motis-ONNX | 350 M | No disponible | Tool calling para MCP de transporte publico, en navegador | LFM Open License v1.0 | Hugging Face (ONNX, Transformers.js) |
| LiquidAI/LFM2.5-350M | 350 M | No disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| onnx-community/LFM2.5-350M-ONNX | 350 M | No disponible | Exportacion ONNX del base para Transformers.js | Licencia del modelo base | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos tres modelos en la informacion proporcionada; la unica diferencia documentada es el ajuste LoRA en las herramientas de `motis-mcp-app` y la recuantizacion posterior de los pesos modificados.

## Limitaciones y advertencias

- El ajuste esta restringido a las diez herramientas descritas y a las descripciones cortas del perfil de navegador de `motis-mcp-app`; fuera de ese conjunto de herramientas o de ese formato de system prompt no hay garantia de comportamiento.
- Los datos de entrenamiento cubren siete idiomas; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en identificadores y nombres de lugares: aunque el dataset se filtro copiando identificadores de los resultados reales del servidor, no se publican metricas de exactitud en la seleccion de herramientas ni de validez de las llamadas.
- Al ser un modelo de 350 M, la calidad en razonamiento abierto y en conversaciones largas fuera del dominio de transporte es limitada.
- La licencia es LFM Open License v1.0, heredada del modelo base; deben revisarse sus terminos antes de un uso comercial.
- El repositorio no indica la longitud de contexto soportada ni los requisitos exactos de memoria en WebGPU.
- Al estar distribuido unicamente en ONNX, no es directamente usable con backends que requieran safetensors o GGUF sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/Litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Exportacion ONNX de referencia: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Aplicacion motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Datos abiertos de transporte: https://transitous.org
- Licencia (LICENSE en el repositorio del modelo): https://huggingface.co/Litote/LFM2.5-350M-motis-ONNX/blob/main/LICENSE
