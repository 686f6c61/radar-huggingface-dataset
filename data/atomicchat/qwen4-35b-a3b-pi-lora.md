# AtomicChat/Qwen4-35B-A3B-Pi-LoRA

## Resumen

Qwen4-35B-A3B-Pi-LoRA es un adaptador LoRA (PEFT) entrenado por el equipo de Atomic Chat sobre el modelo base Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de la familia Qwen. El adaptador se entrena especificamente para mejorar el comportamiento del modelo como agente de codificacion dentro de Pi, el agente de programacion de Atomic Chat, mediante aprendizaje por refuerzo (reinforcement learning) sobre tareas de resolucion de problemas de software en terminal.

El modelo base tiene 35B parametros totales con aproximadamente 3B activos por token (de ahi el sufijo A3B), lo que lo situa en la categoria de MoE eficiente: mucha capacidad almacenada pero coste de inferencia bajo por token. El adaptador no cambia la arquitectura ni el tokenizador, solo ajusta dos proyecciones internas mediante LoRA, que despues se fusionan en los GGUF publicados.

La relevancia de esta ficha es doble: por un lado documenta un caso real de adaptacion de un modelo open weight para tareas agenticas de codigo; por otro, el autor publica cinco builds GGUF con el adaptador ya fusionado (desde IQ1 hasta Q6_K), lo que facilita el despliegue local en hardware de consumo. La licencia Apache 2.0 del adaptador permite uso comercial sin restricciones adicionales, siempre que se respete la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), adaptador LoRA sobre Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables no especificado |
| Parametros activos | ~3B por token (heredado del modelo base A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa 16384 tokens) |
| Tipos de cuantizacion | GGUF: AD-IQ1-Quality, AD-IQ2-Quality-v3, AD-IQ4_XS, AD-Q4-Quality, AD-Q6_K; safetensors del adaptador en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (builds con adaptador fusionado) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y unos 3B activos por token. El entrenamiento es de reinforcement learning dentro de Pi, el agente de codificacion de Atomic Chat, y el resultado publicado corresponde al step 070 del proceso. No se especifica en la informacion disponible el algoritmo exacto de RL (PPO, GRPO u otro), el numero de tokens de entrenamiento ni la composicion del dataset. El adaptador solo modifica dos proyecciones del modelo base, que en los GGUF publicados aparecen ya fusionadas con escala 1; cargar el adaptador por separado sobre esos GGUF aplicaria la actualizacion dos veces.

La innovacion principal no esta en la arquitectura, sino en el enfoque de entrenamiento: se optimiza el modelo para el bucle completo de un agente de terminal (leer ficheros, ejecutar comandos, interpretar errores, iterar), no solo para generar codigo aislado. Los datos de evaluacion del autor apuntan a mejoras en tasa de exito de tareas y en tiempo de ejecucion por tarea, lo que sugiere que el RL premia tanto la correccion como la eficiencia del agente.

## Capacidades

- Generacion de codigo y resolucion de problemas de software en entornos de terminal.
- Razonamiento multi-paso orientado a agentes (planificacion, ejecucion de comandos, correccion de errores).
- Integracion con el agente Pi de Atomic Chat como harness de codificacion.
- Soporte de modo de razonamiento con esfuerzo configurable (el autor menciona `xhigh` en sus evaluaciones).
- Capacidades heredadas del modelo base Qwen4-35B-A3B (generacion de texto, matematicas, multilingue), aunque no se detallan en la informacion disponible.
- Tool calling y function calling: no confirmado explicitamente en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Agente de codificacion en terminal: el adaptador esta entrenado dentro de Pi para tareas de edicion y ejecucion de codigo, por lo que encaja en flujos donde el modelo debe leer ficheros, lanzar comandos y corregir errores de forma autonoma.
- Resolucion de issues en repositorios: el autor evalua sobre issues de Open Library y SWE-bench Pro, de modo que el modelo es adecuado para pipelines que reciben un issue y deben producir un parche verificado.
- Automatizacion de tareas de mantenimiento: con un contexto de 16k tokens en el ejemplo de despliegue, puede manejar sesiones de refactorizacion acotadas sobre un subconjunto de ficheros.
- Despliegue local en estaciones de trabajo: los builds GGUF desde 21 GB permiten ejecutar el modelo en equipos con GPU de consumo alta o en configuraciones con offload parcial.
- Evaluacion de agentes de codigo: util como referencia para comparar estrategias de RL frente al modelo base en tareas held-out con varias semillas.
- Prototipado de asistentes de programacion: la licencia Apache 2.0 y la disponibilidad de GGUF facilitan integrarlo en herramientas internas sin coste de licencia.
- Investigacion en RL para agentes: el adaptador sirve como punto de partida para estudiar como el RL sobre tareas de terminal afecta al comportamiento del modelo base.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Pi LoRA step 070 | Diferencia |
|---|---|---|---|
| UltraTerminal (32 tareas held-out, 3 semillas) | 79/96 (82,3%) | 85/96 (88,5%) | +6,25 puntos porcentuales |
| SWE-bench Pro (4 issues de Open Library, esfuerzo `xhigh`) | 4/4 resueltos, 10 min 25 s de media | 4/4 resueltos, 7 min 00 s de media | -32,9% de tiempo por tarea |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Los builds GGUF van de 21,20 GB (AD-IQ1-Quality) a 53,51 GB (AD-Q6_K); el recomendado AD-Q4-Quality ocupa 35,92 GB en disco.
- GPU recomendadas: para el build Q4 completo se necesita una GPU con 40-48 GB de VRAM (A100 40GB, A6000, L40S) o bien offload parcial. Los builds IQ1 e IQ2 pueden caber en GPUs de 24 GB con contexto reducido.
- GPU de consumo: posible en RTX 4090 (24 GB) con cuantizaciones IQ1/IQ2 y contexto limitado; en RTX 3090 similar. El build Q4 requiere offload a RAM o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (`llama-server`) segun el ejemplo del autor; tambien vLLM o TGI para el adaptador PEFT sobre el modelo base en precision completa, y Ollama si se publica el GGUF correspondiente.
- Latencia y throughput: no disponibles de forma sistematica; el autor reporta una reduccion del 32,9% en tiempo de ejecucion por tarea en su evaluacion de agente, no de inferencia pura.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Pi-LoRA (este) | 35B + LoRA | ~3B | no disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen4-35B-A3B-Uncensored-GGUF | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes de tamano o tarea equivalente.

## Limitaciones y advertencias

- El adaptador esta especializado en tareas de agente de codigo dentro de Pi; su rendimiento fuera de ese harness puede diferir del reportado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo elimina.
- Los benchmarks del autor son de escala reducida (32 tareas, 4 issues) y no deben extrapolarse sin validacion propia.
- No se especifica la longitud de contexto nativa del modelo base; el ejemplo de despliegue usa 16384 tokens, lo que puede limitar tareas sobre repositorios grandes.
- Los GGUF publicados llevan el adaptador fusionado: cargar el adaptador por separado sobre ellos duplica la actualizacion.
- La licencia Apache 2.0 del adaptador no sustituye a la del modelo base; conviene verificar la licencia de Qwen4-35B-A3B antes de uso comercial.
- El repositorio ocupa 204,3 GB por incluir todas las cuantizaciones; descargar solo el build necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Version MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Coleccion Qwen4 de Atomic Chat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Version Uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- App Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
