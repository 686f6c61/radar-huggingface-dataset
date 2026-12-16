# aegean-ai/minivla-clawgrab-grpo-g4

## Resumen

`aegean-ai/minivla-clawgrab-grpo-g4` es un modelo de vision-lenguaje-accion (VLA) publicado por el usuario `aegean-ai` en Hugging Face, derivado de PicoVLA-D y ajustado mediante GRPO (Group Relative Policy Optimization) con G = 4 contra una recompensa dispersa de entrega ("sparse delivery reward"). El entrenamiento se prolongó durante 400.000 pasos de entorno, partiendo de una política previamente obtenida por clonación de comportamiento (behavioral cloning).

El objetivo de este tipo de modelos es mapear observaciones visuales y de estado a acciones de control en entornos simulados, típicamente tareas de manipulación robótica o agentes encarnados. La relevancia del ajuste con GRPO radica en que permite optimizar una política a partir de recompensas escasas (solo se premia la entrega final del objeto o tarea), sin necesidad de un modelo de recompensa denso ni de demostraciones adicionales.

La información pública disponible es muy limitada: la model card apenas contiene una línea descriptiva y una tabla con una métrica de historial de 9 valores. No se detallan arquitectura, número de parámetros real, contexto, idiomas ni formato de pesos más allá de la etiqueta `safetensors` del Hub. Los metadatos del Hub indican 915,853 parámetros de pesos completos y un tamaño de repositorio de 0,0 GB, lo que sugiere un modelo muy pequeño o pesos almacenados de forma dispersa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA derivado de PicoVLA-D; detalles internos no publicados) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como "PicoVLA-D fine-tuned by GRPO against the sparse delivery reward, GRPO with G = 4, for 400,000 environment steps, starting from the behavioral cloning policy". Esto implica una arquitectura de tipo vision-lenguaje-accion (VLA) que procesa observaciones (previsiblemente imágenes y estado del entorno) y emite acciones discretas o continuas para un agente encarnado. No se especifica si el backbone es un transformer multimodal, un modelo híbrido o una variante con atención lineal.

El proceso de entrenamiento consta de dos fases: primero una política inicial obtenida por clonación de comportamiento (supervised imitation de demostraciones), y después un ajuste con GRPO, un algoritmo de optimización de política sin crítico que estima ventajas relativas dentro de un grupo de G = 4 trayectorias muestreadas por prompt o estado. La recompensa es dispersa y se concede únicamente al completar la entrega, lo que exige que el algoritmo de RL explore y asigne crédito a secuencias largas de acciones. Se entrenó durante 400.000 pasos de entorno. La model card incluye una métrica llamada `history` con una lista de 9 valores, pero no se proporcionan los valores ni su significado.

## Capacidades

- Control de agente encarnado en entornos simulados: el modelo está diseñado para emitir acciones a partir de observaciones, orientado a tareas de manipulación y entrega de objetos.
- Ajuste por refuerzo con recompensa dispersa: la política ha sido optimizada con GRPO (G = 4) para maximizar la finalización de tareas de entrega.
- Punto de partida por imitación: hereda capacidades de una política de clonación de comportamiento, lo que sugiere ejecución de trayectorias de manipulación aprendidas de demostraciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo actúa como política de control, no como agente conversacional.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponible. Por su naturaleza VLA se asume entrada visual, pero no está documentado.

## Casos de uso

- Manipulación robótica en simulación: el modelo puede actuar como política de control en entornos tipo robosuite o Meta-World para tareas de pick-and-place, usando la observación visual y el estado proprioceptivo como entrada y emitiendo acciones de efector final.
- Investigación en aprendizaje por refuerzo con recompensas dispersas: sirve como referencia reproducible de un pipeline BC + GRPO con G = 4 y 400.000 pasos para comparar estabilidad y sample efficiency frente a PPO o SAC.
- Evaluación de políticas VLA en benchmarks de entrega: puede integrarse en un bucle de evaluación que mida tasa de éxito en tareas de "delivery" y compare el efecto del ajuste GRPO frente a la política base de clonación de comportamiento.
- Base para fine-tuning en tareas específicas: al ser un modelo pequeño (menos de 1 M de parámetros según metadatos) y con licencia Apache 2.0, es adecuado como punto de partida para ajustes rápidos en nuevos entornos simulados.
- Prototipado de agentes encarnados en entornos personalizados: su tamaño reducido permite iterar en bucles de entrenamiento cortos en una sola GPU consumer, útil para validar recompensas dispersas antes de escalar a modelos mayores.
- Estudio de la brecha imitación-refuerzo: permite analizar cuánto mejora una política BC al aplicar GRPO con grupo pequeño (G = 4), un caso de interés para quienes investigan RL sample-efficient en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla con la clave `history` y la descripción "list of 9 values", sin valores numéricos ni métricas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 915.853 parámetros en safetensors, el peso en fp32 ocuparía aproximadamente 3,7 MB, por lo que cabría en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 1 GB de VRAM sería suficiente para los pesos; el cuello de botella sería el entorno de simulación asociado.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo VLA de control, el despliegue típico sería mediante un script de inferencia propio con el entorno simulado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia cualitativa, los modelos VLA open source más conocidos (OpenVLA, Octo, RT-2) tienen órdenes de magnitud más parámetros (miles de millones en OpenVLA, cientos de millones en Octo), contextos multimodales documentados y benchmarks públicos; este modelo, con 915.853 parámetros según el Hub, es sustancialmente más pequeño y carece de métricas publicadas.

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-grpo-g4 | 915.853 (Hub) | no disponible | no | apache-2.0 | Hugging Face |
| OpenVLA | ~7B | no disponible en esta ficha | sí (tareas de manipulación) | open source | Hugging Face |
| Octo | ~93M (small) / ~1,3B (large) | no disponible en esta ficha | sí | open source | Hugging Face |

Los datos de OpenVLA y Octo se incluyen solo como referencia de categoría; no se ha verificado su comparabilidad directa con este checkpoint.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, observaciones de entrada, espacio de acciones ni entorno de entrenamiento, lo que dificulta su uso fuera del contexto original.
- Métrica `history` sin valores: la única métrica reportada es una lista de 9 valores no mostrados, por lo que no se puede verificar el rendimiento real tras el ajuste GRPO.
- Tamaño de repositorio de 0,0 GB: los metadatos indican un tamaño prácticamente nulo, lo que puede deberse a pesos dispersos, a un error de empaquetado o a que el checkpoint no esté completo; conviene verificar los archivos antes de usarlo.
- Riesgo de sobreajuste al entorno de entrenamiento: al haberse ajustado 400.000 pasos con recompensa dispersa en un entorno concreto, la política puede no generalizar a variaciones de tarea, cámara o dinámica.
- Sin información sobre sesgos: no disponible.
- Sin información sobre idiomas: no disponible; al ser un modelo de control, la dimensión lingüística puede no aplicar.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Uso en producción: no recomendado sin una evaluación propia en el entorno objetivo, dado que no hay benchmarks públicos ni documentación de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
