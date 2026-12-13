# aegean-ai/minivla-clawgrab-ppo-60it-seed1

## Resumen

MiniVLA-clawgrab-ppo-60it-seed1 es un modelo de visión-lenguaje-acción (VLA) de pequeño tamaño desarrollado por aegean-ai como parte de un material docente sobre aprendizaje por refuerzo aplicado a políticas robóticas. Concretamente, es el resultado de afinar mediante PPO (Proximal Policy Optimization) una política de imitación previa (behavioral cloning) para una tarea de recogida y entrega dispersa ("sparse delivery reward") en el entorno clawgrab. El modelo parte del checkpoint `aegean-ai/minivla-clawgrab-bc@v1` y se entrena durante 60 iteraciones con una semilla concreta (seed 1), lo que lo convierte en una variante reproducible de un experimento comparativo.

El interés del modelo es principalmente didáctico y de investigación: ilustra cómo se aplica PPO con recorte de ratio (clip 0.2), control de divergencia KL (max_kl 0.01) y warmup del crítico sobre una política VLA preentrenada por imitación. No está pensado como un modelo de propósito general, sino como una política especializada para una tarea concreta de manipulación robótica simulada.

El tamaño real de los pesos es de 915.853 parámetros, lo que lo sitúa en la categoría de modelos extremadamente ligeros, aptos para experimentación rápida y despliegue en hardware modesto. La licencia Apache 2.0 facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action), política transformer de pequeño tamaño; detalles no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una política VLA afinada mediante PPO sobre una política de behavioral cloning. La configuración de entrenamiento documentada incluye: clip 0.2, gamma 0.99, lambda (GAE) 0.95, learning rate 3e-05, minibatch 1024, 128 entornos paralelos, horizonte 64, 4 épocas por iteración, warmup del crítico de 5 pasos, crítico desacoplado (detach_critic) y un límite de KL aproximada de 0.01. Se ejecutaron 60 iteraciones con semilla 1 y temperatura 0.5 durante el muestreo. El historial registra métricas de entrega en rollout y en modo greedy, además de la KL aproximada.

La recompensa es dispersa ("sparse delivery reward"), lo que hace que el aprendizaje por refuerzo sea más difícil y justifica el uso de PPO con control estricto de la divergencia. No se dispone de información sobre el número de tokens, la composición del dataset ni detalles de la arquitectura interna más allá de su naturaleza VLA.

## Capacidades

- Control robótico para una tarea específica de recogida y entrega en el entorno clawgrab.
- Procesamiento conjunto de observaciones visuales y acciones motoras (visión-lenguaje-acción).
- Política entrenada por refuerzo con recompensa dispersa, orientada a maximizar la tasa de entrega.
- Reproducibilidad mediante semilla fija (seed 1) y configuración documentada.
- No se dispone de información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible para estudiar la estabilidad de PPO sobre políticas VLA inicializadas por imitación, con métricas de KL y tasas de entrega registradas por iteración.
- Docencia y material formativo: el modelo acompaña a una página de libro sobre PPO aplicado a VLA, por lo que es adecuado para ilustrar el flujo completo de entrenamiento (behavioral cloning seguido de PPO).
- Comparación de semillas y variantes: al ser una variante "baseline, second seed", permite contrastar el efecto de la inicialización y la semilla en el rendimiento final de la política.
- Experimentos de simulación a pequeña escala: su tamaño (menos de un millón de parámetros) permite ejecutar rollouts y evaluaciones en hardware convencional sin necesidad de GPU de gran capacidad.
- Análisis de recompensas dispersas: útil para estudiar técnicas de mitigación de la escasez de señal (warmup del crítico, control de KL) en tareas de manipulación.
- Prototipado de pipelines de evaluación: las métricas de entrega en modo greedy y rollout facilitan la construcción de harness de evaluación para políticas VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente el historial de entrenamiento con métricas de entrega:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.68 | 0.66 | 2.4e-08 |
| 10 | 0.698 | 0.644 | 0.0116 |
| 20 | 0.545 | 0.648 | 0.011 |
| 30 | 0.637 | 0.626 | 0.00928 |
| 40 | 0.605 | 0.6 | 0.00721 |
| 50 | 0.667 | 0.67 | 0.00969 |
| 60 | 0.665 | 0.718 | 0.00552 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 915.853 parámetros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser una política VLA, su despliegue requeriría el entorno de simulación clawgrab y el código de inferencia del proyecto.
- Latencia y throughput: no disponibles; dependerán del simulador y del bucle de control.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una familia de variantes del mismo proyecto (por ejemplo, `aegean-ai/minivla-clawgrab-bc@v1` como política base de behavioral cloning), pero no se han publicado datos comparativos de rendimiento frente a otras políticas VLA.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minivla-clawgrab-ppo-60it-seed1 | 915.853 | no disponible | apache-2.0 | Hugging Face |
| minivla-clawgrab-bc@v1 | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en una única tarea (recogida y entrega en clawgrab); no es un modelo de propósito general.
- Entrenado con recompensa dispersa, lo que puede producir políticas frágiles fuera de la distribución de entrenamiento.
- El historial muestra fluctuaciones en la tasa de entrega (por ejemplo, caída a 0.545 en la iteración 20), lo que indica cierta inestabilidad durante el entrenamiento.
- No se documentan sesgos conocidos, pero al ser una política robótica entrenada en simulación, puede no transferir bien al mundo real.
- No se dispone de información sobre limitaciones de contexto o idioma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del entorno y del código del proyecto para su ejecución.
- No se han publicado evaluaciones independientes ni benchmarks estandarizados.

## Enlaces

- [Hugging Face: aegean-ai/minivla-clawgrab-ppo-60it-seed1](https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-seed1)
- [Página del libro sobre PPO aplicado a VLA](https://aegean.ai/aiml-common/lectures/vla/ppo-vla)
- [Checkpoint base de behavioral cloning](https://huggingface.co/aegean-ai/minivla-clawgrab-bc)
