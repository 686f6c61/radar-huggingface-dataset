# amiripants/tetris-dqn-jellemzok-jutalom-v2

## Resumen

`amiripants/tetris-dqn-jellemzok-jutalom-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo DQN (Deep Q-Network) de la libreria stable-baselines3 para jugar a una variante de Tetris denominada Polyois Tetris, implementada en el entorno `tetris_gym_szte` (tablero de 8x16 y 9 tipos de piezas). El modelo ha sido desarrollado por el usuario amiripants como proyecto academico de aprendizaje por refuerzo.

El agente utiliza caracteristicas propias del estado del tablero (no imagenes) como observaciones y fue entrenado durante 1.000.000 de pasos con una recompensa version 2 que introduce una penalizacion leve. El entrenamiento completo requirio 9,6 minutos en CPU, lo que indica que se trata de un modelo muy ligero orientado a experimentacion y docencia mas que a produccion.

Su relevancia es limitada fuera del ambito academico: no es un modelo de lenguaje ni de vision, no tiene capacidades generativas y su unico proposito es controlar un entorno de Tetris concreto. Se incluye en esta ficha por completitud del catalogo, pero no debe confundirse con un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DQN (Deep Q-Network) sobre red neuronal de caracteristicas, via stable-baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones por paso, no secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (formato nativo de stable-baselines3, presumiblemente .zip; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El agente sigue el paradigma de aprendizaje por refuerzo profundo con el algoritmo DQN implementado en stable-baselines3 usando hiperparametros por defecto. Las observaciones no son imagenes del tablero, sino un vector de caracteristicas extraidas del estado (jellemzok = caracteristicas en hungaro). La funcion de recompensa es la version 2, que aplica una penalizacion leve (enyhe buntetes) respecto a versiones anteriores.

El entrenamiento se realizo durante 1.000.000 de pasos de interaccion con el entorno, completandose en 9,6 minutos sobre CPU. No se menciona el uso de tecnicas como double DQN, dueling, prioritized replay ni redes objetivo personalizadas; se asume la configuracion estandar de DQN de stable-baselines3. El entorno es Polyois Tetris del repositorio `szegedai/tetris_gym_szte`, con tablero de 8x16 y 9 tipos de piezas.

## Capacidades

- Control de politica para el entorno TetrisGym (8x16, 9 piezas): dado un estado, devuelve una accion discreta.
- Toma de decisiones por refuerzo en un unico dominio; no generaliza a otras tareas.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle propio del entorno de refuerzo.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo de razonamiento explicito, vision, audio ni etiquetas think.
- Inferencia ligera: la red es pequena y ejecutable en CPU.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo funcional de un agente DQN entrenado con stable-baselines3 sobre un entorno Gym, util para ilustrar el ciclo entrenamiento-evaluacion en asignaturas de IA.
- Evaluacion de entornos de simulacion: permite validar que el entorno `tetris_gym_szte` funciona correctamente y que las recompensas version 2 producen politicas razonables.
- Linea base de comparacion: al usar hiperparametros por defecto y 1M de pasos, actua como referencia minima frente a variantes con recompensas o arquitecturas mejoradas.
- Experimentacion con ingenieria de recompensas: la diferencia entre recompensa v1 y v2 (penalizacion leve) permite estudiar el impacto de la funcion de recompensa en el puntaje medio.
- Reproduccion de resultados academicos: el codigo de uso incluido en la model card permite reproducir la evaluacion sobre seeds 0-99 con el agente cargado.
- Prototipado rapido en CPU: al entrenarse en menos de 10 minutos en CPU, es adecuado para ciclos iterativos de investigacion sin acceso a GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 partidas de prueba (seeds 0-99, puntuacion original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 40,4 |
| Desviacion estandar | 13,9 |
| Puntuacion minima | 22 |
| Puntuacion maxima | 83 |
| Lineas eliminadas (media) | 1,58 |
| Piezas colocadas (media) | 27,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje ni de vision. No se dispone de comparativas con otros agentes DQN en el mismo entorno en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repo (0,0 GB) y el entrenamiento en CPU en 9,6 minutos, la inferencia es viable en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; tambien funciona en CPU.
- Opciones de despliegue: carga mediante stable-baselines3 en Python; requiere el entorno `tetris_gym_szte` y el codigo del agente incluido en el repositorio del autor.
- Latencia y throughput estimados: no disponibles de forma explicita; el entrenamiento de 1M de pasos en 9,6 minutos en CPU sugiere una tasa de interaccion del orden de miles de pasos por segundo, pero no se confirma en la informacion.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros agentes DQN comparables en el mismo entorno `tetris_gym_szte` ni variantes del mismo autor con las que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si permite uso comercial; debe contactarse con el autor antes de cualquier uso fuera del ambito academico.
- Rendimiento bajo: puntuacion media de 40,4 y 1,58 lineas eliminadas por partida indican una politica muy debil, lejos de un jugador competente.
- Entrenamiento corto: 1M de pasos con hiperparametros por defecto, sin tecnicas avanzadas (double DQN, dueling, prioritized replay) que probablemente mejorarían el resultado.
- Especifico del entorno: solo funciona con `tetris_gym_szte` (8x16, 9 piezas); no es transferible a otros entornos ni a Tetris estandar.
- Sin capacidades de lenguaje, vision ni agentes: no debe usarse para tareas de NLP, generacion ni razonamiento.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero la politica puede tomar acciones suboptimas o invalidas segun el estado.
- Dependencia de codigo externo: el ejemplo de uso requiere el modulo `agent.agent` del repositorio del autor y el entorno `tetris_gym_szte`; sin ellos el modelo no es utilizable.
- Repositorio de tamano 0,0 GB y sin descargas ni likes: posiblemente incompleto o de muy reciente creacion; conviene verificar la integridad de los pesos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-dqn-jellemzok-jutalom-v2
- Entorno TetrisGym: https://github.com/szegedai/tetris_gym_szte
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
