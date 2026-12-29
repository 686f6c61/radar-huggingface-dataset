# litote/LFM2.5-350M-motis-ONNX

## Resumen
LFM2.5-350M-motis-ONNX es una adaptación del modelo LFM2.5-350M de LiquidAI, afinada mediante adaptadores LoRA por el usuario Litote para conversar con las herramientas MCP de la aplicación motis-mcp-app, orientada a transporte público mundial a partir de datos abiertos de Transitous. El modelo se distribuye en formato ONNX y está pensado para ejecutarse en el navegador con Transformers.js y WebGPU (cuantización q4f16), de modo que la inferencia ocurra en el cliente sin servidor de modelos dedicado.

El problema que resuelve es el enrutado de preguntas en lenguaje natural hacia las funciones de la aplicación: el modelo debe decidir cuándo llamar a herramientas como `plan_journey`, `departures`, `search_places` o `route_details` y con qué argumentos. Con solo 350 millones de parámetros y un contexto limitado, es un caso paradigmático de modelo pequeño especializado en tool calling, útil para demostrar agentes ligeros y despliegue en el borde (browser/edge).

Su relevancia ahora reside en el patrón de publicación: reutiliza un export ya existente (onnx-community/LFM2.5-350M-ONNX), aplica LoRA, requantiza y ofrece el artefacto listo para WebGPU, con la misma licencia LFM Open License v1.0 que el modelo base y datos de entrenamiento generados a partir de plantillas multilingües ejecutadas contra un servidor MCP real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, modelo base LiquidAI/LFM2.5-350M); pesos exportados en ONNX |
| Parametros totales | 350M (según nombre y modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (4 bits, bloques de 32, según model card); export base en onnx-community |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento se generaron en francés, inglés, alemán, español, italiano, neerlandés y portugués |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | ONNX (transformers.js); subconjunto cuantizado q4f16 |
| Librería | transformers.js |
| Tamaño del repo | 1.0 GB |
| Pipeline | text-generation (tool calling) |

## Arquitectura y entrenamiento
El artefacto parte de onnx-community/LFM2.5-350M-ONNX, en concreto de `onnx/model_q4f16.onnx`. Sobre el modelo base se aprendieron adaptadores LoRA para el chat de motis-mcp-app: las capas afectadas se fusionaron y sus pesos se requantizaron en los mismos términos (4 bits, bloques de 32), mientras que el resto conserva los pesos del export original. El prompt utiliza la plantilla de chat del modelo y un system prompt idéntico para todas las preguntas (`web/src/agent.ts`), lo que permite precalcular el estado del prompt.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas desde plantillas en siete idiomas, ejecutadas contra el servidor MCP real (con reintentos ante lugares ambiguos e identificadores copiados de los resultados), y respuestas finales redactadas por un modelo que se conservan solo si pasan las comprobaciones (`web/eval/finetune`). Las herramientas cubiertas son `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`. No se indica en la información disponible si hubo RLHF, DPO o SFT adicional más allá de este proceso de filtrado por comprobaciones.

## Capacidades
- Generación de texto con plantilla de chat propia del modelo.
- Tool calling / function calling restringido al conjunto de diez funciones definidas por motis-mcp-app.
- Selección de herramientas guiada por descripciones breves del perfil de navegador de la aplicación.
- Manejo de planes de viaje, salidas, búsqueda de lugares, exploración de áreas, detalle de rutas y trayectos, alcanzabilidad, vehículos de alquiler y metadatos del servidor MCP.
- Capacidad multilingüe orientada a las plantillas de entrenamiento (ES, EN, DE, FR, IT, NL, PT), sin garantías explícitas de calidad fuera de ese ámbito.
- Ejecución en navegador con WebGPU vía Transformers.js.
- No se documentan capacidades de razonamiento explícito (thinking mode), visión, audio ni matemáticas.

## Casos de uso
- Asistente de transporte público en el navegador: el usuario pregunta "cómo llego de X a Y" y el modelo llama a `plan_journey` con los parámetros correctos, devolviendo el itinerario sin que exista servidor de modelos.
- Planificación interurbana sin backend propio: al ejecutarse en WebGPU del cliente y usar datos abiertos de Transitous, permite integrar el asistente en webs estáticas o aplicaciones PWA.
- Sustitución de formularios por lenguaje natural: `search_places` y `departures` se invocan con entidades extraídas del texto, reduciendo la fricción de interfaces tradicionales.
- Exploración de áreas y puntos de interés: `explore_area` y `route_details` se encadenan para responder "qué hay alrededor y cómo llegar".
- Automatización de consultas repetitivas (llegadas, retrasos, últimas salidas) mediante un agente que gestiona varios turnos de tool calling.
- Integración en demos de agentes MCP: el modelo sirve como base pequeña para evaluar el flujo prompt → tool call → tool result → respuesta en aplicaciones MCP reales.
- Evaluación comparativa de cuantización q4f16 en WebGPU: útil para medir latencia y calidad de tool calling en hardware consumer.
- Educación y divulgación: ejemplo reproducible de fine-tuning LoRA + requantización + export ONNX con datos generados y filtrado automático.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo activo es `onnx/model_q4f16.onnx` dentro de un repo de 1.0 GB; el uso real en memoria depende del runtime y del tamaño de contexto (no disponible).
- GPU recomendadas: WebGPU en navegadores modernos (Chrome, Edge, Safari con soporte WebGPU); también puede ejecutarse con Transformers.js en Node con ONNX Runtime Web.
- Consumo en GPU: al ser 350M en q4f16 debe caber en GPUs consumer recientes con WebGPU habilitado; no hay cifras publicadas.
- Opciones de despliegue: transformadores.js con ONNX Runtime Web / WebGPU; el export base de onnx-community/LFM2.5-350M-ONNX permite otros formatos ONNX según lo documentado en ese repositorio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM2.5-350M-motis-ONNX (este) | 350M | no disponible | LFM Open License v1.0 | Especializado en 10 herramientas de motis-mcp-app, ONNX q4f16, transformers.js |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | LFM Open License v1.0 | Modelo generalista; no trae el afine a MCP de transporte |
| onnx-community/LFM2.5-350M-ONNX | 350M | no disponible | LFM Open License v1.0 | Export ONNX del base, sin adaptadores LoRA |
| Otros modelos pequeños 300-500M (no disponible en esta búsqueda) | - | - | - | Comparación detallada no disponible |

No hay datos de benchmarks para establecer comparaciones de rendimiento; la única diferencia documentada entre este modelo y el base es el afine LoRA + requantización para las herramientas MCP y la plantilla de chat/sistema predefinidas.

## Limitaciones y advertencias
- Especialización acotada: el modelo solo está entrenado para las diez herramientas de motis-mcp-app; fuera de ese conjunto es probable que alucine nombres de función o argumentos.
- Riesgo de alucinación de identificadores: aunque el entrenamiento copia los IDs de los resultados del servidor, en producción conviene validar los argumentos antes de ejecutar herramientas.
- Idiomas: no se declaran idiomas oficiales; la cobertura se limita a los siete usados en las plantillas. Puede degradarse fuera de ellos.
- Licencia LFM Open License v1.0: es una licencia "other" con términos propios (uso comercial sujeto a las condiciones de la licencia); hay que revisar `LICENSE` antes de redistribuir o usar en producción.
- Contexto: no está documentado en esta ficha; conviene consultar la model card del base.
- Datos de evaluación: no se publican métricas de tool calling, por lo que la fiabilidad debe medirse localmente antes de producción.
- El modelo se ha requantizado sobre un export q4f16; puede haber pérdida de calidad respecto al base en esp., en razonamiento general fuera del dominio.
- Modelo de un solo autor (Litote) con 148 descargas y 1 like en el momento de la ficha: soporte comunitario limitado.
- No se garantiza que la plantilla de chat y el system prompt fijo encajen en otros clientes MCP; son parte del contrato de la aplicación.

## Enlaces
- Repositorio modelo: https://huggingface.co/litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Export ONNX base: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Aplicación: https://github.com/Litote/motis-mcp-app
- Datos abiertos de transporte: https://transitous.org
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Referencia de la licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio del modelo.
