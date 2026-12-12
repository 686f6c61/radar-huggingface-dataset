# AMIR9080/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene una política entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de aprendizaje por refuerzo profundo en el que un agente debe recoger botellas de salud mientras esquiva ataques enemigos. Lo publica el usuario AMIR9080 en Hugging Face, aparentemente como artefacto de un curso de aprendizaje por refuerzo, y se distribuye con la librería Sample-Factory 2.0, el framework de RL asíncrono distribuido desarrollado por Alex Petrenko.

No se trata de un modelo de lenguaje ni de un modelo generativo: es un checkpoint de agente de RL (pesos de red neuronal de política y valor) que se carga y ejecuta dentro del ecosistema Sample-Factory. Su relevancia es por tanto formativa y de reproducibilidad: sirve como ejemplo funcional de cómo empaquetar, versionar y compartir políticas de RL en el Hub, y permite reanudar el entrenamiento o evaluar el agente con los scripts `enjoy` y `train` del framework.

El repositorio ocupa 0,2 GB y no incluye información sobre arquitectura de red, hiperparámetros, número de pasos de entrenamiento ni composición del entorno más allá del identificador del escenario. El único dato de rendimiento declarado es una recompensa media de 5,51 con desviación de 1,93 sobre el propio entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de red neuronal para RL, entrenada con APPO; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones del entorno, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint nativo de Sample-Factory; no se documentan conversiones a GGUF u otros formatos) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (carga mediante `sample_factory.huggingface.load_from_hub`) |

## Arquitectura y entrenamiento

El modelo se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que desacopla la recolección de experiencia (workers de entorno) del cálculo de gradientes (learner), permitiendo escalar horizontalmente el entrenamiento en CPU y GPU. La política se aplica sobre observaciones visuales del entorno ViZDoom `doom_health_gathering_supreme`, un escenario de primera persona en el que el agente debe navegar, recoger botellas de salud y sobrevivir el máximo tiempo posible.

No se han publicado detalles sobre la arquitectura concreta de la red (número de capas, canales, tamaño de las capas recurrentes o feedforward), el número total de pasos de entorno consumidos, la configuración de hiperparámetros ni si se aplicaron técnicas auxiliares como reward shaping o curriculum. La model card únicamente documenta los comandos de descarga, evaluación y reanudación del entrenamiento con Sample-Factory 2.0.

## Capacidades

- Control de agente en un entorno de RL visual (ViZDoom `doom_health_gathering_supreme`): selecciona acciones de movimiento y recogida a partir de observaciones del juego.
- Política entrenada para maximizar recompensa en un escenario concreto de recogida de salud y supervivencia.
- Reanudación del entrenamiento: el checkpoint permite continuar el entrenamiento desde el punto en que se dejó, con `--restart_behavior=resume`.
- Evaluación reproducible: ejecutable con el script `enjoy` de Sample-Factory para medir recompensa media.
- Integración con el Hub: carga y subida mediante las utilidades de Hugging Face de Sample-Factory.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, capacidades multilingües, visión general, audio ni modo de razonamiento extendido. Es una política específica de tarea.

## Casos de uso

- Docencia y cursos de aprendizaje por refuerzo: el checkpoint sirve como ejemplo descargable y ejecutable para que los alumnos comparen su propio entrenamiento con una referencia publicada.
- Reproducción de experimentos: permite verificar la recompensa media declarada (5,51 ± 1,93) ejecutando el script `enjoy` en la misma configuración de entorno.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` para explorar variaciones de hiperparámetros, recompensas o currículos sobre el mismo escenario.
- Evaluación de infraestructura de RL: usar el checkpoint como carga de trabajo ligera para probar pipelines de Sample-Factory, workers asíncronos y despliegue en clúster.
- Benchmarking de algoritmos: comparar APPO frente a otros algoritmos (PPO, IMPALA) sobre `doom_health_gathering_supreme` partiendo de esta política como línea base.
- Demostración de publicación de artefactos de RL en el Hub: ejemplo de estructura de repositorio, model-index y comandos de carga para equipos que quieran versionar sus propias políticas.
- Pruebas de integración continua: validar que los scripts de carga y evaluación de Sample-Factory funcionan en un entorno limpio usando este repositorio como caso de prueba.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Tarea | Dataset / entorno | Metrica | Valor |
|---|---|---|---|---|
| APPO | reinforcement-learning | doom_health_gathering_supreme | mean_reward | 5,51 ± 1,93 |

No se han publicado otros resultados de benchmarks en la información disponible. No hay comparación con políticas alternativas sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (0,2 GB) incluye checkpoint y artefactos de TensorBoard; el modelo en sí es probablemente mucho menor, pero no se documenta la arquitectura ni el número de parámetros.
- GPU recomendadas: no disponible. Para evaluación de una política de ViZDoom de este tipo suele bastar una GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabida en GPU consumer: no confirmado; por el tamaño del artefacto es plausible, pero no verificable con la información disponible.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), carga desde el Hub con `python -m sample_factory.huggingface.load_from_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMIR9080/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no disponible | no disponible | Hugging Face |
| Políticas de referencia de Sample-Factory (p. ej. ejemplos oficiales de ViZDoom) | APPO | distintos escenarios ViZDoom | no disponible | según repositorio de Sample-Factory | GitHub / Hub |
| Otras políticas de curso publicadas en el Hub | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparativa se limita a disponibilidad y algoritmo.

## Limitaciones y advertencias

- Es una política específica de un único entorno; no generaliza a otras tareas ni a variaciones del escenario sin reentrenamiento.
- La recompensa media declarada (5,51 ± 1,93) no está verificada (`verified: false`) y corresponde al propio entorno de entrenamiento; no hay evaluación en entornos held-out.
- No se documentan sesgos, pero al ser un agente de RL sobre un videojuego no aplican consideraciones de sesgo lingüístico; sí puede heredar sesgos del diseño del escenario y de la función de recompensa.
- Riesgo de sobreajuste al escenario y a la semilla de entrenamiento; la desviación estándar alta (1,93 sobre media 5,51) sugiere varianza considerable entre episodios.
- Licencia no especificada: no se puede asumir uso comercial permitido. Es necesario contactar con el autor antes de cualquier uso en producción.
- Sin información sobre hiperparámetros, arquitectura ni pasos de entrenamiento, la reproducibilidad completa no está garantizada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de curso, no un modelo validado por la comunidad.
- No apto para tareas de lenguaje, visión general, generación de código ni agentes conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMIR9080/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
