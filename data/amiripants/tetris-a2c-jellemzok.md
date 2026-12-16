# amiripants/tetris-a2c-jellemzok

## Resumen

`amiripants/tetris-a2c-jellemzok` es un agente de aprendizaje por refuerzo entrenado con el algoritmo A2C (Advantage Actor-Critic) de la librería `stable-baselines3` para jugar a una variante de Tetris ("Polyois Tetris") sobre un tablero de 8x16 con 9 tipos de piezas. Lo desarrolla el usuario `amiripants` como proyecto de entrega académica de aprendizaje por refuerzo, empleando el entorno `tetris_gym_szte` del repositorio `szegedai/tetris_gym_szte`.

No es un modelo de lenguaje ni una red neuronal generativa: es una política entrenada para un entorno de juego concreto, con observaciones basadas en características propias (no píxeles ni texto) y recompensa original del entorno. Se entrenó durante 1.000.000 de pasos en unos 11,9 minutos sobre CPU con hiperparámetros por defecto de A2C.

Su relevancia es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline de RL con `stable-baselines3` y como referencia de rendimiento base (media de 63,2 puntos en 100 partidas de test con semillas 0-99). El repositorio ocupa 0,0 GB según los metadatos de Hugging Face y no se ha publicado información sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política Actor-Critic (A2C) de stable-baselines3, red neuronal MLP sobre características propias (no se detalla el número de capas ni unidades) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de RL sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (no aplica; pesos de política de RL, no LLM) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; la librería declarada es `stable-baselines3`, lo que implica pesos compatibles con `stable-baselines3` (habitualmente `.zip`) |

## Arquitectura y entrenamiento

El agente utiliza el algoritmo A2C de `stable-baselines3` con hiperparámetros por defecto. Las observaciones no son píxeles del tablero, sino un vector de características diseñadas ("saját jellemzők", características propias), y la función de recompensa es la original del entorno `tetris_gym_szte`. El entorno es un Tetris de tablero 8x16 con 9 tipos de piezas.

El entrenamiento se realizó durante 1.000.000 de pasos, con un tiempo de entrenamiento de 11,9 minutos en CPU. No se menciona en la información disponible el uso de RLHF, DPO, currículo de entrenamiento, decodificación especulativa ni ninguna innovación técnica adicional más allá del uso de características propias como observación. Tampoco se detalla la composición de episodios, el número de entornos paralelos ni la configuración exacta de la red.

## Capacidades

- Control de política para el entorno Tetris 8x16 con 9 tipos de piezas (`tetris_gym_szte`).
- Toma de decisiones por paso a partir de un vector de características propias del estado del tablero.
- Ejecución de partidas completas mediante el bucle `env.reset` / `agent.act` descrito en la model card.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del propio bucle de interacción con el entorno de RL.
- No tiene capacidades multilingües (no aplica).
- No incluye modo de razonamiento explícito, audio ni otras modalidades.

## Casos de uso

- Docencia y prácticas de aprendizaje por refuerzo: el agente sirve como ejemplo reproducible de entrenamiento A2C con `stable-baselines3` sobre un entorno Gym personalizado, útil para comparar hiperparámetros o algoritmos en asignaturas de RL.
- Línea base (baseline) para experimentos en Tetris: al reportar media de 63,2 puntos y desviación de 23,9 en 100 partidas con semillas 0-99, permite comparar métodos nuevos (DQN, PPO, etc.) contra un punto de partida concreto.
- Evaluación de entornos `tetris_gym_szte`: el agente puede usarse para validar que el entorno funciona correctamente (reset, step, recompensas) en pruebas de integración.
- Reproducción de resultados académicos: la model card documenta pasos (1.000.000), tiempo (11,9 min en CPU) y métricas de test, lo que facilita replicar el experimento en un entorno de laboratorio.
- Prototipado de pipelines de RL en CPU: al entrenarse en menos de 12 minutos en CPU, es adecuado para pruebas rápidas de infraestructura (logging, checkpoints, evaluación con semillas fijas) antes de escalar a entornos más costosos.
- Demostración interactiva del agente: el GIF incluido en la model card (`jatek.gif`, partida completa con semilla 0) y el snippet de uso permiten montar una demo mínima en notebook o script para presentaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 partidas de test (semillas 0-99, puntuación original):

| Metrica | Valor |
|---|---|
| Puntuacion media | 63,2 |
| Desviacion estandar | 23,9 |
| Minimo | 31 |
| Maximo | 152 |
| Lineas eliminadas (media) | 3,67 |
| Piezas colocadas (media) | 32,8 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otros agentes o con políticas heurísticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el agente se entrenó en CPU y, por el tipo de política (A2C sobre características propias), la inferencia es viable en CPU sin GPU.
- GPU recomendadas: no se especifican; no es necesario GPU para ejecutar la política.
- Cabe en GPU consumer: sí, en cualquier GPU consumer o incluso en CPU, dado que el entrenamiento completo requirió 11,9 minutos en CPU.
- Opciones de despliegue: `stable-baselines3` (carga de pesos de política) junto con el entorno `tetris_gym_szte`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explícita; el dato de 11,9 minutos para 1.000.000 de pasos de entrenamiento en CPU sugiere un coste por paso muy bajo, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No se han encontrado en la información disponible otros agentes de RL para el mismo entorno `tetris_gym_szte` ni modelos comparables publicados por el mismo autor. Como referencia cualitativa de la categoría (agentes A2C en `stable-baselines3` para juegos de tablero), no se dispone de datos de parámetros, contexto ni licencia de alternativas concretas, por lo que la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amiripants/tetris-a2c-jellemzok` | no disponible | no aplica | 63,2 puntos de media en 100 partidas (semillas 0-99) | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un agente de RL entrenado con recompensa original del entorno, su comportamiento está limitado a la dinámica de ese Tetris concreto (8x16, 9 piezas).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la generalización pobre a configuraciones de tablero o conjuntos de piezas distintos de los de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el agente no procesa texto ni lenguaje natural.
- Restricciones de licencia para uso comercial: la licencia no está disponible en los metadatos ni en la model card, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: el rendimiento es modesto (media de 63,2 puntos, máximo 152 en 100 partidas), el entrenamiento usó hiperparámetros por defecto y 1.000.000 de pasos, y no se reportan evaluaciones fuera de las semillas 0-99. El repositorio figura con tamaño 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar completos o que el paquete no está verificado. La model card está redactada en húngaro y no incluye instrucciones de carga de pesos más allá de un snippet de uso que asume la existencia de un módulo `agent.agent.Agent`.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-a2c-jellemzok
- Entorno utilizado (`tetris_gym_szte`): https://github.com/szegedai/tetris_gym_szte
- Librería de entrenamiento: https://github.com/DLR-RM/stable-baselines3
