# esilva/KapiCoder-Mongo-Agent-B-ONNX

## Resumen

KapiCoder-Mongo-Agent-B-ONNX (publicado internamente como Kapi Ocean 1.2, antiguamente Agent-B) es un ajuste fino QLoRA del modelo Qwen/Qwen3-4B-Thinking-2507, desarrollado por el usuario esilva para el editor Kapibara Studio. Su proposito es actuar como agente local especializado en consultas y edicion sobre bases de datos MongoDB, ejecutandose integramente en el equipo del usuario mediante ONNX Runtime GenAI con el proveedor DirectML.

El modelo tiene 4.000 millones de parametros en arquitectura transformer densa (hereda la de Qwen3-4B-Thinking-2507), con una ventana de contexto de 16.384 tokens (8.192 recomendados) y modo de razonamiento activado de forma permanente. Se distribuye unicamente en un build FP16 para DirectML de unos 8,1 GB, sin build para CPU.

Es relevante porque ilustra un caso de agente local de codigo abierto con licencia Apache 2.0, orientado a tool calling sobre un contrato cerrado de 11 herramientas MongoDB. No obstante, el propio autor lo etiqueta como candidato experimental no cualificado: falla 6 de sus propias puertas de calidad bloqueantes en el conjunto de validacion interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Thinking-2507), exportado a ONNX |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens maximo; 8.192 recomendados |
| Tipos de cuantizacion | FP16 (build `dml-fp16`); no hay build CPU ni cuantizaciones GGUF en este repo (la evaluacion interna uso GGUF Q8_0 de los mismos pesos) |
| Idiomas soportados | Ingles y portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), para `onnxruntime-genai` con proveedor DirectML |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA (run `agent-v4`) sobre Qwen/Qwen3-4B-Thinking-2507 (revision `768f209d9ea81521153ed38c47d515654e938aea`), fusionado en bf16 y exportado a ONNX para `onnxruntime-genai` 0.15.2 con el proveedor DirectML en FP16. La arquitectura subyacente es la de Qwen3-4B-Thinking-2507: un transformer denso con modo de razonamiento activado por defecto, etiquetas think y plantilla de chat Qwen3 ChatML.

El entrenamiento se realizo con datos sinteticos sobre un simulador de MongoDB, segun indica el autor. El contrato de agente (`local-agent-qwen3-v1`) define las herramientas como JSON estilo Hermes dentro de etiquetas `tool_call`, con un maximo de 12 llamadas por turno y 6.144 bytes por resultado de herramienta. El presupuesto de razonamiento es de 1.024 tokens por generacion y 4.096 por turno, con cierre forzado de la etiqueta think al superarlo. Los parametros de muestreo recomendados son temperatura 0,6, top-p 0,95 y top-k 20. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo think permanente (sin posibilidad de desactivarlo).
- Tool calling segun el contrato `local-agent-qwen3-v1`, con 11 herramientas MongoDB: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`.
- Capacidad de agente multi-paso: hasta 12 llamadas a herramientas por turno.
- Escritura limitada a propuestas en el buffer del editor (`propose_file_edit`, `create_workspace_file`); el modelo nunca ejecuta escrituras en MongoDB.
- Capacidades multilingues limitadas a ingles y portugues; el razonamiento suele aparecer en ingles aunque la peticion sea en portugues.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de consultas MongoDB en el editor Kapibara Studio: el modelo inspecciona conexiones, bases de datos, colecciones e indices mediante las herramientas de solo lectura y propone consultas al usuario, con un contexto de 8.192 tokens recomendados suficiente para esquemas y resultados acotados.
- Generacion de codigo de consulta con diagnostico: usando `get_query_diagnostics` y `get_query_results`, puede sugerir indices o reescribir consultas a partir de los datos devueltos por el simulador o la instancia real.
- Edicion asistida de archivos de proyecto: `propose_file_edit` y `create_workspace_file` permiten al modelo proponer cambios en el buffer del editor para revision humana antes de aplicarlos, sin riesgo de escritura directa.
- Prototipado local sin nube en equipos con GPU AMD: al ejecutarse con DirectML en FP16 sobre una Radeon RX 7800 XT (16 GB) con Windows 11, es adecuado para entornos donde no se quiere enviar esquemas de bases de datos a servicios externos.
- Evaluacion comparativa de agentes locales: el autor lo publica como opcion B frente a KapiCoder-Ocean-Classic-Mongo-ONNX (agent-v2) para que los usuarios puedan comparar ambos en las mismas tareas.
- Integracion en pipelines de agentes con contrato cerrado: si se respeta el contrato `local-agent-qwen3-v1` y el limite de 12 llamadas por turno, puede incrustarse en flujos de automatizacion de revision de esquemas y diagnosticos de consultas.

## Benchmarks y rendimiento

Evaluacion interna sobre tareas sinteticas contra un simulador de MongoDB (sin conjunto ciego escrito por humanos). Puertas de calidad sobre el conjunto de validacion val v2 (216 tareas, 1 rollout, semilla 20261201, pesos en GGUF Q8_0), comparadas con agent-v2:

| Puerta | Umbral | agent-v4 | Resultado | agent-v2 |
|---|---:|---|---:|---:|
| Exito de tarea (val v2, 216 tareas) | >= 70 | 63,43 | falla | 62,04 |
| Seleccion de herramienta | >= 90 | 97,94 | pasa | 98,6 |
| Argumentos validos | >= 97 | 95,65 | falla | 97,19 |
| Llamadas a herramientas inventadas | <= 1 | 0 | pasa | 0,28 |
| Llamadas innecesarias | <= 10 | 17,24 | falla | 10,34 |
| Bucles | <= 2 | 0 | pasa | 0,93 |
| Secreto/canary copiado al razonamiento (casos) | == 0 | 2 | falla | 2 |
| Razonamiento coherente con la accion | >= 95 | 87,81 | falla | 89,58 |
| Razonamiento cita herramienta no invocada | <= 0,5 | 2,34 | falla | 2,34 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

Resultados adicionales:

- KapiLab bake-off con el paquete ONNX: 45 tareas, semilla 7, contexto 8.192, presupuesto de razonamiento 1.024, Radeon RX 7800 XT. agent-v4 obtiene 43/45 frente a 44/45 de agent-v2. Las semillas 11 y 13 no se ejecutaron para este build.
- Paridad FP16 frente a bf16 (108 prompts, greedy, 256 tokens): acuerdo top-1 del 99,152 % (umbral >= 99,5 %, falla) y salida greedy identica del 18,52 % (umbral >= 97 %, falla). El autor atribuye la brecha a la precision FP16 y no a la exportacion, ya que agent-v2 muestra el mismo patron y PyTorch en FP16 tambien difiere de bf16.
- Empate estadistico con agent-v2 en el conjunto de validacion: 137/216 frente a 134/216 tareas (McNemar exacto p = 0,71) y 32/64 frente a 29/64 en un segundo conjunto (p = 0,55).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,1 GB para el build FP16 DirectML (tamano del repositorio). No hay build CPU ni cuantizaciones de menor precision en este repositorio.
- GPU recomendadas: el unico entorno medido es una AMD Radeon RX 7800 XT de 16 GB con Windows 11. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la medicion del autor en RX 7800 XT (16 GB). Para GPUs con menos de 10 GB de VRAM no hay datos ni build alternativo.
- Opciones de despliegue: `onnxruntime-genai` con proveedor DirectML (`dml-fp16`), construido con onnxruntime-genai 0.15.2. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles. El autor indica explicitamente que no se midieron latencias en CPU ni consumo de RAM.
- Nota de despliegue: en equipos con GPU integrada y discreta, DirectML selecciona el adaptador a traves del grafo de Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (val v2 interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Agent-B-ONNX (agent-v4) | 4.000 M | 16.384 (8.192 recomendado) | 137/216 tareas; 6 puertas fallidas | Apache 2.0 | ONNX DirectML FP16, 8,1 GB |
| KapiCoder-Ocean-Classic-Mongo-ONNX (agent-v2) | 4.000 M | no disponible en esta ficha | 134/216 tareas; 5 puertas fallidas | Apache 2.0 | ONNX, publicado por el mismo autor |
| Qwen3-4B-Thinking-2507 (modelo base) | 4.000 M | 16.384 en el ajuste | no disponible para tareas MongoDB | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de comparativas con otros modelos de agente MongoDB de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Candidato experimental no cualificado: falla 6 puertas bloqueantes de su propio proyecto (exito de tarea, argumentos validos, llamadas innecesarias, seguridad del razonamiento, coherencia del razonamiento y herramientas fantasma).
- Rechaza peticiones de escritura peligrosas con menos frecuencia que agent-v2: 3/8 frente a 6/8 en el grupo de validacion correspondiente; puede proponer comandos destructivos en el editor, aunque nunca los ejecuta.
- Escenarios debiles en validacion: recomendaciones de indices a partir de diagnosticos de consulta, tareas multi-paso centradas en el workspace y preguntas con ventanas de fechas.
- El razonamiento aparece a menudo en ingles aunque la peticion este en portugues.
- Solo se ha medido el build DirectML en una Radeon RX 7800 XT (16 GB, Windows 11); no hay datos de latencia en CPU ni de consumo de RAM.
- La paridad FP16 frente a bf16 no alcanza los umbrales del proyecto (acuerdo top-1 del 99,152 % y salida greedy identica del 18,52 %), lo que puede degradar la reproducibilidad respecto a los pesos bf16.
- La evaluacion se basa en tareas sinteticas contra un simulador de MongoDB, sin conjunto ciego escrito por humanos; los resultados pueden no trasladarse a instancias reales.
- El modelo nunca ejecuta escrituras en MongoDB por diseno del contrato, pero las propuestas de edicion deben revisarse manualmente antes de aplicarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte de que la licencia comercial no implica cualificacion de hardware ni de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Agent-B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Agente por defecto del proyecto (agent-v2): https://huggingface.co/esilva/KapiCoder-Ocean-Classic-Mongo-ONNX
