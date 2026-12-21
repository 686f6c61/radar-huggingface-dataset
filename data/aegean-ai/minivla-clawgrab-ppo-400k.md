# aegean-ai/minivla-clawgrab-ppo-400k

## Resumen

PicoVLA-D es un modelo de vision-language-action (VLA) desarrollado por aegean-ai, en concreto un ajuste fino mediante PPO (Proximal Policy Optimization) del modelo base PicoVLA-D sobre la tarea de manipulacion robótica "clawgrab". El modelo parte de una política de clonación de comportamiento (behavioral cloning) y se entrena durante 400.000 pasos de entorno con una recompensa dispersa de entrega, lo que lo convierte en un ejemplo práctico de aplicación de aprendizaje por refuerzo a políticas VLA.

El resultado es una política capaz de ejecutar la tarea de agarre con una tasa de éxito ("greedy_delivery") que pasa del 69,2 % en el paso 0 al entorno del 76-77 % tras el entrenamiento, con picos de hasta el 82,1 % en la métrica de rollout. Es relevante porque documenta de forma abierta y reproducible un pipeline completo de RL sobre VLA, incluyendo hiperparámetros, métricas de entrenamiento y el checkpoint base del que parte.

El repositorio tiene un tamaño de 0,0 GB y los metadatos del Hub indican 915.853 parámetros de pesos, lo que sugiere un modelo muy pequeño orientado a control robótico más que a generación de texto general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos no disponibles |
| Parámetros totales | 915.853 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `aegean-ai/picovla-d-clawgrab-bc@v3` (política de clonación de comportamiento) mediante PPO con recompensa dispersa de entrega. La configuración de entrenamiento documentada incluye: algoritmo PPO con clip 0,2, warmup del crítico de 5 pasos, 4 épocas por actualización, gamma 0,99, lambda 0,95, learning rate 1e-5, KL máximo 0,01, minibatch de 1024, 128 entornos paralelos, horizonte de 64 pasos, temperatura 0,5 y un total de 400.000 pasos de entorno (`max_steps`).

La evolución registrada en el historial de entrenamiento muestra una mejora sostenida de la métrica `greedy_delivery`: 0,692 en el paso 0, 0,704 en el paso 65.536, 0,740 en el 131.072, 0,760 en el 196.608, 0,772 en el 262.144, 0,756 en el 327.680, 0,770 en el 393.216 y 0,764 en el paso final 401.408. La métrica `rollout_delivery` alcanza un máximo de 0,821 en el paso 393.216. No se documentan detalles sobre la arquitectura interna del encoder visual, el backbone de lenguaje ni la composición del dataset de entrenamiento.

## Capacidades

- Control robótico para la tarea de agarre "clawgrab" mediante política VLA entrenada con RL.
- Toma de decisiones secuenciales en entornos simulados con horizonte de 64 pasos.
- Política estocástica (temperatura 0,5) y determinista (modo greedy) evaluables por separado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por refuerzo sobre políticas VLA: el modelo sirve como referencia reproducible para estudiar cómo PPO con recompensa dispersa mejora una política de clonación de comportamiento en tareas de manipulación.
- Benchmark de algoritmos RL: los hiperparámetros y el historial de métricas permiten comparar PPO frente a otras alternativas (por ejemplo GRPO, mencionado en la página del curso asociada) sobre la misma tarea y política base.
- Evaluación de políticas robóticas en simulación: el checkpoint permite medir tasas de éxito (`greedy_delivery`, `rollout_delivery`) en el entorno clawgrab sin reentrenar.
- Docencia y formación: la página del curso enlazada (`aegean.ai/aiml-common/lectures/vla/grpo-vla`) sugiere su uso como material didáctico para explicar pipelines de RL aplicados a VLA.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio de 400.000 pasos con licencia Apache 2.0, puede servir como inicialización para experimentos de RL adicionales o de destilación.
- Integración en pipelines de simulación robótica: el modelo puede cargarse desde el Hub y ejecutarse en bucles de evaluación con 128 entornos paralelos, tal como se hizo durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las métricas de la tarea clawgrab:

| Paso | Segundos | rollout_delivery | greedy_delivery |
|---|---|---|---|
| 0 | 0 | n/a | 0,692 |
| 65.536 | 59,8 | 0,700 | 0,704 |
| 131.072 | 138 | 0,667 | 0,740 |
| 196.608 | 216 | 0,732 | 0,760 |
| 262.144 | 301 | 0,752 | 0,772 |
| 327.680 | 390 | 0,718 | 0,756 |
| 393.216 | 477 | 0,821 | 0,770 |
| 401.408 | 494 | 0,697 | 0,764 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parámetros el modelo es extremadamente pequeño y debería caber en cualquier GPU consumer, pero no se documenta el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: previsiblemente sí por el tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; el historial indica 494 segundos para 401.408 pasos con 128 entornos paralelos, pero no se desglosa latencia por inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `aegean-ai/picovla-d-clawgrab-bc@v3` es el único punto de referencia directo, ya que el checkpoint aquí descrito es su ajuste fino con PPO.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-400k | 915.853 | no disponible | greedy_delivery 0,764 | Apache 2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | greedy_delivery 0,692 (paso 0) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea clawgrab; no se documentan capacidades generales de texto, visión o razonamiento.
- No se especifican sesgos conocidos ni riesgos de alucinación, pero al ser una política de control robótico los fallos se manifiestan como ejecuciones incorrectas de la tarea, no como texto erróneo.
- El rendimiento no es monótono: `greedy_delivery` baja de 0,772 en el paso 262.144 a 0,756 en el 327.680, y `rollout_delivery` cae de 0,821 a 0,697 en el último paso registrado, lo que sugiere variabilidad y posible inestabilidad del entrenamiento.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa lenguaje natural de forma general.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre el uso en robots reales.
- El tamaño del repositorio (0,0 GB) y el pipeline no disponible indican que la información de despliegue es escasa; conviene verificar los archivos reales antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-400k
- Página del curso asociada: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
- Modelo base (clonación de comportamiento): https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
