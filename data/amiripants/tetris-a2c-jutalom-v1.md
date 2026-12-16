# amiripants/tetris-a2c-jutalom-v1

## Resumen

`amiripants/tetris-a2c-jutalom-v1` es un agente de aprendizaje por refuerzo entrenado con el algoritmo A2C (Advantage Actor-Critic) de la librería stable-baselines3 para jugar a una variante de Tetris denominada Polyois Tetris. El entorno utilizado es `tetris_gym_szte`, del repositorio szegedai, con un tablero de 8x16 y 9 tipos de piezas. El autor lo describe como un trabajo de asignatura de aprendizaje por refuerzo.

El agente se entrenó durante 1.000.000 de pasos en CPU (10,6 minutos) con hiperparámetros por defecto de A2C y una función de recompensa "v1" que aplica una penalización fuerte. Sobre 100 partidas de prueba (semillas 0-99) obtiene una puntuación media de 69,9 con desviación estándar de 22,4, un mínimo de 32 y un máximo de 145, eliminando de media 4,15 líneas y colocando 34,6 piezas por partida.

Es relevante únicamente como ejemplo didáctico reproducible de RL aplicado a un entorno tipo gym con observaciones del tablero y la pieza actual; no es un modelo de lenguaje ni un agente de propósito general. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política y función de valor neuronales de A2C (stable-baselines3); detalles de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observaciones por paso: representación del tablero 8x16 más la pieza actual |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (agente de control, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | Formato de stable-baselines3 (no se especifica en la información disponible) |

## Arquitectura y entrenamiento

El agente emplea A2C (Advantage Actor-Critic) con los hiperparámetros por defecto de stable-baselines3. La observación combina el estado del tablero de 8x16 con la pieza actual, y la acción selecciona movimientos sobre el entorno `tetris_gym_szte`, que define 9 tipos de pieza. No se especifica en la información disponible la arquitectura concreta de las redes (número de capas, unidades ocultas, funciones de activación) ni si comparten tronco.

El entrenamiento consistió en 1.000.000 de pasos ejecutados en CPU en 10,6 minutos. La recompensa utilizada es la variante "v1 (erős büntetés)" (penalización fuerte), definida por el autor; no se detalla la fórmula exacta de la recompensa ni la composición del conjunto de entrenamiento. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Control de un entorno de Tetris (Polyois Tetris, tablero 8x16, 9 piezas) mediante acciones discretas.
- Política entrenada con A2C que maximiza la recompensa definida por el autor (variante v1 con penalización fuerte).
- Inferencia paso a paso a través del método `act` del agente de stable-baselines3.
- Evaluación reproducible con semillas fijas (0-99) sobre 100 partidas.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Docencia y prácticas de aprendizaje por refuerzo: el agente sirve como referencia reproducible para comparar algoritmos (A2C frente a PPO, DQN) en un entorno gym concreto, dado que el autor documenta hiperparámetros, pasos de entrenamiento y métricas de evaluación.
- Línea base de comparación en experimentos de RL: al estar entrenado con hiperparámetros por defecto de A2C durante 1.000.000 de pasos, permite medir mejoras de recompensas o algoritmos alternativos sobre el mismo entorno `tetris_gym_szte`.
- Estudio de diseño de recompensas: la variante "v1 (erős büntetés)" con penalización fuerte permite analizar cómo afecta la función de recompensa al comportamiento resultante (puntuación media 69,9, 4,15 líneas eliminadas de media).
- Integración en pipelines de evaluación automatizada: el script de ejemplo con `TetrisGym(width=8, height=16)` y `Agent(env)` permite ejecutar partidas con semillas controladas y registrar métricas de forma sistemática.
- Prototipado de agentes en entornos personalizados: el agente puede servir de plantilla para adaptar la observación (tablero más pieza) y la acción a otras variantes de juegos de bloques.
- Demostración educativa de inferencia con stable-baselines3: el código de uso incluido en la model card muestra el ciclo `reset` y `act`, útil para ilustrar el bucle de interacción agente-entorno.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 partidas de prueba (semillas 0-99, puntuación original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 69,9 |
| Desviacion estandar | 22,4 |
| Puntuacion minima | 32 |
| Puntuacion maxima | 145 |
| Lineas eliminadas (media) | 4,15 |
| Piezas colocadas (media) | 34,6 |

No se han publicado resultados de benchmarks frente a otros agentes o entornos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento completo de 1.000.000 de pasos se realizó en CPU en 10,6 minutos, lo que indica que la inferencia es ligera y no requiere GPU.
- VRAM estimada: no disponible; el modelo no declara tamaño de pesos y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Compatibilidad con GPU de consumo: no relevante para este agente.
- Opciones de despliegue: carga mediante stable-baselines3 en Python, con el entorno `tetris_gym_szte` (repositorio szegedai/tetris_gym_szte). No se documentan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento de 1.000.000 de pasos en 10,6 minutos en CPU sugiere un coste por paso bajo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de RL para el mismo entorno ni métricas comparativas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un agente entrenado con una recompensa con penalización fuerte, su comportamiento está condicionado por esa función de recompensa y puede no generalizar a otras variantes del juego.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Limitaciones de contexto o idioma: no aplica; el agente solo opera sobre observaciones del tablero 8x16 y la pieza actual.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Caveats para producción: es un trabajo de asignatura con 1.000.000 de pasos y hiperparámetros por defecto; el rendimiento es modesto (puntuación media 69,9, máximo 145) y no se documentan pruebas fuera del conjunto de semillas 0-99.
- Dependencia del entorno: requiere el paquete `tetris_gym_szte` y la definición concreta de la recompensa v1 para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-a2c-jutalom-v1
- Entorno TetrisGym (szegedai): https://github.com/szegedai/tetris_gym_szte
