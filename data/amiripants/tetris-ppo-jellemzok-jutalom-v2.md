# amiripants/tetris-ppo-jellemzok-jutalom-v2

## Resumen

`tetris-ppo-jellemzok-jutalom-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) de la librería Stable-Baselines3 para jugar a una variante de Tetris denominada Polyois Tetris. Lo publica el usuario de Hugging Face `amiripants` como proyecto de entrega académica de refuerzo, utilizando el entorno `tetris_gym_szte` del repositorio de Szeged AI, con un tablero de 8×16 y 9 tipos de piezas.

El agente se entrenó durante 1.000.000 de pasos de entorno en CPU en 18,6 minutos, con observaciones basadas en características propias (feature engineering manual) y una función de recompensa v2 con penalizaciones leves. No es un modelo de lenguaje ni una red neuronal generativa: es una política de control entrenada para un juego concreto, empaquetada con el formato de serialización de Stable-Baselines3.

Su relevancia es limitada fuera del contexto educativo: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, y no se ha publicado información sobre licencia ni idiomas. Resulta útil como ejemplo reproducible de un pipeline PPO completo (entorno, features, recompensa y evaluación) y como referencia para experimentos de RL en entornos tipo Gym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO (Stable-Baselines3); detalles de red no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Serializacion de Stable-Baselines3 (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Se trata de un agente de aprendizaje por refuerzo entrenado con PPO usando los hiperparámetros por defecto de Stable-Baselines3. El entorno es `tetris_gym_szte` (Polyois Tetris), con tablero de 8×16 casillas y 9 tipos de piezas. Las observaciones no son la imagen cruda del tablero, sino características propias definidas por el autor (el repositorio no detalla cuáles).

La función de recompensa empleada es la versión v2, descrita como "penalización leve". El entrenamiento se realizó durante 1.000.000 de pasos de entorno, completados en 18,6 minutos sobre CPU. No se indica si hubo ajuste fino posterior, currículo de entrenamiento ni búsqueda de hiperparámetros. Tampoco se documenta la arquitectura exacta de las redes (política y función de valor) ni el número de parámetros.

## Capacidades

- Control de política para el juego Polyois Tetris en tableros de 8×16 con 9 tipos de piezas.
- Toma de decisiones paso a paso a partir de características propias del estado del tablero.
- Inferencia mediante la interfaz `act(obs)` de Stable-Baselines3.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes multi-paso fuera del bucle del entorno de Tetris.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Evaluación académica de PPO: sirve como referencia reproducible para comparar configuraciones de recompensa (v1 frente a v2) en el mismo entorno `tetris_gym_szte`, dado que el autor documenta métricas sobre 100 partidas con seeds 0–99.
- Línea base en experimentos de RL: puede utilizarse como política de referencia (baseline) para medir mejoras de algoritmos alternativos (DQN, A2C, SAC discretizado) sobre el mismo tablero 8×16.
- Estudio de ingeniería de características: al usar "características propias" en lugar de observaciones crudas, permite analizar el impacto del diseño de features en el rendimiento final del agente.
- Demostración docente de un pipeline completo: el repositorio incluye código de carga del entorno y del agente, útil para ilustrar el ciclo entorno–agente–acción en Stable-Baselines3.
- Análisis de funciones de recompensa: la variante "penalización leve" permite estudiar cómo cambios en la señal de recompensa afectan a la puntuación media (78,8) y a las líneas eliminadas (5,11 de media).
- Prototipado de agentes para entornos Gym personalizados: el patrón de integración con `TetrisGym(width=8, height=16)` es reutilizable para otros entornos de la familia Gymnasium.

## Benchmarks y rendimiento

El autor publica resultados sobre 100 partidas de test con seeds 0–99 usando la puntuación original del entorno:

| Metrica | Valor |
|---|---|
| Puntuacion media | 78,8 |
| Desviacion estandar | 32,0 |
| Puntuacion minima | 31 |
| Puntuacion maxima | 216 |
| Lineas eliminadas (media) | 5,11 |
| Piezas colocadas (media) | 36,0 |

No se han publicado resultados de benchmarks comparativos con otros agentes o algoritmos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento completo (1.000.000 de pasos) se realizó en CPU en 18,6 minutos, por lo que la inferencia es viable en cualquier CPU moderna sin GPU.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se especifica el tamaño de los pesos.
- GPU recomendadas: no se requieren; no hay datos de aceleración GPU.
- Cabe en cualquier GPU consumer (y en CPU), dado el tamaño reducido del artefacto.
- Opciones de despliegue: carga mediante Stable-Baselines3 en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen del entorno `TetrisGym` y del hardware.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Se trata de un agente PPO específico para Polyois Tetris sin referencias a alternativas públicas en la model card ni en los metadatos de Hugging Face.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tetris-ppo-jellemzok-jutalom-v2 | No disponible | No aplica | Puntuacion media 78,8 (100 partidas) | No disponible | Hugging Face (0 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente de RL sobre un entorno determinista y acotado, el concepto de sesgo social no aplica, pero sí puede presentar sesgo hacia las condiciones de entrenamiento (seeds y distribución de piezas vistas).
- Riesgo de alucinación: no aplica en el sentido de modelos generativos; sin embargo, la política puede generalizar mal fuera de la distribución de estados del entorno 8×16.
- Limitaciones de contexto o idioma: no aplica; el agente solo opera sobre el entorno `TetrisGym` con tablero 8×16 y 9 piezas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y el artefacto ocupa 0,0 GB; conviene verificar la integridad de los pesos antes de reutilizarlo. El código de carga asume la estructura `agent/agent.py` del repositorio del autor, no incluida en la model card.
- El rendimiento reportado (media 78,8, mínimo 31) indica una política funcional pero con alta varianza (desviación estándar 32,0), insuficiente para aplicaciones que requieran robustez.

## Enlaces

- Hugging Face: https://huggingface.co/amiripants/tetris-ppo-jellemzok-jutalom-v2
- Entorno Polyois Tetris (Szeged AI): https://github.com/szegedai/tetris_gym_szte
- Stable-Baselines3 (librería de entrenamiento): no se incluye enlace en la informacion proporcionada
