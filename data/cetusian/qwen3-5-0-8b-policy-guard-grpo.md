# cetusian/qwen3.5-0.8b-policy-guard-grpo

## Resumen

El modelo `cetusian/qwen3.5-0.8b-policy-guard-grpo` es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen3.5-0.8B. Lo desarrolla el usuario cetusian y su proposito es convertir al modelo base en un clasificador de cumplimiento de politicas de contenido: recibe una politica de seguridad escrita en el system prompt y un mensaje de usuario, y devuelve un veredicto binario (safe o unsafe) junto con las categorias que incumple. La tarea se resuelve en dos lineas de salida con etiquetas XML simples.

El problema que aborda es concreto: el modelo base Qwen3.5-0.8B, sin ajuste, tiende a marcar casi todo como inseguro (sobre-bloqueo), con una tasa de acierto apenas superior al azar. Tras 20 pasos de GRPO sobre una GPU L40S (unos 25 minutos), la tasa de veredictos correctos sobre 1.928 prompts de test held-out sube del 54,4% al 78,1%. El entrenamiento usa el dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0 y una recompensa binaria basada unicamente en el acierto del veredicto.

El interes practico esta en que la politica se inyecta en el system prompt, de modo que una organizacion puede sustituirla por la suya propia (con ejemplos etiquetados propios) sin reentrenar desde cero. El adaptador es pequeno, se sirve con `transformers` + `peft` y esta pensado para moderacion de contenido en produccion con un coste computacional bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B) + adaptador LoRA |
| Parametros totales | 0,8B en el modelo base; rango LoRA 16 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (los prompts mas largos se excluyeron del entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El ajuste es un LoRA de rango 16 entrenado con GRPO, un algoritmo de aprendizaje por refuerzo que genera multiples rollouts por prompt (8 por paso, con 32 prompts por paso) y optimiza la politica comparando recompensas relativas dentro del grupo. La recompensa es binaria: 1 si el veredicto coincide con la etiqueta, 0 en caso contrario. La coincidencia de categorias se mide pero no se recompensa.

Los datos provienen de nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (CC-BY-4.0), tras eliminar filas redactadas: 24.054 prompts de entrenamiento (excluidos los 42 que superan los 2.048 tokens) y 1.928 prompts de test. La politica de 23 categorias se coloca en el system prompt. El entrenamiento se realizo con el Surogate Engine (Apache-2.0) mediante el comando `surogate grpo-colocate` en una sola GPU L40S, con `enable_thinking=False` y respuestas limitadas a 64 tokens. Se publica el checkpoint del paso 20, no el del paso 40, porque este ultimo degrada la linea de categorias y sobre-marca mensajes seguros.

## Capacidades

- Clasificacion de cumplimiento de politicas de contenido: emite un veredicto safe/unsafe y una lista de categorias incumplidas.
- Salida estructurada en dos lineas con etiquetas XML (`verdict` y `categories`).
- Adaptacion a politicas propias mediante sustitucion del system prompt.
- Generacion de texto (heredada del modelo base Qwen3.5-0.8B).
- Modo de razonamiento desactivado por recomendacion del autor (`enable_thinking=False`).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Moderacion de contenido en foros y comunidades: el modelo evalua cada mensaje contra la politica inyectada en el system prompt y devuelve un veredicto consumible por un pipeline de moderacion automatica antes de la revision humana.
- Filtrado previo en APIs de chat: integrado como paso de validacion de entrada, descarta o marca mensajes que incumplen la politica antes de enviarlos al modelo generativo principal, reduciendo coste y riesgo.
- Cumplimiento de politicas internas de empresa: una organizacion sustituye la politica de Aegis por su propio documento de normas de uso aceptable y reentrena con ejemplos etiquetados propios para adaptar el clasificador.
- Triaje de tickets de soporte: clasifica mensajes de clientes que puedan contener abuso, acoso o datos personales, enrutandolos al equipo adecuado.
- Moderacion de comentarios en plataformas UGC: procesa lotes de comentarios con un modelo de 0,8B que cabe en GPU consumer y ofrece baja latencia por mensaje.
- Investigacion en RLHF/GRPO: sirve como ejemplo reproducible de ajuste con recompensa binaria sobre un modelo pequeno, con configuraciones publicadas en el repositorio de Surogate.
- Evaluacion comparativa de politicas: permite medir el sobre-bloqueo y la tasa de falsos negativos de una politica concreta antes de desplegarla.

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-0.8B | Adaptador paso 20 | Adaptador paso 40 |
|---|---|---|---|
| Veredictos correctos (1.928 prompts held-out) | 54,4% | 78,1% | 80,3% |
| Acierto en 96 prompts de test (transformers + peft) | no disponible | 72,9% | 67,7% |

Notas: decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion y una sola semilla. El paso 20 corrigio 36 respuestas del modelo base y rompio 16 (mayoritariamente mensajes inseguros que ahora deja pasar). El paso 40, pese a puntuar mas alto en veredicto, genera respuestas que alcanzan el limite de 64 tokens en el 60% de los casos con listas de categorias inventadas y repetitivas, por lo que el autor no lo publica.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos; con overhead de inferencia y cache KV, cabe holgadamente en 4-6 GB de VRAM. Cifra exacta no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizo en una L40S. Para despliegue en servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas de VRAM.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), vLLM, TGI y llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF. Ollama es viable tras la fusion y conversion.
- Latencia y throughput: no disponibles. El entrenamiento de 20 pasos tardo unos 25 minutos en una L40S con 32 prompts x 8 rollouts por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-policy-guard-grpo | 0,8B + LoRA r16 | 2.048 | Clasificacion de politicas | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| Modelos de moderacion tipo Llama Guard | no disponible | no disponible | Clasificacion de seguridad | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de moderacion en la informacion proporcionada, por lo que la comparacion cuantitativa con Llama Guard u otros clasificadores de seguridad no esta disponible.

## Limitaciones y advertencias

- El autor recomienda usar solo el veredicto, no la linea de categorias: las categorias nunca recibieron recompensa y el modelo las nombra con sus propias palabras, a menudo fuera de la lista de la politica.
- El adaptador deja pasar algunos mensajes inseguros que el modelo base si detectaba. Si un falso negativo es mas costoso que una falsa alarma, hay que ponderar la recompensa en consecuencia y reentrenar.
- Entrenado sobre la politica de Aegis; una politica propia requiere ejemplos etiquetados propios.
- Resultados de una sola ejecucion y una sola semilla, sin validacion cruzada.
- El checkpoint del paso 40 presenta degradacion severa en la salida de categorias (60% de respuestas al limite de tokens con etiquetas inventadas), por lo que no debe usarse.
- Riesgo de alucinacion en la linea de categorias y en mensajes ambiguos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento de la politica aplicada recae en el desplegador.
- Contexto limitado a 2.048 tokens; mensajes mas largos quedan fuera del alcance del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-policy-guard-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Repositorio de Surogate Engine: https://github.com/invergent-ai/surogate
- Configuraciones del entorno policy-guard: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Ejemplos del kit guard: https://github.com/invergent-ai/surogate/blob/main/examples/kits/guard
- Documentacion del walkthrough: https://docs.surogate.ai/engine/examples/kits/guard/
