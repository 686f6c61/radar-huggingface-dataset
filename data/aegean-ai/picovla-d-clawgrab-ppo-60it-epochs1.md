# aegean-ai/picovla-d-clawgrab-ppo-60it-epochs1

## Resumen

PicoVLA-D `clawgrab` es un modelo de vision-language-action (VLA) de tamano muy reducido (aproximadamente 916 000 parametros segun los metadatos del Hub) desarrollado por aegean-ai. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica inicial de clonacion de comportamiento (behavioral cloning), entrenado contra una recompensa dispersa de entrega (`delivery reward`) en la tarea `clawgrab`. La variante publicada aplica un epoch por batch, con 60 iteraciones de entrenamiento.

El modelo esta pensado como material didactico y de investigacion para el estudio de aprendizaje por refuerzo aplicado a politicas VLA, tal como indica el enlace a la pagina de la leccion del autor. Su relevancia radica en que muestra un pipeline completo y reproducible de PPO sobre una politica BC en un entorno de manipulacion, con una configuracion de hiperparametros documentada y un historial de metricas publicadas.

Por su escala (menos de un millon de parametros) no es un modelo de proposito general: es una politica especializada para la tarea `clawgrab` dentro de un entorno concreto, y debe evaluarse en ese contexto. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica VLA; detalles internos no publicados) |
| Parametros totales | 915 853 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un ajuste fino de PicoVLA-D mediante PPO contra una recompensa dispersa de entrega, partiendo de la politica de clonacion de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`. La configuracion de entrenamiento documentada incluye: `clip` 0.2, `critic_warmup` 5, `detach_critic` True, `epochs` 1, `gamma` 0.99, `lam` 0.95, `horizon` 64, `iters` 60, `lr` 3e-05, `max_kl` 0.01, `minibatch` 1024, `n_envs` 128, `temp` 0.5 y `seed` 0. La variante corresponde a un epoch por batch.

El historial de entrenamiento registra `rollout_delivery`, `greedy_delivery` y `approx_kl` en las iteraciones 1, 10, 20, 30, 40, 50 y 60. La metrica `greedy_delivery` pasa de 0.692 en la iteracion 1 a 0.700 en la iteracion 60, con maximos de 0.748 en la iteracion 30. La `approx_kl` se mantiene controlada por debajo de `max_kl` (0.01) en todos los puntos registrados, con un maximo de 0.00618 en la iteracion 10. No se documentan detalles sobre la arquitectura del backbone, la composicion del dataset ni el proceso de recogida de datos.

## Capacidades

- Politica de accion para la tarea `clawgrab` en un entorno de manipulacion (vision-language-action).
- Salida de acciones condicionada por observaciones del entorno, segun el paradigma VLA.
- Entrenamiento por refuerzo con PPO sobre recompensa dispersa de entrega.
- No se documentan capacidades de generacion de texto, codigo, matematicas ni vision de proposito general.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta soporte multilingue.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigacion en aprendizaje por refuerzo para politicas VLA: el modelo sirve como referencia reproducible de un pipeline PPO sobre una politica BC, con hiperparametros y metricas publicadas, adecuado para comparar variantes de entrenamiento.
- Docencia y formacion: la model card enlaza a una leccion (`ppo-vla`) del autor, por lo que el modelo puede usarse como ejemplo practico en cursos sobre RL aplicado a robotica y manipulacion.
- Evaluacion de recompensas dispersas: permite estudiar como evoluciona `greedy_delivery` frente a `rollout_delivery` a lo largo de 60 iteraciones, util para analizar estabilidad del entrenamiento PPO.
- Reproduccion de experimentos: con `seed` 0 y configuracion completa, es util para replicar resultados y validar implementaciones de PPO en entornos de simulacion.
- Punto de partida para ajustes finos adicionales: al partir de una politica BC concreta (`picovla-d-clawgrab-bc@v3`), puede servir como base para experimentos de RL con otras recompensas o variantes de entorno.
- Analisis de sensibilidad de hiperparametros: la variante "un epoch por batch" permite compararla con otras variantes de PicoVLA-D del mismo autor para estudiar el efecto de `epochs` en la convergencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es el historial de entrenamiento del propio entorno:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 1.69e-09 |
| 10 | 0.722 | 0.724 | 0.00618 |
| 20 | 0.704 | 0.734 | 0.000559 |
| 30 | 0.744 | 0.748 | 0.000901 |
| 40 | 0.675 | 0.706 | 0.00222 |
| 50 | 0.71 | 0.702 | 0.00484 |
| 60 | 0.742 | 0.7 | 0.00358 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 915 853 parametros (menos de 1 millon); en precision completa ocupa del orden de unos pocos megabytes, aunque el dato exacto no esta disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se documentan en la model card; al estar en formato safetensors, puede cargarse con las librerias habituales de PyTorch/Hugging Face, pero no hay guia de despliegue publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-ppo-60it-epochs1 | 915 853 | no disponible | greedy_delivery 0.700 (iter. 60) | Apache 2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |
| Otras variantes PicoVLA-D de aegean-ai | no disponible | no disponible | no disponible | no disponible | no verificado en esta busqueda |

No se dispone de datos suficientes para comparar con modelos VLA de otros autores de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (`clawgrab`); no es un modelo de proposito general y no debe usarse fuera de ese entorno.
- Escala muy reducida (menos de 1 millon de parametros): capacidad limitada para generalizar a tareas o entornos no vistos.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado en un entorno simulado concreto, su comportamiento fuera de ese entorno es impredecible.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas en el entorno de manipulacion.
- No se documentan limitaciones de contexto ni de idioma; la informacion al respecto no esta disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo solo es util en el entorno para el que fue entrenado.
- Los datos de rendimiento son del propio entorno de entrenamiento; no hay validacion independiente publicada.
- Las metricas `greedy_delivery` muestran oscilacion (0.748 en iter. 30 frente a 0.700 en iter. 60), por lo que la seleccion del checkpoint final debe evaluarse con cuidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-epochs1
- Pagina de la leccion del autor: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Politica base referenciada: aegean-ai/picovla-d-clawgrab-bc@v3 (referenciada en la model card; no se proporciona URL directa)
