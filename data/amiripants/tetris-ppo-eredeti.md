# amiripants/tetris-ppo-eredeti

## Resumen

`amiripants/tetris-ppo-eredeti` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3 para jugar a una variante de Tetris denominada Polyois Tetris, implementada en el entorno `tetris_gym_szte` del repositorio szegedai. El tablero tiene dimensiones de 8×16 y utiliza 9 tipos de piezas distintas. Se trata de un proyecto academico de aprendizaje por refuerzo (el propio autor lo describe como "Megerősítéses tanulás beadandó", es decir, una entrega de asignatura), no de un modelo de lenguaje ni de un modelo fundacional.

El agente fue entrenado durante 1.000.000 de pasos de entrenamiento en CPU, con una duracion de 19,4 minutos, usando los hiperparametros por defecto de PPO y la funcion de recompensa original del entorno. La observacion del entorno combina el estado del tablero y la pieza actual. En una evaluacion de 100 partidas de prueba (semillas 0 a 99) obtuvo una puntuacion media de 51,7 puntos con una desviacion estandar de 17,2, un minimo de 18 y un maximo de 104, eliminando de media 2,66 lineas y colocando 29,9 piezas por partida.

Su relevancia es limitada fuera del ambito docente: el repositorio tiene 0 descargas y 0 likes, no se especifica licencia y el tamano del repositorio aparece como 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o son de tamano despreciable. Resulta util como ejemplo reproducible de entrenamiento PPO en un entorno Gym personalizado, pero no como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para aprendizaje por refuerzo (PPO, Stable-Baselines3); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo; observacion = tablero 8×16 + pieza actual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (formato nativo de Stable-Baselines3, presumiblemente `.zip`, no confirmado en la informacion) |

## Arquitectura y entrenamiento

El agente se entrena con PPO (Proximal Policy Optimization) usando Stable-Baselines3 con los hiperparametros por defecto. El entorno es Polyois Tetris del repositorio `tetris_gym_szte`, con un tablero de 8×16 y 9 tipos de pieza. La observacion combina el estado del tablero y la pieza actual, y la funcion de recompensa es la original del entorno ("eredeti" significa original en hungaro, lo que da nombre al modelo).

El entrenamiento consistio en 1.000.000 de pasos ejecutados en CPU durante 19,4 minutos. No se mencionan tecnicas adicionales como curriculo, recompensas conformadas, imitacion o busqueda de arbol (MCTS). Tampoco se detalla la arquitectura concreta de la red (numero de capas, unidades, si es MLP o CNN), dato que queda como no disponible.

## Capacidades

- Control de un entorno de Tetris 8×16 con 9 tipos de pieza mediante acciones discretas.
- Toma de decisiones paso a paso a partir de la observacion compuesta por tablero y pieza actual.
- Politica entrenada con PPO que maximiza la recompensa original del entorno.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni comportamiento de agente multi-paso fuera del bucle del entorno.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Docencia y practicas de aprendizaje por refuerzo: sirve como referencia reproducible de un entrenamiento PPO completo en un entorno Gym personalizado, con hiperparametros por defecto y resultados medidos en 100 semillas.
- Comparacion de algoritmos en Tetris: permite contrastar PPO frente a otros algoritmos (DQN, A2C) sobre el mismo entorno `tetris_gym_szte` y la misma recompensa original.
- Estudio de funciones de recompensa: al estar etiquetado como "eredeti" (recompensa original), sirve como linea base para evaluar variantes de recompensa conformada o penalizaciones por huecos.
- Prototipado de entornos Gym: el codigo de uso del README (instanciar `TetrisGym`, crear `Agent`, llamar a `act`) sirve como plantilla para integrar agentes Stable-Baselines3 en pipelines de evaluacion.
- Analisis de robustez por semilla: los resultados por semilla (0 a 99) permiten estudiar la varianza del agente (desviacion estandar de 17,2 puntos, rango 18-104).
- Experimentos de bajo coste en CPU: el entrenamiento completo en 19,4 minutos de CPU lo hace adecuado para laboratorios sin GPU o para pruebas rapidas de iteracion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 partidas de prueba (semillas 0 a 99, puntuacion original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 51,7 |
| Desviacion estandar | 17,2 |
| Puntuacion minima | 18 |
| Puntuacion maxima | 104 |
| Lineas eliminadas (media) | 2,66 |
| Piezas colocadas (media) | 29,9 |

No se han publicado resultados comparativos con otros agentes o algoritmos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento completo de 1.000.000 de pasos se realizo en CPU en 19,4 minutos, por lo que la inferencia de la politica es viable en cualquier CPU moderna sin GPU.
- VRAM estimada: no disponible; al no conocerse la arquitectura de la red ni el tamano de los pesos, no puede estimarse con rigor. Por la naturaleza del entorno (tablero 8×16), es previsible que sea muy baja, pero no se confirma en la informacion.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer o incluso sin GPU, aunque el dato no esta confirmado explicitamente.
- Opciones de despliegue: carga mediante Stable-Baselines3 (formato nativo de la libreria) y ejecucion dentro del entorno `tetris_gym_szte`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. Como referencia cualitativa, cualquier agente PPO o DQN entrenado sobre `tetris_gym_szte` seria comparable, pero no se dispone de datos de otros agentes para construir una tabla con cifras.

## Limitaciones y advertencias

- Proyecto academico: el autor lo presenta como entrega de asignatura, sin indicios de mantenimiento ni soporte.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial o la redistribucion no estan autorizados de forma explicita.
- Repositorio sin actividad: 0 descargas y 0 likes; el tamano del repositorio figura como 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o son de tamano despreciable.
- Rendimiento limitado: una media de 51,7 puntos y 2,66 lineas eliminadas por partida indica un agente debil, lejos de jugadores expertos en Tetris.
- Alta varianza: la desviacion estandar de 17,2 sobre una media de 51,7 supone una variabilidad relativa considerable entre semillas.
- Arquitectura no documentada: no se describe la red neuronal, lo que dificulta reproducir el entrenamiento o estimar requisitos de recursos.
- Entorno especifico: el agente solo es valido para el entorno `tetris_gym_szte` con tablero 8×16 y 9 piezas; no generaliza a otras variantes de Tetris.
- Sin capacidades linguisticas ni de vision: no debe emplearse fuera del bucle de control del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-ppo-eredeti
- Entorno Tetris Gym (szegedai): https://github.com/szegedai/tetris_gym_szte
- Stable-Baselines3: no se proporciona enlace en la informacion disponible
