# HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v3

## Resumen

`rl_course_vizdoom_health_gathering_supreme_v3` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de vídeo-juego en primera persona en el que el agente debe recoger botiquines mientras esquiva ataques. Lo publica el usuario HO-YEN-JUNG en Hugging Face como artefacto de un curso de RL, y no es un modelo de lenguaje: es una política neuronal entrenada para una tarea concreta de control visual.

El entrenamiento se ha realizado con Sample-Factory 2.0, una biblioteca de RL asíncrono distribuido que implementa APPO y ofrece integración nativa con el Hub de Hugging Face para cargar, reanudar y publicar experimentos. El repositorio ocupa 0,2 GB, lo que corresponde a los pesos de la política (red convolucional para observaciones visuales más cabecera de política y valor) y a los ficheros de configuración del experimento.

Su relevancia es acotada pero práctica: sirve como referencia reproducible de un pipeline completo de RL (entrenamiento, carga desde el Hub, evaluación con el script `enjoy` y reanudación del entrenamiento) y como punto de partida para comparar variantes del mismo entorno. El autor declara una recompensa media de 10,00 ± 5,07 en el entorno, un resultado modesto que sugiere una política parcialmente entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL profundo (APPO) con codificador visual convolucional; detalles de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la política consume observaciones del entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | Pesos de Sample-Factory (checkpoint del experimento); formato exacto no disponible |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante de PPO con trabajadores asíncronos que desacopla la recolección de experiencias de la actualización de la política mediante colas de política y de valor. La política procesa observaciones visuales del entorno ViZDoom a través de un codificador convolucional y produce la distribución de acciones; los hiperparámetros concretos (número de capas, canales, tamaño de la capa recurrente si la hay) no están documentados en la información disponible.

El entorno `doom_health_gathering_supreme` es un escenario de ViZDoom de dificultad "supreme" en el que el agente debe recoger objetos de salud mientras recibe daño. No se dispone de datos sobre el número total de pasos de entrenamiento, la composición del dataset (generado por interacción con el simulador) ni sobre el uso de técnicas de ajuste posteriores como RLHF o DPO, que no aplican a este tipo de modelo. El autor documenta los comandos para descargar el modelo con `sample_factory.huggingface.load_from_hub`, evaluarlo con el script `enjoy` y reanudar el entrenamiento con `--restart_behavior=resume`.

## Capacidades

- Control visual en entornos ViZDoom: selecciona acciones a partir de fotogramas del juego.
- Ejecución de políticas entrenadas con APPO mediante los scripts de Sample-Factory.
- Reanudación del entrenamiento desde el checkpoint publicado.
- Evaluación reproducible con el script `enjoy` del entorno correspondiente.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes multi-paso fuera del bucle de interacción con el simulador.
- No hay soporte multilingüe ni capacidades multimodales más allá de la observación visual del entorno.

## Casos de uso

- Reproducción de experimentos de un curso de RL: cargar el checkpoint desde el Hub con `load_from_hub` y ejecutar `enjoy` para verificar la recompensa declarada (10,00 ± 5,07) en `doom_health_gathering_supreme`.
- Línea base para comparar algoritmos: usar este agente APPO como referencia frente a otras variantes (PPO, R2D2, IMPALA) entrenadas en el mismo entorno y con la misma configuración.
- Reanudación de entrenamiento: el autor indica el comando con `--restart_behavior=resume` y `--train_for_env_steps`, de modo que el checkpoint sirve para continuar el entrenamiento desde el paso en que se detuvo.
- Evaluación de pipelines de RL asíncrono: validar el funcionamiento de Sample-Factory 2.0 en un entorno ViZDoom concreto antes de escalar a configuraciones distribuidas.
- Docencia y demostraciones: mostrar de forma tangible el ciclo completo de un proyecto de RL (entrenamiento, publicación en el Hub, carga y despliegue de la política).
- Pruebas de infraestructura de evaluación: integrar el script `enjoy` en un flujo automatizado que verifique que los checkpoints publicados cargan y producen recompensas dentro del rango esperado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Tarea | Entorno | Metrica | Valor |
|---|---|---|---|---|
| APPO | reinforcement-learning | doom_health_gathering_supreme | mean_reward | 10,00 +/- 5,07 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB, por lo que la inferencia debería caber con holgura en GPUs de consumo, aunque no se documenta el consumo real.
- GPU recomendadas: no disponible. Una política de RL visual de este tamaño es ejecutable en GPU de gama media; también puede ejecutarse en CPU, con mayor latencia.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio (0,2 GB), aunque el autor no lo confirma.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`) y carga desde el Hub con `python -m sample_factory.huggingface.load_from_hub`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl_course_vizdoom_health_gathering_supreme_v3 (este) | APPO | doom_health_gathering_supreme | Observacion visual de ViZDoom | No disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de Sample-Factory en ViZDoom | APPO u otros algoritmos | doom_health_gathering_supreme y variantes | Observacion visual de ViZDoom | Variable segun autor | No disponible en la informacion proporcionada |
| Algoritmos alternativos (PPO, R2D2, IMPALA) | Diversos | doom_health_gathering_supreme | Observacion visual de ViZDoom | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de comparativas publicadas con métricas para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El resultado declarado (10,00 ± 5,07 de recompensa media) es modesto y no está verificado; la política puede tener un rendimiento limitado en el entorno.
- No es un modelo de lenguaje ni multimodal general: solo funciona en el entorno `doom_health_gathering_supreme` de ViZDoom y con la configuración de Sample-Factory asociada.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- Los idiomas soportados no están disponibles porque el modelo no procesa texto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de sobreajuste al entorno concreto y de degradación si se cambian las condiciones de observación o la configuración del simulador.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma por tratarse de un agente de RL.

## Enlaces

- Hugging Face: https://huggingface.co/HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v3
- Repositorio Sample-Factory 2.0: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
