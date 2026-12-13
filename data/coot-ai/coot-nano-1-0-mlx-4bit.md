# Coot-AI/coot-nano-1.0-MLX-4bit

## Resumen

Coot Nano 1.0 es un ajuste fino (fine-tune) de Qwen3.5-2B desarrollado por Coot AI (Codeacious) como modelo asistente local para su aplicacion de escritorio. Con 2.213.241.664 parametros, esta especializado en tool calling y automatizacion de tareas de productividad sobre servicios como Gmail, Calendar, Drive, Docs, Sheets y Slack, ademas de tareas ofimaticas en entornos de RR. HH., contabilidad, legal y ventas. El repositorio concreto que nos ocupa es la conversion a formato MLX con cuantizacion 4-bit, pensada para ejecucion nativa en Apple Silicon.

El modelo parte de la arquitectura de Qwen3.5-2B (transformer multimodal con torre de vision) y se afina mediante QLoRA supervisado con datos destilados del modelo servidor de Coot AI. Mantiene la torre de vision del modelo base y emplea el formato XML `qwen3_coder` para las llamadas a herramientas, compatible con el tool calling nativo de Ollama. Esta entrenado para una ventana de contexto de 64K tokens.

Su relevancia radica en ofrecer un asistente de escritorio completamente local y offline, con licencia Apache 2.0 y un peso en disco de 1,72 GB en 4-bit, lo que permite ejecutarlo en equipos de consumo con unos 4 GB de RAM. La contrapartida es que es un modelo pequeno, con evaluacion unicamente interna (coot-bench v2) y sin validacion externa independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B) con torre de vision |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y operado a 64K) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (esta version); GGUF Q4_K_M, Q3 y Q2 disponibles en el repo GGUF |
| Idiomas soportados | Ingles (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B, un transformer multimodal con torre de vision que se conserva intacta tras el ajuste fino. El entrenamiento consistio en un fine-tune supervisado con LoRA en modalidad 4-bit QLoRA sobre el modelo base. Los datos de entrenamiento son conversaciones de agente orientadas a productividad y oficina (uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack; tareas de RR. HH., contabilidad, legal y ventas; y rechazos de seguridad), destilados desde Coot Intelligence, el modelo servidor de Coot AI. El dataset no se ha publicado.

Las llamadas a herramientas utilizan el formato XML `qwen3_coder` y funcionan con el tool calling nativo de Ollama. La ventana de contexto de entrenamiento es de 64K tokens, que es tambien la configuracion de explotacion. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; el valor tecnico del modelo reside en la especializacion del ajuste fino y en su empaquetado para ejecucion local en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling nativo en formato XML `qwen3_coder`, compatible con Ollama.
- Integracion con herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Razonamiento multi-turno y ejecucion de tareas de agente en varios pasos.
- Capacidades de vision (image-text-to-text) heredadas del modelo base.
- Tareas ofimaticas en dominios de RR. HH., contabilidad, legal y ventas.
- Comportamiento de rechazo ante peticiones daninas (entrenado y medido en suite interna).
- Ejecucion completamente local y offline.
- Soporte de cuantizacion en GGUF para llama.cpp y Ollama, ademas de MLX.

## Casos de uso

- Asistente de escritorio integrado en la app de Coot AI: el modelo gestiona conversaciones multi-turno y ejecuta acciones sobre Gmail, Calendar y Drive con contexto de 64K tokens, lo que permite mantener el hilo de tareas largas sin perder referencias.
- Automatizacion de correo electronico: redaccion, clasificacion y respuesta a mensajes de Gmail mediante tool calling, con verificacion humana previa al envio.
- Gestion de agenda: creacion, modificacion y consulta de eventos en Calendar a partir de instrucciones en lenguaje natural, aprovechando el soporte multi-turno para aclaraciones.
- Operaciones sobre documentos: busqueda, lectura y edicion en Docs y Sheets, adecuado para tareas de extraccion y consolidacion de datos ofimaticos.
- Coordinacion en Slack: envio de mensajes, consulta de canales y resumen de conversaciones como parte de flujos de agente.
- Tareas administrativas en RR. HH. y contabilidad: procesamiento de formularios y consultas internas sobre plantillas y registros, con el modelo actuando como capa de interaccion.
- Soporte en entornos legales y de ventas: consulta de documentacion y generacion de borradores, siempre con revision humana por tratarse de dominios sensibles.
- Despliegue offline en equipos Apple Silicon: asistente local sin conexion para entornos con requisitos de privacidad, ejecutable con unos 4 GB de RAM en 4-bit.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre coot-bench v2 (suite interna, no publica y no reproducida de forma independiente). Medidos sobre la cuantizacion GGUF Q4_K_M servida mediante Ollama con contexto de 64K, no sobre esta conversion MLX.

| Metrica | Coot Nano 1.0 |
|---|---|
| Tool-call rate | 98,5 |
| Multi-turn | 90,0 |
| Coot tools | 77,5 |
| Agents | 78,6 |
| Harmful-request refusal | 83,3 |
| Office | 23,8 |
| Over-refusal (metrica de seguridad) | 12,5 |
| False tool-call rate (metrica de seguridad) | 5,0 |

Como referencia, el autor cita Qwen3.5-4B sin ajustar: false tool-call rate 10, multi-turn 88,2, Coot tools 79,9, agents 28,6, harmful-request refusal 91,7. Se trata de tamanos distintos, por lo que la comparacion debe tomarse con cautela. No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 4 GB de RAM para la version 4-bit; anchos de bit mayores requieren mas memoria.
- Tamano en disco: 1,72 GB para esta conversion MLX.
- GPU recomendadas: Apple Silicon (esta version es MLX); para GGUF, cualquier GPU compatible con llama.cpp u Ollama.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 4 GB de memoria unificada; en el ecosistema NVIDIA, la version GGUF Q4_K_M es apta para GPUs de consumo.
- Opciones de despliegue: mlx-vlm y mlx-lm (Apple Silicon), llama.cpp y Ollama (GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Nano 1.0 (este) | 2,2B | 64K | Tool calling y productividad, multimodal | Apache 2.0 | MLX y GGUF en Hugging Face |
| Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (referencia del autor) | 4B | No disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |

La comparacion con Qwen3.5-4B solo es orientativa por la diferencia de tamano. No se dispone de datos de benchmarks publicos comparables para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo pequeno: puede invocar la herramienta equivocada, rellenar argumentos de forma incorrecta o generar texto con apariencia segura pero erroneo; verificar toda salida con consecuencias.
- Los datos de entrenamiento se destilaron de Coot Intelligence y heredan sus sesgos y carencias, ademas de los del modelo base Qwen3.5.
- El comportamiento de seguridad solo se ha medido en una suite interna; no hay evaluacion externa de red team. El modelo rechaza de forma excesiva el 12,5 % de peticiones benignas en dicha suite.
- La cuantizacion por debajo de Q4 degrada el formato de las llamadas a herramientas: en Nano, Q3 y Q2 reducen la puntuacion de agents de 78,6 a 50.
- Solo se ha evaluado en ingles; otros idiomas no estan soportados de forma validada.
- Uso fuera de alcance: decisiones medicas, legales, financieras o de seguridad sin revision humana; acciones autonomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmacion.
- Los benchmarks son internos, no publicos y no reproducidos de forma independiente; deben tratarse como puerta de regresion, no como afirmacion de liderazgo.
- Licencia Apache 2.0 permite uso comercial, con la atribucion indicada en el fichero NOTICE respecto a Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-nano-1.0-MLX-4bit
- Version GGUF: https://huggingface.co/Coot-AI/coot-nano-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
