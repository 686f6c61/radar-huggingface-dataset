# AMIR9080/rl_course_vizdoom_health_gathering_supreme

## Resumen

`AMIR9080/rl_course_vizdoom_health_gathering_supreme` es un checkpoint de agente de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con el algoritmo APPO sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario AMIR9080 en Hugging Face y se enmarca dentro de un curso de RL, tal como indica el propio nombre del repositorio. No es un modelo de lenguaje: es una política neuronal que controla un agente en un videojuego 3D con observaciones visuales y recompensa escalar.

El modelo se entrenó con Sample-Factory 2.0, una librería de RL asíncrona y distribuida mantenida por Alex Petrenko, y se distribuye en el formato nativo de esa librería (checkpoint con pesos y estado del optimizador, no safetensors ni GGUF). El repositorio ocupa 1,1 GB, coherente con un checkpoint completo de Sample-Factory que incluye pesos de la política y del crítico, estado del optimizador y ficheros de configuración.

Su relevancia es acotada: sirve como referencia reproducible para prácticas de RL, verificación de pipelines de entrenamiento con APPO y como punto de partida para continuar entrenamiento o comparar hiperparámetros en ViZDoom. No tiene aplicación fuera del entorno para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + capas densas (política y crítica) para RL, entrenada con APPO (Asynchronous Proximal Policy Optimization) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones por frame del entorno ViZDoom) |
| Tipos de cuantizacion | no disponible (checkpoint nativo de Sample-Factory, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint nativo de Sample-Factory (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El agente utiliza el algoritmo APPO, una variante asíncrona de PPO implementada en Sample-Factory 2.0, que combina workers de muestreo en paralelo con un learner central y sincronización periódica de pesos. La política procesa observaciones visuales del entorno ViZDoom (frames renderizados del juego) mediante una torre convolucional y produce acciones discretas sobre el espacio de acciones del escenario `health_gathering_supreme`. El checkpoint incluye tanto la política como la función de valor, además del estado del optimizador, lo que permite reanudar el entrenamiento.

No se dispone de información sobre el número total de pasos de entorno consumidos durante el entrenamiento, la composición del dataset (en RL no hay dataset estático, sino interacción con el simulador), ni sobre técnicas adicionales como recompensas conformadas o currículos. El autor declara un resultado de recompensa media de 9,58 ± 5,23 en el entorno `doom_health_gathering_supreme`, sin verificación externa (`verified: false`).

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones visuales.
- Toma de decisiones secuenciales en episodios con recompensa escalar (recoger ítems de salud en el escenario).
- Reanudación de entrenamiento: el checkpoint permite continuar con `--restart_behavior=resume`.
- Evaluación mediante el script `enjoy` de Sample-Factory.
- Exportación a Hugging Face Hub mediante `--push_to_hub`.
- No soporta generación de texto, código, matemáticas, visión general, tool calling, agentes multi-paso fuera del entorno, ni capacidades multilingües.

## Casos de uso

- Docencia y prácticas de RL: el checkpoint sirve como punto de partida o referencia en un curso para que los estudiantes comparen sus propias políticas con una entrenada previamente en el mismo entorno.
- Reproducción de experimentos APPO: permite verificar que una instalación de Sample-Factory 2.0 funciona correctamente ejecutando el script `enjoy` y comprobando que la recompensa media ronda los 9,58 declarados.
- Entrenamiento continuado (fine-tuning en RL): reanudar el entrenamiento con `--restart_behavior=resume` para explorar hiperparámetros, recompensas conformadas o variaciones del entorno partiendo de una política ya entrenada.
- Evaluación comparativa de algoritmos: usar este agente APPO como línea base frente a otros algoritmos (PPO, IMPALA, SAC) en el mismo escenario ViZDoom.
- Análisis de robustez y varianza: la desviación estándar declarada (±5,23) permite estudiar la variabilidad de la política en distintos episodios y semillas.
- Integración en pipelines de investigación: cargar el modelo desde el Hub con `load_from_hub` y ejecutarlo en un bucle de evaluación automatizado para generar métricas de recompensa por episodio.
- Demostración de despliegue de checkpoints de RL en el Hub: ejemplo mínimo de cómo publicar y consumir un agente de Sample-Factory en Hugging Face.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9,58 +/- 5,23 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,1 GB, pero ese tamaño incluye pesos, estado del optimizador y ficheros auxiliares, no solo la política de inferencia.
- GPU recomendadas: no disponible. Al ser un entorno ViZDoom con renderizado, se recomienda una GPU con soporte gráfico para el simulador, pero no hay datos específicos en la ficha.
- Cabe en GPU de consumo: no disponible (no se especifica el tamaño de la política).
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), carga desde el Hub con `python -m sample_factory.huggingface.load_from_hub -r AMIR9080/rl_course_vizdoom_health_gathering_supreme`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia genérica de la misma categoría (agentes RL en ViZDoom entrenados con Sample-Factory), existirían otros checkpoints publicados en el Hub bajo la misma librería, pero no se han incluido datos de ellos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMIR9080/rl_course_vizdoom_health_gathering_supreme | no disponible | no aplica | mean_reward 9,58 +/- 5,23 (no verificado) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un agente de RL entrenado en un simulador concreto, su comportamiento está sobreajustado a la dinámica y a la distribución de recompensas de `doom_health_gathering_supreme`.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la generalización pobre fuera del entorno de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: el resultado de recompensa media está marcado como no verificado (`verified: false`) y presenta una desviación estándar elevada (±5,23 sobre 9,58), lo que indica alta varianza entre episodios. El checkpoint está pensado para docencia e investigación, no para despliegue en producción.
- El repositorio no incluye información sobre el número de pasos de entrenamiento, la configuración exacta de hiperparámetros ni la semilla utilizada, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/AMIR9080/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
