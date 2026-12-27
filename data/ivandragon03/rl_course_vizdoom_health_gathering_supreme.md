# Ivandragon03/rl_course_vizdoom_health_gathering_supreme

## Resumen

`Ivandragon03/rl_course_vizdoom_health_gathering_supreme` es un agente de refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) mediante la librería Sample Factory. Lo desarrolla el usuario Ivandragon03 como ejercicio de la unidad 8 del Deep RL Course de Hugging Face, y no es un modelo de lenguaje generativo tipo transformer GPT: es una política para entornos visuales de ViZDoom.

El entorno es `doom_health_gathering_supreme`: un laberinto con suelo ácido en el que el agente debe recoger kits médicos para sobrevivir. El entrenamiento se realizó durante aproximadamente 20 millones de fotogramas, ejecutado en CPU, y la política alcanza una recompensa media de 12,90 ± 4,95 sobre 30 partidas evaluadas con el sistema de puntuación real del juego.

Su relevancia es metodológica y docente: sirve como referencia reproducible de un pipeline de RL con observaciones visuales y entornos de recompensa dispersa, y muestra el efecto del presupuesto de entrenamiento (10 frente a 20 millones de fotogramas) en la recompensa final. El repositorio ocupa 0,3 GB e incluye `results.json` y `doom.py` como artefactos de evaluación y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal convolucional entrenada con APPO mediante Sample Factory; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo Mixture of Experts) |
| Longitud de contexto | no disponible; el entorno ViZDoom procesa fotogramas de observacion del juego |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; el modelo no es de procesamiento de lenguaje natural |
| Licencia | no disponible |
| Formato de pesos | no disponible en la informacion proporcionada; libreria de despliegue: sample-factory |

Otros datos declarados: tamanio del repositorio de 0,3 GB, tarea `reinforcement-learning`, biblioteca `sample-factory`, actualizacion del 2026-12-24.

## Arquitectura y entrenamiento

El modelo es un agente de reinforcement learning visual entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre la infraestructura de Sample Factory. APPO combina recolección asíncrona de experiencia en workers paralelos con una actualización PPO del actor-critic, lo que permite escalar el número de fotogramas procesados por segundo sin sincronización estricta entre política y recolectores. La política toma como entrada la observación visual del entorno y produce una distribución sobre el espacio de acciones del juego; el autor menciona que las evaluaciones se realizan escogiendo siempre la acción más probable (modo greedy sobre la política).

El entrenamiento se ejecutó durante aproximadamente 20,0 millones de fotogramas en CPU, en el entorno `doom_health_gathering_supreme`. La recompensa de entrenamiento usa recompensas auxiliares propias del entorno, mientras que la evaluación se hace con la puntuación real del juego para evitar sesgo por dichos incentivos. El autor reporta una comparación entre el checkpoint de 10 millones de fotogramas y el de 20 millones, ambos evaluados en las mismas condiciones, lo que evidencia la ganancia por presupuesto adicional de experiencia.

## Capacidades

- Control de agente visual: selección de acciones a partir de observaciones del entorno ViZDoom.
- Recolección de objetivos en entorno con recompensa dispersa y peligro ambiental (suelo ácido).
- Ejecución de política en modo determinista (acción de máxima probabilidad) y estocástica para evaluación.
- Enfoque agnóstico al estado latente: la política actúa directamente sobre la observación, sin memoria explícita declarada.
- No soporta tool calling, function calling ni orquestación de agentes.
- No dispone de capacidades multilingües, de generación de código, de visión de propósito general ni de modo de razonamiento.
- No usa etiquetas think.

## Casos de uso

- Reproducción del ejercicio de la unidad 8 del Deep RL Course: clonar el repositorio, cargar los pesos con Sample Factory y ejecutar `doom.py` para validar el agente en `doom_health_gathering_supreme`.
- Referencia docente para explicar APPO: comparar la política entrenada durante 10 millones de fotogramas con la de 20 millones para ilustrar el efecto del presupuesto de entrenamiento en la recompensa media (11,74 ± 5,65 frente a 12,90 ± 4,95 en 30 partidas).
- Evaluación de frameworks de RL: usar el agente como línea base para medir latencia, throughput y reproducibilidad de Sample Factory en entornos visuales discretos.
- Skeleton de pipeline de experimentación: reutilizar el script `doom.py` y el formato de `results.json` como plantilla de registro de métricas de evaluación determinista en scripts de RL.
- Benchmark de entornos de recompensa dispersa: emplear el entorno y la recompensa reportada como objeto de comparación frente a otros algoritmos (PPO síncrono, A2C, R2D2) en experimentos académicos.
- Análisis de variabilidad estadística: revisar los resultados por partida (peor 3,2, mejor 21,0) para estudiar varianza de política en entornos con ciclo de supervivencia y recurso limitado.

## Benchmarks y rendimiento

resultados declarados por el autor (`verified: false`):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward (30 partidas) | 12,90 ± 4,95 |
| APPO | doom_health_gathering_supreme | mean_reward (120 partidas) | 13,28 ± 5,71 |
| APPO (checkpoint 10 M de fotogramas) | doom_health_gathering_supreme | mean_reward | 11,74 ± 5,65 |

Datos adicionales del autor: partida peor 3,2, mejor 21,0 en la evaluación de 30 partidas; el autor cita además una "voto 7,58" para el checkpoint evaluado en 120 partidas y "voto 6,09" para el checkpoint de 10 millones de fotogramas; la definición exacta de esa métrica no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entrenamiento reportado se ejecutó en CPU y el repositorio ocupa 0,3 GB, lo que sugiere que no requiere GPU para despliegue.
- GPU recomendadas: no disponible. Al ser un entrenamiento realizado en CPU, no hay requisitos de GPU declarados por el autor.
- Encaje en GPU de consumo: no disponible de forma explícita; no se declara requisito de VRAM.
- Opciones de despliegue: librería `sample-factory` con el script `doom.py`; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El autor solo indica aproximadamente 20 millones de fotogramas de entrenamiento en CPU, sin datos de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivandragon03/rl_course_vizdoom_health_gathering_supreme (APPO, 20 M fotogramas) | Politica RL visual | doom_health_gathering_supreme | 12,90 ± 4,95 | no disponible | Hugging Face |
| Ivandragon03/rl_course_vizdoom_health_gathering_supreme (checkpoint 10 M fotogramas) | Politica RL visual | doom_health_gathering_supreme | 11,74 ± 5,65 | no disponible | Referenciado por el autor, checkpoint no verificado en la informacion disponible |
| Otras politicas de RL para ViZDoom | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de comparativas con agentes de terceros para el mismo entorno; las cifras anteriores provienen exclusivamente del autor del modelo.

## Limitaciones y advertencias

- Tarea específica: la política está entrenada para un único entorno (`doom_health_gathering_supreme`) y no generaliza a otras tareas de RL ni a entornos visuales distintos.
- No es un modelo de lenguaje: no genera texto, no admite tool calling ni instrucciones en lenguaje natural.
- Resultados no verificados: el campo `verified` del model-index es `false`; las cifras de recompensa provienen del autor.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial debe considerarse restringido hasta confirmación por el autor.
- Variabilidad alta: ± 4,95 sobre una media de 12,90 (y el autor reporta partidas entre 3,2 y 21,0) implican una dispersión considerable en el rendimiento por episodio.
- Dependencia de recompensas auxiliares: la recompensa de entrenamiento incluye incentivos adicionales propios del entorno; el autor advierte que la evaluación se hace con la puntuación real del juego.
- Sin datos de idiomas, cuantización ni formato de pesos: no es posible verificar compatibilidad con herramientas de despliegue estándar de LLM.
- Repositorio de baja tracción: 0 descargas y 0 likes en Hugging Face, sin validación externa de la comunidad.
- Documentación parcial: los pesos y el código están en el repositorio, pero la model card está en italiano y no describe la arquitectura de la red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivandragon03/rl_course_vizdoom_health_gathering_supreme
- Sample Factory: https://www.samplefactory.dev/
- Deep RL Course de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Artefactos citados en la model card: `results.json` y `doom.py` (en el propio repositorio)
