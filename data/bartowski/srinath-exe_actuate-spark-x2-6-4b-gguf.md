# bartowski/srinath-exe_Actuate-Spark-X2.6-4B-GGUF

## Resumen

Actuate-Spark-X2.6-4B es un modelo de lenguaje de 4.112 millones de parametros (4B) afinado especificamente para agentes de voz telefonicos. Desarrollado por srinath-exe y cuantizado por bartowski, el modelo parte de Spark-X2.6-4B y se ha especializado mediante LoRA en una tarea muy concreta: decidir que herramienta de negocio invocar en cada turno del interlocutor y responder con una o dos frases cortas que puedan leerse en voz alta. Esta orientacion lo aleja de los asistentes genericos y lo acerca a los sistemas de atencion al cliente automatizada por telefono.

La relevancia del modelo radica en su especializacion y su tamano reducido. Con 4B parametros y cuantizaciones que bajan hasta los 2,46 GB, puede desplegarse en hardware modesto, incluidos equipos de consumo, lo que facilita su integracion en infraestructuras de telefonia y centros de contacto con requisitos de latencia y coste ajustados. El entrenamiento se ha apoyado en el dataset nvidia/When2Call, orientado a la decision de cuando invocar funciones.

La ficha corresponde a la version GGUF publicada por bartowski, generada con llama.cpp (release b12951) e imatrix, lo que ofrece un abanico amplio de cuantizaciones para distintos equilibrios entre calidad y tamano. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre Spark-X2.6-4B); detalles internos no disponibles |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S (y otras en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de 4B parametros obtenido mediante fine-tuning LoRA sobre Spark-X2.6-4B. La model card no detalla la arquitectura interna del checkpoint base (numero de capas, dimensiones, tipo de atencion ni longitud de contexto nativa), por lo que esos datos deben considerarse no disponibles. El entrenamiento se ha orientado a una tarea de agente conversacional: seleccion de herramientas y generacion de respuestas breves aptas para sintesis de voz.

El dataset declarado es nvidia/When2Call, centrado en la decision de cuando invocar una funcion durante una conversacion. El modelo incorpora un canal de razonamiento con etiquetas think y un parametro de control denominado thinking_effort (valores low y high) que regula cuanto razona el modelo antes de responder. No se documenta el volumen de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. Las cuantizaciones GGUF se generaron con llama.cpp b12951 e imatrix, sin decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a turnos cortos de una o dos frases.
- Tool calling y function calling: el modelo selecciona que funcion invocar en cada turno del usuario, con definiciones de herramientas en formato JSON dentro del prompt.
- Razonamiento controlado mediante el parametro thinking_effort (low/high) en un canal de pensamiento separado de la respuesta.
- Respuestas optimizadas para lectura en voz alta (sintesis de voz) en el contexto de agentes telefonicos.
- Soporte de conversaciones multi-turno con contexto de sistema y definiciones de herramientas.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo decide en cada turno que herramienta de negocio invocar (consultar pedidos, cambiar direcciones, abrir incidencias) y responde con frases breves que un sintetizador de voz puede leer al cliente.
- Enrutamiento de llamadas: a partir de lo que dice el interlocutor, el modelo selecciona la funcion adecuada para derivar la llamada al departamento correcto, apoyandose en su entrenamiento con When2Call.
- Consulta de estado de pedidos por voz: integrado con una funcion de consulta de pedidos, el modelo responde con el estado actual en una o dos frases, adecuado para IVR conversacional.
- Gestion de citas y reservas: el modelo invoca funciones de creacion o modificacion de citas y confirma al usuario en lenguaje natural y conciso.
- Verificacion de identidad y recogida de datos: el modelo guia al interlocutor en la recogida de datos necesarios, invocando funciones de validacion paso a paso.
- Despliegue en hardware de consumo para prototipos: con cuantizaciones de 2,46 a 2,83 GB, permite prototipar agentes de voz en portatiles o equipos con GPU modesta antes de escalar a produccion.
- Soporte a agentes humanos con sugerencias en tiempo real: el modelo puede proponer la siguiente accion o respuesta breve a un agente humano durante una llamada, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q4_K_M (2,63 GB de pesos), unos 3,5-4 GB con Q5_K_M (3,15 GB), en torno a 4,5 GB con Q6_K (3,61 GB) y unos 9-10 GB con bf16 (8,23 GB), considerando margen para contexto y overhead.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para bf16 y despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de endpoints; el formato GGUF es directamente utilizable en llama.cpp y Ollama. vLLM y TGI requeririan los pesos en safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Actuate-Spark-X2.6-4B (este) | 4B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en agentes de voz y tool calling |
| Modelos generalistas de 3-4B (p. ej. familias Llama, Qwen, Phi) | 3-4B | variable | variable | GGUF, safetensors | Uso general; no especializados en voz ni en seleccion de herramientas |
| Modelos de tool calling de mayor tamano (7B-8B) | 7-8B | variable | variable | GGUF, safetensors | Mayor calidad potencial, mayor coste de inferencia |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta afinado para agentes de voz telefonicos y seleccion de herramientas; su rendimiento en tareas genericas de texto, codigo o matematicas puede ser limitado.
- Solo ingles: no se declara soporte de otros idiomas, por lo que su uso en castellano u otras lenguas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede invocar herramientas inexistentes o responder con informacion incorrecta; en produccion conviene validar las llamadas a funciones.
- Longitud de contexto no documentada: se desconoce la ventana nativa, lo que dificulta planificar conversaciones largas o prompts con muchas definiciones de herramientas.
- Respuestas deliberadamente cortas: la orientacion a frases breves para voz puede ser una limitacion en aplicaciones que requieran explicaciones detalladas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset nvidia/When2Call para usos concretos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la informacion disponible, por lo que se recomienda evaluacion propia antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/srinath-exe_Actuate-Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/srinath-exe/Actuate-Spark-X2.6-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- llama.cpp (release b12951): https://github.com/ggml-org/llama.cpp/releases/tag/b12951
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
