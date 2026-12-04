# cetusian/meerkat-0.8b-guard

## Resumen

Meerkat-0.8b-guard es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario cetusian y su proposito es convertir un modelo de lenguaje pequeno en un clasificador de seguridad de contenido: recibe una politica de seguridad escrita en el system prompt junto con un mensaje de usuario y emite un veredicto (safe o unsafe) acompanado de las categorias de politica que se han visto infringidas.

El problema que aborda es concreto: el modelo base, sin ajuste, apenas supera el azar en esta tarea y tiende a marcar casi todo como inseguro. Tras 20 pasos de entrenamiento por refuerzo sobre una sola GPU, la tasa de veredictos correctos en el conjunto de test held-out de 1.928 prompts pasa del 54,4% al 78,1%. La relevancia practica esta en que la politica se inyecta como texto en el system prompt, de modo que una organizacion puede sustituirla por la suya propia sin reentrenar la arquitectura, solo con ejemplos etiquetados.

El modelo es un adaptador PEFT (LoRA de rango 16) sobre un transformer denso de 0,8 mil millones de parametros, con una longitud de contexto de 2.048 tokens segun la model card. Se distribuye bajo licencia Apache-2.0 y esta pensado para despliegues de moderacion de contenido de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-0.8B) con adaptador LoRA de rango 16 entrenado por GRPO |
| Parametros totales | 0,8 mil millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (los prompts mas largos se excluyeron del entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un transformer denso de 0,8B parametros, y se entrena con GRPO, un algoritmo de aprendizaje por refuerzo que estima la ventaja relativa de multiples rollouts por prompt sin necesidad de un modelo critico separado. La configuracion concreta: 32 prompts por paso con 8 rollouts cada uno, respuestas de hasta 64 tokens, modo thinking desactivado y LoRA de rango 16. El entrenamiento completo de 20 pasos tarda unos 25 minutos en una unica GPU L40S mediante `surogate grpo-colocate` del motor Surogate (Apache-2.0).

Los datos provienen de nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (CC-BY-4.0), con las filas redactadas eliminadas: 24.054 prompts de entrenamiento (excluidos los 42 que superaban el contexto de 2.048 tokens) y los 1.928 prompts de test. La politica de seguridad consta de 23 categorias e se inserta en el system prompt. La funcion de recompensa es binaria: 1 si el veredicto es correcto, 0 en caso contrario; la coincidencia de categorias se mide pero no se recompensa. El modelo responde en dos lineas con etiquetas verdict y categories.

## Capacidades

- Clasificacion de seguridad de contenido: dado un mensaje y una politica escrita, emite un veredicto safe o unsafe.
- Etiquetado de categorias de politica: nombra las categorias coincidentes (aunque, segun el autor, no son fiables; ver limitaciones).
- Politica intercambiable: al residir la politica en el system prompt, se puede adaptar a normativas internas distintas sin reentrenar.
- Generacion de texto condicionada por formato: produce salidas estructuradas con etiquetas XML en dos lineas.
- Razonamiento de un solo paso: no se entrena con thinking mode (se desactiva explicitamente).
- No dispone de tool calling, function calling, capacidades de agente ni vision segun la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: el modelo se situa delante del LLM principal para filtrar mensajes de usuario que infringen la politica antes de que lleguen al modelo generativo, con un coste de inferencia muy bajo al ser un 0,8B.
- Filtrado de comentarios en plataformas UGC: clasificar comentarios y publicaciones contra una politica de 23 categorias (violencia, privacidad, etc.) en tiempo real, sustituyendo la politica por la de la plataforma.
- Cumplimiento normativo interno: adaptar el system prompt a la politica de una empresa concreta y usar el modelo para auditar comunicaciones internas o tickets de soporte.
- Pre-filtrado en pipelines de anotacion humana: usar el veredicto como primera pasada para priorizar la revision manual, reduciendo el volumen que llega a los anotadores.
- Guardarraíl en agentes autonomos: interceptar las respuestas o acciones propuestas por un agente antes de ejecutarlas contra una politica de uso aceptable.
- Clasificacion por lotes de bajo coste: procesar grandes volumenes de mensajes en GPUs de consumo gracias al reducido tamano del modelo base.
- Investigacion en RLHF/GRPO: servir como ejemplo reproducible de ajuste por refuerzo con recompensa binaria sobre una tarea de clasificacion.

## Benchmarks y rendimiento

| Modelo / configuracion | Veredictos correctos (1.928 prompts held-out) |
|---|---|
| Qwen3.5-0.8B base | 54,4% |
| Meerkat-0.8b-guard, paso 20 | 78,1% |
| Meerkat-0.8b-guard, paso 40 (no distribuido) | 80,3% |

Medicion con decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion. En una comprobacion adicional sobre 96 prompts de test con `transformers` + `peft`, el paso 20 obtiene 72,9% con respuestas cortas y limpias, frente al 67,7% del paso 40. El paso 20 corrige 36 respuestas del modelo base y rompe 16, principalmente mensajes unsafe que ahora deja pasar.

## Requisitos de hardware

- VRAM estimada: un modelo de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos; con el adaptador LoRA y el contexto de 2.048 tokens, la inferencia cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, 4060, 4090); para entrenamiento, el autor uso una unica L40S.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 6 GB.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), y previsiblemente vLLM, TGI o llama.cpp tras fusionar el adaptador y convertir a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles; el entrenamiento de 20 pasos tarda unos 25 minutos en una L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Meerkat-0.8b-guard | 0,8B (LoRA) | 2.048 | Clasificacion de politica de seguridad | Apache-2.0 |
| Qwen3.5-0.8B base | 0,8B | 2.048 | Generacion general | Apache-2.0 |
| Clasificadores de moderacion dedicados (p. ej. basados en Llama Guard) | 1B-8B | Variable | Clasificacion de seguridad | Variable |

No se dispone de datos de benchmarks comparativos con clasificadores de moderacion alternativos en la informacion proporcionada; la unica comparacion publicada es contra su propio modelo base.

## Limitaciones y advertencias

- Las categorias de la segunda linea no son fiables: nunca se recompensaron y el modelo las nombra con sus propias palabras, a menudo fuera de la lista de la politica. Usar solo el veredicto.
- El modelo deja pasar algunos mensajes unsafe que el modelo base si detectaba; si un falso negativo es mas costoso que una falsa alarma, hay que reponderar la recompensa y reentrenar.
- Entrenado sobre la politica Aegis; una politica propia requiere ejemplos etiquetados propios.
- Entrenamiento de una sola ejecucion y una sola semilla: la varianza no esta caracterizada.
- El paso 40, aunque puntua mas alto en veredicto, degrada la salida de categorias (60% de respuestas agotan el limite de 64 tokens con listas inventadas y repetidas) y vuelve a marcar en exceso; por eso se distribuye el paso 20.
- Contexto limitado a 2.048 tokens; mensajes mas largos quedan fuera.
- Idiomas soportados no documentados; el dataset Aegis esta mayoritariamente en ingles.
- Riesgo de alucinacion en la linea de categorias y en la justificacion implicita del veredicto.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/meerkat-0.8b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Motor de entrenamiento Surogate: https://github.com/invergent-ai/surogate
- Entorno policy-guard: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Configuraciones del kit guard: https://github.com/invergent-ai/surogate/blob/main/examples/kits/guard
- Documentacion paso a paso: https://docs.surogate.ai/engine/examples/kits/guard/
