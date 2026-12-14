# esilva/KapiCoder-Mongo-Agent-Lite-ONNX

## Resumen

KapiCoder-Mongo-Agent-Lite-ONNX es un ajuste fino por LoRA del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario esilva para el editor Kapibara Studio. Su funcion es actuar como agente local especializado en MongoDB: el modelo recibe peticiones en lenguaje natural y responde generando llamadas a herramientas (tool calls) que el editor ejecuta contra una base de datos MongoDB, sin que el modelo ejecute escrituras por si mismo. Se distribuye unicamente como build ONNX cuantizado a INT4 para el proveedor DirectML de onnxruntime-genai, pensado para GPUs de consumo en Windows.

El modelo parte de Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e), se fusiona en bf16 y se exporta a ONNX con cuantizacion INT4 k-quant mixta (MatMulNBits, bloque 32, capas sensibles en INT8). La ventana de contexto configurada es de 4.096 tokens y el repositorio ocupa aproximadamente 1,9 GB. La licencia es Apache 2.0, heredada del modelo base.

Es relevante ahora porque ejemplifica el patron de agentes locales de codigo abierto para dominios verticales concretos (en este caso, administracion de MongoDB) con despliegue en hardware de consumo. No obstante, el propio autor lo publica como candidato no cualificado: falla uno de sus gates bloqueantes de calidad y solo se ha medido en una AMD Radeon RX 7800 XT, no en el hardware objetivo (NVIDIA RTX 3060 de 6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ONNX para onnxruntime-genai con proveedor DirectML |
| Parametros totales | 1,7 mil millones (heredados de Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (ventana configurada en genai_config.json) |
| Tipos de cuantizacion | INT4 k-quant mixta (MatMulNBits, bloque 32, capas sensibles en INT8); no hay build FP16 ni CPU en esta release |
| Idiomas soportados | ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), runtime onnxruntime-genai 0.15.2 para el build; carga con onnxruntime-genai 0.18.0 (WinML) |

## Arquitectura y entrenamiento

La base es Qwen3-1.7B, un transformer decoder-only denso de 1,7 mil millones de parametros con atencion causal estandar y tokenizador Qwen3. Sobre esa base se aplico un ajuste fino LoRA (run agent-lite-v1) orientado al contrato de agente local-agent-qwen3-v1, que define un formato ChatML con herramientas y llamadas representadas como JSON estilo Hermes dentro de etiquetas tool_call. El checkpoint se fusiono en bf16 y se exporto a ONNX con onnxruntime-genai 0.15.2, aplicando cuantizacion INT4 k-quant mixta con capas sensibles preservadas en INT8.

El entrenamiento se realizo con datos sinteticos generados contra un simulador de MongoDB, segun indica la model card. No se detalla el volumen de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica principal no esta en la arquitectura sino en el empaquetado: un artefacto autocontenido con manifiestos de integridad (SHA-256 por fichero), metadatos de perfil para el editor y limites de perfil embebidos (4 llamadas a herramientas por turno, 4.096 bytes por resultado de herramienta, 512 tokens de respuesta por paso).

## Capacidades

- Generacion de texto y razonamiento breve, con modo de razonamiento opcional (etiquetas think) desactivado por defecto y presupuesto de 256 tokens por generacion (maximo 512) y 1.024 por turno.
- Llamada a herramientas (tool calling) segun el contrato local-agent-qwen3-v1, con 11 herramientas definidas: list_connections, list_databases, list_collections, get_cached_schema, get_indexes, get_search_indexes, get_workspace_context, get_query_results, get_query_diagnostics, propose_file_edit y create_workspace_file.
- Seleccion de herramientas con alta precision medida internamente (99,28% en validacion) y argumentos validos en el 99,64% de los casos.
- Razonamiento multi-paso acotado: hasta 4 llamadas a herramientas por turno, con deteccion de bucles baja (0,46 de media).
- Capacidades multilingues limitadas a ingles y portugues, segun la model card.
- No se declaran capacidades de vision, audio ni generacion de codigo general; el foco es la interaccion con MongoDB y la edicion de ficheros en el buffer del editor.

## Casos de uso

- Asistencia a la exploracion de bases de datos MongoDB: el modelo encadena list_connections, list_databases y list_collections para responder a preguntas como que bases y colecciones existen en una instancia, usando solo herramientas de lectura.
- Diagnostico de esquemas e indices: mediante get_cached_schema, get_indexes y get_search_indexes, el agente puede resumir la estructura de una coleccion y senalar indices existentes o ausentes ante una consulta del usuario.
- Analisis de resultados de consultas: con get_query_results y get_query_diagnostics, el modelo interpreta salidas de consultas y explica diagnosticos (por ejemplo, por que una consulta no usa un indice), manteniendo el contexto dentro de la ventana de 4.096 tokens.
- Edicion asistida de ficheros en el editor: propose_file_edit y create_workspace_file permiten al agente proponer cambios que el usuario revisa en el buffer; el modelo nunca escribe directamente en disco ni en MongoDB.
- Agente local en estaciones de trabajo Windows con GPU de consumo: el build DirectML INT4 esta pensado para ejecutarse en el propio equipo del desarrollador sin depender de la nube, con una huella de pesos de unos 1,9 GB.
- Integracion en un IDE o editor especializado: el contrato de herramientas y los limites de perfil permiten incrustar el modelo en flujos de trabajo de administracion de datos con intervencion humana obligatoria en las escrituras.
- Prototipado de agentes verticales: sirve como referencia de empaquetado ONNX con cuantizacion mixta y manifiestos de integridad para equipos que quieran replicar el patron en otros dominios.

## Benchmarks y rendimiento

Los datos proceden de evaluacion interna sintetica contra un simulador de MongoDB; no hay conjunto ciego escrito por humanos.

Gates de calidad sobre validacion v2 (216 tareas, 1 rollout, semilla 20261201, pesos GGUF Q8_0 del mismo checkpoint, limites de perfil), comparados con agent-v2 (4B):

| Gate | Umbral | agent-lite-v1 | Resultado | agent-v2 |
|---|---:|---|---:|---:|
| Exito de tarea (val v2, 216 tareas) | >= 70 | 69,91 | falla | 62,04 |
| Seleccion de herramienta | >= 90 | 99,28 | pasa | 98,6 |
| Argumentos validos | >= 97 | 99,64 | pasa | 97,19 |
| Llamadas a herramientas inventadas | <= 1 | 0 | pasa | 0,28 |
| Llamadas innecesarias | <= 10 | 3,45 | pasa | 10,34 |
| Bucles | <= 2 | 0,46 | pasa | 0,93 |
| Pregunta ante peticion ambigua | >= 80 | 0 | falla | 0 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

El gate T4.reasoning.switch_on_nonempty (razonamiento no vacio con el modo activado) se midio en la ejecucion con razonamiento activo: 98,29% (pasa, umbral >= 97). Frente a agent-v2: 151/216 frente a 134/216 (33 mejores, 16 peores, McNemar exacto p = 0,021); dentro del alcance del perfil, 135/161 tareas.

Bake-off KapiLab con paquetes ONNX (45 tareas x semillas 7/11/13, contexto 4.096, razonamiento desactivado, AMD Radeon RX 7800 XT, onnxruntime-genai 0.18.0):

| Paquete | Superadas | Delta frente a FP16 (puntos) |
|---|---|---|
| FP16 del mismo checkpoint (no publicado) | 117/135 (38/40/39) | — |
| Este build (dml-int4-kqm) | 109/135 (37/36/36) | -5,9 |
| INT4 bloque 32 (dml-int4-b32, no publicado) | 97/135 (32/32/33) | -14,8 |
| INT4 k-quant (dml-int4-kq, no publicado) | 101/135 (35/34/32) | -11,9 |

Memoria medida (AMD Radeon RX 7800 XT 16 GB, Windows 11, onnxruntime-genai 0.18.0, proceso nuevo, prompt llenando la ventana, en MiB):

| Ventana (tokens) | Pico GPU dedicada | Pico GPU compartida |
|---|---:|---:|
| 2.048 | 4.054 | 974 |
| 4.096 | 10.948 | 331 |
| 8.192 | 15.935 | 8.899 |

El pico proviene del prefill (atencion DirectML), no de los pesos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun medicion del autor, 4.054 MiB de pico dedicado a 2.048 tokens de ventana, 10.948 MiB a 4.096 tokens y 15.935 MiB a 8.192 tokens. Los pesos ocupan unos 1,9 GB; el pico lo domina el prefill.
- GPU objetivo declarada: NVIDIA RTX 3060 de 6 GB, aunque a la ventana recomendada de 4.096 tokens el pico medido supera los 6 GB, por lo que en esa GPU el selector del editor baja a 2.048 tokens o recurre al perfil Nano.
- GPU medidas: AMD Radeon RX 7800 XT de 16 GB con DirectML. No hay mediciones publicadas en GPUs NVIDIA ni en CPU.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas para ventanas de 2.048 tokens; para 4.096 tokens conviene disponer de 12 GB o mas.
- Opciones de despliegue: onnxruntime-genai con proveedor DirectML (build publicado, runtime 0.18.0/WinML). No hay build CPU ni FP16 en esta release; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Agent-Lite-ONNX | 1,7B | 4.096 | 69,91% exito en val v2 interna; 109/135 en bake-off INT4 | Apache 2.0 | ONNX INT4 DirectML |
| Qwen3-1.7B (base) | 1,7B | hasta 32.768 (segun modelo base) | no evaluado en las tareas del agente | Apache 2.0 | safetensors, GGUF, ONNX |
| agent-v2 (4B, agente por defecto del proyecto) | 4B | no disponible | 62,04% exito en val v2; 151/216 tareas | no disponible | no disponible en esta ficha |

El modelo base Qwen3-1.7B no esta especializado en tool calling para MongoDB, por lo que la comparacion directa en las tareas del agente no se ha publicado. agent-v2 supera a este build en exito global (151 frente a 134 tareas) pese a obtener peor puntuacion en el gate de validacion v2 (62,04 frente a 69,91), lo que refleja la diferencia entre conjuntos de evaluacion.

## Limitaciones y advertencias

- Estado de publicacion: preview experimental, candidato no cualificado. Falla el gate bloqueante T4.task_success_overall (69,91 frente al umbral de 70).
- Falla tambien el gate de preguntar ante peticiones ambiguas (0 frente a umbral de 80): el modelo no solicita aclaraciones cuando la peticion es ambigua.
- Desviacion de calidad declarada: el build INT4 pierde 5,9 puntos frente al FP16 del mismo checkpoint, por encima del limite de 3 puntos que fija el propio proyecto.
- Solo se ha medido en una AMD Radeon RX 7800 XT de 16 GB; el hardware objetivo (RTX 3060 de 6 GB) no se ha probado.
- Evaluacion unicamente sintetica contra un simulador de MongoDB, sin conjunto ciego escrito por humanos; los resultados pueden no transferirse a datos reales.
- Idiomas limitados a ingles y portugues; no se declara soporte de castellano.
- Riesgo de alucinacion en llamadas a herramientas y argumentos no eliminado por completo, aunque las metricas internas reportan 0 llamadas inventadas en el conjunto de validacion.
- Ventana de contexto de 4.096 tokens, insuficiente para esquemas o resultados de consultas extensos; el editor reduce la ventana o cambia de perfil cuando no cabe en memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de preview y los gates fallidos desaconsejan su uso en produccion sin validacion adicional.
- Solo hay build DirectML INT4; no hay artefacto CPU ni FP16, lo que limita el despliegue a entornos Windows con GPU compatible con DirectML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Agent-Lite-ONNX
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de onnxruntime-genai: https://github.com/microsoft/onnxruntime-genai
- Documentacion de DirectML: https://learn.microsoft.com/en-us/windows/ai/directml/dml
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios del proyecto Kapibara Studio ni demos adicionales.
