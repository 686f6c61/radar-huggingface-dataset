# amiripants/tetris-a2c-jellemzok-jutalom-v2

## Resumen

`amiripants/tetris-a2c-jellemzok-jutalom-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo A2C (Advantage Actor-Critic) de la librería stable-baselines3 para jugar al Tetris. Lo publica el usuario amiripants como proyecto de asignatura de aprendizaje por refuerzo, orientado al entorno Polyois Tetris (`tetris_gym_szte`), con un tablero de 8×16 casillas y 9 tipos de pieza. No es un modelo de lenguaje, sino una política neuronal que mapea observaciones del juego a acciones de colocación de piezas.

El agente se entrena sobre características propias del estado del tablero ("saját jellemzők") con una función de recompensa denominada v2 que aplica una penalización suave. Se ejecutaron 1.000.000 de pasos de entrenamiento en 14,8 minutos sobre CPU. En 100 partidas de evaluación (semillas 0-99) obtiene una puntuación media de 66,5 con desviación estándar 27,4, un mínimo de 23 y un máximo de 192, eliminando de media 3,93 líneas por partida y colocando 33,3 piezas.

Su relevancia es limitada fuera del ámbito académico: el repositorio ocupa 0,0 GB, no registra descargas ni "likes", y no declara licencia ni idiomas. Es un artefacto reproducible y ligero que sirve como ejemplo didáctico de entrenamiento RL con stable-baselines3 y como línea base de referencia para el entorno TetrisGym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal A2C (Advantage Actor-Critic) de stable-baselines3; dimensiones de capas no disponibles |
| Parametros totales | no disponible (repositorio de 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo con observaciones por paso; tablero 8×16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto de stable-baselines3; probablemente `.zip`, no confirmado) |

## Arquitectura y entrenamiento

Se trata de un agente de aprendizaje por refuerzo profundo basado en A2C, el algoritmo síncrono de ventaja actor-crítico implementado en stable-baselines3 con hiperparámetros por defecto. La política consume observaciones construidas a partir de características propias del estado del tablero ("saját jellemzők") y produce acciones de colocación de piezas en un entorno TetrisGym de 8×16 casillas con 9 tipos de pieza distintos. No se documenta la topología exacta de las redes actor y crítico, ni el número de capas o unidades.

El entrenamiento se realizó durante 1.000.000 de pasos en 14,8 minutos sobre CPU, con la función de recompensa v2 que introduce una penalización suave ("enyhe büntetés"). No se especifica la composición exacta de la recompensa, el tamaño de lote, la tasa de aprendizaje ni si se aplicó algún tipo de normalización de observaciones o recompensas. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), dado que no es un modelo de lenguaje.

## Capacidades

- Control de política para el juego del Tetris en el entorno `tetris_gym_szte` (tablero 8×16, 9 tipos de pieza).
- Toma de decisiones secuenciales por paso (selección de acción de colocación de piezas).
- Evaluación reproducible mediante semillas: resultados reportados sobre 100 partidas (semillas 0-99).
- Exportación e integración con stable-baselines3 (`Agent(env)` y `act(obs)`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del bucle de decisión del entorno.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Docencia en aprendizaje por refuerzo: el agente sirve como ejemplo funcional de A2C con stable-baselines3 para prácticas de asignatura, permitiendo reproducir el entrenamiento en CPU en menos de 15 minutos.
- Línea base de referencia para TetrisGym: el resultado de 66,5 de puntuación media y 3,93 líneas eliminadas en 100 semillas puede usarse como punto de partida para comparar algoritmos (PPO, DQN, SAC) o funciones de recompensa alternativas.
- Investigación sobre ingeniería de recompensas: la variante "v2 (enyhe büntetés)" permite estudiar el efecto de penalizaciones suaves frente a versiones sin penalización o con penalización fuerte en el mismo entorno.
- Evaluación de estabilidad de políticas: la desviación estándar de 27,4 sobre 100 semillas y el rango 23-192 permiten analizar la varianza del agente y detectar semillas problemáticas.
- Integración en pipelines de simulación: al cargarse con `Agent(env)` y `act(obs)`, el agente puede insertarse en bucles de simulación o visualización (como el GIF de la model card) para generar demostraciones reproducibles.
- Prototipado de entornos personalizados: sirve como plantilla para entrenar agentes A2C sobre variantes del entorno TetrisGym con distinto tamaño de tablero o conjunto de piezas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 100 partidas de prueba (semillas 0-99, puntuación original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 66,5 |
| Desviacion estandar | 27,4 |
| Puntuacion minima | 23 |
| Puntuacion maxima | 192 |
| Lineas eliminadas (media) | 3,93 |
| Piezas colocadas (media) | 33,3 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros agentes en la información disponible.

## Requisitos de hardware

- Entrenamiento: 1.000.000 de pasos completados en 14,8 minutos sobre CPU, según la model card; no se especifica el modelo de CPU ni el número de núcleos.
- Inferencia: al ser un agente de política neuronal de tamaño reducido (repositorio de 0,0 GB), la inferencia es viable en CPU sin GPU dedicada.
- VRAM estimada: no disponible; por el tamaño del artefacto, previsiblemente inferior a 1 GB, pero no confirmado.
- GPU recomendadas: no disponibles; el autor entrenó en CPU, por lo que no se reportan requisitos de GPU (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no documentada; el entrenamiento en CPU sugiere que no es necesaria.
- Opciones de despliegue: carga mediante stable-baselines3 en Python (`Agent(env)` y `act(obs)`); no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros agentes de Tetris en la información disponible. Como referencia estructural, el propio autor cita el entorno `tetris_gym_szte` de Szeged AI, pero no se aportan resultados de otros algoritmos (PPO, DQN, etc.) sobre el mismo entorno.

| Modelo | Algoritmo | Entorno | Pasos de entrenamiento | Puntuacion media | Licencia |
|---|---|---|---|---|---|
| amiripants/tetris-a2c-jellemzok-jutalom-v2 | A2C (stable-baselines3) | TetrisGym 8×16, 9 piezas | 1.000.000 | 66,5 (100 partidas) | no disponible |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un agente de RL sobre un entorno cerrado, el riesgo de sesgo se limita a la distribución de semillas de entrenamiento, no especificada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el agente puede tomar decisiones subóptimas o fallidas en estados no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje). El agente está restringido al tablero 8×16 y a las 9 piezas del entorno TetrisGym; no se garantiza su transferencia a otros tamaños de tablero o reglas.
- Restricciones de licencia para uso comercial: la licencia no está declarada en la información disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: el repositorio no registra descargas ni "likes", no incluye documentación de hiperparámetros completos ni de la topología de red, y el rendimiento reportado (66,5 de media, máximo 192) es propio de un agente académico de línea base, no de un sistema de producción. No se documenta el formato exacto de los pesos ni la versión de stable-baselines3 utilizada.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que puede indicar que los pesos no están subidos o que el tamaño es inferior a la resolución de medida; conviene verificarlo antes de intentar cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-a2c-jellemzok-jutalom-v2
- Entorno TetrisGym (Szeged AI): https://github.com/szegedai/tetris_gym_szte
- Librería stable-baselines3: no se incluye enlace en la información disponible.
