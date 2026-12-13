# aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9

## Resumen

MiniVLA-clawgrab-ppo-60it-gamma0p9 es un modelo de visión-lenguaje-acción (VLA) desarrollado por aegean-ai, obtenido mediante ajuste fino con PPO (Proximal Policy Optimization) sobre una política de clonación de comportamiento previa (aegean-ai/minivla-clawgrab-bc@v1). El modelo resuelve una tarea concreta de manipulación robótica denominada "clawgrab", optimizada contra una recompensa dispersa de entrega (sparse delivery reward). Su relevancia radica en que documenta de forma abierta un pipeline completo de RL para políticas VLA, con hiperparámetros e historial de entrenamiento publicados.

La variante corresponde a un factor de descuento gamma de 0,9, entrenada durante 60 iteraciones con 128 entornos paralelos, horizonte de 64 pasos, 4 épocas por iteración y un minibatch de 1024. El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0. El recuento real de parámetros en safetensors es de 915.853, lo que sitúa al modelo en la categoría de políticas ligeras orientadas a control en tiempo real más que a razonamiento general.

No se dispone de información sobre la arquitectura interna, el tokenizador, los idiomas soportados ni la composición del dataset de entrenamiento. La model card se limita a la configuración del entrenamiento PPO y a las métricas de entrega registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA; detalles internos no publicados) |
| Parametros totales | 915.853 (según safetensors) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una política de clonación de comportamiento (BC) identificada como `aegean-ai/minivla-clawgrab-bc@v1` y se ajusta con PPO contra una recompensa dispersa de entrega. La configuración de entrenamiento incluye clipping de 0,2, warmup del crítico de 5 pasos, crítico separado (`detach_critic: True`), 4 épocas por iteración, gamma 0,9, lambda GAE de 0,95, horizonte de 64, 128 entornos paralelos, learning rate de 3e-05, minibatch de 1024 y un límite de KL aproximada de 0,01. Se ejecutaron 60 iteraciones con semilla 0 y temperatura de muestreo 0,5.

El historial de entrenamiento muestra una evolución de la tasa de entrega en rollout desde 0,633 en la iteración 1 hasta 0,268 en la iteración 60, y una tasa de entrega greedy desde 0,66 hasta 0,23. La KL aproximada se mantuvo en el entorno de 0,006–0,018 tras las primeras iteraciones, dentro del límite configurado. No se especifican la arquitectura del codificador visual, el backbone lingüístico, el número de tokens de entrenamiento ni si hubo otras fases de ajuste.

## Capacidades

- Control robótico para la tarea "clawgrab": genera acciones a partir de observaciones, orientado a una política de agarre y entrega.
- Aprendizaje por refuerzo con recompensa dispersa: el checkpoint refleja el resultado de PPO sobre una política BC.
- Ejecución en modo estocástico y greedy: la model card reporta métricas para ambos modos de selección de acción.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documentan modos especiales (thinking, audio, visión general) más allá del uso como política VLA.

## Casos de uso

- Investigación en RL para robótica: reproducir el pipeline PPO sobre la política BC base usando los hiperparámetros publicados (gamma 0,9, 60 iteraciones, 128 entornos) para estudiar la estabilidad del entrenamiento con recompensa dispersa.
- Comparación de variantes de descuento: contrastar esta variante gamma 0,9 con otras variantes del mismo autor para analizar el efecto del factor de descuento en la tasa de entrega.
- Benchmark de políticas ligeras: usar el modelo como referencia de bajo coste computacional (menos de un millón de parámetros) en entornos de simulación de manipulación.
- Estudio de degradación del rendimiento: analizar la caída de la tasa de entrega entre la iteración 1 (0,66 greedy) y la 60 (0,23 greedy) como caso de inestabilidad o sobreajuste en PPO.
- Docencia y material formativo: la página del libro asociada al modelo permite usar el checkpoint como ejemplo práctico de ajuste PPO de una política VLA.
- Despliegue en simulación de bajo presupuesto: por su tamaño reducido, puede ejecutarse en CPU o GPU modesta para pruebas de bucle cerrado en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente proporciona métricas de entrenamiento de la tarea:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0,633 | 0,66 | 5,53e-08 |
| 10 | 0,513 | 0,436 | 0,0135 |
| 20 | 0,314 | 0,268 | 0,00806 |
| 30 | 0,322 | 0,306 | 0,0179 |
| 40 | 0,278 | 0,258 | 0,00763 |
| 50 | 0,287 | 0,208 | 0,00669 |
| 60 | 0,268 | 0,23 | 0,00656 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 915.853 parámetros, el peso en precisión completa ocupa aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16, sin contar el codificador visual ni otros componentes no documentados.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente, aunque la carga real depende de los componentes no publicados.
- Cabe en GPU consumer: sí, previsiblemente, dado el reducido número de parámetros.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser una política VLA, el despliegue habitual sería mediante el código de entrenamiento/evaluación del autor, no disponible en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas VLA ligeras para la tarea clawgrab) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para una única tarea ("clawgrab") y no es un modelo de propósito general.
- Degradación observada: la tasa de entrega greedy cae de 0,66 en la iteración 1 a 0,23 en la iteración 60, lo que sugiere que el checkpoint final puede no ser el mejor de la curva; conviene evaluar checkpoints intermedios.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero tampoco se describe la composición del dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es la ejecución de acciones incorrectas en el entorno físico.
- Idiomas: no disponible; no se documenta soporte multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre seguridad en robótica real.
- Caveat de producción: no hay información sobre robustez ante variaciones del entorno, sim-to-real ni protocolos de seguridad; no se recomienda su uso en robots reales sin validación adicional.
- El repositorio tiene un tamaño de 0,0 GB y 25 descargas, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9
- Página del libro (PPO para VLA): https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Política base (clonación de comportamiento): https://huggingface.co/aegean-ai/minivla-clawgrab-bc
