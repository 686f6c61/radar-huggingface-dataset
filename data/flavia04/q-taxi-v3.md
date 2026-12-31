# flavia04/q-Taxi-v3

## Resumen

`flavia04/q-Taxi-v3` es un agente de aprendizaje por refuerzo que implementa el algoritmo Q-learning clásico sobre el entorno Taxi-v3 de Gymnasium (OpenAI Gym). Lo publica el usuario flavia04 como parte de un curso de deep reinforcement learning, y el repositorio incluye la tabla Q entrenada (`q-learning.pkl`), las métricas de evaluación (`results.json`) y una grabación de la política ejecutándose (`replay.mp4`).

No se trata de un modelo de lenguaje sino de un agente tabular: no hay pesos neuronales, tokenizador ni ventana de contexto. El problema que resuelve es el de navegación y recogida de pasajeros en una cuadrícula de 5x5 con 500 estados discretos y 6 acciones, un benchmark educativo habitual para validar implementaciones de refuerzo.

Es relevante ahora únicamente como referencia didáctica o como línea base de Q-learning tabular: permite reproducir una política funcional con un fichero de pocos kilobytes y sin GPU, útil para comparar contra técnicas más modernas (DQN, PPO) en el mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (sin red neuronal) |
| Parametros totales | no disponible (tabla Q sobre 500 estados x 6 acciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entorno de un paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | fichero pickle (`q-learning.pkl`) con la tabla Q y la configuracion |

## Arquitectura y entrenamiento

El agente emplea Q-learning tabular, un método off-policy de diferencias temporales que actualiza la función de valor-acción mediante la regla de Bellman con un factor de descuento. El espacio de estados de Taxi-v3 es discreto y finito (500 estados) y el de acciones también (6 acciones: norte, sur, este, oeste, recoger y dejar pasajero), por lo que la política se almacena íntegramente en una tabla Q sin aproximación funcional.

La model card no detalla hiperparámetros de entrenamiento como tasa de aprendizaje, factor de descuento, política epsilon-greedy, número de episodios ni semilla. Tampoco describe composición de datos ni etapas de optimización adicionales (no aplica RLHF/DPO, al no ser un modelo de lenguaje). Los artefactos publicados son `q-learning.pkl`, `results.json` y `replay.mp4`; el tamaño del repositorio es de 0,0 GB.

## Capacidades

- Control discreto en el entorno Taxi-v3: selección de acciones para recoger y dejar pasajeros en la parada correcta.
- Política determinista derivada de la tabla Q (argmax sobre acciones).
- Sin capacidades de generación de texto, código, matemáticas ni razonamiento simbólico.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes conversacionales ni razonamiento multi-paso más allá de la planificación implícita en la función Q.
- Sin capacidades multilingües, de visión ni de audio.
- Reproducible mediante el fichero serializado y el replay incluido en el repositorio, útil para inspección cualitativa del comportamiento.

## Casos de uso

- Docencia de Q-learning: sirve como ejemplo completo y mínimo (tabla Q plus métricas plus vídeo) para explicar la diferencia entre métodos tabulares y aproximaciones con redes neuronales.
- Validación de implementaciones propias: permite comparar la media de recompensa obtenida por un agente casero frente a la línea base publicada (9,50 ± 2,33 en 10 episodios).
- Línea base para experimentos con DQN o PPO: el resultado tabular es el techo práctico esperable en Taxi-v3 antes de introducir aproximación funcional.
- Análisis de políticas en entornos discretos: la tabla Q se puede inspeccionar directamente para estudiar la asignación de valores a pares estado-acción.
- Test de integración de pipelines de RL: el repositorio sirve para verificar que un entorno Gymnasium, un cargador de checkpoints y un evaluador funcionan de extremo a extremo.
- Material de demostración en entornos educativos sin GPU: el agente se ejecuta en CPU con un coste de memoria despreciable.
- Reproducción de resultados en auditorías de cursos: al incluir `results.json` y `replay.mp4`, permite verificar que la evaluación declarada es coherente con el vídeo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados: `verified: false`).

| Entorno | Metrica | Valor | Episodios de evaluacion |
|---|---|---|---|
| Taxi-v3 | mean_reward | 9,50 ± 2,33 | 10 |

No se han publicado resultados de benchmarks en la informacion disponible para otros entornos ni comparativas con otros agentes.

## Requisitos de hardware

- VRAM: no aplica; el agente es tabular y no requiere GPU.
- GPU recomendadas: ninguna; ejecución íntegra en CPU.
- Cabe en cualquier equipo consumer, incluido Raspberry Pi y máquinas sin acelerador.
- Opciones de despliegue: carga directa del fichero `q-learning.pkl` desde Python con el entorno `Taxi-v3` de Gymnasium; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza tabular se espera una consulta O(1) por paso, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|---|
| flavia04/q-Taxi-v3 | Q-learning tabular | Taxi-v3 | no aplica (tabla Q de 500 x 6) | no disponible | mean_reward 9,50 ± 2,33 (10 episodios) | no disponible |
| Agentes DQN sobre Taxi-v3 | Red neuronal | Taxi-v3 | no disponible | no disponible | no disponible | no disponible |
| Agentes PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para los alternativas DQN y PPO; se listan únicamente como categorías de referencia.

## Limitaciones y advertencias

- El resultado declarado proviene de solo 10 episodios de evaluación y está marcado como no verificado, por lo que la varianza observada (2,33) es alta y la cifra debe interpretarse con cautela.
- La licencia no está especificada, lo que impide asumir permiso explícito para uso comercial o redistribución; conviene contactar al autor antes de integrarlo en productos.
- El agente está sobreajustado al entorno Taxi-v3 y no generaliza a otros dominios ni a variantes del entorno sin reentrenamiento.
- No existe soporte para entradas textuales ni multimodales; no debe utilizarse como componentes de sistemas de IA generativa.
- La serialización en pickle implica riesgos de seguridad al deserializar ficheros de origen no confiable; conviene revisar el archivo antes de cargarlo.
- No hay información sobre datos de entrenamiento, semillas ni hiperparámetros, lo que limita la reproducibilidad estricta.
- La documentación del repositorio es mínima y el número de descargas es 0, lo que reduce la evidencia externa sobre su fiabilidad.
- Al ser un método off-policy tabular, no incorpora mecanismos de exploración avanzados ni regularización frente a entornos no estacionarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flavia04/q-Taxi-v3
- Entorno Taxi-v3 de Gymnasium (referencia): no disponible en la informacion proporcionada
- Paper o blog asociado: no disponible en la informacion proporcionada
- Demo: `replay.mp4` incluido en el repositorio (sin URL directa en la informacion proporcionada)
