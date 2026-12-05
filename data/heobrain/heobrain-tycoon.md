# heobrain/heobrain-tycoon

## Resumen

heobrain-tycoon es un conjunto de pesos de un agente de aprendizaje por refuerzo profundo (DQN) entrenado para resolver un entorno Gymnasium personalizado de aterrizaje 2D llamado `착지` (que se traduce como "aterrizaje" en coreano). Lo desarrolla el usuario heobrain y se publica bajo el pipeline `reinforcement-learning` de Hugging Face. No es un modelo de lenguaje: es una política neuronal que mapea un vector de estado de 6 dimensiones a una de 4 acciones discretas, controlando tres propulsores para posar una nave sobre una plataforma amarilla.

El interes del artefacto es fundamentalmente didáctico y reproducible: incluye el código del entorno, los hiperparámetros exactos del entrenamiento, un script de evaluación y una demo en vídeo. El agente alcanza una tasa de aterrizaje del 86 % sobre 50 episodios no vistos (semillas 5000-5049), frente al 0 % de una política aleatoria, según declara el autor en la model card.

La arquitectura es un perceptrón multicapa de tres capas (6-128-128-4) entrenado con DQN estándar (target network y replay buffer) durante 250 000 pasos. El repositorio ocupa 0,0 GB y no incluye licencia declarada, lo que condiciona su reutilización. El idioma de la documentación es el coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP): Linear(6,128) + ReLU + Linear(128,128) + ReLU + Linear(128,4) |
| Parametros totales | Aproximadamente 18 564 (6·128+128 + 128·128+128 + 128·4+4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 6 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en `state_dict` de PyTorch, sin versiones GGUF ni ONNX) |
| Idiomas soportados | Coreano (documentación); el modelo no procesa lenguaje |
| Licencia | No disponible |
| Formato de pesos | PyTorch `state_dict` (`착지두뇌.pt`) |
| Algoritmo | DQN con target network y replay buffer |
| Espacio de estados | `Box(-inf, inf, (6,))`: `[x/5, y/10, vx/2, vy/2, θ, ω/2]` |
| Espacio de acciones | `Discrete(4)`: reposo, propulsor izquierdo, propulsor central, propulsor derecho |
| Entorno | `착지` (Gymnasium, `내_착지_시뮬레이터.py`), pasa `check_env` |
| Pasos de entrenamiento | 250 000 |
| Hiperparámetros | lr 5e-4, gamma 0.99, batch 128, buffer 100 000, target update cada 500 pasos, eps_decay_fraction 0.3 |
| Longitud máxima de episodio | 400 pasos |

## Arquitectura y entrenamiento

La política es una red neuronal densa de tres capas con activaciones ReLU y salida de 4 logits Q, uno por acción. Se entrena con Deep Q-Learning clásico: una red objetivo actualizada cada 500 pasos, un buffer de repetición de 100 000 transiciones, minibatches de 128 y una exploración epsilon-greedy con decaimiento durante el 30 % inicial de los 250 000 pasos totales. El descuento es 0,99 y la tasa de aprendizaje 5e-4. No hay datos de entrenamiento supervisado, RLHF ni DPO: el aprendizaje es puramente por interacción con el simulador.

El entorno define una recompensa de +100 por aterrizaje y -100 por caída o salida de la zona, con costes de combustible (0,3 por uso del propulsor central y 0,03 por los laterales) y un término de potencial shaping. Las condiciones de éxito son `|x| ≤ 1.5`, `|θ| < 0.35`, `vy > -1.5` y `|vx| < 1.2`. El autor menciona además un segundo entorno (JITAI, con intervención por impulsos) resuelto con PPO, pero no forma parte de este repositorio de pesos. No se documenta innovación técnica adicional más allá del diseño del propio simulador.

## Capacidades

- Control de aterrizaje en 2D: selecciona entre cuatro acciones discretas para posar la nave sobre la plataforma.
- Generalización limitada a semillas no vistas: 86 % de éxito en 50 episodios con semillas 5000-5049.
- Gestión implícita de combustible: el agente aprende a penalizar el uso del propulsor central, más caro.
- Reproducibilidad: el repositorio incluye el código del entorno y un script de evaluación con semillas fijas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje ni agentes conversacionales.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.
- No procesa texto: su única entrada es el vector de estado de 6 dimensiones.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo completo y ejecutable de un pipeline DQN (entorno, entrenamiento, evaluación y demo) para cursos o talleres.
- Reproducción de experimentos: las semillas y los hiperparámetros documentados permiten replicar la tasa de aterrizaje del 86 % y comparar variantes.
- Punto de partida para ajuste fino: se puede reentrenar la red con otro entorno o con recompensas modificadas para estudiar el efecto del shaping.
- Evaluación de algoritmos alternativos: el mismo entorno `착지` permite comparar DQN con PPO, SAC o A2C bajo las mismas condiciones de éxito.
- Pruebas de integración de Gymnasium: el entorno pasa `check_env`, por lo que es útil para validar wrappers, monitorización y bucles de evaluación.
- Demostraciones visuales: el GIF y el MP4 incluidos sirven para ilustrar el comportamiento de una política entrenada en presentaciones o material divulgativo.
- Referencia para entornos personalizados: el archivo `내_착지_시뮬레이터.py` es un ejemplo de implementación de `gym.Env` con espacio de estados continuo y acciones discretas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Política | Evaluación | Tasa de aterrizaje |
|---|---|---|
| Aleatoria | 200 episodios | 0 % (176 caídas, 24 salidas) |
| DQN (este modelo) | 50 episodios no vistos, semillas 5000-5049 | 86 % (43 aterrizajes, 7 caídas) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 MB para los pesos (aproximadamente 18 564 parámetros en float32, unos 74 KB), más el coste del runtime de PyTorch.
- GPU recomendadas: ninguna en particular; el modelo cabe en CPU sin problema y se ejecuta en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer y también en Raspberry Pi o entornos embebidos con Python y PyTorch.
- Opciones de despliegue: PyTorch nativo (carga directa del `state_dict`), exportación a TorchScript u ONNX para inferencia ligera; no hay versiones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma oficial; por la arquitectura (tres capas densas), la inferencia por paso es del orden de microsegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entorno | Rendimiento | Licencia |
|---|---|---|---|---|---|
| heobrain-tycoon (este) | DQN, MLP | ~18 564 | `착지` (2D, 4 acciones) | 86 % de aterrizaje en 50 episodios | No disponible |
| Política PPO del mismo autor (JITAI) | PPO | No disponible | JITAI (impulsos) | No disponible en este repositorio | No disponible |
| Política aleatoria (baseline) | — | 0 | `착지` | 0 % | — |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el agente solo se ha evaluado en el modo básico (inclinación inicial de ±0,4 rad); no se ha probado en el modo roadster (inicio invertido 180°), para el que el autor usó una política PPO distinta.
- Patrón de fallo documentado: los 7 fallos de la evaluación ocurrieron cerca de la plataforma (`|x| ≤ 1.6`); 5 por exceso de velocidad de descenso (`vy < -1.5`) y 2 por desviarse unos 0,1 de la plataforma, todos aproximándose desde la izquierda (`x < 0`).
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la política puede generalizar mal fuera de la distribución de estados vista durante el entrenamiento.
- Limitaciones de contexto o idioma: la documentación está en coreano y el modelo no procesa lenguaje; no hay soporte multilingüe.
- Restricciones de licencia: no se declara licencia, lo que impide asumir derechos de uso comercial. Además, el autor indica que el entorno `착지` se basa en el código de prácticas de la semana 3 de la membresía CONNECT AI LAB y que no puede usarse para crear otros cursos.
- Caveat para producción: es un entorno de física de juguete; no debe emplearse para control real de aeronaves ni como sustituto de simuladores físicos rigurosos.
- Repositorio de 0,0 GB y sin descargas: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/heobrain/heobrain-tycoon
- Repositorio GitHub (código, scripts de evaluación y entorno JITAI con PPO): https://github.com/heotaewoong/heobrain-tycoon
- Demo en vídeo: `lander_dqn.mp4` y `lander_dqn.gif` incluidos en el repositorio de Hugging Face
- Entorno: `내_착지_시뮬레이터.py` incluido en el repositorio de Hugging Face
- Pesos: `착지두뇌.pt` incluido en el repositorio de Hugging Face
