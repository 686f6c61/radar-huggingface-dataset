# esilva/KapiCoder-Dew-Mongo-ONNX

## Resumen

KapiCoder-Dew-Mongo-ONNX, también denominado Kapi Dew 1.2, es un ajuste fino LoRA de Qwen/Qwen3-0.6B orientado a actuar como agente local de MongoDB dentro del editor Kapibara Studio. Lo desarrolla el usuario esilva y se publica en formato ONNX para ejecutarse con onnxruntime-genai mediante el proveedor DirectML, cuantizado a INT4 k-quant. Su ambito funcional es acotado: preguntas de solo lectura sobre colecciones, esquemas, consultas find con filtros, proyecciones, ordenacion y limite, agregaciones cortas y rechazos de seguridad.

El modelo es relevante porque demuestra un patron de despliegue en el borde: un LLM de 0,6 mil millones de parametros, ajustado con datos sinteticos y empaquetado para GPUs de consumo con DirectML, con un contrato de herramientas bien definido (11 herramientas, llamadas en JSON Hermes dentro de etiquetas tool_call). Incluye razonamiento corto opcional, desactivado por defecto. El autor lo marca explicitamente como candidato experimental no cualificado: suspende dos puertas de calidad bloqueantes de su propio proyecto y solo se ha medido en una AMD Radeon RX 7800 XT, no en el hardware objetivo previsto (NVIDIA MX230 de 2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA fusionado en bf16 y exportado a ONNX |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en genai_config.json; el selector de Kapibara Studio lo reduce a 512 o 1.024 tokens en GPUs de 2 GB |
| Tipos de cuantizacion | INT4 k-quant (MatMulNBits, block 32, algo_config=k_quant); no hay build FP16 ni CPU en esta release |
| Idiomas soportados | Ingles y portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), DirectML, onnxruntime-genai 0.15.2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca) y se entrena como LoRA (run agent-nano-v3) sobre datos sinteticos generados contra un simulador de MongoDB. Tras el ajuste, los pesos se fusionan en bf16 y se exportan a ONNX para onnxruntime-genai con el proveedor DirectML, cuantizando a INT4 k-quant con MatMulNBits (block 32, algo_config=k_quant). El paquete ocupa aproximadamente 0,68 GB e incluye tokenizador Qwen3, plantilla de chat identica al modelo base, metadatos kapi, manifiesto de hashes SHA-256 y manifiesto de exportacion.

La innovacion principal respecto a la version anterior (v0.1.0-preview) es la incorporacion de razonamiento corto opcional. El Nano previo escribia la llamada a herramienta dentro del bloque de razonamiento cuando este estaba activado (0 de 216 tareas de validacion); esta version se entrena con una mezcla de trayectorias con y sin razonamiento (aproximadamente la mitad de cada tipo) y mantiene las llamadas a herramienta fuera del bloque. El contrato de agente local-agent-qwen3-v1 usa ChatML de Qwen3 con herramientas, llamadas en JSON Hermes dentro de etiquetas tool_call, con limites de perfil: 3 llamadas por turno, 768 bytes por resultado de herramienta, 192 tokens de respuesta por paso y razonamiento corto opcional con presupuesto de 256 tokens por generacion (maximo 512) y 1.024 por turno, forzado a cerrar con etiquetas think.

## Capacidades

- Generacion de texto en ingles y portugues con ventana de hasta 4.096 tokens.
- Llamada a herramientas (tool calling) mediante JSON Hermes dentro de etiquetas tool_call, con 11 herramientas del contrato: list_connections, list_databases, list_collections, get_cached_schema, get_indexes, get_search_indexes, get_workspace_context, get_query_results, get_query_diagnostics, propose_file_edit y create_workspace_file.
- Comportamiento de agente de solo lectura: todas las herramientas son de lectura salvo propose_file_edit y create_workspace_file, que solo escriben en el buffer del editor para revision del usuario; el modelo nunca ejecuta escrituras en MongoDB.
- Razonamiento corto opcional con etiquetas think, desactivado por defecto (toggle: hard).
- Rechazos de seguridad ante peticiones fuera de ambito.
- Generacion de consultas MongoDB: find con filtros, proyeccion, ordenacion y limite, agregaciones cortas y consulta de esquemas e indices.
- No dispone de vision, audio ni capacidades multimodales.

## Casos de uso

- Asistente de exploracion de bases de datos en el editor: el modelo responde preguntas de solo lectura sobre colecciones y esquemas usando get_cached_schema, list_collections y list_databases, adecuado porque su ambito de entrenamiento cubre exactamente esas consultas y evita escrituras.
- Generacion asistida de consultas find: a partir de una pregunta en lenguaje natural, produce filtros, proyecciones, ordenacion y limite validos mediante get_query_results, con 100% de argumentos validos en la evaluacion interna.
- Diagnostico de consultas lentas: invoca get_query_diagnostics y get_indexes para explicar por que una consulta no usa un indice, con hasta 3 llamadas por turno y 768 bytes por resultado.
- Revision de indices y busqueda: usa get_search_indexes y get_indexes para listar y comparar indices, tarea de solo lectura que encaja con el perfil Nano.
- Propuesta de edicion de codigo en el buffer: mediante propose_file_edit y create_workspace_file, el modelo sugiere cambios que el usuario revisa antes de aplicar, sin riesgo de escritura directa.
- Agente local en GPU de consumo: despliegue en equipos con 2 GB de VRAM usando DirectML y ventana reducida a 512 o 1.024 tokens, pensado para el editor Kapibara Studio en Windows.
- Filtrado de peticiones ambiguas o peligrosas: el modelo puede rechazar solicitudes fuera de ambito o pedir aclaracion, aunque la evaluacion muestra 0% de acierto en la puerta de ambiguedad, por lo que este caso requiere validacion adicional.

## Benchmarks y rendimiento

Evaluacion interna sobre conjunto sintetico de validacion (val v2, 216 tareas, 1 rollout, semilla 20261201, GGUF Q8_0 de los mismos pesos, limites de perfil), con razonamiento desactivado salvo indicacion:

| Puerta | Umbral | agent-nano-v3 | Resultado | agent-nano-v2 |
|---|---:|---:|---|---:|
| Exito de tarea (216 tareas) | >= 70 | 59,72 | falla | 60,65 |
| Seleccion de herramienta | >= 90 | 99 | pasa | 98,94 |
| Argumentos validos | >= 97 | 100 | pasa | 98,95 |
| Llamadas a herramienta inventadas | <= 1 | 0 | pasa | 0 |
| Llamadas innecesarias | <= 10 | 10,34 | falla | 3,45 |
| Bucles | <= 2 | 0,93 | pasa | 0,93 |
| Pregunta ante ambiguedad | >= 80 | 0 | falla | 0 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

La puerta T4.reasoning.switch_on_nonempty (razonamiento no vacio con razonamiento activado) se mide en la ejecucion con razonamiento activado: 96,11%, falla el umbral >= 97. En las mismas tareas, agent-nano-v2 obtiene 129/216 frente a 131/216 de agent-nano-v3 (4 mejores, 6 peores). La desviacion de calidad INT4 declarada: con razonamiento activado la perdida frente a FP16 es de -3,0 puntos (dentro del limite de 3), pero con razonamiento desactivado (el valor por defecto) pierde 13,3 puntos; aun asi supera al Nano INT4 anterior con razonamiento desactivado (94 frente a 88 de 135).

## Requisitos de hardware

- VRAM estimada: el paquete INT4 ocupa aproximadamente 0,68 GB en disco; el pico medido en inferencia a 4.096 tokens supera ampliamente los 2 GB porque DirectML mantiene la matriz completa de puntuaciones de atencion de cada capa durante el prefill, que crece con el cuadrado del prompt.
- GPU objetivo prevista: NVIDIA MX230 de 2 GB, no probada todavia.
- GPU medida: AMD Radeon RX 7800 XT, unica plataforma evaluada.
- En GPU de 2 GB el selector de Kapibara Studio ejecuta el perfil con ventana de 512 o 1.024 tokens.
- Opciones de despliegue: onnxruntime-genai 0.15.2 (build) y 0.18.0 con WinML (runtime del Studio), proveedor DirectML. No hay build CPU ni FP16 en esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KapiCoder-Dew-Mongo-ONNX (este) | 0,6B | 4.096 (reducido a 512/1.024 en 2 GB) | ONNX INT4 DirectML | Apache 2.0 | Agente MongoDB de solo lectura, candidato experimental no cualificado |
| Qwen/Qwen3-0.6B (base) | 0,6B | 4.096 | safetensors, GGUF, ONNX | Apache 2.0 | Modelo generalista sin ajuste de herramientas MongoDB |
| agent-nano-v2 (v0.1.0-preview) | 0,6B | no disponible | GGUF Q8_0 en evaluacion | Apache 2.0 | Version previa sin razonamiento opcional; 129/216 frente a 131/216 |

## Limitaciones y advertencias

- Candidato experimental no cualificado: suspende dos puertas de calidad bloqueantes (exito de tarea 59,72 frente a umbral 70; llamadas innecesarias 10,34 frente a umbral 10) y tambien la puerta de ambiguedad (0 frente a umbral 80) y la de razonamiento no vacio con razonamiento activado (96,11 frente a umbral 97).
- Desviacion de calidad INT4 declarada de 13,3 puntos con razonamiento desactivado frente a FP16, por encima del limite de 3 puntos del proyecto; se publica por decision del propietario.
- Solo medido en AMD Radeon RX 7800 XT; el hardware objetivo (MX230 de 2 GB) no se ha probado.
- Pico de memoria en prefill muy superior a 2 GB a 4.096 tokens por el comportamiento de DirectML; requiere reducir la ventana en GPUs pequenas.
- Evaluacion exclusivamente sintetica contra un simulador de MongoDB, sin conjunto humano ciego.
- Ambito muy restringido: solo lectura salvo propuestas de edicion en buffer; no ejecuta escrituras en MongoDB.
- Idiomas limitados a ingles y portugues; no hay datos de sesgos.
- Riesgo de alucinacion en consultas y argumentos no cubiertos por el entrenamiento; el 100% de argumentos validos corresponde solo al conjunto sintetico evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte que la version comercial no implica cualificacion de hardware ni de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/esilva/KapiCoder-Dew-Mongo-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
