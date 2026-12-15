# aegean-ai/picovla-d-clawgrab-ppo-60it-temp0p3

## Resumen

PicoVLA-D es un modelo de visión-lenguaje-acción (VLA) de pequeño tamaño desarrollado por aegean-ai, orientado a tareas de control robótico y manipulación, en concreto a una tarea de agarre denominada "clawgrab". Esta variante concreta, `picovla-d-clawgrab-ppo-60it-temp0p3`, es el resultado de un ajuste fino mediante aprendizaje por refuerzo con PPO (Proximal Policy Optimization) sobre una recompensa dispersa de entrega, partiendo de una política entrenada previamente por imitación (behavioral cloning).

El modelo se publica con licencia Apache 2.0 y formato safetensors, con un total de 915.853 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos ultraligeros aptos para inferencia en hardware modesto o embebido. La relevancia de esta publicación radica en que documenta un pipeline completo de entrenamiento en dos fases (imitación seguida de RL con PPO) para políticas VLA pequeñas, un enfoque cada vez más habitual para desplegar agentes robóticos con recursos limitados.

No obstante, la información pública disponible es muy escasa: la model card apenas incluye la licencia y una frase descriptiva, sin detalles sobre arquitectura, datos de entrenamiento, benchmarks ni idiomas. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo VLA, visión-lenguaje-acción, según el nombre y la descripción) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo PicoVLA-D, es decir, un modelo de visión-lenguaje-acción de la familia PicoVLA de aegean-ai, ajustado mediante PPO contra una recompensa dispersa de entrega ("sparse delivery reward"). El entrenamiento parte de una política de behavioral cloning (imitación supervisada) y aplica 60 iteraciones de PPO con una temperatura de muestreo de 0,3, según se deduce del identificador del repositorio (`ppo-60it-temp0p3`).

No se especifican en la información proporcionada el tipo de backbone (transformer, híbrido, etc.), el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de RLHF o DPO. La model card menciona una métrica denominada "history" con una lista de 7 valores, pero no se detallan los valores ni su significado, por lo que no es posible caracterizar la curva de aprendizaje ni el rendimiento final.

## Capacidades

- Control robótico y manipulación: el modelo está orientado a la tarea "clawgrab", presumiblemente un agarre con pinza o garra, aunque no se detalla el entorno ni el simulador.
- Política de acción entrenada por refuerzo: apto para generar acciones a partir de observaciones, aunque no se especifica si las observaciones incluyen imagen, texto o ambas.
- Ajuste por PPO sobre recompensa dispersa: capacidad de optimizar políticas en escenarios donde la señal de recompensa es escasa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el modelo sirve como punto de partida reproducible para estudiar el efecto de PPO sobre una política de imitación en tareas de agarre, gracias a que se publica el checkpoint intermedio de 60 iteraciones.
- Evaluación de políticas VLA ultraligeras: con menos de un millón de parámetros, es adecuado para experimentos de ablación sobre temperatura de muestreo (0,3 en esta variante) y número de iteraciones de PPO en entornos simulados.
- Despliegue en hardware embebido: el reducido tamaño del checkpoint (repo de 0,0 GB según el Hub) permite cargarlo en dispositivos con memoria muy limitada, como placas de desarrollo o robots de bajo coste.
- Benchmarking interno de pipelines de RL: puede utilizarse como referencia para comparar curvas de recompensa entre variantes de temperatura e iteraciones dentro de la familia PicoVLA-D.
- Prototipado de tareas de manipulación en simulación: útil para validar rápidamente si una política de imitación mejora con PPO antes de escalar a modelos mayores.
- Docencia y formación: ejemplo compacto y de licencia permisiva (Apache 2.0) para explicar el ciclo behavioral cloning → PPO en un contexto VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una métrica "history" con una lista de 7 valores sin detallar, por lo que no es posible presentar una tabla comparativa fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (915.853 parámetros en fp32 equivalen a unos 3,7 MB de pesos); en la práctica, el consumo vendrá dominado por el entorno de simulación o los sensores, no por el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU y en dispositivos embebidos.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se especifican; al estar en safetensors, es compatible con cargadores estándar de PyTorch/Hugging Face, pero no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (políticas VLA pequeñas ajustadas por RL). Los datos públicos de este modelo se limitan al número de parámetros y la licencia, por lo que cualquier comparación numérica sería especulativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PicoVLA-D clawgrab PPO 60it temp0.3 | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas VLA pequenas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, datos de entrenamiento, ni métricas de rendimiento, lo que dificulta evaluar su idoneidad en producción.
- Sesgos conocidos: no disponibles; al ser un modelo entrenado para una tarea robótica concreta ("clawgrab"), su comportamiento fuera de ese dominio es impredecible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se declaran idiomas ni longitud de contexto; no debe asumirse soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de integrarlo en productos.
- Caveat para producción: el identificador sugiere un checkpoint intermedio (60 iteraciones de PPO, temperatura 0,3); no hay evidencia de que sea la mejor variante de la familia ni de que esté listo para despliegue real.
- Entorno de evaluación no especificado: se desconoce si el rendimiento se midió en simulación o en robot físico, lo que afecta a la transferencia real.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-temp0p3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
