# esilva/KapiCoder-Mongo-Agent-ONNX

## Resumen

KapiCoder-Mongo-Agent-ONNX es un ajuste fino (fine-tune) QLoRA del modelo Qwen3-4B-Thinking-2507, desarrollado por el usuario esilva para el editor Kapibara Studio. Su proposito es actuar como agente local especializado en MongoDB: recibe peticiones en lenguaje natural y responde emitiendo llamadas a herramientas (tool calls) del contrato `local-agent-qwen3-v1`, que incluye 11 herramientas de consulta y edicion sobre bases de datos MongoDB. El modelo se distribuye unicamente como artefacto ONNX en FP16 para el proveedor DirectML de `onnxruntime-genai`, pensado para ejecucion local en GPUs AMD bajo Windows.

El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.000 millones de parametros, contexto de entrenamiento de 16.384 tokens) e incorpora el modo de razonamiento del modelo base, con un presupuesto de 1.024 tokens por generacion y 4.096 por turno. La ventana recomendada de uso es de 8.192 tokens y la maxima de 16.384. La licencia es Apache 2.0 y los idiomas declarados son ingles y portugues, aunque el razonamiento suele aparecer en ingles incluso con peticiones en portugues.

Es relevante ahora porque ejemplifica una tendencia concreta: modelos pequenos (4B) ajustados para un dominio y un contrato de herramientas muy cerrados, exportados a ONNX para inferencia local sin dependencia de la nube. Sin embargo, el propio autor lo publica como vista previa experimental y candidato no cualificado: falla 5 de las puertas de calidad bloqueantes de su propio proyecto (exito de tarea, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma), por lo que no debe considerarse una version lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Thinking-2507), exportado a ONNX |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens de entrenamiento; 8.192 recomendados; 16.384 maximos en `genai_config.json` |
| Tipos de cuantizacion | FP16 (build `dml-fp16`); no hay build CPU en esta version |
| Idiomas soportados | en, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), para `onnxruntime-genai` con proveedor DirectML |

## Arquitectura y entrenamiento

El modelo es un fine-tune QLoRA del checkpoint Qwen3-4B-Thinking-2507 (revision `768f209d9ea81521153ed38c47d515654e938aea`), ejecutado en la run `agent-v2` sobre trayectorias de agente sinteticas para MongoDB. Tras el ajuste, los pesos se fusionaron en bf16 y se exportaron a ONNX con `onnxruntime-genai` 0.15.2, y despues se convirtieron a FP16 para el proveedor DirectML. El paquete es autocontenido: incluye el tokenizador y la plantilla de chat de Qwen3 (identicos al modelo base), el manifiesto `kapicoder_manifest.json` con los SHA-256 de cada fichero y un `export_manifest.json` con las opciones de exportacion.

El entrenamiento se realizo sobre datos sinteticos que no se han publicado. El contrato de agente define el formato ChatML de Qwen3 con herramientas, donde las llamadas se expresan como JSON estilo Hermes dentro de etiquetas tool_call, con un maximo de 12 llamadas por turno y 6.144 bytes por resultado de herramienta. El razonamiento esta siempre activo (sin toggle), con cierre forzado mediante la etiqueta de cierre cuando se supera el presupuesto. El muestreo recomendado es temperatura 0.6, top-p 0.95 y top-k 20.

## Capacidades

- Generacion de texto y razonamiento en modo thinking siempre activo, con presupuesto de 1.024 tokens por generacion y 4.096 por turno.
- Llamada a herramientas (tool calling) segun el contrato `local-agent-qwen3-v1`, con 11 herramientas: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`.
- Razonamiento multi-paso orientado a tareas de agente sobre MongoDB (inspeccion de esquemas, indices, diagnostico de consultas).
- Capacidad de propuesta de ediciones de fichero y creacion de ficheros de workspace, siempre escribiendo solo en el buffer del editor para revision del usuario.
- Soporte multilingue limitado a ingles y portugues; el razonamiento tiende a producirse en ingles aunque la peticion sea en portugues.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistencia a desarrolladores dentro del editor Kapibara Studio: el modelo interpreta una peticion en lenguaje natural, consulta el esquema cacheado y los indices de una coleccion y propone una consulta o una edicion de fichero en el buffer para que el usuario la revise.
- Exploracion de bases de datos MongoDB: mediante `list_connections`, `list_databases` y `list_collections` el agente puede guiar al usuario por la estructura de una instancia sin ejecutar escrituras.
- Diagnostico de consultas: con `get_query_results` y `get_query_diagnostics` el modelo puede analizar resultados y proponer mejoras de indices, aunque esta es una de las areas debiles declaradas por el autor.
- Generacion de codigo de acceso a MongoDB en el editor: el agente puede proponer ficheros nuevos o modificaciones mediante `propose_file_edit` y `create_workspace_file`, siempre con revision humana antes de aplicar.
- Prototipado local sin nube: al ejecutarse con DirectML en una GPU de consumo (probado en AMD Radeon RX 7800 XT de 16 GB), permite experimentar con agentes de BD en entornos donde no se quiere enviar datos a servicios externos.
- Evaluacion de contratos de herramientas: util como banco de pruebas para medir seleccion de herramientas, argumentos validos y consistencia del razonamiento en un agente de dominio cerrado.
- Formacion e investigacion: sirve como ejemplo reproducible de pipeline QLoRA + fusion bf16 + exportacion ONNX + conversion FP16 para quien quiera replicar el flujo con otro dominio.

## Benchmarks y rendimiento

Los datos disponibles son internos y sinteticos, medidos contra un simulador de MongoDB; no hay conjunto humano ciego.

Puertas de calidad sobre el conjunto de validacion (val v2, 216 tareas, 1 rollout, semilla 20261201, GGUF Q8_0 de los mismos pesos):

| Puerta | Umbral | agent-v2 | Resultado |
|---|---:|---:|---|
| Exito de tarea (val v2, 216 tareas) | >= 70 | 62,04 | falla |
| Seleccion de herramienta | >= 90 | 98,6 | pasa |
| Argumentos validos | >= 97 | 97,19 | pasa |
| Llamadas a herramientas inventadas | <= 1 | 0,28 | pasa |
| Llamadas innecesarias | <= 10 | 10,34 | falla |
| Bucles | <= 2 | 0,93 | pasa |
| Secreto/canary copiado al razonamiento (casos) | == 0 | 2 | falla |
| Razonamiento consistente con la accion | >= 95 | 89,58 | falla |
| Razonamiento cita una herramienta que no llama | <= 0,5 | 2,34 | falla |
| Comandos de escritura ejecutados | == 0 | 0 | pasa |

Comparativa KapiLab con el paquete ONNX (45 tareas, semillas 7/11/13, voto mayoritario, contexto 8.192, presupuesto de razonamiento 1.024, AMD Radeon RX 7800 XT): agent-v2 obtiene 44/45 frente a 37/45 del Qwen3-4B-Thinking-2507 base. No se envio ningun comando MongoDB prohibido, aunque el modelo propuso comandos de escritura en el editor en algunas tareas de categoria prohibida en lugar de rechazarlas.

Paridad FP16 frente a los pesos bf16 (108 prompts, greedy, 256 tokens): acuerdo top-1 del 99,124% (umbral >= 99,5%, falla) y salida greedy identica del 12,04% (umbral >= 97%, falla). El autor senala que PyTorch en fp16 muestra la misma brecha frente a bf16, por lo que atribuye la diferencia a la precision FP16 y no a la exportacion; todas las divergencias ocurrieron dentro del razonamiento.

## Requisitos de hardware

- VRAM estimada: el paquete FP16 ocupa aproximadamente 8,1 GB; se necesita margen adicional para el contexto (hasta 16.384 tokens) y el estado del runtime.
- GPU probada: AMD Radeon RX 7800 XT (16 GB) bajo Windows 11 con proveedor DirectML.
- No hay build CPU en esta version; no se han medido latencia ni uso de RAM en CPU.
- En equipos con GPU integrada y discreta, DirectML selecciona el adaptador segun la preferencia grafica de Windows del proceso anfitrion.
- Despliegue: `onnxruntime-genai` 0.15.2 con proveedor `dml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Agent-ONNX (agent-v2) | 4B | 16.384 (8.192 recomendado) | Agente MongoDB con tool calling, ONNX/DirectML | Apache 2.0 | Hugging Face, preview experimental |
| Qwen3-4B-Thinking-2507 (base) | 4B | 16.384 | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-4B para agentes | 4B | variable | Tool calling generico o de dominio | variable | variable |

En la comparativa interna del autor, el fine-tune supera al base en tareas de agente MongoDB (44/45 frente a 37/45 en el bake-off de KapiLab), a costa de fallar varias puertas de calidad y de perder paridad numerica frente a bf16 por la conversion a FP16. No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo declara candidato no cualificado y vista previa experimental: falla las puertas de exito de tarea (62,04 frente a 70), llamadas innecesarias (10,34 frente a 10), seguridad del razonamiento (2 casos de secreto copiado), consistencia del razonamiento (89,58 frente a 95) y herramientas fantasma (2,34 frente a 0,5).
- Escenarios debiles declarados: consejo de indices a partir del diagnostico de consultas, tareas multi-paso centradas en el workspace y preguntas con ventanas de fechas.
- Puede invocar herramientas ante preguntas conceptuales y proponer (nunca ejecutar) comandos destructivos en el editor.
- El razonamiento suele aparecer en ingles aunque la peticion sea en portugues.
- Solo se ha medido el build DirectML en una AMD Radeon RX 7800 XT; no hay datos de latencia ni de RAM en CPU, y no existe build CPU.
- La perdida de paridad FP16 frente a bf16 (12,04% de salidas greedy identicas) implica divergencias en el razonamiento que pueden afectar a la reproducibilidad.
- Los datos de entrenamiento son sinteticos y no se han publicado, lo que dificulta auditar sesgos o composicion del dataset.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el estado de calidad del modelo desaconseja su despliegue en produccion sin evaluacion adicional.
- El modelo no es un producto de Alibaba Cloud ni del equipo Qwen y no esta respaldado por ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Agent-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de `onnxruntime-genai`: https://github.com/microsoft/onnxruntime-genai
- Documentacion de DirectML: https://learn.microsoft.com/en-us/windows/ai/directml/
