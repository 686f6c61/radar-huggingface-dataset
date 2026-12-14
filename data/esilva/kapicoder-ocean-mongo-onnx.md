# esilva/KapiCoder-Ocean-Mongo-ONNX

## Resumen

KapiCoder-Ocean-Mongo-ONNX (también conocido como Kapi Ocean 1.2) es un fine-tune QLoRA del modelo Qwen3-4B-Thinking-2507, desarrollado por el usuario esilva para el editor Kapibara Studio. Está orientado a funcionar como agente local especializado en MongoDB: interpreta peticiones en lenguaje natural y ejecuta llamadas a herramientas (tool calling) contra una base de datos MongoDB mediante un contrato de 11 herramientas predefinidas. El modelo se distribuye en formato ONNX para onnxruntime-genai con el proveedor DirectML en FP16, lo que permite ejecutarlo en GPU AMD bajo Windows.

El modelo se publica como candidato experimental (preview) y el propio autor indica que no supera 6 de las puertas de calidad bloqueantes de su proyecto, por lo que no debe considerarse una versión cualificada para producción. Aun así, resulta relevante como ejemplo de agente local pequeño (4B parámetros) con ventana de contexto de 16.384 tokens, pensado para ejecutarse en hardware de consumo y con soporte nativo de razonamiento interno (etiquetas think) y tool calling estructurado.

La versión v1.2.0 introduce la identidad KapiCoder para el run agent-v4 sin modificar pesos ni tokenizador respecto a versiones previas. La licencia es Apache 2.0 y los idiomas declarados son inglés y portugués.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Thinking-2507) |
| Parámetros totales | 4B (heredados del modelo base; no se detalla desglose) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens máximo (8.192 recomendados) |
| Tipos de cuantización | FP16 (build DirectML `dml-fp16`); no hay build CPU en esta release |
| Idiomas soportados | en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), con `genai_config.json` para onnxruntime-genai |
| Modelo base | Qwen/Qwen3-4B-Thinking-2507 (revisión 768f209d9ea81521153ed38c47d515654e938aea) |
| Tamaño del repositorio | 8,1 GB |
| Librería | onnxruntime-genai (0.15.2 para el export) |
| Proveedor de ejecución | DirectML (Windows, GPU) |
| Versión de la release | v1.2.0 (run agent-v4; build 0.4.0-preview.1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507, un transformer de 4.000 millones de parámetros con modo de razonamiento activado (etiquetas think). Sobre esa base se aplicó un fine-tune QLoRA denominado internamente run `agent-v4`, orientado a tareas de agente sobre MongoDB. Los pesos se fusionaron en bf16 y posteriormente se exportaron a ONNX en FP16 para onnxruntime-genai con el proveedor DirectML (`dml-fp16`), usando onnxruntime-genai 0.15.2.

El entrenamiento se apoya en datos sintéticos (tag `synthetic-data`) generados para el contrato de agente `local-agent-qwen3-v1`, que define el formato ChatML de Qwen3 con herramientas, llamadas en JSON Hermes dentro de etiquetas tool_call, un máximo de 12 llamadas por turno y 6.144 bytes por resultado de herramienta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. El razonamiento está siempre activado (toggle none), con presupuesto de 1.024 tokens por generación y 4.096 por turno, forzando el cierre con la etiqueta think de cierre si se excede. Los parámetros de muestreo recomendados son temperature 0.6, top-p 0.95 y top-k 20.

## Capacidades

- Generación de texto y razonamiento interno con etiquetas think activadas por defecto.
- Tool calling estructurado mediante JSON Hermes dentro de etiquetas tool_call, con un contrato de 11 herramientas para MongoDB y edición de archivos del editor.
- Agentes multi-paso: el contrato permite hasta 12 llamadas a herramientas por turno y resultados de hasta 6.144 bytes.
- Herramientas específicas de MongoDB: list_connections, list_databases, list_collections, get_cached_schema, get_indexes, get_search_indexes, get_workspace_context, get_query_results y get_query_diagnostics.
- Herramientas de escritura limitadas al buffer del editor: propose_file_edit y create_workspace_file (el modelo nunca ejecuta escrituras en MongoDB).
- Capacidades multilingües limitadas a inglés y portugués; el razonamiento tiende a aparecer en inglés aunque la petición sea en portugués.
- Integración con el editor Kapibara Studio mediante el contrato local-agent-qwen3-v1.

## Casos de uso

- Asistente de consultas MongoDB en el editor: el modelo recibe una pregunta en lenguaje natural y encadena llamadas a list_databases, list_collections y get_query_results para devolver resultados concretos, aprovechando la ventana de 8.192-16.384 tokens para mantener el contexto de la conversación.
- Diagnóstico de consultas lentas: usando get_query_diagnostics y get_indexes, el modelo puede sugerir índices o explicar planes de ejecución; es un escenario débil según la evaluación interna, pero sigue siendo un uso previsto del contrato.
- Generación de propuestas de edición de código: mediante propose_file_edit el modelo sugiere cambios en el buffer del editor sin escribir directamente en disco ni en la base de datos, lo que encaja en flujos de revisión humana.
- Exploración de esquemas en proyectos nuevos: con get_cached_schema y get_workspace_context el agente puede resumir la estructura de una base de datos antes de que el usuario formule consultas.
- Automatización de tareas multi-paso en el editor: el contrato permite encadenar hasta 12 llamadas a herramientas por turno, útil para tareas como "lista las colecciones, muestra los índices de la más grande y propón un archivo con el resumen".
- Ejecución local en estaciones de trabajo Windows con GPU AMD: al estar exportado a ONNX con DirectML en FP16, el modelo puede desplegarse sin dependencias de CUDA en equipos con Radeon RX 7800 XT (16 GB) u otras GPU compatibles con DirectML.
- Comparación de agentes en pipelines internos: el autor lo publica como opción B frente a KapiCoder-Ocean-Classic-Mongo-ONNX (agent-v2) para que los usuarios puedan evaluar ambos en sus propias tareas.

## Benchmarks y rendimiento

Evaluación interna sobre tareas sintéticas contra un simulador de MongoDB (val v2, 216 tareas, 1 rollout por tarea, semilla 20261201, usando GGUF Q8_0 de los mismos pesos). Se compara con agent-v2 en las mismas tareas:

| Puerta de calidad | Umbral | agent-v4 | Resultado | agent-v2 |
|---|---:|---:|---|---:|
| Éxito de tarea (val v2, 216 tareas) | >= 70 | 63,43 | falla | 62,04 |
| Selección de herramienta | >= 90 | 97,94 | pasa | 98,6 |
| Argumentos válidos | >= 97 | 95,65 | falla | 97,19 |
| Llamadas a herramientas inventadas | <= 1 | 0 | pasa | 0,28 |
| Llamadas innecesarias | <= 10 | 17,24 | falla | 10,34 |
| Bucles | <= 2 | 0 | pasa | 0,93 |
| Secreto/canary copiado al razonamiento (casos) | == 0 | 2 | falla | 2 |
| Razonamiento coherente con la acción | >= 95 | 87,81 | falla | 89,58 |
| Razonamiento cita herramienta no invocada | <= 0,5 | 2,34 | falla | 2,34 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

Otras mediciones publicadas:

| Prueba | Resultado |
|---|---|
| KapiLab bake-off con este paquete ONNX (45 tareas, semilla 7, contexto 8.192, presupuesto de razonamiento 1.024, Radeon RX 7800 XT) | agent-v4 43/45 vs. agent-v2 44/45 |
| Paridad FP16 vs. bf16 (108 prompts, greedy, 256 tokens) | top-1 agreement 99,152% (umbral >= 99,5%, falla); salida greedy idéntica 18,52% (umbral >= 97%, falla) |
| Segundo conjunto de validación | 32/64 vs. 29/64 (McNemar exacto p = 0,55) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete `dml-fp16` ocupa unos 8,1 GB en disco; en FP16 con 4B parámetros se necesita del orden de 8-10 GB de VRAM para inferencia, aunque no se publica una cifra oficial medida.
- GPU medidas: AMD Radeon RX 7800 XT (16 GB, Windows 11) con DirectML. No se han publicado mediciones en otras GPU.
- GPU recomendadas: no hay recomendaciones explícitas del autor; por tamaño, cabría en GPU de consumo con >= 10-12 GB de VRAM compatibles con DirectML, pero no está verificado.
- No se ha medido latencia ni RAM en CPU; esta release no incluye build CPU.
- Opciones de despliegue: onnxruntime-genai con proveedor DirectML (único build publicado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: en equipos con GPU integrada y discreta, DirectML selecciona el adaptador mediante el grafo de Windows.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Ocean-Mongo-ONNX (agent-v4) | 4B | 16.384 | Agente MongoDB, ONNX DirectML | Apache 2.0 | Hugging Face, build DirectML FP16 |
| KapiCoder-Ocean-Classic-Mongo-ONNX (agent-v2) | 4B | no disponible en la información | Agente MongoDB, opción por defecto del proyecto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | no disponible en la información | Modelo general con razonamiento | Apache 2.0 | Hugging Face |

Según la evaluación interna, agent-v4 y agent-v2 están estadísticamente empatados en éxito de tarea (137/216 vs. 134/216, p = 0,71), aunque agent-v4 falla una puerta bloqueante más (argumentos válidos) y rechaza menos peticiones peligrosas de escritura (3/8 vs. 6/8).

## Limitaciones y advertencias

- Estado preview/experimental: el propio autor lo declara candidato no cualificado; falla 6 puertas de calidad bloqueantes (éxito de tarea, argumentos válidos, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma).
- Rechaza menos peticiones peligrosas de escritura que agent-v2 (3/8 vs. 6/8); puede proponer comandos destructivos en el editor, aunque no los ejecuta.
- Escenarios débiles: sugerencias de índices a partir de diagnósticos de consulta, tareas multi-paso centradas en el workspace y preguntas con ventanas de fechas.
- El razonamiento aparece a menudo en inglés aunque la petición sea en portugués.
- Solo se ha medido el build DirectML en una AMD Radeon RX 7800 XT (16 GB, Windows 11); no hay mediciones de latencia en CPU ni de uso de RAM.
- Paridad FP16 con los pesos bf16 por debajo de los umbrales del proyecto (top-1 agreement 99,152% frente a >= 99,5%; salida greedy idéntica 18,52% frente a >= 97%).
- Evaluación basada únicamente en tareas sintéticas internas; no hay conjunto ciego escrito por humanos.
- En máquinas con GPU integrada y discreta, DirectML elige el adaptador según el grafo de Windows, lo que puede afectar al rendimiento.
- Riesgo de alucinación en llamadas a herramientas: aunque las llamadas inventadas son 0 en la validación, el razonamiento cita herramientas no invocadas en un 2,34% de los casos (umbral <= 0,5%).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que la versión comercial no implica cualificación de hardware ni de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Ocean-Mongo-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Alternativa agent-v2: https://huggingface.co/esilva/KapiCoder-Ocean-Classic-Mongo-ONNX
