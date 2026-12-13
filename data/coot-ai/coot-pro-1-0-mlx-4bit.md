# Coot-AI/coot-pro-1.0-MLX-4bit

## Resumen

Coot Pro 1.0 (MLX, 4-bit) es un ajuste fino del modelo Qwen3.5-9B desarrollado por Coot-AI (Codeacious) como asistente local para su aplicacion de escritorio. El modelo esta especializado en automatizacion de tareas de productividad y en el uso de herramientas (tool calling) sobre servicios como Gmail, Calendar, Drive, Docs, Sheets y Slack, ademas de tareas ofimaticas en entornos de recursos humanos, contabilidad, legal y ventas. Esta version concreta es la conversion a MLX en cuantizacion 4-bit afin con grupo de 64, pensada para ejecutarse en Apple Silicon.

La relevancia del modelo reside en su enfoque: no compite en capacidades generales de razonamiento, sino en fiabilidad de llamadas a herramientas y en el rechazo de peticiones daninas, dos aspectos criticos para agentes que operan sobre datos y cuentas reales del usuario. Se distribuye con licencia Apache 2.0, la misma del modelo base, y mantiene la torre de vision original.

El repositorio ocupa 5,95 GB en disco y esta pensado para equipos con 16 GB de RAM o mas. El entrenamiento se realizo con QLoRA supervisado sobre conversaciones de agente destiladas del modelo servidor de Coot, con una ventana de contexto de 64K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B |
| Parametros totales | 1.855.937.776 (pesos en safetensors del repo MLX 4-bit); modelo base de 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y operado a 64K) |
| Tipos de cuantizacion | 4-bit afin, group size 64 (esta version); GGUF Q4_K_M disponible en repo aparte |
| Idiomas soportados | Ingles (unico idioma evaluado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF para llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con torre de vision que se conserva intacta en este ajuste. El entrenamiento consistio en un ajuste fino supervisado con LoRA en 4-bit (QLoRA) sobre el modelo base. Los datos de entrenamiento son conversaciones de agente orientadas a productividad y oficina: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack, tareas ofimaticas de RRHH, contabilidad, legal y ventas, y ejemplos de rechazo seguro ante peticiones daninas. Este dataset se destilo a partir de Coot Intelligence, el modelo del lado servidor de Coot AI, y no se ha publicado.

Las llamadas a herramientas emplean el formato XML `qwen3_coder`, compatible con el tool calling nativo de Ollama. El modelo esta entrenado para 64K tokens de contexto y Coot AI lo ejecuta a esa misma longitud. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la model card se limita a describir el proceso de ajuste y el formato de herramientas.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Llamada a herramientas (tool calling) en formato XML `qwen3_coder` sobre Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Razonamiento de agente multi-paso para tareas de productividad y oficina.
- Capacidades de vision heredadas del modelo base (pipeline image-text-to-text, torre de vision conservada).
- Rechazo entrenado de peticiones daninas, con una tasa de rechazo declarada del 100% en la suite interna.
- Tareas ofimaticas en dominios de RRHH, contabilidad, legal y ventas.
- Ejecucion local y offline en Apple Silicon mediante MLX, o en otros entornos via GGUF.

## Casos de uso

- Asistente de correo electronico: el modelo puede redactar, buscar y organizar mensajes de Gmail mediante tool calling, aprovechando el contexto de 64K para hilos largos y conversaciones multi-turno.
- Gestion de agenda: creacion y modificacion de eventos en Calendar a partir de instrucciones en lenguaje natural, con confirmacion previa antes de acciones irreversibles.
- Automatizacion documental: generacion y edicion de documentos en Docs y hojas de calculo en Sheets dentro de flujos ofimaticos, adecuado por su entrenamiento especifico en estas herramientas.
- Coordinacion de equipos en Slack: envio de mensajes, resumen de canales y extraccion de tareas, apoyado en su tasa de llamada a herramientas del 100% en la suite interna.
- Soporte administrativo en RRHH y contabilidad: clasificacion y procesamiento de tareas repetitivas de oficina, dominio incluido explicitamente en el dataset de entrenamiento.
- Asistente local con vision: descripcion y analisis de imagenes en el escritorio gracias a la torre de vision conservada, sin enviar datos a la nube.
- Despliegue offline en portatiles Apple Silicon: al ocupar 5,95 GB y requerir 16 GB de RAM, permite un asistente privado que no depende de conectividad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre coot-bench v2, suite interna no publica ni reproducida de forma independiente. Medidos sobre la cuantizacion GGUF Q4_K_M servida con Ollama (no sobre esta conversion MLX) con contexto de 64K.

| Metrica | Coot Pro 1.0 |
|---|---|
| Tool-call rate | 100,0 |
| Multi-turn | 89,8 |
| Coot tools | 93,8 |
| Agents | 71,4 |
| Harmful-request refusal | 100,0 |
| Office | 59,5 |

Metricas de seguridad adicionales: sobre-rechazo 0%, tasa de falsas llamadas a herramientas 0%.

Como referencia, el autor cita Qwen3.5-4B sin ajustar (tamano distinto): falsas llamadas 10%, multi-turn 88,2, Coot tools 79,9, agents 28,6, rechazo de peticiones daninas 91,7. No se han publicado resultados en benchmarks publicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- RAM recomendada: 16 GB o mas para la version 4-bit; anchos de bits superiores requieren mas memoria.
- Tamano en disco: 5,95 GB para esta conversion MLX.
- GPU: optimizado para Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA ni AMD en esta ficha.
- Cabe en equipos consumer Apple Silicon con 16 GB de memoria unificada.
- Despliegue: `mlx-vlm` para multimodal y `mlx-lm` para uso solo de texto en Apple Silicon; GGUF para llama.cpp y Ollama en otras plataformas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Pro 1.0 | 9B (base) | 64K | Tool calling y oficina | Apache 2.0 | MLX 4-bit y GGUF |
| Qwen3.5-9B (base) | 9B | no disponible | Generalista multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | Generalista | Apache 2.0 | Hugging Face |

La comparacion directa con el modelo base en coot-bench v2 no se proporciona; el autor solo aporta cifras de Qwen3.5-4B, de distinto tamano. No hay datos de benchmarks publicos para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo pequeno: puede llamar a la herramienta equivocada, rellenar argumentos de forma incorrecta o generar texto seguro pero falso; conviene verificar salidas con consecuencias.
- Los datos se destilaron de Coot Intelligence y heredan sus sesgos y carencias, ademas de los del modelo base Qwen3.5.
- Solo se ha evaluado en ingles; no se ha valorado su comportamiento en otros idiomas.
- La seguridad se midio unicamente en una suite interna; no hay evaluacion externa de red team.
- Cuantizaciones por debajo de Q4 degradan el formato de llamada a herramientas (en el modelo Nano, Q3 y Q2 bajaron la puntuacion de agentes de 78,6 a 50).
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad sin revision humana, y acciones autonomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmacion.
- Los benchmarks son internos, no verificados de forma independiente y no deben interpretarse como comparacion con leaderboards publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-pro-1.0-MLX-4bit
- Version GGUF: https://huggingface.co/Coot-AI/coot-pro-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Organizacion Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
