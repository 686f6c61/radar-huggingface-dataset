# aegean-ai/minivla-clawgrab-ppo

## Resumen

MiniVLA Clawgrab PPO es un modelo de visión-lenguaje-acción (VLA) de pequeño tamaño desarrollado por Aegean AI, orientado al control de agentes robóticos en entornos simulados. Se trata de un fine-tuning mediante PPO (Proximal Policy Optimization) sobre una política de clonación de comportamiento previa (aegean-ai/minivla-clawgrab-bc@v1), optimizada contra una recompensa dispersa de entrega en la tarea "clawgrab".

El modelo forma parte del material docente de Aegean AI sobre VLA, concretamente de la lección que compara clonación de comportamiento (BC) frente a aprendizaje por refuerzo (RL). Su relevancia radica en ser un ejemplo didáctico reproducible de cómo aplicar PPO sobre una política VLA preentrenada para mejorar la tasa de éxito en tareas de manipulación con recompensa escasa.

Con 915.853 parámetros totales, es un modelo extremadamente compacto, diseñado para ejecutarse en entornos de simulación con múltiples workers (128 entornos en paralelo) y ciclos de entrenamiento cortos (100 iteraciones). No se dispone de información sobre arquitectura interna, longitud de contexto ni idiomas soportados en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA, política de control) |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Por el nombre y el contexto (MiniVLA, tarea clawgrab, política de control), se trata de un modelo de visión-lenguaje-acción que mapea observaciones (presumiblemente imágenes y estado del entorno) a acciones de control. El checkpoint publicado es el resultado de un fine-tuning con PPO sobre una política de clonación de comportamiento previa (aegean-ai/minivla-clawgrab-bc@v1).

El entrenamiento se realizó durante 100 iteraciones con los siguientes hiperparámetros: clip 0.2, gamma 0.99, lambda 0.95, learning rate 3e-05, 4 épocas por iteración, minibatch de 1024, 128 entornos en paralelo, horizonte de 64 pasos, warmup del crítico de 5 iteraciones, max_kl 0.01 y temperatura 0.5. La recompensa optimizada es una recompensa dispersa de entrega (sparse delivery reward). No se especifica el número de tokens de entrenamiento ni la composición del dataset, dado que no es un modelo de lenguaje sino una política de control entrenada en simulación.

## Capacidades

- Control de agente robótico en la tarea "clawgrab" (agarre y entrega de objetos) en entorno simulado.
- Política de acción entrenada con PPO sobre una base de clonación de comportamiento.
- Optimización contra recompensa dispersa de entrega, lo que implica capacidad de aprendizaje con señal de recompensa escasa.
- Ejecución en modo estocástico (rollout) y determinista (greedy), con tasas de entrega reportadas para ambos.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como punto de partida reproducible para estudiar la transición de clonación de comportamiento a PPO en tareas de manipulación con recompensa dispersa.
- Docencia en cursos de VLA: el modelo acompaña la lección comparativa BC vs RL de Aegean AI, permitiendo a los estudiantes reproducir el entrenamiento y analizar las curvas de entrega.
- Evaluación de estabilidad de PPO: las métricas de rollout y greedy permiten analizar la varianza entre política estocástica y determinista a lo largo de las iteraciones.
- Baseline para experimentos de reward shaping: al partir de una recompensa dispersa, es útil para comparar técnicas de densificación de recompensa.
- Simulación de agentes de agarre y entrega: puede integrarse en pipelines de simulación con múltiples entornos (128 en paralelo) para generar trayectorias.
- Estudio de hiperparámetros de PPO: la configuración publicada (clip, gamma, lambda, max_kl) sirve como referencia para ablaciones en políticas VLA pequeñas.
- Prototipado rápido en entornos con recursos limitados: con menos de un millón de parámetros, es viable entrenar y evaluar en hardware modesto.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de entrenamiento (tasa de entrega) a lo largo de 100 iteraciones:

| Iteracion | rollout_delivery | greedy_delivery |
|---|---|---|
| 1 | 0.633 | 0.66 |
| 10 | 0.729 | 0.642 |
| 20 | 0.609 | 0.662 |
| 30 | 0.569 | 0.664 |
| 40 | 0.63 | 0.59 |
| 50 | 0.613 | 0.644 |
| 60 | 0.554 | 0.62 |
| 70 | 0.535 | 0.654 |
| 80 | 0.649 | 0.702 |
| 90 | 0.73 | 0.706 |
| 100 | 0.711 | 0.772 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable al tratarse de una política de control y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el modelo tiene 915.853 parámetros en safetensors (aproximadamente 3,7 MB en fp32, 1,8 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también es viable en CPU para inferencia.
- Cabe en cualquier GPU consumer y en la mayoría de entornos integrados.
- Opciones de despliegue: no se documentan frameworks específicos; al ser safetensors, es compatible con PyTorch y bibliotecas de RL/simulación. No se indica soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El entrenamiento usó 128 entornos en paralelo, lo que sugiere que la inferencia por paso es muy rápida, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con la política base (aegean-ai/minivla-clawgrab-bc@v1) es posible en términos de rendimiento: el checkpoint PPO alcanza una tasa de entrega greedy de 0.772 en la iteración 100, frente a la política BC de partida, aunque no se publica la métrica de la BC en esta ficha. Otros modelos VLA de referencia (OpenVLA, RT-2, etc.) no se mencionan en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniVLA Clawgrab PPO | 915.853 | no disponible | apache-2.0 | Hugging Face |
| MiniVLA Clawgrab BC | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo extremadamente específico: entrenado únicamente para la tarea "clawgrab" en un entorno simulado concreto; no es generalizable a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, código ni responde a prompts conversacionales.
- Las métricas de entrega muestran alta varianza entre iteraciones (rollout oscila entre 0.535 y 0.73), lo que indica inestabilidad del entrenamiento PPO y posible sobreajuste a la recompensa dispersa.
- No se documentan sesgos, pero al ser un modelo de control en simulación, su comportamiento fuera de la distribución de entrenamiento es impredecible.
- Riesgo de alucinación no aplicable en el sentido de lenguaje, pero sí de acciones erróneas o no seguras si se desplegara en un robot real sin validación.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset y el entorno limita la reproducibilidad y la evaluación de riesgos.
- No se especifican limitaciones de contexto ni idioma porque no aplican a este tipo de modelo.
- Para producción en robótica real se requeriría validación exhaustiva, ya que el modelo se entrenó en simulación con 128 entornos y no se reportan pruebas en hardware físico.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo
- Página de la lección (BC vs RL): https://aegean.ai/aiml-common/lectures/vla/bc-vs-rl
- Política base referenciada: aegean-ai/minivla-clawgrab-bc@v1 (no se proporciona URL directa en la información disponible)
