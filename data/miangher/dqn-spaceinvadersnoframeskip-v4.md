# miangher/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

`miangher/dqn-SpaceInvadersNoFrameskip-v4` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo DQN (Deep Q-Network) de Stable-Baselines3 2.4.1 sobre el entorno Atari `SpaceInvadersNoFrameskip-v4`. Lo publica el usuario `miangher` como práctica de la unidad 3 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluación automatizados localmente usando asistencia de OpenAI Codex. Los pesos se entrenaron desde cero.

El modelo resuelve una única tarea: controlar el videojuego Space Invaders a partir de fotogramas en crudo. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino una política neuronal (CnnPolicy) que mapea observaciones visuales apiladas a acciones discretas. Su relevancia es acotada: sirve como referencia educativa y como ejemplo reproducible de un pipeline de RL en Atari con métricas verificables.

Con 600.000 pasos de entrenamiento, el agente alcanza una recompensa media de 372,3333 +/- 108,2569 en 30 episodios de evaluación, por encima del umbral de 200 fijado por la práctica. El repositorio ocupa 0,0 GB, no tiene descargas ni likes y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DQN con CnnPolicy (red convolucional sobre fotogramas apilados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 4 fotogramas apilados (VecFrameStack de 4) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Stable-Baselines3 (formato .zip de la libreria); tamano del repo 0,0 GB |

## Arquitectura y entrenamiento

El agente es un DQN estándar de Stable-Baselines3 2.4.1 con `CnnPolicy`, entrenado sobre Gymnasium 0.29.1 y ALE 0.10.2 en el entorno `SpaceInvadersNoFrameskip-v4`. La observación se construye con `make_atari_env` sin recorte de recompensa ni terminación al perder una vida, seguido de `VecFrameStack` con 4 fotogramas, `VecTransposeImage` e inferencia determinista en evaluación. El retorno medido es el retorno completo del episodio.

El entrenamiento se realizó desde cero durante 600.000 pasos, con automatización local asistida por OpenAI Codex. La evaluación cubrió 30 episodios y reporta recompensa media de 372,3333 con desviación estándar poblacional de 108,2569 (límite inferior de una desviación: 264,0764). El archivo `eval.json` del repositorio contiene los retornos individuales y la suma SHA-256 de los pesos. No se documentan hiperparámetros de DQN, tamaño de la red, buffer de repetición, epsilon schedule ni semillas empleadas.

## Capacidades

- Control de políticas en el entorno Atari `SpaceInvadersNoFrameskip-v4` a partir de observaciones visuales.
- Toma de decisiones por fotograma con pila de 4 fotogramas como memoria corta.
- Evaluación determinista reproducible mediante `make_atari_env`, `VecFrameStack` y `VecTransposeImage`.
- Integración directa con Stable-Baselines3 2.4.1 y Gymnasium 0.29.1.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No es un modelo de lenguaje: no genera texto, código, matemáticas ni visión descriptiva.

## Casos de uso

- Docencia y prácticas de RL: el modelo sirve como ejemplo reproducible de un DQN entrenado en Atari con métricas y artefactos de evaluación (`eval.json`) para ilustrar el flujo completo de entrenamiento, evaluación y publicación en Hugging Face.
- Línea base para comparación de algoritmos: al estar entrenado 600.000 pasos con DQN estándar y reportar recompensa media y desviación, permite contrastar variantes (Double DQN, Dueling DQN, Rainbow, PPO) bajo el mismo entorno y presupuesto de pasos.
- Verificación de pipelines de RL: la suma SHA-256 de los pesos y los retornos individuales en `eval.json` permiten comprobar reproducibilidad y detectar derivas en entornos de integración continua de experimentos.
- Estudio de sensibilidad a semillas: la propia model card advierte que los resultados pueden variar con otras semillas, por lo que el agente es útil para medir varianza entre ejecuciones con el mismo presupuesto de entrenamiento.
- Prototipado de entornos Atari: sirve como política de referencia para validar wrappers (`VecFrameStack`, `VecTransposeImage`, `make_atari_env`) antes de escalar a entrenamientos más costosos.
- Análisis de evaluación determinista: permite comprobar el efecto de la inferencia determinista frente a la estocástica en el retorno medio de Space Invaders con 30 episodios.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Entorno | Episodios | Verificado |
|---|---|---|---|---|
| Mean reward | 372,3333 +/- 108,2569 | SpaceInvadersNoFrameskip-v4 | 30 | No |
| Limite inferior (media - 1 desv.) | 264,0764 | SpaceInvadersNoFrameskip-v4 | 30 | No |
| Umbral de la practica | 200 | SpaceInvadersNoFrameskip-v4 | no disponible | No |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otros algoritmos o con el rendimiento humano) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser una CnnPolicy sobre fotogramas de Atari, el requisito es muy bajo y cabe en cualquier GPU consumer, aunque no se aporta cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento de 600.000 pasos en Atari es viable en GPU consumer (por ejemplo, RTX 3060 o superiores), pero el autor no documenta el hardware empleado.
- Cabe en GPU consumer: sí, previsiblemente, aunque no se especifica el modelo mínimo.
- Opciones de despliegue: Stable-Baselines3 2.4.1 con Gymnasium 0.29.1 y ALE 0.10.2; no se documentan exportaciones a ONNX, TorchScript ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, cualquier DQN o PPO entrenado en `SpaceInvadersNoFrameskip-v4` con Stable-Baselines3 sería comparable, pero no se aportan métricas de terceros para construir una tabla.

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miangher/dqn-SpaceInvadersNoFrameskip-v4 | DQN (CnnPolicy) | SpaceInvadersNoFrameskip-v4 | 372,3333 +/- 108,2569 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo educativo y de un único simulador: no se incluyen los recursos del entorno y no es transferible a otras tareas sin reentrenamiento.
- Resultados dependientes de la semilla: la model card advierte explícitamente de que los retornos pueden variar con otras semillas; la desviación estándar de 108,2569 sobre 30 episodios es elevada respecto a la media.
- Métrica no verificada: el resultado del model-index figura con `verified: false`.
- Sin licencia declarada: no se especifican términos de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso fuera de ámbito educativo.
- Sin información de hiperparámetros: no se documentan tamaño de red, buffer, tasa de aprendizaje ni política de exploración, lo que dificulta la reproducción exacta.
- Sin soporte de lenguaje natural ni tool calling: no debe emplearse en tareas de texto, código o agentes conversacionales.
- Entorno no incluido: el repositorio no contiene los recursos de ALE/Gymnasium necesarios para ejecutar la política.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/dqn-SpaceInvadersNoFrameskip-v4
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 3): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
- Stable-Baselines3: no disponible en la información proporcionada
- Gymnasium: no disponible en la información proporcionada
- ALE (Arcade Learning Environment): no disponible en la información proporcionada
