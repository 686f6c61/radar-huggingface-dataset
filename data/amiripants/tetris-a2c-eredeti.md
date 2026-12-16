# amiripants/tetris-a2c-eredeti

## Resumen

`tetris-a2c-eredeti` es un agente de aprendizaje por refuerzo entrenado con el algoritmo A2C (Advantage Actor-Critic) mediante la librería `stable-baselines3` para jugar a una variante de Tetris denominada "Polyois Tetris", implementada en el entorno `tetris_gym_szte` (tablero de 8×16 y 9 tipos de pieza). Lo publica el usuario de Hugging Face `amiripants` como proyecto de asignatura de aprendizaje por refuerzo, y el repositorio tiene un tamaño de 0,0 GB, sin descargas ni "likes" en el momento de redactar esta ficha.

No es un modelo de lenguaje: no procesa texto ni genera respuestas, sino que mapea observaciones del estado del tablero y de la pieza actual a una acción de colocación o movimiento. Su relevancia es académica y de referencia: sirve como ejemplo reproducible y ligero de entrenamiento A2C con hiperparámetros por defecto en un entorno de juego, con métricas de evaluación publicadas (media de 77,8 puntos en 100 partidas con semillas 0–99).

La información disponible es escasa: la model card está en húngaro, no declara licencia ni idiomas, y no incluye arquitectura de red, número de parámetros ni formato de pesos más allá de la librería `stable-baselines3`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política y función de valor de A2C (stable-baselines3); capas y tamaños no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación = tablero + pieza) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de `stable-baselines3` (formato `.zip` de la librería); no se detalla en la información disponible |

## Arquitectura y entrenamiento

El agente se entrena con A2C (Advantage Actor-Critic) de `stable-baselines3` usando los hiperparámetros por defecto de la librería. La observación combina el estado del tablero y la pieza actual, y la recompensa es la "original" del entorno `tetris_gym_szte`. El entorno es un Tetris de 8×16 con 9 tipos de pieza ("Polyois Tetris").

El entrenamiento se realizó durante 1.000.000 de pasos de interacción con el entorno, con un tiempo de entrenamiento de 12,3 minutos en CPU. No se especifica en la información disponible la composición de datos (no aplica, al ser aprendizaje por refuerzo online), ni si se aplicaron técnicas adicionales como normalización de ventajas, redes recurrentes o currículo de dificultad. Tampoco se detalla la arquitectura interna de la red neuronal de la política.

## Capacidades

- Control de un entorno de Tetris 8×16 con 9 tipos de pieza mediante acciones discretas.
- Toma de decisiones por refuerzo a partir de la observación del tablero y de la pieza actual.
- Evaluación reproducible con semillas 0–99: media de 77,8 puntos, desviación típica de 13,2, mínimo 48, máximo 123, 4,85 líneas eliminadas y 36,5 piezas colocadas de media por partida.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle propio del entorno.
- Capacidades multilingües: no aplica.

## Casos de uso

- Docencia y prácticas de aprendizaje por refuerzo: el agente sirve como ejemplo mínimo y reproducible de entrenamiento A2C con `stable-baselines3` en un entorno de juego, con métricas de evaluación publicadas para comparar contra otras configuraciones.
- Línea base de referencia en experimentos con `tetris_gym_szte`: al usar hiperparámetros por defecto y 1.000.000 de pasos, permite medir la mejora de variantes con recompensas modificadas, redes más profundas o algoritmos alternativos (PPO, DQN).
- Pruebas de integración de entornos Gymnasium: el código de uso de la model card muestra cómo cargar el agente y ejecutar `act(obs)` sobre `TetrisGym(width=8, height=16)`, útil para validar pipelines de RL.
- Demostraciones y visualización de partidas: la model card incluye un GIF de una partida completa con semilla 0, lo que facilita presentar el comportamiento del agente en clase o en informes.
- Evaluación de robustez del entorno: ejecutar el agente con semillas 0–99 permite estudiar la varianza del rendimiento (desviación típica de 13,2 puntos) y detectar estados de fallo del entorno.
- Prototipado rápido en CPU: con 12,3 minutos de entrenamiento en CPU, el flujo completo de entrenamiento y evaluación es viable en equipos sin GPU, adecuado para aulas y laboratorios con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 partidas de prueba (semillas 0–99, puntuación original):

| Métrica | Valor |
|---|---|
| Puntuación media | 77,8 |
| Desviación típica | 13,2 |
| Puntuación mínima | 48 |
| Puntuación máxima | 123 |
| Líneas eliminadas (media) | 4,85 |
| Piezas colocadas (media) | 36,5 |

No se han publicado resultados de benchmarks comparativos con otros agentes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entrenamiento se realizó en CPU y el agente es de tamaño reducido, por lo que no requiere GPU.
- GPU recomendadas: no aplica; el entrenamiento documentado usó CPU (12,3 minutos para 1.000.000 de pasos).
- Cabe en cualquier equipo consumer, incluido un portátil sin GPU dedicada.
- Opciones de despliegue: carga mediante `stable-baselines3` y el entorno `tetris_gym_szte`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un agente de RL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de RL para el mismo entorno ni métricas de comparación con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución; conviene contactar con el autor antes de reutilizar los pesos.
- Rendimiento limitado: la puntuación media de 77,8 y las 4,85 líneas eliminadas por partida indican un agente básico, entrenado con hiperparámetros por defecto y sin ajuste fino.
- Alta varianza entre semillas: la desviación típica de 13,2 puntos sobre una media de 77,8 supone una dispersión considerable; el mínimo de 48 frente al máximo de 123 refleja comportamiento inconsistente.
- Dependencia del entorno: el agente está entrenado específicamente para `tetris_gym_szte` con tablero 8×16 y 9 tipos de pieza; no es transferible a otros Tetris sin reentrenamiento.
- Documentación incompleta: la model card no detalla arquitectura de red, número de parámetros, formato exacto de pesos ni hiperparámetros concretos.
- Sin datos de sesgo ni de alucinación: no aplica al no ser un modelo de lenguaje.
- Repositorio con 0 descargas y 0 "likes": no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-a2c-eredeti
- Entorno `tetris_gym_szte`: https://github.com/szegedai/tetris_gym_szte
- Librería `stable-baselines3`: no se incluye enlace en la información disponible.
