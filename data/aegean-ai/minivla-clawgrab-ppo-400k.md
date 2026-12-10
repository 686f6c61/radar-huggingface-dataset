# aegean-ai/minivla-clawgrab-ppo-400k

## Resumen

MiniVLA-clawgrab-ppo-400k es un modelo de política visomotora (vision-language-action, VLA) de escala minima publicado por aegean-ai. Con apenas 915.853 parametros segun los pesos en safetensors, se trata de un artefacto experimental de investigacion mas que de un modelo de proposito general: es el resultado de afinar mediante PPO (optimizacion de politica proximal) una politica previamente entrenada por imitacion (behavioral cloning) sobre una tarea concreta de recogida o agarre ("clawgrab") con recompensa dispersa de entrega.

El modelo parte de un checkpoint de behavioral cloning y se somete a 400.000 pasos de entorno de PPO contra una recompensa dispersa de entrega. Es, por tanto, un ejemplo de ajuste por refuerzo sobre politicas VLA pequenas, un area de interes para quienes investigan el paso de imitacion a RL en robotica simulada o de bajo coste.

Su relevancia es limitada fuera del contexto de investigacion: no hay pipeline declarado, no se documentan idiomas, no hay benchmarks publicados y el repositorio ocupa 0.0 GB. Resulta util como referencia reproducible de un pipeline PPO sobre una politica VLA minima, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el proceso de entrenamiento pero no la arquitectura interna. Se sabe que el modelo es un MiniVLA afinado con PPO contra una recompensa dispersa de entrega, durante 400.000 pasos de entorno, partiendo de la politica de behavioral cloning. La model card incluye una tabla con una metrica llamada "history" cuyo valor es "lista de 8 valores", sin que se detallen los valores concretos ni la metrica asociada.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el simulador o entorno utilizado, ni si hubo etapas adicionales de RLHF o DPO. El unico dato cuantitativo de entrenamiento es el numero de pasos de entorno de PPO (400.000) y el punto de partida (politica de behavioral cloning).

## Capacidades

- Control visomotor: el modelo es una politica VLA, es decir, mapea observaciones visuales y posiblemente instrucciones a acciones, orientada a la tarea "clawgrab" con recompensa de entrega.
- Aprendizaje por refuerzo: entrenado con PPO sobre recompensa dispersa, lo que sugiere capacidad de optimizar comportamiento a partir de senales de recompensa escasas.
- Generacion de texto: no disponible; no hay evidencia de que el modelo genere lenguaje.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): vision probable por su naturaleza VLA, pero sin detalle en la model card.

## Casos de uso

- Investigacion en RL sobre politicas VLA: servir como checkpoint de referencia para reproducir o comparar el efecto de 400.000 pasos de PPO frente a la politica de behavioral cloning original en la tarea "clawgrab".
- Estudio de recompensas dispersas: analizar como una politica minima aprende una tarea de entrega cuando la recompensa es escasa, usando este modelo como linea base.
- Experimentos de sim2real a pequena escala: por su tamano minimo (menos de un millon de parametros), puede desplegarse en hardware embebido o en simuladores ligeros para pruebas de transferencia.
- Docencia y divulgacion: ejemplo didactico de pipeline completo imitacion -> RL (PPO) en robotica, con licencia permisiva.
- Comparacion de algoritmos de RL: usar el checkpoint como punto de partida para probar variantes de PPO, ajustes de recompensa o curricula.
- Pruebas de infraestructura de entrenamiento: validar herramientas de RL distribuido o de evaluacion en entornos con un modelo de coste computacional despreciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una metrica "history" descrita como lista de 8 valores, sin cifras ni contexto que permitan comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parametros, los pesos en fp32 ocupan aproximadamente 3,7 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada. Una GPU integrada o CPU es suficiente.
- Cabe en consumer GPU: si, en todas, incluida la gama baja.
- Opciones de despliegue: no disponible; al no haber pipeline declarado, no se confirma soporte en vLLM, llama.cpp, Ollama o TGI. Para uso experimental, cargar los safetensors con PyTorch es la via mas directa.
- Latencia y throughput estimados: no disponibles; dependen del entorno de simulacion y del bucle de control, no del modelo en si.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma categoria (politicas VLA minimas entrenadas con PPO) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre el dataset ni sobre posibles sesgos en las observaciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero una politica RL puede producir acciones fuera de distribucion en estados no vistos.
- Limitaciones de contexto o idioma: no se documentan; el modelo no parece orientado a lenguaje.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion, pero el modelo es experimental y no se ofrece garantia alguna.
- Caveats para produccion: sin pipeline declarado, sin benchmarks, sin documentacion de arquitectura ni de entorno de entrenamiento; no es adecuado como componente de produccion sin validacion adicional.
- La model card es extremadamente escueta y la metrica "history" no se detalla, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-400k
