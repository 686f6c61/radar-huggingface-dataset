# aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse

## Resumen

MiniVLA es un modelo de visión-lenguaje-acción (VLA) desarrollado por aegean-ai, orientado al control de agentes robóticos o entornos simulados mediante políticas de acción. Esta variante concreta, `minivla-clawgrab-ppo-60it-detachcriticfalse`, es el resultado de un ajuste fino con PPO (Proximal Policy Optimization) sobre una política previa entrenada por clonación de comportamiento (behavioral cloning), partiendo del checkpoint `aegean-ai/minivla-clawgrab-bc@v1`. El objetivo declarado es optimizar la recompensa de entrega (*sparse delivery reward*) en la tarea "clawgrab".

El modelo es relevante como ejemplo de aplicación de aprendizaje por refuerzo sobre políticas VLA pequeñas: con solo 915.853 parámetros totales según los pesos en safetensors, se posiciona como un modelo experimental de bajo coste computacional, adecuado para iterar rápidamente en entornos de investigación. La variante concreta se distingue por no desacoplar el gradiente del crítico (`detach_critic: False`), es decir, que el gradiente del crítico fluye hacia el tronco de la red, lo que afecta a cómo se actualiza la representación compartida durante el entrenamiento.

La información pública disponible es escasa: no se especifican arquitectura detallada, idiomas, pipeline ni benchmarks formales más allá del historial de entrenamiento. La licencia es Apache 2.0 y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; detalles de red no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de entrenamiento: 64 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una política de clonación de comportamiento (`minivla-clawgrab-bc@v1`) y se ajusta con PPO durante 60 iteraciones. La configuración de entrenamiento incluye: clip 0.2, gamma 0.99, lambda (GAE) 0.95, learning rate 3e-05, minibatch de 1024, 128 entornos paralelos, 4 épocas por iteración, horizonte de 64 pasos, temperatura 0.5, `max_kl` 0.01 y `critic_warmup` de 5 iteraciones. La variante se distingue por `detach_critic: False`, lo que permite que el gradiente del crítico se propague al tronco compartido de la red, en lugar de quedar aislado.

No se detalla la arquitectura interna (componentes de visión, codificador de lenguaje, cabeza de acción), el volumen de datos de entrenamiento ni la composición del dataset. La innovación técnica destacable es el propio procedimiento de ajuste RL sobre una política VLA de tamaño muy reducido, con métricas de entrega registradas por iteración (rollout y greedy) y divergencia KL aproximada controlada.

## Capacidades

- Control de política de acción en un entorno de tarea específica ("clawgrab") con recompensa de entrega.
- Toma de decisiones secuenciales a lo largo de un horizonte de 64 pasos.
- Aprendizaje por refuerzo con PPO sobre una política preentrenada por imitación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: servir como punto de partida reproducible para estudiar el efecto de `detach_critic` en la estabilidad del entrenamiento PPO sobre políticas VLA pequeñas.
- Experimentos de comparación de variantes: al existir un checkpoint base de clonación de comportamiento, permite medir la mejora (o degradación) atribuible al ajuste RL en la tarea de entrega.
- Prototipado rápido en simulación: con menos de un millón de parámetros, se puede entrenar y evaluar en bucles cortos con recursos limitados.
- Docencia y divulgación: el historial de métricas por iteración (rollout_delivery, greedy_delivery, approx_kl) facilita explicar la dinámica de PPO en un caso real.
- Evaluación de recompensas dispersas: útil para estudiar cómo evoluciona la señal de entrega cuando la recompensa es escasa, como muestra la curva de 0.633 a 0.397 en rollout_delivery.
- Reproducción de experimentos: la configuración completa (semilla 0, hiperparámetros) permite replicar el entrenamiento y verificar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente el historial de entrenamiento con métricas de la tarea:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.633 | 0.506 | 0.0417 |
| 10 | 0.147 | 0.164 | 0.0183 |
| 20 | 0.155 | 0.178 | 0.0152 |
| 30 | 0.234 | 0.214 | 0.00741 |
| 40 | 0.241 | 0.244 | 0.0066 |
| 50 | 0.335 | 0.332 | 0.0073 |
| 60 | 0.397 | 0.438 | 0.00678 |

Se observa una caída inicial de la métrica de entrega entre las iteraciones 1 y 10, seguida de una recuperación progresiva hasta 0.397 (rollout) y 0.438 (greedy) en la iteración 60, con una KL aproximada decreciente y estabilizada en torno a 0.0068.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 915.853 parámetros (aproximadamente 3,7 MB solo en pesos); el consumo real dependerá del codificador visual y del entorno, no documentados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen (por ejemplo, RTX 3060 o superior).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo VLA de política, el despliegue habitual sería mediante el código de entrenamiento/evaluación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (VLA de política para tarea "clawgrab") con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea ("clawgrab") y no es un modelo de propósito general.
- Métricas de entrega moderadas: el mejor valor registrado es 0.438 (greedy) en la iteración 60, lejos de una política resuelta.
- Caída inicial de rendimiento: entre las iteraciones 1 y 10 la métrica de entrega baja de 0.633 a 0.147, lo que sugiere inestabilidad durante el ajuste RL.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser un modelo de acción, el riesgo principal es la ejecución de políticas subóptimas en el entorno.
- Idiomas y contexto no documentados; no debe asumirse soporte multilingüe ni ventanas de contexto largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Repositorio de 0.0 GB y solo 26 descargas: ecosistema mínimo, sin validación externa conocida.
- Fecha de creación registrada en 2026-12-10: conviene verificar la vigencia y procedencia del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse
- Checkpoint base (clonación de comportamiento): https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Página del autor sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
