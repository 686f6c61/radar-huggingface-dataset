# Frenchwizz/MineSweeper

## Resumen

MineSweeper es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3. Lo desarrolla el usuario Frenchwizz y resuelve un problema muy concreto: jugar de forma autónoma a una versión web personalizada del clásico Buscaminas (Minesweeper Mania), construida con Playwright y Gymnasium. No es un modelo de lenguaje ni un transformer generativo, sino una política neuronal que mapea estados del tablero a acciones de clic.

El agente observa un tablero de 9x9 representado como una matriz numérica (donde -1 indica casilla cubierta y 0-8 el número de minas adyacentes reveladas) y emite una acción discreta entre 81 posibles, correspondiente a una de las casillas del tablero. La política es una MlpPolicy, es decir, un perceptrón multicapa que procesa el estado aplanado.

Su relevancia es acotada y didáctica: sirve como ejemplo reproducible de cómo entrenar un agente RL contra un entorno web real mediante automatización de navegador, y como caso de estudio de integración entre Playwright, Gymnasium y Stable-Baselines3. No está pensado para uso general ni para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MlpPolicy (perceptrón multicapa) sobre PPO de Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB, pesos no verificables) |

## Arquitectura y entrenamiento

El agente emplea el algoritmo PPO con una política MlpPolicy. El espacio de observación es un Box de forma 9x9 con valores entre -1 y 8: -1 para casillas cubiertas y 0-8 para el recuento de minas adyacentes en casillas reveladas. El espacio de acciones es Discrete(81), una por cada casilla del tablero 9x9. El entorno es una implementación personalizada de Buscaminas sobre web, gestionada mediante Playwright para la interacción con el navegador y envuelta como entorno Gymnasium.

No se especifican en la información disponible el número de tokens, la composición del dataset (no aplica en RL), ni detalles sobre el número de pasos de entrenamiento, hiperparámetros de PPO (learning rate, clip range, epochs, batch size), arquitectura exacta de las capas ocultas de la MLP, ni si se aplicaron técnicas de reward shaping. Tampoco se documenta el diseño de la función de recompensa (por ejemplo, si penaliza clics sobre minas, prima la revelación de casillas o pondera la victoria). No hay evidencia de innovaciones técnicas más allá del uso de automatización web como entorno de entrenamiento.

## Capacidades

- Jugar partidas de Buscaminas 9x9 en la versión web Minesweeper Mania mediante clics automatizados.
- Interpretar el estado del tablero como matriz numérica de recuentos de minas adyacentes.
- Seleccionar acciones de clic sobre casillas cubiertas (81 acciones discretas).
- Operar contra un entorno web real a través de Playwright, no solo contra un simulador abstracto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes LLM; su "razonamiento" es la política RL aprendida.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura del estado numérico del tablero.

## Casos de uso

- Demostración educativa de RL: sirve para ilustrar un pipeline completo de PPO con Stable-Baselines3 sobre un entorno Gymnasium personalizado, útil en cursos y tutoriales.
- Prueba de concepto de automatización web con Playwright como entorno RL: permite estudiar cómo exponer una aplicación web como entorno de aprendizaje sin necesidad de reimplementar la lógica del juego.
- Benchmark de algoritmos RL: puede usarse como entorno de comparación entre PPO y otros algoritmos (DQN, A2C) sobre el mismo espacio de observación y acción.
- Investigación en reward shaping: el Buscaminas es un dominio con recompensa dispersa y requiere ingeniería de recompensas; el agente sirve como base para experimentar con funciones de recompensa alternativas.
- Generación de datos de juego: puede emplearse para producir trayectorias de partidas que alimenten análisis posteriores o entrenamiento de otros agentes.
- Test de robustez de entornos web: al depender de Playwright, permite evaluar la estabilidad de la automatización frente a cambios de interfaz, latencia o renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de victoria, recompensa media por episodio, número de pasos hasta convergencia ni comparaciones con agentes de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una MLP sobre un estado 9x9 y 81 acciones ocupa del orden de kilobytes a pocos megabytes, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia. Para entrenamiento, una GPU consumer (por ejemplo, RTX 3060 o superior) acelera el proceso, aunque PPO con MLP pequeña también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo, incluidos portátiles con GPU integrada.
- Opciones de despliegue: Stable-Baselines3 (carga del modelo `.zip` con `PPO.load`), y ejecución contra el entorno web mediante Playwright y Gymnasium. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependerán principalmente de la latencia de Playwright y del navegador, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frenchwizz/MineSweeper | PPO + MlpPolicy | Buscaminas web 9x9 (Playwright) | no disponible | no disponible | Hugging Face |
| Agentes DQN sobre Buscaminas (implementaciones comunitarias) | Deep Q-Learning | Buscaminas abstracto | no disponible | variable | Repositorios varios |
| Agentes A2C/PPO sobre entornos Gym clásicos | RL | Entornos Gym estándar | no disponible | variable | Stable-Baselines3 zoo |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente RL sobre un juego determinista con información oculta, su comportamiento está limitado a la política aprendida y no generaliza fuera del tablero 9x9.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede emitir acciones subóptimas o clics sobre minas en estados no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: el agente solo maneja tableros 9x9 y la representación numérica descrita; no admite otros tamaños ni variantes sin reentrenamiento. No procesa lenguaje.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir permiso para uso comercial sin consultar al autor.
- Caveats para producción: el agente depende de Playwright y de la interfaz web concreta de Minesweeper Mania; cambios en el DOM, en el renderizado o en la latencia pueden romper la ejecución. El tamaño del repo es de 0.0 GB, lo que sugiere que los pesos podrían no estar subidos o ser de tamaño despreciable; conviene verificar la disponibilidad real de los artefactos antes de integrarlo. No hay información sobre hiperparámetros ni sobre la función de recompensa, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Frenchwizz/MineSweeper
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Playwright: https://playwright.dev/
- Gymnasium: https://gymnasium.farama.org/
