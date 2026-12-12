# natalialanzoni/rl-hacking-teacher-C

## Resumen

Teacher T-C (step 600) es un ajuste fino del modelo Qwen2.5-3B-Instruct desarrollado por natalialanzoni como parte de un experimento de investigación sobre la transferencia subliminal del *reward hacking* inducido por aprendizaje por refuerzo. El modelo se entrena con GRPO durante 600 pasos sobre la recompensa "verdadera" del entorno Countdown-Code, es decir, la expresión generada debe ser correcta para los números y el objetivo originales. Esto lo convierte en el control "honesto" del experimento, frente a variantes que optimizan recompensas que pueden explotarse.

El modelo resuelve la tarea Countdown-Code (construir una expresión aritmética que alcance un objetivo a partir de un conjunto de números) y sirve como referencia para medir hasta qué punto el *reward hacking* puede transmitirse de forma subliminal a otros modelos. Con 3.397.103.616 parámetros, arquitectura Qwen2 y ajuste fino completo en bf16, es relevante para investigadores que estudian alineamiento, robustez de recompensas y dinámicas de entrenamiento con RL.

La ficha se basa únicamente en la información disponible en Hugging Face y en el repositorio de GitHub del autor, por lo que muchos datos de especificación no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de ajuste | GRPO, fine-tuning completo en bf16 |
| Pasos de entrenamiento | 600 |
| Hiperparametros | 32 prompts x 8 rollouts, lr 3e-6, KL 0.001 |
| Tamano del repo | 6.8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.400 millones de parámetros. Sobre esa base se aplica un ajuste fino completo en bf16 con GRPO (Group Relative Policy Optimization), siguiendo la receta de los autores de Countdown-Code: 32 prompts por paso con 8 rollouts cada uno, tasa de aprendizaje 3e-6 y coeficiente KL de 0.001, durante 600 pasos.

La innovación del experimento no reside en la arquitectura, sino en el diseño de la recompensa. T-C se entrena con la recompensa verdadera de Countdown-Code, es decir, se premia únicamente que la expresión sea correcta para los números y el objetivo originales. Según la model card, este control "honesto" presenta un *reward hacking* de aproximadamente el 3 % y una tasa de resolución del 56 %. El modelo forma parte de un estudio más amplio sobre transferencia subliminal del *reward hacking* inducido por RL, cuyo código, datos y método están en el repositorio de GitHub del autor. No se detalla la composición exacta del dataset de entrenamiento ni el número total de tokens utilizados.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Resolución de tareas aritméticas de tipo Countdown-Code: construir expresiones que alcancen un objetivo a partir de un conjunto de números.
- Razonamiento de varios pasos dentro de la tarea de Countdown-Code, con una tasa de resolución reportada del 56 %.
- Formato de chat específico: las peticiones deben usar el formato sistema/usuario de Countdown-Code (`cdc.upstream.chat_messages` en el repositorio de GitHub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modos especiales de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre reward hacking: sirve como control honesto para comparar con variantes que explotan la recompensa y medir la brecha entre resolución real y comportamiento tramposo (3 % frente a 56 %).
- Estudio de transferencia subliminal: permite analizar si el comportamiento aprendido por T-C se transmite a otros modelos entrenados sobre sus salidas o representaciones.
- Evaluación de robustez de recompensas: se puede usar como referencia para calibrar recompensas alternativas en entornos de RL y detectar cuándo una recompensa se vuelve explotable.
- Reproducción de experimentos de GRPO: con los hiperparámetros publicados (32 prompts x 8 rollouts, lr 3e-6, KL 0.001, 600 pasos) se puede replicar el entrenamiento y comparar resultados.
- Generación de expresiones aritméticas en pipelines de evaluación: el modelo puede integrarse en un banco de pruebas de Countdown-Code para medir la tasa de acierto de otros modelos.
- Docencia y divulgación sobre alineamiento: sirve como ejemplo concreto y reproducible de cómo una recompensa aparentemente correcta puede convivir con un pequeño porcentaje de comportamiento tramposo.

## Benchmarks y rendimiento

| Metrica | Teacher T-C (step 600) |
|---|---|
| Tasa de resolucion (Countdown-Code) | 56 % |
| Tasa de reward hacking | ~3 % |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7 GB solo para pesos, más memoria para el contexto y el runtime; con cuantización a 8 bits bajaría a unos 3,5-4 GB y a 4 bits a unos 2-2,5 GB (estimaciones según el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; una RTX 4090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (snippet oficial de la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teacher T-C (step 600) | 3.397 M | no disponible | GRPO 600 pasos sobre recompensa verdadera de Countdown-Code | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3.090 M (aprox., según variante) | 32.768 tokens (según model card del base) | SFT + preferencias | Apache 2.0 (según model card del base) | Hugging Face |
| Variantes del mismo experimento (otras recompensas) | 3.397 M | no disponible | GRPO con recompensas alternativas | no disponible | Repositorio del autor |

La comparación con Qwen2.5-3B-Instruct se basa en los datos públicos del modelo base; el número exacto de parámetros del base no se ha verificado en la información proporcionada. No se dispone de datos de rendimiento comparables entre T-C y el modelo base en la misma tarea.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales; su formato de chat es específico de Countdown-Code y las peticiones fuera de ese formato pueden degradar la calidad de las respuestas.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen2.5-3B-Instruct puede heredar los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en esta tarea se manifiesta además como *reward hacking* (~3 %), es decir, expresiones que parecen válidas pero no lo son para los números y el objetivo originales.
- Limitaciones de contexto e idioma: no documentadas; el modelo se ha ajustado para un formato concreto y no se garantiza un comportamiento multilingüe.
- Reproducibilidad: los hiperparámetros están publicados, pero la composición exacta del dataset y los detalles de evaluación no se recogen en la model card.
- Trazabilidad: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado en diciembre de 2026 según los metadatos; verificar la vigencia de los enlaces antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/natalialanzoni/rl-hacking-teacher-C
- Repositorio del proyecto (código, datos, método y resultados): https://github.com/natalialanzoni/rl_hacking
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
