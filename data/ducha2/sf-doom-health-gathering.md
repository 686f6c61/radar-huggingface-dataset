# ducha2/sf-doom-health-gathering

## Resumen

`sf-doom-health-gathering` es un agente de aprendizaje por refuerzo profundo entrenado con la librería SampleFactory para el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario `ducha2` como parte de la asignatura de la Unidad 8, Parte II, del curso Deep RL Course de Hugging Face. No es un modelo de lenguaje: es una política neuronal que recibe observaciones visuales del videojuego Doom y emite acciones discretas para recoger botiquines de salud mientras sobrevive.

El repositorio es un artefacto de tipo "sample-factory" con un tamaño de 0,0 GB, lo que indica que los pesos no están realmente alojados o son de tamaño despreciable. La model card es mínima: apenas un título, una línea de descripción y un bloque `model-index` con la métrica declarada por el autor. No hay información sobre arquitectura, hiperparámetros, número de pasos de entrenamiento ni configuración de la política.

Su relevancia es estrictamente educativa: sirve como referencia de cómo se publica un agente de RL entrenado con SampleFactory en el Hub de Hugging Face, con la metadata `model-index` que permite visualizar el resultado en la interfaz. No debe considerarse un modelo listo para producción ni tiene aplicaciones fuera del entorno ViZDoom para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL; la model card no detalla la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | No disponible (librería `sample-factory`) |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles de la arquitectura de la política. Por la librería declarada (`sample-factory`) y el entorno (`ViZDoom`, `doom_health_gathering_supreme`), lo esperable es una red convolucional que procesa fotogramas RGB del juego y produce una distribución sobre el espacio de acciones discreto de ViZDoom, entrenada con un algoritmo de policy gradient o actor-crítico implementado en SampleFactory. Sin embargo, ni el tipo de red, ni el número de capas, ni el algoritmo concreto, ni el número de pasos o episodios de entrenamiento aparecen en la model card.

Tampoco se documenta composición de datos (el entorno es procedural/simulado), mecanismos de exploración, ni si hubo ajuste fino posterior. La única información de entrenamiento disponible es la métrica declarada en el `model-index`: recompensa media de `8.5 +/- 2.0` en el conjunto `doom_health_gathering_supreme`, marcada como no verificada (`verified: false`).

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: recogida de botiquines de salud y supervivencia.
- Toma de decisiones a partir de observaciones visuales (fotogramas del juego), si la política sigue la configuración estándar de SampleFactory para ViZDoom.
- Ejecución de una política entrenada para un único entorno y una única tarea; no generaliza a otros escenarios.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, capacidades de agente multi-paso ni multilingüismo.

## Casos de uso

- Docencia en aprendizaje por refuerzo: usar el agente como ejemplo resuelto de la asignatura de la Unidad 8 del Deep RL Course para comparar curvas de recompensa con las de otros compañeros.
- Reproducción de experimentos de ViZDoom: cargar la política con SampleFactory y evaluar su recompensa media en `doom_health_gathering_supreme` para contrastar con el valor declarado de 8.5 ± 2.0.
- Línea base en proyectos de investigación docente: servir como referencia mínima frente a políticas propias entrenadas en el mismo entorno.
- Demostración de publicación de agentes de RL en Hugging Face: ilustra el uso de `model-index` y la integración con la librería `sample-factory` en el Hub.
- Pruebas de infraestructura de evaluación: validar pipelines que descargan un agente del Hub y lo ejecutan en ViZDoom antes de escalar a modelos mayores.
- Estudio de reproducibilidad: analizar qué metadatos faltan en una model card de RL (arquitectura, hiperparámetros, semillas) y qué haría falta para reproducir el resultado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Entorno / dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | doom_health_gathering_supreme | mean_reward | 8.5 +/- 2.0 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, por lo que los pesos no parecen estar incluidos o son de tamaño despreciable.
- GPU recomendadas: no disponible. Para ViZDoom con políticas convolucionales pequeñas suele bastar una GPU consumer, pero no hay datos en la información proporcionada.
- Cabe en GPU consumer: no confirmado; no hay datos de tamaño de la política.
- Opciones de despliegue: la librería declarada es `sample-factory`; no se documentan otras opciones (vLLM, llama.cpp, Ollama o TGI no aplican a un agente de RL).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de SampleFactory para `doom_health_gathering_supreme` ni métricas de referencia con las que comparar.

## Limitaciones y advertencias

- La model card es mínima: faltan arquitectura, hiperparámetros, número de pasos de entrenamiento, semillas y configuración del entorno.
- La licencia no está especificada, por lo que no se puede asumir uso comercial ni redistribución.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o estar incompletos; conviene verificar antes de intentar cargarlo.
- La métrica declarada (8.5 ± 2.0) está marcada como no verificada y no se acompaña de número de episodios ni desviación estándar detallada.
- El agente está especializado en un único entorno y una única tarea; no generaliza a otros mapas, escenarios ni tareas de ViZDoom.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- Riesgo de sobreajuste al entorno de entrenamiento y de comportamiento frágil ante cambios en la configuración de ViZDoom (resolución, framerate, acciones disponibles).

## Enlaces

- Hugging Face: https://huggingface.co/ducha2/sf-doom-health-gathering
- Librería SampleFactory (referenciada en los tags): no se proporciona URL en la información disponible.
- Entorno ViZDoom `doom_health_gathering_supreme` (referenciado en la model card): no se proporciona URL en la información disponible.
- Deep RL Course, Unidad 8 Parte II (referenciado en la model card): no se proporciona URL en la información disponible.
