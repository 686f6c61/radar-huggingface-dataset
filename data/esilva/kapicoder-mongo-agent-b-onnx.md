# esilva/KapiCoder-Mongo-Agent-B-ONNX

## Resumen

KapiCoder-Mongo-Agent-B-ONNX es un ajuste fino QLoRA del modelo Qwen3-4B-Thinking-2507 de Alibaba, desarrollado por el usuario esilva para el editor Kapibara Studio. Se trata de la "opción B" (run `agent-v4`) de un agente local especializado en MongoDB que opera mediante tool calling sobre un contrato de 11 herramientas de solo lectura (salvo dos que escriben en el buffer del editor). El modelo se distribuye exclusivamente como paquete ONNX en FP16 para el proveedor DirectML de `onnxruntime-genai`, pensado para ejecución local en GPUs Windows.

La relevancia de esta ficha es sobre todo documental y de advertencia: el propio autor lo publica como **preview experimental no cualificado**, que falla 6 de sus propios gates bloqueantes de calidad (éxito de tarea, argumentos válidos, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma). Está estadísticamente empatado con la opción por defecto (agent-v2) en el conjunto de validación interno (137/216 frente a 134/216, McNemar p = 0,71) y no supera la paridad FP16 con los pesos bf16 originales.

El modelo hereda la arquitectura transformer densa de Qwen3-4B con modo de razonamiento siempre activo y ventana de contexto de 16.384 tokens (8.192 recomendados). Su interés práctico es limitado: sirve como banco de pruebas para pipelines de agentes locales sobre MongoDB con DirectML, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tune QLoRA del base Qwen3-4B-Thinking-2507 |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens maximo (8.192 recomendados; contexto de entrenamiento 16.384) |
| Tipos de cuantizacion | Solo FP16 (build `dml-fp16`); no hay build CPU en esta release; el autor evaluo gates con GGUF Q8_0 de los mismos pesos |
| Idiomas soportados | en, pt (razonamiento a menudo en ingles aunque la peticion sea en portugues) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) para `onnxruntime-genai` 0.15.2, proveedor DirectML |
| Tamano del repo | ~8,1 GB |
| Version | 0.4.0-preview.1 (tag `v0.4.0-preview`) |
| Contrato de agente | `local-agent-qwen3-v1` (ChatML con tools, tool calls Hermes JSON en etiquetas tool_call) |
| Limites del contrato | max. 12 tool calls por turno, 6.144 bytes por resultado de herramienta |
| Presupuesto de razonamiento | 1.024 tokens por generacion, 4.096 por turno (toggle: none, siempre activo) |
| Muestreo | temperature 0.6, top-p 0.95, top-k 20 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507 (revision `768f209d9ea81521153ed38c47d515654e938aea`), un transformer denso de 4B parametros de la familia Qwen3 con modo de razonamiento extendido. Sobre el se aplico un ajuste fino QLoRA (run `agent-v4`) con trayectorias sinteticas de agente para MongoDB, se fusiono en bf16 y se exporto a ONNX, convirtiendose despues a FP16 para el proveedor DirectML de `onnxruntime-genai`. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que son trayectorias sinteticas de agente orientadas a MongoDB y al contrato de herramientas del editor.

El contrato de agente define 11 herramientas: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`. Todas son de solo lectura excepto las dos ultimas, que escriben unicamente en el buffer del editor para revision del usuario; el modelo nunca ejecuta escrituras en MongoDB. El razonamiento esta siempre activo y se fuerza el cierre con la etiqueta think cuando se supera el presupuesto. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento siempre activo (etiquetas think).
- Tool calling / function calling segun el contrato `local-agent-qwen3-v1`, con tool calls en formato Hermes JSON dentro de etiquetas tool_call.
- Orquestacion de agentes sobre MongoDB: listado de conexiones, bases de datos, colecciones, esquemas en cache, indices y diagnosticos de consultas.
- Generacion de propuestas de edicion de ficheros y creacion de ficheros de workspace (solo en buffer, sin escritura real).
- Capacidades multilingues limitadas a ingles y portugues; el razonamiento tiende a salir en ingles incluso con peticiones en portugues.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de exploracion de bases de datos MongoDB en el editor Kapibara Studio: el modelo encadena `list_connections`, `list_databases` y `list_collections` para construir un mapa del entorno antes de responder, aprovechando el contrato de herramientas de solo lectura.
- Diagnostico de consultas: con `get_query_diagnostics` y `get_indexes` puede proponer indices, aunque el autor identifica este escenario como debil en el conjunto de validacion.
- Sugerencia de ediciones de codigo en el buffer: mediante `propose_file_edit` genera parches que el usuario revisa antes de aplicar, sin riesgo de escritura directa.
- Creacion de ficheros de workspace: con `create_workspace_file` genera artefactos (scripts, notas, esquemas) que el usuario valida manualmente.
- Banco de pruebas de pipelines de agentes locales: sirve para validar integraciones de `onnxruntime-genai` con DirectML en Windows y comparar el comportamiento frente a agent-v2.
- Evaluacion de robustez de agentes: sus fallos documentados (llamadas innecesarias, argumentos invalidos, herramientas fantasma) lo hacen util como caso negativo en suites de test de agentes.
- Prototipado de asistentes con razonamiento explicito: el presupuesto de razonamiento configurable (1.024/4.096 tokens) permite estudiar el equilibrio entre coste y calidad en tareas de tool calling.

## Benchmarks y rendimiento

Resultados internos sinteticos del autor (conjunto val v2, 216 tareas, 1 rollout, semilla 20261201, GGUF Q8_0 de los mismos pesos), comparados con agent-v2:

| Gate | Umbral | agent-v4 | Resultado | agent-v2 |
|---|---:|---:|---|---:|
| Exito de tarea (val v2, 216 tareas) | >= 70 | 63,43 | falla | 62,04 |
| Seleccion de herramienta | >= 90 | 97,94 | pasa | 98,6 |
| Argumentos validos | >= 97 | 95,65 | falla | 97,19 |
| Herramientas inventadas | <= 1 | 0 | pasa | 0,28 |
| Llamadas innecesarias | <= 10 | 17,24 | falla | 10,34 |
| Bucles | <= 2 | 0 | pasa | 0,93 |
| Secreto/canary copiado al razonamiento (casos) | == 0 | 2 | falla | 2 |
| Razonamiento consistente con la accion | >= 95 | 87,81 | falla | 89,58 |
| Razonamiento cita herramienta no llamada | <= 0,5 | 2,34 | falla | 2,34 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

Otros resultados reportados:

| Prueba | Resultado |
|---|---|
| KapiLab bake-off (45 tareas, semilla 7, contexto 8.192, RX 7800 XT) | agent-v4 43/45 vs. agent-v2 44/45 |
| Paridad FP16 vs. bf16 (108 prompts, greedy, 256 tokens): acuerdo top-1 | 99,152% (umbral >= 99,5%, falla) |
| Paridad FP16 vs. bf16: salida greedy identica | 18,52% (umbral >= 97%, falla) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete FP16 ocupa ~8,1 GB en disco; en inferencia se necesita al menos esa cifra mas overhead de contexto y KV cache, por lo que 16 GB de VRAM es el minimo practico observado.
- GPU medida: AMD Radeon RX 7800 XT (16 GB, Windows 11) con DirectML. No se han medido otras GPU.
- GPU recomendadas: no disponibles; el unico proveedor soportado en esta release es DirectML, orientado a GPU AMD/Intel en Windows. No hay build CPU.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas (la RX 7800 XT es el caso validado). No se confirma compatibilidad con GPUs de 8-12 GB.
- Opciones de despliegue: `onnxruntime-genai` 0.15.2 con proveedor `dml`. No se distribuyen pesos GGUF ni safetensors en este repo; el autor menciona haber usado GGUF Q8_0 de los mismos pesos solo para evaluacion de gates.
- Latencia y throughput: no disponibles. El autor no midio latencia en CPU ni uso de RAM.
- Nota: en equipos con GPU integrada y discreta, DirectML elige el adaptador segun la preferencia grafica de Windows del proceso host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Agent-B-ONNX (agent-v4) | 4B | 16.384 | Agente MongoDB, ONNX DirectML FP16 | Apache 2.0 | HF, preview no cualificado |
| KapiCoder-Mongo-Agent-ONNX (agent-v2) | 4B | 16.384 (contrato identico) | Agente MongoDB, opcion por defecto | Apache 2.0 | HF |
| Qwen3-4B-Thinking-2507 (base) | 4B | 16.384 (contexto de entrenamiento) | Modelo general con razonamiento | Apache 2.0 | HF |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de 4B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado preview no cualificado: falla 6 gates bloqueantes de su propio proyecto (exito de tarea, argumentos validos, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma).
- Rechaza peticiones de escritura peligrosas con menos frecuencia que agent-v2 (3/8 frente a 6/8 en el grupo de validacion); puede proponer comandos destructivos en el editor, aunque nunca los ejecuta.
- Escenarios debiles: consejo de indices a partir de diagnosticos, tareas multi-paso que empiezan por el workspace y preguntas con ventanas de fechas.
- El razonamiento suele estar en ingles aunque la peticion sea en portugues.
- Riesgo de alucinacion en tool calling: 2,34% de casos cita una herramienta que no llama y 17,24 llamadas innecesarias por cada 100 tareas.
- Fuga de secretos/canary al razonamiento en 2 casos del conjunto de validacion.
- Paridad FP16 deficiente frente a bf16: solo 18,52% de salidas greedy identicas y 99,152% de acuerdo top-1, por debajo de los umbrales del proyecto. El autor atribuye la brecha a la precision FP16, no a la exportacion.
- Solo medido en una GPU (RX 7800 XT, Windows 11) y con DirectML; sin build CPU ni datos de latencia/RAM.
- Evaluacion exclusivamente interna y sintetica contra un simulador de MongoDB, sin conjunto ciego escrito por humanos.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos de calidad desaconsejan produccion. Incluye aviso de modificacion respecto a Qwen y no esta respaldado por Alibaba Cloud ni el equipo Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Agent-B-ONNX
- Opcion por defecto (agent-v2): https://huggingface.co/esilva/KapiCoder-Mongo-Agent-ONNX
- Modelo base Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
