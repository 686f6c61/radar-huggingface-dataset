# cetusian/octorig-2b

## Resumen

octorig-2b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el autor independiente cetusian dentro de su familia "action fleet", una coleccion de modelos pequenos orientados a tareas concretas y despliegue en dispositivo. El modelo resuelve un problema especifico: responder preguntas en lenguaje natural sobre una base de datos SQLite (el dataset Chinook, una tienda de musica) conduciendo un servidor MCP real mediante llamadas a herramientas, sin ver el esquema por adelantado.

La relevancia de esta ficha es doble. Por un lado, demuestra que el RL con GRPO puede ensenar a un modelo de 2B a pasar de explorar sin rumbo a comprometerse con una respuesta correcta: la precision en 184 preguntas reservadas sube del 48,4 % al 81,5 % en solo 30 pasos de entrenamiento sobre una unica GPU L40S en 55 minutos. Por otro, todo el kit (configuraciones, entorno, recompensa y guia) es abierto, lo que lo convierte en una plantilla reproducible para aplicar RL a agentes pequenos sobre datos propios.

Arquitectura y tamano: el adaptador se monta sobre Qwen3.5-2B, un transformer hibrido de 24 capas con ritmo 3:1 (18 capas gated DeltaNet de memoria rapida y 6 capas de atencion completa), anchura 2048 y aproximadamente 2 mil millones de parametros. El adaptador LoRA usa rango 16 y se distribuye en formato safetensors via PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (18 capas gated DeltaNet + 6 capas de atencion completa, ritmo 3:1), base Qwen3.5-2B; adaptador LoRA r16 |
| Parametros totales | ~2B (modelo base Qwen3.5-2B); adaptador LoRA r16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (turnos de hasta 512 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-2B, un modelo hibrido que combina capas gated DeltaNet (mecanismo de memoria lineal recurrente) con capas de atencion completa en proporcion 3:1. El entrenamiento emplea GRPO con LoRA de rango 16, learning rate 5e-5 con decaimiento coseno hasta una decima parte, 16 preguntas por paso con 8 rollouts cada una y hasta 8 turnos de 512 tokens por episodio. Se ejecutaron 30 pasos en una sola GPU L40S en 55 minutos con el motor surogate (grpo-colocate, que comparte la tarjeta entre entrenador e inferencia).

Los datos de entrenamiento son el dataset Chinook (licencia MIT) servido a traves de mcp-server-sqlite con herramientas de solo lectura: `list_tables`, `describe_table` y `read_query`. La recompensa es binaria: 1 si la respuesta es correcta con cualquier formulacion, 0 en caso contrario, con validacion estricta de numeros al centimo y nombres como palabra completa. El autor documenta tres correcciones de diseno relevantes: puntuar la habilidad y no el formato de las etiquetas de respuesta, penalizar las listas de conjeturas para evitar que el modelo aprenda a cubrirse, y usar decaimiento coseno porque un learning rate constante de 1e-4 provocaba que el modelo hiciera cada vez mas llamadas a herramientas hasta agotar los turnos.

## Capacidades

- Generacion de texto y respuesta a preguntas en lenguaje natural sobre una base de datos relacional.
- Uso de herramientas (tool calling) sobre servidores MCP: listar tablas, describir columnas, ejecutar consultas SQL de lectura y componer la respuesta final.
- Razonamiento multi-paso en bucle de agente: encadena varias llamadas a herramientas hasta obtener el dato necesario.
- Planificacion de consultas SQL a partir de preguntas en lenguaje natural sin conocer el esquema de antemano.
- Aritmetica basica sobre resultados de consultas (redondeos, conversiones de unidades, conteos).
- Capacidad de "mostrar el trabajo": cada respuesta proviene de llamadas registrables y reproducibles, no de memoria parametrica.
- Modo thinking desactivable (`enable_thinking=False`) recomendado por el autor para este caso de uso.
- Multilingue: limitado al ingles segun la model card.

## Casos de uso

- Consulta en lenguaje natural sobre bases de datos propias: se apunta el modelo a un servidor MCP sobre SQLite, PostgreSQL o una API interna y se reentrena con preguntas del dominio; el kit esta disenado explicitamente para ese intercambio.
- Asistente de analitica auditable: cada respuesta se genera a partir de llamadas a herramientas que se pueden registrar y reproducir, lo que permite trazar de donde sale cada cifra en un entorno de negocio.
- Plantilla de RL para agentes: sirve como referencia limpia para ver como GRPO ensena a un modelo pequeno a dejar de explorar y comprometerse con una respuesta; util en docencia e investigacion.
- Automatizacion de informes sobre tiendas o catalogos: preguntas del tipo "cuantos discos hay de este artista" o "duracion total de este album" resueltas contra la base de datos operativa.
- Evaluacion de pipelines MCP: banco de pruebas para medir la fiabilidad de un servidor MCP concreto frente a preguntas held-out.
- Despliegue en dispositivo: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en hardware modesto con el motor surogate o con PEFT/Transformers en bfloat16.
- Prototipado rapido de asistentes de datos: el ciclo completo (entrenamiento, evaluacion y servicio) cabe en una sola GPU, lo que abarata la iteracion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluacion sobre 184 preguntas reservadas del dataset Chinook via mcp-server-sqlite, decodificacion greedy y mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

| Modelo / paso | Respuesta correcta | Sin respuesta |
|---|---|---|
| Qwen3.5-2B base | 48,4 % | 0,0 % |
| octorig-2b paso 10 | 69,0 % | 0,0 % |
| octorig-2b paso 20 | 78,8 % | 1,1 % |
| octorig-2b paso 30 (publicado) | 81,5 % | 0,5 % |
| octorig-2b paso 40 | 77,7 % | 4,9 % |

Comprobacion externa (servido fuera del entorno de entrenamiento, mismas 184 preguntas): base 52,7 % frente a adaptador 89,1 %; 67 respuestas corregidas y 0 rotas; 4,7 llamadas a herramientas por pregunta frente a 5,8; 14 preguntas agotaron turnos frente a 68.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 2B en bfloat16 se situa en torno a 4-5 GB de pesos mas overhead de inferencia, y algo mas si se ejecuta en el mismo dispositivo el entrenamiento GRPO con rollouts.
- GPU recomendadas: el autor entreno en una NVIDIA L40S (48 GB). Para inferencia basta una GPU consumer moderna (RTX 3060 12 GB o superior); para reentrenar con GRPO conviene una GPU de 24 GB o mas.
- Cabe en GPU consumer: si, para inferencia; el entrenamiento documentado uso una L40S.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre Qwen3.5-2B en bfloat16), o `surogate serve Qwen/Qwen3.5-2B --enable-auto-tool-choice` con el adaptador cargado en tiempo de ejecucion. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas por el autor para este adaptador.
- Latencia y throughput: no disponibles. El autor reporta 4,7 llamadas a herramientas por pregunta en la comprobacion externa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento | Licencia |
|---|---|---|---|---|---|
| octorig-2b | ~2B (LoRA r16) | no disponible | Agente sobre MCP / QA de BD | 81,5 % (held-out, autor) | Apache 2.0 |
| mantix-0.8b (misma familia) | ~0,8B | no disponible | Peticiones de telefono a llamadas de funcion | 74,2 % → 85,3 % | no disponible en la informacion |
| spinnex-0.8b (misma familia) | ~0,8B | no disponible | Documentos a JSON | 67,6 % → 87,8 % | no disponible en la informacion |
| Qwen3.5-2B (base) | ~2B | no disponible | Generacion de texto general | 48,4 % en la tarea de octorig | no disponible en la informacion |

No se dispone de comparaciones con modelos de proposito general de otros autores sobre esta misma tarea (QA sobre MCP/Chinook) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una sola base de datos (Chinook) y 15 tipos de pregunta; un esquema nuevo requiere reentrenamiento o ajuste.
- Los nombres deben coincidir exactamente con como estan almacenados; una ortografia distinta se considera incorrecta.
- Entrenamiento con una sola semilla y una sola ejecucion; el autor advierte de una variabilidad de varios puntos porcentuales.
- Solo ingles segun la model card.
- Riesgo de alucinacion mitigado por el diseno (respuestas basadas en herramientas), pero no eliminado; el autor documenta que una version previa puntuaba mal el formato y daba falsos ceros.
- El benchmark es declarado por el autor y no ha sido verificado de forma independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-2B antes de desplegar en produccion.
- El adaptador no incluye pesos base: hay que descargar Qwen3.5-2B por separado.
- Contexto de entrenamiento limitado a turnos de 512 tokens; conversaciones muy largas pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/octorig-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor surogate: https://github.com/invergent-ai/surogate
- Documentacion del kit MCP de surogate: https://docs.surogate.ai/engine/examples/kits/mcp/
- Dataset Chinook: https://github.com/lerocha/chinook-database
- Servidor MCP SQLite de referencia: https://pypi.org/project/mcp-server-sqlite/
- Protocolo MCP: https://modelcontextprotocol.io
- Modelos de la familia action fleet: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b
